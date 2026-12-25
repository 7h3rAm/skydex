#!/usr/bin/env python3
"""TIC 360528858: 111.25 c/d pulsation (or its alias 320.75 c/d) and Gaia XP delta-a.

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
from scipy.special import erf

TIC = 360528858
GAIA = 5299090143987041664
RA, DEC = 142.54395, -61.30197
F0 = 111.25
ALIAS = 320.75  # reflection of F0 about the 216 c/d Nyquist frequency of the 200 s data
SECTORS = (64, 89, 90)
EARLY = (9, 10, 36, 37)  # 1800 s and 600 s cadence, above their Nyquist frequencies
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
        x = 2 * np.pi * res["DET_FLUX"]["frequency_cd"] * t
        X = np.column_stack([np.sin(x), np.cos(x), np.ones_like(t)])
        left = f - X @ np.linalg.lstsq(X, f, rcond=None)[0]
        near = np.abs(fr - F0) < 5
        al = spectrum(t, left, fr[near])
        res["second_peak_cd"] = float(fr[near][al.argmax()])
        res["second_peak_ppt"] = float(1e3 * al.max())
        res["second_peak_over_median"] = float(al.max() / np.median(a[(np.abs(fr - F0) < 10)]))
        res["strongest_peak_cd"] = float(fr[a.argmax()])
        res["strongest_peak_ppt"] = float(1e3 * a.max())
        res["peak_over_local_median"] = float(a[np.abs(fr - F0) < 0.1].max() / np.median(a[band]))
        res["strongest_below_60_cd"] = [float(fr[low][a[low].argmax()]), float(1e3 * a[low].max())]
        out[s] = res
        data[s] = (t, f, fr, a)
    return out, data


def early_sectors(cache):
    """Fit at the signal frequency in the longer-cadence sectors (exposure smearing lowers the amplitude)."""
    out = {}
    for s in EARLY:
        t, f, cad = series(qlp(s, cache), "DET_FLUX")
        best, err, amp, snr = fit(t, f, F0)
        fs = 1 / np.polyfit(cad, t, 1)[0]
        out[s] = {"sampling_per_day": float(fs), "frequency_cd": float(best), "frequency_err": float(err),
                  "semi_amplitude_ppt": float(1e3 * amp), "amplitude_snr": float(snr)}
    return out


def alias_test(cache):
    """Least-squares fits at F0 and at ALIAS per sector; chi2(ALIAS) - chi2(F0) with chi2 scaled to F0."""
    out = {}
    for s in EARLY + SECTORS:
        t, f, _ = series(qlp(s, cache), "DET_FLUX")
        best = []
        for f0 in (F0, ALIAS):
            trial = []
            for nu in np.arange(f0 - 0.15, f0 + 0.15, 0.0005):
                X = np.column_stack([np.ones_like(t), np.cos(2 * np.pi * nu * t), np.sin(2 * np.pi * nu * t)])
                c = np.linalg.lstsq(X, f, rcond=None)[0]
                trial.append((np.sum((f - X @ c) ** 2), float(nu)))
            best.append(min(trial))
        out[s] = {"low_cd": best[0][1], "high_cd": best[1][1],
                  "dchi2_high_minus_low": float((best[1][0] - best[0][0]) / (best[0][0] / len(t)))}
    return out


def frequency_stability(sectors):
    """chi2 (2 dof) of one constant true frequency across SECTORS for each choice of reflection.
    The barycentric correction makes the sampling rate differ by sector, so a wrong choice drifts."""
    out = {}
    for col in ("DET_FLUX", "SAP_FLUX"):
        v = [sectors[s] for s in sectors]
        fs = np.array([x["sampling_per_day"] for x in v])
        f = np.array([x[col]["frequency_cd"] for x in v])
        w = np.array([x[col]["frequency_err"] for x in v]) ** -2.0
        out[col] = {}
        for a, b in ((0, 1), (1, -1), (1, 1), (2, -1), (2, 1)):
            p = a * fs + b * f
            m = np.average(p, weights=w)
            out[col][f"{m:.2f}"] = {"chi2": float(np.sum(w * (p - m) ** 2)),
                                    "exposure_attenuation": float(abs(np.sinc(m * 200 / 86400)))}
            i, j = list(sectors).index(89), list(sectors).index(90)
            out[col][f"{m:.2f}"]["sigma_89_90"] = float(abs(p[i] - p[j]) / np.sqrt(1 / w[i] + 1 / w[j]))
    return out

def localise(cache, freqs):
    """Fit a pixel-integrated Gaussian PSF to the signal at trial sky positions, summed over sectors."""
    cos = np.cos(np.radians(DEC))
    grid = np.arange(-60, 60.1, 2.0)  # arcsec
    frames = []
    for sector, freq in freqs.items():
        url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y=15&x=15&units=px&sector={sector}"
        z = zipfile.ZipFile(io.BytesIO(get(url, cache, f"tesscut_s{sector}.zip")))
        (cache / f"tesscut_s{sector}.fits").write_bytes(z.read(z.namelist()[0]))
        with fits.open(cache / f"tesscut_s{sector}.fits") as h:
            d, w = h[1].data, WCS(h[2].header)
            t, fl, q = np.array(d["TIME"]), np.array(d["FLUX"], float), np.array(d["QUALITY"])
        ok = (q == 0) & np.isfinite(t) & np.all(np.isfinite(fl.reshape(len(t), -1)), axis=1)
        t, fl = t[ok], fl[ok]
        k = int(2 / 24 / np.median(np.diff(t))) | 1
        hp = fl - median_filter(fl, size=(k, 1, 1), mode="nearest")
        tx, ty = w.world_to_pixel_values(RA, DEC)
        yy, xx = np.mgrid[:15, :15]
        level = np.median(fl, 0)
        sky = (np.hypot(xx - tx, yy - ty) > 4) & (level < np.median(level))
        hp = hp - np.median(hp[:, sky], 1)[:, None, None]
        X = np.column_stack([np.sin(2 * np.pi * freq * t), np.cos(2 * np.pi * freq * t), np.ones_like(t)])
        y = hp.reshape(len(t), -1)
        c = np.linalg.lstsq(X, y, rcond=None)[0]
        err = (y - X @ c).std(0) * np.sqrt(2 / len(t))
        use = (np.hypot(xx - tx, yy - ty) < 4).ravel()
        frames.append((w, (c[:2] / err)[:, use], err, use, yy, xx))

    out = {}
    for sig in (0.6, 0.75, 0.9):  # PSF width in pixels
        def edge(u, c):
            return erf((u + 0.5 - c) / (sig * 2 ** 0.5)) - erf((u - 0.5 - c) / (sig * 2 ** 0.5))

        chi = np.zeros((len(grid), len(grid)))
        for w, data, err, use, yy, xx in frames:
            for i, dy in enumerate(grid):
                for j, dx in enumerate(grid):
                    px, py = w.world_to_pixel_values(RA + dx / 3600 / cos, DEC + dy / 3600)
                    m = ((edge(xx, px) * edge(yy, py)).ravel() / err)[use]
                    chi[i, j] += np.sum(data ** 2) - np.sum((data @ m) ** 2) / (m @ m)
        i, j = np.unravel_index(chi.argmin(), chi.shape)
        d = chi - chi.min()
        mid = len(grid) // 2
        inside = np.argwhere(d < 6.18)  # 95 per cent for two parameters
        r = np.hypot(grid[inside[:, 1]], grid[inside[:, 0]])
        out[str(sig)] = {"best_offset_arcsec": [float(grid[j]), float(grid[i])], "dchi2_at_target": float(d[mid, mid]),
                         "region95_max_radius_arcsec": float(r.max())}
    return out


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
            "teff_gspphot": float(target["teff_gspphot"]) if target["teff_gspphot"] else None,
            "mh_gspphot": float(target["mh_gspphot"]) if target["mh_gspphot"] else None,
            "bp_rp": bp, "ruwe": float(target["ruwe"])}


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


def renson(cache):
    """Record in the Renson et al. (2009) Ap and Am catalogue at the position (VizieR III/260, CfA mirror)."""
    url = ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=III/260&"
           f"-c={RA}%20{DEC}&-c.rs=5&-out=n_Seq,Seq,SpType,TYC,Vmag,b-y,m1,c1,Hbeta")
    text = get(url, cache, "renson.tsv").decode()
    lines = [x.split("\t") for x in text.splitlines() if x.strip() and not x.startswith("#")]
    rows = [{k: v.strip() for k, v in zip(lines[0], row)} for row in lines[3:]]
    notes = get("https://vizier.cfa.harvard.edu/ftp/cats/III/260/notes.dat", cache, "renson_notes.dat").decode("latin-1")
    for r in rows:
        r["notes"] = [" ".join(x.split()[1:]) for x in notes.splitlines() if x.split()[:1] == [r["Seq"]]]
    return rows


def gaia_class(cache):
    rows = tap("SELECT classifier_best_class_name,classifier_best_class_prob FROM gaiadr4.vari_classifier_result "
               f"WHERE source_id={GAIA}", cache, "dr4_class.csv")
    return sorted({(r["classifier_best_class_name"], round(float(r["classifier_best_class_prob"]), 3)) for r in rows})


def figure(data, sectors, path):
    fig, ax = plt.subplots(len(SECTORS), 2, figsize=(11, 8))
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
    freqs = {k: sectors[k]["DET_FLUX"]["frequency_cd"] for k in SECTORS}
    out = {"tic": TIC, "gaia_dr3": str(GAIA), "sectors": sectors, "early_sectors": early_sectors(a.cache),
           "alias_test": alias_test(a.cache), "frequency_stability": frequency_stability(sectors), "localisation": localise(a.cache, freqs), "gaia_dr4_class": gaia_class(a.cache),
           "neighbours": neighbours(a.cache, min(sectors[k]["DET_FLUX"]["semi_amplitude_ppt"] for k in SECTORS)),
           "delta_a": delta_a(a.cache), "renson_iii260": renson(a.cache)}
    figure(data, sectors, a.figure)
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
