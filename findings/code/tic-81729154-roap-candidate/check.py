#!/usr/bin/env python3
"""TIC 81729154: 76.77 c/d pulsation and Gaia XP delta-a.

Usage: check.py --cache DIR --out results.json --figure fold.png
Needs numpy, scipy, astropy, matplotlib. Downloads public data only.
"""

import argparse
import csv
import io
import json
import time
import urllib.parse
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
from scipy.ndimage import median_filter

TIC = 81729154
GAIA = 3436264279671339392
RA, DEC = 92.66915544, 27.48604829
F0 = 76.767
SECTORS = (71, 72)
EARLY = (43, 44, 45)  # 600 s cadence: the signal lies above the 72 c/d Nyquist frequency
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
DATALINK = "https://gea.esac.esa.int/data-server/data"
WL = np.arange(336.0, 1021.0, 2.0)


def get(url, cache, name, data=None):
    path = cache / name
    if path.exists():
        return path.read_bytes()
    for attempt in range(8):
        try:
            with urllib.request.urlopen(url, data=data, timeout=600) as r:
                body = r.read()
            path.write_bytes(body)
            return body
        except OSError:
            if attempt == 7:
                raise
            time.sleep(20 * (attempt + 1))


def tap(q, cache, name):
    body = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode()
    return list(csv.DictReader(io.StringIO(get(GAIA_TAP, cache, name, body).decode())))


def qlp(sector, cache):
    name = f"hlsp_qlp_tess_ffi_s{sector:04d}-{TIC:016d}_tess_v01_llc.fits"
    t16 = f"{TIC:016d}"
    uri = f"mast:HLSP/qlp/s{sector:04d}/" + "/".join(t16[i:i + 4] for i in range(0, 16, 4)) + f"/{name}"
    get("https://mast.stsci.edu/api/v0.1/Download/file?uri=" + urllib.parse.quote(uri, safe=""), cache, name)
    with fits.open(cache / name) as h:
        flux = "DET_FLUX" if "DET_FLUX" in h[1].columns.names else "KSPSAP_FLUX"
        out = {c: np.array(h[1].data[c]) for c in ("TIME", "CADENCENO", "SAP_FLUX", "QUALITY")}
        out["DET_FLUX"] = np.array(h[1].data[flux])
        return out


def series(d, column):
    ok = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]) & np.isfinite(d[column])
    t = d["TIME"][ok].astype(float)
    f = d[column][ok].astype(float)
    return t, f / np.median(f) - 1, d["CADENCENO"][ok].astype(float)


def spectrum(t, f, fr):
    return np.sqrt(4 * LombScargle(t, f).power(fr, normalization="psd") / len(t))


def fit(t, f, f0):
    """Frequency, error, amplitude and amplitude S/N of one sinusoid."""
    half = 1 / np.ptp(t)
    fr = np.linspace(f0 - half, f0 + half, 4001)
    a = spectrum(t, f, fr)
    best = fr[a.argmax()]
    x = 2 * np.pi * best * (t - t.mean())
    X = np.column_stack([np.sin(x), np.cos(x), np.ones_like(t)])
    c = np.linalg.lstsq(X, f, rcond=None)[0]
    sigma = np.std(f - X @ c)
    amp = np.hypot(c[0], c[1])
    err_a = sigma * np.sqrt(2 / len(t))
    err_f = np.sqrt(6 / len(t)) * sigma / (np.pi * np.ptp(t) * amp)
    return best, err_f, amp, amp / err_a


def sector_results(cache):
    out, data = {}, {}
    for s in SECTORS:
        d = qlp(s, cache)
        res = {}
        for column in ("DET_FLUX", "SAP_FLUX"):
            t, f, cad = series(d, column)
            if column == "SAP_FLUX":
                f = f - median_filter(f, size=int(1.0 / np.median(np.diff(t))) | 1, mode="nearest")
            freq, err, amp, snr = fit(t, f, F0)
            res[column] = {"n": len(t), "frequency_cd": freq, "frequency_err": err,
                           "semi_amplitude_ppt": 1e3 * amp, "amplitude_snr": snr}
        t, f, cad = series(d, "DET_FLUX")
        fs = 1 / np.polyfit(cad, t, 1)[0]
        fr = np.arange(0.5, fs / 2, 0.1 / np.ptp(t))
        a = spectrum(t, f, fr)
        band = (np.abs(fr - F0) < 10) & (np.abs(fr - F0) > 0.3)
        low = fr < 60
        res["sampling_per_day"] = fs
        res["strongest_peak_cd"] = float(fr[a.argmax()])
        res["strongest_peak_ppt"] = float(1e3 * a.max())
        res["peak_over_local_median"] = float(a[np.abs(fr - F0) < 0.1].max() / np.median(a[band]))
        res["strongest_below_60_cd"] = [float(fr[low][a[low].argmax()]), float(1e3 * a[low].max())]
        out[s] = res
        data[s] = (t, f, fr, a)
    return out, data


def early_sectors(cache, freq):
    """Strongest peak from 20 to 72 c/d in 600 s data, against the predicted reflection of freq."""
    out = {}
    for s in EARLY:
        t, f, cad = series(qlp(s, cache), "DET_FLUX")
        fs = 1 / np.polyfit(cad, t, 1)[0]
        fr = np.arange(20, fs / 2, 0.1 / np.ptp(t))
        a = spectrum(t, f, fr)
        best, err, amp, snr = fit(t, f, fr[a.argmax()])
        out[s] = {"predicted_reflection_cd": float(fs - freq), "strongest_peak_cd": float(best), "frequency_err": float(err),
                  "semi_amplitude_ppt": float(1e3 * amp), "amplitude_snr": float(snr),
                  "peak_over_median": float(a.max() / np.median(a))}
    return out


def alias_test(sectors):
    a, b = (sectors[s] for s in SECTORS)
    df = b["DET_FLUX"]["frequency_cd"] - a["DET_FLUX"]["frequency_cd"]
    err = float(np.hypot(a["DET_FLUX"]["frequency_err"], b["DET_FLUX"]["frequency_err"]))
    step = b["sampling_per_day"] - a["sampling_per_day"]
    return {"difference_cd": df, "error_cd": err, "no_reflection_sigma": abs(df) / err,
            "reflection_sigma": {f"k={k}{'+' if s > 0 else '-'}": abs(df - s * k * step) / err
                                 for k in (1, 2, 3) for s in (1, -1)}}


def pixels(sector, cache, freq):
    url = (f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y=15&x=15&units=px&sector={sector}")
    body = get(url, cache, f"tesscut_s{sector}.zip")
    z = zipfile.ZipFile(io.BytesIO(body))
    (cache / f"tesscut_s{sector}.fits").write_bytes(z.read(z.namelist()[0]))
    with fits.open(cache / f"tesscut_s{sector}.fits") as h:
        d, w = h[1].data, WCS(h[2].header)
        t, fl, q = np.array(d["TIME"]), np.array(d["FLUX"], float), np.array(d["QUALITY"])
    ok = (q == 0) & np.isfinite(t) & np.all(np.isfinite(fl.reshape(len(t), -1)), axis=1)
    t, fl = t[ok], fl[ok]
    ny, nx = fl.shape[1:]
    k = int(2 / 24 / np.median(np.diff(t))) | 1
    hp = fl - median_filter(fl, size=(k, 1, 1), mode="nearest")
    mean = np.median(fl, 0)
    mean = mean - np.median(mean)
    tx, ty = w.world_to_pixel_values(RA, DEC)
    yy, xx = np.mgrid[:ny, :nx]
    # Scattered light varies frame by frame: subtract the median of the fainter pixels away from the star.
    level = np.median(fl, 0)
    sky = (np.hypot(xx - tx, yy - ty) > 4) & (level < np.median(level))
    hp = hp - np.median(hp[:, sky], 1)[:, None, None]
    ap = np.hypot(xx - tx, yy - ty) < 1.6
    box = np.hypot(xx - tx, yy - ty) < 3.2

    def image(f, phase=None):
        X = np.column_stack([np.sin(2 * np.pi * f * t), np.cos(2 * np.pi * f * t)])
        c = np.linalg.lstsq(X, hp.reshape(len(t), -1), rcond=None)[0]
        s, co = c[0].reshape(ny, nx), c[1].reshape(ny, nx)
        if phase is None:
            phase = np.arctan2((co * ap).sum(), (s * ap).sum())
        return s * np.cos(phase) + co * np.sin(phase), phase

    def centre(img):
        m = np.where(box, img.clip(0), 0)
        return np.array([(xx * m).sum() / m.sum(), (yy * m).sum() / m.sum()])

    amp, phase = image(freq)
    cp, cl = centre(amp), centre(mean)
    noise = [image(freq + df, phase)[0] for df in np.r_[np.linspace(-9, -2, 12), np.linspace(2, 9, 12)]]
    scatter = np.median([np.hypot(*(centre(amp + n) - cp)) for n in noise])
    # Instrumental test: the same frequency in equal apertures away from the star on the same cutout.
    X = np.column_stack([np.sin(2 * np.pi * freq * t), np.cos(2 * np.pi * freq * t), np.ones_like(t)])

    def aperture_amplitude(cx, cy):
        m = np.hypot(xx - cx, yy - cy) < 1.6
        c = np.linalg.lstsq(X, hp[:, m].sum(1), rcond=None)[0]
        return float(np.hypot(c[0], c[1]))

    away = [aperture_amplitude(cx, cy) for cy in range(2, ny - 2) for cx in range(2, nx - 2) if np.hypot(cx - tx, cy - ty) > 4]

    return {"target_aperture_amplitude_e_per_s": aperture_amplitude(tx, ty),
            "away_apertures": len(away), "away_amplitude_median": float(np.median(away)),
            "away_amplitude_max": float(max(away)),
            "offset_from_light_centroid_arcsec": float(21 * np.hypot(*(cp - cl))),
            "noise_scatter_arcsec": float(21 * scatter),
            "offset_from_catalogue_position_arcsec": float(21 * np.hypot(cp[0] - tx, cp[1] - ty))}


def delta_a(cache):
    cols = "source_id,ra,dec,bp_rp,phot_g_mean_mag"
    target = tap(f"SELECT {cols},teff_gspphot,mh_gspphot,ruwe FROM gaiadr3.gaia_source WHERE source_id={GAIA}",
                 cache, "target.csv")[0]
    bp = float(target["bp_rp"])
    control = tap(f"SELECT TOP 90 {cols} FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({RA},{DEC},1)) "
                  f"AND has_xp_sampled='t' AND phot_g_mean_mag BETWEEN 10 AND 12 AND bp_rp BETWEEN {bp - 0.2} AND {bp + 0.2} "
                  "AND ruwe<1.2 ORDER BY random_index", cache, "control.csv")
    def spectrum_csv(sid):
        q = urllib.parse.urlencode({"RETRIEVAL_TYPE": "XP_SAMPLED", "ID": sid, "FORMAT": "csv", "RELEASE": "Gaia DR3"})
        return get(f"{DATALINK}?{q}", cache, f"xp_{sid}.csv")

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(spectrum_csv, [GAIA] + [r["source_id"] for r in control]))

    def index(sid):
        rows = list(csv.DictReader(io.StringIO(spectrum_csv(sid).decode())))
        flux = np.array([float(r["flux"]) for r in rows])
        assert len(flux) == len(WL)

        def mag(c, fwhm):
            w = np.exp(-4 * np.log(2) * ((WL - c) / fwhm) ** 2)
            return -2.5 * np.log10((flux * w).sum() / w.sum())

        g1, g2, y = mag(500, 13), mag(520, 13), mag(550, 23)
        return g1 - y, g2 - (g1 + y) / 2

    pts = np.array([index(c["source_id"]) for c in control if c["source_id"] != str(GAIA)])
    keep = np.ones(len(pts), bool)
    for _ in range(5):
        line = np.polyfit(pts[keep, 0], pts[keep, 1], 1)
        res = pts[:, 1] - np.polyval(line, pts[:, 0])
        sig = 1.4826 * np.median(np.abs(res - np.median(res)))
        keep = np.abs(res) < 3 * sig

    def score(row):
        x, a = index(row["source_id"])
        d = a - np.polyval(line, x)
        return {"delta_a_mmag": float(1000 * d), "sigma": float(d / sig), "controls_above": int((res > d).sum())}

    return {"controls": len(pts), "control_scatter_mmag": float(1000 * sig), "target": score(target),
            "teff_gspphot": float(target["teff_gspphot"]), "mh_gspphot": float(target["mh_gspphot"]),
            "ruwe": float(target["ruwe"])}


def neighbours(cache, amp_ppt):
    """Gaia stars within 63 arcsec (3 pixels) and the amplitude each would need to fake the signal."""
    rows = tap("SELECT source_id,phot_g_mean_mag,phot_g_n_obs,phot_g_mean_flux_over_error AS snr,bp_rp,"
               f"DISTANCE(POINT(ra,dec),POINT({RA},{DEC}))*3600 AS sep FROM gaiadr3.gaia_source "
               f"WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({RA},{DEC},0.0175)) ORDER BY phot_g_mean_mag", cache, "cone2.csv")
    g = next(float(r["phot_g_mean_mag"]) for r in rows if r["source_id"] == str(GAIA))
    out = [{"source_id": r["source_id"], "sep_arcsec": round(float(r["sep"]), 1),
            "g": round(float(r["phot_g_mean_mag"]), 2),
            "needed_semi_amplitude_percent": float(0.1 * amp_ppt * 10 ** (0.4 * (float(r["phot_g_mean_mag"]) - g))),
            "bp_rp": round(float(r["bp_rp"]), 2) if r["bp_rp"] else None,
            "gaia_observation_scatter_percent": float(100 * np.sqrt(int(r["phot_g_n_obs"])) / float(r["snr"])),
            "g_observations": int(r["phot_g_n_obs"])}
           for r in rows if r["source_id"] != str(GAIA) and r["phot_g_mean_mag"]]
    for r in out:
        # A sinusoid of semi-amplitude A adds an rms of A / sqrt(2) to the scatter between observations.
        r["excluded_by_scatter"] = bool(r["gaia_observation_scatter_percent"] < r["needed_semi_amplitude_percent"] / np.sqrt(2))
    return {"target_g": round(g, 2), "count": len(out), "not_excluded_by_scatter": [r for r in out if not r["excluded_by_scatter"]],
            "below_5_percent": [r for r in out if r["needed_semi_amplitude_percent"] < 5], "all": out}


def lamost(cache):
    """LAMOST low-resolution DR7 record at the position (VizieR V/156, CfA mirror)."""
    url = (f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/156&-c={RA}%20%2B{DEC}&-c.rs=8"
           "&-out=ObsID,Obs.Date,subClass,snrg,snrr,offsetsv,GaiaDR2")
    text = get(url, cache, "lamost.tsv").decode()
    lines = [x.split("\t") for x in text.splitlines() if x and not x.startswith("#")]
    head = lines[0]
    rows = {tuple(v.strip() for v in x) for x in lines[1:] if str(GAIA) in [v.strip() for v in x]}
    return [dict(zip(head, r)) for r in sorted(rows)]


def gaia_class(cache):
    rows = tap("SELECT classifier_best_class_name,classifier_best_class_prob FROM gaiadr4.vari_classifier_result "
               f"WHERE source_id={GAIA}", cache, "dr4_class.csv")
    return sorted({(r["classifier_best_class_name"], round(float(r["classifier_best_class_prob"]), 3)) for r in rows})


def figure(data, sectors, path):
    fig, ax = plt.subplots(len(SECTORS), 2, figsize=(11, 6))
    for row, s in enumerate(SECTORS):
        t, f, fr, a = data[s]
        ax[row, 0].plot(fr, 1e3 * a, lw=0.6, color="black")
        ax[row, 0].set(title=f"Sector {s} amplitude spectrum", ylabel="semi-amplitude (ppt)")
        ph = (t * sectors[s]["DET_FLUX"]["frequency_cd"]) % 1
        edges = np.linspace(0, 1, 26)
        idx = np.digitize(ph, edges) - 1
        mean = np.array([1e3 * f[idx == i].mean() for i in range(25)])
        err = np.array([1e3 * f[idx == i].std() / np.sqrt((idx == i).sum()) for i in range(25)])
        x = edges[:-1] + 0.02
        ax[row, 1].errorbar(np.r_[x, x + 1], np.r_[mean, mean], np.r_[err, err], fmt=".", color="black")
        ax[row, 1].set(title=f"Sector {s} folded at {sectors[s]['DET_FLUX']['frequency_cd']:.3f} c/d",
                       ylabel="flux (ppt)")
    ax[-1, 0].set_xlabel("cycles per day")
    ax[-1, 1].set_xlabel("phase")
    fig.tight_layout()
    fig.savefig(path, dpi=90)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cache", type=Path, default=Path("cache"))
    p.add_argument("--out", type=Path, default=Path("results.json"))
    p.add_argument("--figure", type=Path, default=Path("fold.png"))
    a = p.parse_args()
    a.cache.mkdir(parents=True, exist_ok=True)
    sectors, data = sector_results(a.cache)
    out = {"tic": TIC, "gaia_dr3": str(GAIA), "sectors": sectors, "alias_test": alias_test(sectors),
           "early_600s_sectors": early_sectors(a.cache, sectors[71]["DET_FLUX"]["frequency_cd"]),
           "pixels": {s: pixels(s, a.cache, sectors[s]["DET_FLUX"]["frequency_cd"]) for s in SECTORS},
           "gaia_dr4_class": gaia_class(a.cache), "lamost_dr7": lamost(a.cache),
           "neighbours": neighbours(a.cache, sectors[71]["DET_FLUX"]["semi_amplitude_ppt"]), "delta_a": delta_a(a.cache)}
    figure(data, sectors, a.figure)
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
