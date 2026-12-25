#!/usr/bin/env python3
"""Reproduce the eclipses of TIC 253929998 (HD 213728) in six TESS sectors.

Usage: python3 check.py [CACHE_DIR]
Needs numpy, scipy, astropy, matplotlib. Downloads about 6 light curves and pixel cut-outs.
"""

import io
import json
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
from scipy.optimize import least_squares

TIC = 253929998
DR3 = 6601089375009046528
RA, DEC = 338.521791, -32.142176
SECTORS = (1, 28, 68, 95, 96, 106)
P0, T00 = 1.14750, 3155.55689  # starting values only


def fetch(url):
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url, timeout=600) as r:
                return r.read()
        except OSError:
            if attempt == 5:
                raise
            time.sleep(20 * (attempt + 1))


def mast(service, params):
    req = {"service": service, "format": "json", "params": params}
    url = "https://mast.stsci.edu/api/v0/invoke?" + urllib.parse.urlencode({"request": json.dumps(req)})
    return json.loads(fetch(url))["data"]


def light_curve_files(cache):
    """One light curve per sector: SPOC 120 s if it exists, else TESS-SPOC full frame."""
    obs = mast("Mast.Caom.Filtered", {"columns": "*", "filters": [
        {"paramName": "target_name", "values": [str(TIC)]},
        {"paramName": "dataproduct_type", "values": ["timeseries"]}]})
    out = {}
    for pipe in ("TESS-SPOC", "SPOC"):  # SPOC last so that it wins
        for o in obs:
            if o["provenance_name"] != pipe or o["sequence_number"] not in SECTORS:
                continue
            for p in mast("Mast.Caom.Products", {"obsid": o["obsid"]}):
                name = p["productFilename"]
                if name.endswith(("_lc.fits", "_llc.fits")) and "fast" not in name:
                    path = cache / name
                    if not path.exists():
                        path.write_bytes(fetch("https://mast.stsci.edu/api/v0.1/Download/file?uri=" + p["dataURI"]))
                    out[o["sequence_number"]] = (pipe, path)
    return out


def pixel_files(cache):
    """15x15 pixel full-frame cut-outs from TESScut, one per sector."""
    out = {}
    for s in SECTORS:
        found = sorted(cache.glob(f"tess-s{s:04d}-*_astrocut.fits"))
        if not found:
            url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y=15&x=15&sector={s}"
            with zipfile.ZipFile(io.BytesIO(fetch(url))) as z:
                z.extractall(cache, [n for n in z.namelist() if n.endswith("_astrocut.fits") and "/" not in n])
            found = sorted(cache.glob(f"tess-s{s:04d}-*_astrocut.fits"))
        if found:
            out[s] = found[0]
    return out


def light_curve(path):
    with fits.open(path) as h:
        d = h[1].data
        col = "PDCSAP_FLUX" if "PDCSAP_FLUX" in d.names else "SAP_FLUX"
        t, f, q = np.array(d["TIME"], float), np.array(d[col], float), np.array(d["QUALITY"])
    ok = (q == 0) & np.isfinite(t) & np.isfinite(f)
    t, f = t[ok], f[ok] / np.median(f[ok]) - 1
    return t, f


def pixel_light_curve(path):
    """4x4 pixel aperture on the star, background from the faintest fifth of the pixels."""
    with fits.open(path) as h:
        d = h[1].data
        t, cube, q = np.array(d["TIME"], float), np.array(d["FLUX"], float), np.array(d["QUALITY"])
        x, y = (int(round(float(v))) for v in WCS(h[2].header).all_world2pix(RA, DEC, 0))
    ok = (q == 0) & np.isfinite(t) & np.isfinite(cube).all((1, 2))
    t, cube = t[ok], cube[ok]
    med = np.median(cube, 0)
    f = cube[:, y - 1:y + 3, x - 1:x + 3].sum((1, 2)) - 16 * np.median(cube[:, med < np.percentile(med, 20)], 1)
    return t, f / np.median(f) - 1


def phase_of(t, p, t0):
    return ((t - t0) / p + 0.5) % 1 - 0.5


def detrend(t, f, p, t0, knot=0.3):
    """Remove the slow wave with a least-squares cubic spline that ignores both eclipses."""
    from scipy.interpolate import LSQUnivariateSpline
    out = np.full_like(f, np.nan)
    breaks = np.flatnonzero(np.diff(t) > 0.2) + 1
    for seg in np.split(np.arange(len(t)), breaks):
        if len(seg) < 50:
            continue
        x, y = t[seg], f[seg]
        ph = phase_of(x, p, t0)
        keep = (np.abs(ph) * p > 0.07) & (np.abs(phase_of(x, p, t0 + p / 2)) * p > 0.07)
        knots = np.arange(x[keep][0] + knot, x[keep][-1] - knot, knot)
        knots = [k for k in knots if (np.abs(x[keep] - k) < knot / 2).sum() > 4]
        out[seg] = y - LSQUnivariateSpline(x[keep], y[keep], knots, k=3)(x)
    return out


def model(x, t, p):
    t0, d1, d2, w = x

    def tri(ph):
        return np.clip(1 - np.abs(ph) * p / w, 0, 1)

    return -d1 * tri(phase_of(t, p, t0)) - d2 * tri(phase_of(t, p, t0 + p / 2))


def fit_all(curves, p, t0):
    t = np.concatenate([c[0] for c in curves])
    y = np.concatenate([c[1] for c in curves])

    def res(x):
        return y - model(x[1:], t, x[0])

    best = min(np.arange(p - 4e-4, p + 4e-4, 2e-6),
               key=lambda q: np.sum(np.clip(y - model((t0, 0.006, 0.0015, 0.05), t, q), -0.004, 0.004) ** 2))
    sol = least_squares(res, [best, t0, 0.006, 0.0015, 0.05], loss="soft_l1", f_scale=7e-4,
                        x_scale=[1e-6, 1e-3, 1e-3, 1e-3, 1e-2])
    cov = np.linalg.pinv(sol.jac.T @ sol.jac) * np.median(np.abs(sol.fun)) ** 2 * 2.198
    return sol.x, np.sqrt(np.diag(cov))


def fit_error(t, r, p, g, w):
    """White-noise error of one sector's mid-time, in days."""
    def res(y):
        return r - model([y[0], y[1], y[2], w], t, p)
    sol = least_squares(res, g, loss="soft_l1", f_scale=7e-4, x_scale=[1e-3, 1e-3, 1e-3])
    cov = np.linalg.pinv(sol.jac.T @ sol.jac) * np.median(np.abs(sol.fun)) ** 2 * 2.198
    return np.sqrt(cov[0, 0])


def eclipse_depths(t, r, p, t0, w, parity):
    """Depth from a one-parameter fit of the triangle shape, using every other cycle."""
    cycle = np.round((t - t0) / p).astype(int)
    m = (cycle % 2 == parity) & (np.abs(phase_of(t, p, t0)) * p < 0.12)
    shape = np.clip(1 - np.abs(phase_of(t[m], p, t0)) * p / w, 0, 1)
    d = -np.sum(shape * r[m]) / np.sum(shape ** 2)
    err = np.std(r[m] + d * shape) / np.sqrt(np.sum(shape ** 2))
    return [round(100 * float(d), 4), round(100 * float(err), 4)]


def centroid(path, p, t0, half_phase):
    """Where does the light go missing? Out-of-eclipse minus in-eclipse image."""
    with fits.open(path) as h:
        d = h[1].data
        t, cube, q = np.array(d["TIME"], float), np.array(d["FLUX"], float), np.array(d["QUALITY"])
        w = WCS(h[2].header)
    ok = (q == 0) & np.isfinite(t) & np.isfinite(cube).all((1, 2))
    t, cube = t[ok], cube[ok]
    tx, ty = (float(v) for v in w.all_world2pix(RA, DEC, 0))
    diffs, c = [], t0 + half_phase * p
    for n in range(int((t[0] - c) / p) - 1, int((t[-1] - c) / p) + 2):
        dt = t - (c + n * p)
        inn, out = np.abs(dt) < 0.015, (np.abs(dt) > 0.07) & (np.abs(dt) < 0.14)
        a, b = out & (dt < 0), out & (dt > 0)
        if inn.sum() and a.sum() and b.sum():
            diffs.append((cube[a].mean(0) + cube[b].mean(0)) / 2 - cube[inn].mean(0))
    diff = np.mean(diffs, 0)
    yy, xx = np.indices(diff.shape)
    near = np.where(np.hypot(xx - tx, yy - ty) < 3, diff, -np.inf)
    py, px = np.unravel_index(np.argmax(near), diff.shape)
    wgt = np.clip(diff, 0, None) * ((np.abs(xx - px) <= 1) & (np.abs(yy - py) <= 1))
    cx, cy = (wgt * xx).sum() / wgt.sum(), (wgt * yy).sum() / wgt.sum()
    ra, dec = (float(v) for v in w.all_pix2world(cx, cy, 0))
    east, north = (ra - RA) * np.cos(np.radians(DEC)) * 3600, (dec - DEC) * 3600
    return {"eclipses": len(diffs), "offset_arcsec": round(float(np.hypot(east, north)), 1),
            "east_arcsec": round(float(east), 1), "north_arcsec": round(float(north), 1)}


def timing(curves, p, t0, d1, d2, w):
    """Mid-times of primary and secondary, fitted apart in each sector."""
    out = {}
    for sec, (t, r) in curves.items():
        out[sec] = {}
        for name, c, d in (("primary", t0, d1), ("secondary", t0 + p / 2, d2)):
            m = np.abs(phase_of(t, p, c)) * p < 0.15

            def res(y):
                return r[m] + y[1] * np.clip(1 - np.abs(phase_of(t[m], p, y[0])) * p / w, 0, 1) - y[2]

            sol = least_squares(res, [c, d, 0.0], loss="soft_l1", f_scale=7e-4, x_scale=[1e-3, 1e-3, 1e-3])
            cov = np.linalg.pinv(sol.jac.T @ sol.jac) * np.median(np.abs(sol.fun)) ** 2 * 2.198
            out[sec][name] = {"oc_min": round(float(1440 * (sol.x[0] - c)), 1),
                              "err_min": round(float(1440 * np.sqrt(cov[0, 0])), 2)}
    return out


def linear_ephemeris(curves, times, p, t0):
    """Straight line through the sector primary times, sectors weighted equally."""
    n = np.array([np.round((np.median(curves[s][0]) - t0) / p) for s in times])
    y = np.array([times[s]["primary"]["oc_min"] / 1440 for s in times])
    coef, cov = np.polyfit(n, y, 1, cov=True)
    res = 1440 * (y - np.polyval(coef, n))
    sec = np.array([(times[s]["secondary"]["oc_min"] - times[s]["primary"]["oc_min"],
                     np.hypot(times[s]["secondary"]["err_min"], times[s]["primary"]["err_min"])) for s in times])
    late = {}
    for name, m in (("sectors_1_28_68", slice(0, 3)), ("sectors_95_96_106", slice(3, 6))):
        wgt = 1 / sec[m, 1] ** 2
        late[name] = [round(float((wgt * sec[m, 0]).sum() / wgt.sum()), 2), round(float(wgt.sum() ** -0.5), 2)]
    return {"period_d": round(p + float(coef[0]), 7), "period_err_d": float(f"{np.sqrt(cov[0, 0]):.2g}"),
            "t0_btjd": round(t0 + float(coef[1]), 4), "rms_min": round(float(np.std(res)), 1),
            "residual_min": {s: round(float(r), 1) for s, r in zip(times, res)},
            "secondary_minus_primary_min": late}


def harmonics(t, f, p, t0):
    """Orbital harmonics outside eclipse, with a separate quadratic for each gap-free segment."""
    keep = (np.abs(phase_of(t, p, t0)) * p > 0.08) & (np.abs(phase_of(t, p, t0 + p / 2)) * p > 0.08)
    x, y = t[keep] - t0, f[keep]
    seg = np.concatenate([[0], np.cumsum(np.diff(x) > 0.3)])
    cols = []
    for k in np.unique(seg):
        m = seg == k
        u = np.where(m, x - x[m].mean(), 0.0)
        cols += [m.astype(float), u, u ** 2]
    for freq in (0.388, 0.776, 1 / p, 2 / p):
        cols += [np.cos(2 * np.pi * freq * x), np.sin(2 * np.pi * freq * x)]
    m = np.array(cols).T
    c = np.linalg.lstsq(m, y, rcond=None)[0]
    # white-noise errors: correlated noise makes the true errors larger
    e = np.sqrt(np.diag(np.linalg.pinv(m.T @ m)) * np.var(y - m @ c))
    out = {}
    for i, name in zip((-4, -3, -2, -1), ("cos_1", "sin_1", "cos_2", "sin_2")):
        out[name] = [round(float(100 * c[i]), 4), round(float(100 * e[i]), 4)]
    return out


def primary_star():
    """Radius from TIC temperature, V and parallax, and the Roche lobe at this period.

    The catalogue values are typed in below. 1.28 is the Morris (1985) coefficient for TESS-band
    gravity darkening (about 0.52) and limb darkening (about 0.27)."""
    teff, plx, v = 10829.0, 2.7878, 6.68
    mv = v + 5 * np.log10(plx / 100)
    bc = -0.45  # bolometric correction near B8; extinction ignored, so the radius is a lower limit
    lum = 10 ** (-0.4 * (mv + bc - 4.74))
    radius = float(np.sqrt(lum) / (teff / 5772) ** 2)
    out = {"teff_k_tic": teff, "parallax_mas_tic": plx, "v_mag": v, "radius_rsun_from_v": round(radius, 2),
           "radius_rsun_tic": 5.27, "mass_msun_assumed": 4.0, "cases": {}}
    for q in (0.01, 0.1, 0.3, 0.6):
        p = 1.147469
        a = 4.2083 * (4.0 * (1 + q) * p ** 2) ** (1 / 3)
        big = 1 / q  # Eggleton 1983, mass ratio primary over companion
        lobe = a * 0.49 * big ** (2 / 3) / (0.6 * big ** (2 / 3) + np.log(1 + big ** (1 / 3)))
        row = {"a_rsun": round(float(a), 2), "roche_lobe_rsun": round(float(lobe), 2)}
        for r in (2.7, round(radius, 2)):
            cosi = min((r + q ** 0.7 * 2.6) / a * 0.8, 0.95)
            row[f"ellipsoidal_percent_if_r_{r}"] = round(float(100 * 1.28 * q * (r / a) ** 3 * (1 - cosi ** 2)), 3)
        out["cases"][str(q)] = row
    return out


def tess_neighbours(cache):
    """TESS-band flux of TIC entries within 120 arcsec, as per cent of the target."""
    path = cache / "tic_cone.tsv"
    if not path.exists():
        path.write_bytes(fetch("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=IV/39/tic82&-c.rs=120&-c="
                               f"{RA}{DEC:+}&-out=TIC,Tmag,_r"))
    rows = [[v.strip() for v in ln.split("\t")] for ln in path.read_text().splitlines()]
    rows = [r for r in rows if len(r) == 3 and r[0].isdigit() and r[1]]
    own = float(next(r[1] for r in rows if r[0] == str(TIC)))
    out = [{"tic": r[0], "separation_arcsec": float(r[2]),
            "flux_percent_of_target": round(float(100 * 10 ** (-0.4 * (float(r[1]) - own))), 3)}
           for r in rows if r[0] != str(TIC)]
    return sorted(out, key=lambda x: -x["flux_percent_of_target"])[:5]


def main():
    cache = Path(sys.argv[1] if len(sys.argv) > 1 else "cache")
    cache.mkdir(exist_ok=True)
    here = Path(__file__).resolve().parent
    pix = pixel_files(cache)
    raw = {sec: pixel_light_curve(path) for sec, path in pix.items()}
    p, t0 = P0, T00
    for _ in range(2):  # detrend, fit, detrend again with the fitted ephemeris
        curves = {}
        for s, (t, f) in raw.items():
            r = detrend(t, f, p, t0)
            ok = np.isfinite(r)
            curves[s] = (t[ok], r[ok])
        x, err = fit_all(list(curves.values()), p, t0)
        p, t0 = float(x[0]), float(x[1])
    d1, d2, w = (float(v) for v in x[2:])
    res = {"sectors_used": sorted(raw),
           "period_d": round(p, 7), "period_err_d": float(f"{err[0]:.2g}"),
           "t0_btjd": round(t0, 4), "t0_err_d": float(f"{err[1]:.2g}"),
           "primary_depth_percent": round(100 * d1, 3), "secondary_depth_percent": round(100 * d2, 3),
           "half_width_h": round(24 * w, 2), "sectors": {}}
    res["timing"] = timing(curves, p, t0, d1, d2, w)
    res["linear_ephemeris"] = linear_ephemeris(curves, res["timing"], p, t0)
    # Each sector shifted by its own primary offset, so timing scatter cannot smear the minima.
    t = np.concatenate([c[0] - res["timing"][sec]["primary"]["oc_min"] / 1440 for sec, c in curves.items()])
    r = np.concatenate([c[1] for c in curves.values()])
    res["odd_even_primary_depth_percent"] = [eclipse_depths(t, r, p, t0, w, k) for k in (0, 1)]
    # Model-free depths: median at mid-eclipse against the median of the shoulders.
    res["measured_depth_percent"] = {}
    for name, c in (("primary", t0), ("secondary", t0 + p / 2)):
        h = np.abs(phase_of(t, p, c)) * p * 24
        res["measured_depth_percent"][name] = round(
            float(100 * (np.median(r[(h > 1.7) & (h < 2.5)]) - np.median(r[h < 0.15]))), 3)
    for s, (ts, rs) in curves.items():
        g = least_squares(lambda y: rs - model([y[0], y[1], y[2], w], ts, p), [t0, d1, d2],
                          loss="soft_l1", f_scale=7e-4).x
        tr, fr = raw[s]
        freq = np.arange(0.05, 5, 0.1 / np.ptp(tr))
        ecl = (np.abs(phase_of(tr, p, t0)) * p < 0.07) | (np.abs(phase_of(tr, p, t0 + p / 2)) * p < 0.07)
        pw = LombScargle(tr[~ecl], fr[~ecl], normalization="psd").power(freq)
        amp = np.sqrt(4 * pw / (~ecl).sum())
        res["sectors"][s] = {"oc_min": round(float(1440 * (g[0] - t0)), 1),
                             "primary_percent": round(float(100 * g[1]), 3),
                             "secondary_percent": round(float(100 * g[2]), 3),
                             "oc_err_min": round(float(1440 * fit_error(ts, rs, p, g, w)), 2),
                             "strongest_wave_cd": round(float(freq[amp.argmax()]), 3),
                             "strongest_wave_amp_percent": round(float(100 * amp.max()), 3)}
    # Ellipsoidal test on the undetrended data: the slow wave and its harmonic plus the first
    # two orbital harmonics, fitted together outside the eclipses, sector by sector.
    res["orbital_harmonics_percent"] = {sec: harmonics(tr, fr, p, t0) for sec, (tr, fr) in raw.items()}
    res["sector_1_by_orbit"] = {}
    tr, fr = raw[1]
    cut = tr[np.argmax(np.diff(tr))]
    for name, m in (("first", tr <= cut), ("second", tr > cut)):
        res["sector_1_by_orbit"][name] = harmonics(tr[m], fr[m], p, t0)
    res["primary_star"] = primary_star()
    res["tess_band_neighbours"] = tess_neighbours(cache)
    # Independent check on the pipeline light curve where one exists.
    res["pipeline"] = {}
    for sec, (pipe, path) in sorted(light_curve_files(cache).items()):
        tp, fp = light_curve(path)
        rp = detrend(tp, fp, p, t0)
        m = np.isfinite(rp)
        g = least_squares(lambda y: rp[m] - model([y[0], y[1], y[2], y[3]], tp[m], p), [t0, d1, d2, w],
                          loss="soft_l1", f_scale=7e-4).x
        res["pipeline"][sec] = {"name": pipe, "oc_min": round(float(1440 * (g[0] - t0)), 1),
                                "primary_percent": round(float(100 * g[1]), 3),
                                "secondary_percent": round(float(100 * g[2]), 3)}
    res["centroid_primary"] = {s: centroid(path, p, t0, 0) for s, path in pix.items()}
    res["centroid_secondary"] = {s: centroid(path, p, t0, 0.5) for s, path in pix.items()}
    tsv = cache / "gaia_neighbours.tsv"
    if not tsv.exists():
        tsv.write_bytes(fetch("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c.rs=63&-c="
                              f"{RA}{DEC:+}&-out=Source,Gmag,RUWE,_r"))
    rows = [[v.strip() for v in ln.split("\t")] for ln in tsv.read_text().splitlines()]
    mags = {r[0]: float(r[1]) for r in rows if len(r) == 4 and r[0].isdigit() and r[1]}
    seps = {r[0]: float(r[3]) for r in rows if len(r) == 4 and r[0].isdigit() and r[3]}
    res["neighbours_within_63_arcsec"] = {
        k: {"flux_percent_of_target": round(100 * 10 ** (-0.4 * (v - mags[str(DR3)])), 3),
            "separation_arcsec": round(seps[k], 1)} for k, v in mags.items() if k != str(DR3)}
    (here / "results.json").write_text(json.dumps(res, indent=1) + "\n")

    ph = phase_of(t, p, t0) % 1.0
    ph = np.where(ph > 0.75, ph - 1, ph)
    bins = np.linspace(-0.25, 0.75, 401)
    idx = np.digitize(ph, bins)
    bx = np.array([ph[idx == i].mean() for i in range(1, len(bins)) if (idx == i).any()])
    by = np.array([np.median(r[idx == i]) for i in range(1, len(bins)) if (idx == i).any()])
    fig, axs = plt.subplots(2, 1, figsize=(10, 6.4))
    axs[0].plot(bx, 100 * by, ".", ms=4, color="black")
    axs[0].set_xlabel("orbital phase")
    for ax, centre, name in ((axs[1], 0.0, "primary"),):
        for s, (ts, rs) in curves.items():
            hp = phase_of(ts, p, t0 + centre * p) * p * 24
            m = np.abs(hp) < 3
            grid = np.linspace(-3, 3, 31)
            j = np.digitize(hp[m], grid)
            ax.plot([hp[m][j == i].mean() for i in range(1, 31) if (j == i).any()],
                    [100 * np.median(rs[m][j == i]) for i in range(1, 31) if (j == i).any()],
                    lw=1, label=f"S{s}")
        ax.set_xlabel(f"hours from {name} mid-eclipse, each sector")
        ax.legend(ncol=6, fontsize=8, loc="lower center")
    for ax in axs:
        ax.set_ylabel("flux change (%)")
    axs[0].set_title(f"HD 213728 (TIC {TIC}), TESS, folded at P = {p:.6f} d", fontsize=11)
    fig.tight_layout()
    out = here.parents[1] / "assets" / here.name
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "eclipses.png", dpi=120)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
