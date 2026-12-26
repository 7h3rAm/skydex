#!/usr/bin/env python3
"""TIC 181958251: fit both TESS eclipses from TESScut pixels and compare with the Gaia DR4 orbit.

Usage: check.py DATA_DIR   (downloads the TESScut cutout there if it is missing)
Needs numpy, scipy, astropy and matplotlib. Reads stars.json and coords.json; writes results.json
next to this file, and eclipses.webp in the entry's assets folder.
"""

import json
import sys
from pathlib import Path

import matplotlib
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from pixels import cutout
from scipy.optimize import least_squares

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent


def light_curve(
    star: dict, data: Path, column: str = "3x3"
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sum of a square aperture of each TESScut frame, after removing that frame's sky level."""
    half = {"3x3": 1, "5x5": 2}[column]
    ra, dec = json.loads((HERE / "coords.json").read_text())[str(star["tic"])]
    times, fluxes, sectors = [], [], []
    for s in star["sectors"]:
        with fits.open(cutout(star["tic"], s, ra, dec, data)) as hdul:
            d = hdul[1].data
            t, cube = d["TIME"].astype(float), d["FLUX"].astype(float)
            x, y = WCS(hdul[2].header).all_world2pix(ra, dec, 0)
            ix, iy = round(float(x)), round(float(y))
            cube = cube - np.nanpercentile(cube, 20, axis=(1, 2), keepdims=True)
            box = cube[:, iy - half : iy + half + 1, ix - half : ix + half + 1]
            f = np.sum(box, axis=(1, 2))  # a missing pixel drops the frame
            good = (d["QUALITY"] == 0) & np.isfinite(t) & np.isfinite(f)
            times.append(t[good])
            fluxes.append(f[good] / np.median(f[good]))
            sectors.append(np.full(int(good.sum()), s))
    return np.concatenate(times), np.concatenate(fluxes), np.concatenate(sectors)


def predicted_gap(e: float, omega_deg: float) -> float:
    """Phase from the omega+nu=90 conjunction to the omega+nu=270 one."""

    def mean(target):
        nu = np.radians(target - omega_deg)
        ecc = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
        return ecc - e * np.sin(ecc)

    return float((mean(270.0) - mean(90.0)) / (2 * np.pi) % 1)


def coarse(t: np.ndarray, f: np.ndarray, per: float) -> list[tuple[float, float]]:
    """(phase, width in phase) of the two deepest dips of the folded light curve."""
    n = int(np.clip(t.size // 3, 150, 1000))
    ph = (t / per) % 1
    idx = (ph * n).astype(int)
    prof = np.array([np.median(f[idx == i]) if (idx == i).any() else 1.0 for i in range(n)])
    smooth = np.array([np.mean(np.take(prof, range(i - 1, i + 2), mode="wrap")) for i in range(n)])
    out, work = [], smooth.copy()
    for _ in range(2):
        i = int(np.argmin(work))
        half = 1 - (1 - smooth[i]) / 2
        lo = hi = 0
        while lo < 0.08 * n and smooth[(i - lo - 1) % n] < half:
            lo += 1
        while hi < 0.08 * n and smooth[(i + hi + 1) % n] < half:
            hi += 1
        width = (lo + hi + 1) / n
        out.append((((i - lo + i + hi + 1) / 2) / n % 1, 1.6 * width))
        away = np.abs((np.arange(n) / n - i / n + 0.5) % 1 - 0.5)
        work[away < max(0.08, 2 * width)] = 2
    return out


def refine_period(t: np.ndarray, f: np.ndarray, p0: float, err: float) -> float:
    """Over long baselines, scan +/-30 DR4 errors for the sharpest folded eclipse."""
    span = float(np.ptp(t))
    if span < 100:
        return p0
    n = 1500
    trials = np.arange(p0 - 30 * err, p0 + 30 * err, 0.002 * p0**2 / span)
    scores = []
    for per in trials:
        i = (((t / per) % 1) * n).astype(int)
        tot, cnt = np.bincount(i, f - 1, n), np.bincount(i, None, n)
        box = np.ones(9)
        a = np.convolve(np.r_[tot, tot[:8]], box, "valid")
        b = np.convolve(np.r_[cnt, cnt[:8]], box, "valid")
        scores.append(np.where(b > 5, a / np.maximum(b, 1), 0).min())
    return float(trials[int(np.argmin(scores))])


def shape(t, mid, depth, dur, frac):
    return depth * np.clip((dur / 2 - np.abs(t - mid)) / (frac * dur), 0, 1)


def windows(t, f, per, mid0, dur):
    """Points near each eclipse, divided by a line fitted outside it."""
    cyc = np.round((t - mid0) / per)
    d = t - mid0 - cyc * per
    out_t, out_f, out_c = [], [], []
    for c in np.unique(cyc[np.abs(d) < 1.6 * dur]):
        near = (cyc == c) & (np.abs(d) < 1.6 * dur)
        side = near & (np.abs(d) > 0.65 * dur)
        core = near & (np.abs(d) < 0.3 * dur)
        both = (d[side] < 0).sum() >= 3 and (d[side] > 0).sum() >= 3
        if side.sum() < 8 or core.sum() < 1 or not both:
            continue
        line = np.polyfit(t[side], f[side], 1)
        out_t.append(t[near])
        out_f.append(f[near] / np.polyval(line, t[near]))
        out_c.append(np.full(near.sum(), c))
    if not out_t:
        return np.empty(0), np.empty(0), np.empty(0)
    return np.concatenate(out_t), np.concatenate(out_f), np.concatenate(out_c)


def fit(t, f, star: dict) -> tuple[dict, list]:
    o = star["dr4"]
    p0 = refine_period(t, f, o["period"], o["period_error"])
    first, second = coarse(t, f, p0)
    start = float(np.median(t))
    mids = [ph * p0 + p0 * np.round((start - ph * p0) / p0) for ph, _ in (first, second)]
    phase2 = ((mids[1] - mids[0]) / p0) % 1
    par = np.array([p0, mids[0], phase2, 0.1, first[1] * p0, 0.3, 0.08, second[1] * p0, 0.3])
    for _ in range(3):
        per, t1, ph2 = par[:3]
        w1 = windows(t, f, per, t1, par[4])
        w2 = windows(t, f, per, t1 + ph2 * per, par[7])

        def residual(p, a=w1, b=w2):
            per, t1, ph2, d1, dur1, r1, d2, dur2, r2 = p
            out = []
            for (tt, ff, cc), mid, depth, dur, frac in (
                (a, t1, d1, dur1, r1),
                (b, t1 + ph2 * per, d2, dur2, r2),
            ):
                out.append(ff - 1 + shape(tt, mid + cc * per, depth, dur, frac))
            return np.concatenate(out)

        low = [p0 - 0.01, par[1] - 0.15, par[2] - 0.02, 0.005, 0.5 * par[4], 0.05,
               0.005, 0.5 * par[7], 0.05]
        high = [p0 + 0.01, par[1] + 0.15, par[2] + 0.02, 0.6, 1.6 * par[4], 0.5,
                0.6, 1.6 * par[7], 0.5]
        sol = least_squares(residual, par, bounds=(low, high), loss="soft_l1", f_scale=0.004,
                            x_scale=[1e-4, 0.01, 1e-3, 0.02, 0.02, 0.1, 0.02, 0.02, 0.1])
        par = sol.x
    res = residual(par)
    mad = 1.4826 * np.median(np.abs(res - np.median(res)))
    cov = np.linalg.pinv(sol.jac.T @ sol.jac) * mad**2
    err = np.sqrt(np.abs(np.diag(cov)))
    per, t1, ph2, d1, dur1, r1, d2, dur2, r2 = par
    seen = []
    for (tt, _, cc), mid, dur in ((w1, t1, dur1), (w2, t1 + ph2 * per, dur2)):
        inside = np.abs(tt - mid - cc * per) < dur / 2
        seen.append({"eclipses": int(np.unique(cc[inside]).size), "points": int(inside.sum())})
    out = {
        "period_d": round(float(per), 7),
        "period_err_d": float(f"{err[0]:.2g}"),
        "t_first_btjd": round(float(t1), 5),
        "t_first_err_d": float(f"{err[1]:.2g}"),
        "second_phase": round(float(ph2 % 1), 5),
        "second_phase_err": float(f"{err[2]:.2g}"),
        "depths": [round(float(d1), 4), round(float(d2), 4)],
        "durations_h": [round(float(dur1 * 24), 2), round(float(dur2 * 24), 2)],
        "ingress_fractions": [round(float(r1), 3), round(float(r2), 3)],
        "coverage": seen,
        "residual_mad": round(float(mad), 5),
    }
    return out, [(w1, t1, dur1), (w2, t1 + ph2 * per, dur2)]


def compare(res: dict, o: dict, order: tuple) -> dict:
    e, w, per = o["eccentricity"], o["arg_periastron"], o["period"]
    k1, k2 = o["semi_amplitude_primary"], o["semi_amplitude_secondary"]
    e2 = 1 - e**2
    common = 1.036149e-7 * e2**1.5 * (k1 + k2) ** 2 * per
    s1, s2 = o["semi_amplitude_primary_error"], o["semi_amplitude_secondary_error"]
    ecc = 3 * e * o["eccentricity_error"] / e2
    b1, b2 = 2 / (k1 + k2) * s1, 2 / (k1 + k2) * s2
    m1, m2 = common * k2, common * k1
    gap = predicted_gap(e, w)
    best = gap if order[0] == 90.0 else 1 - gap
    # Sample e and omega from their errors (correlation ignored): a linear error fails as e -> 0.
    rng = np.random.default_rng(1)
    es = np.clip(rng.normal(e, o["eccentricity_error"], 4000), 0, 0.99)
    ws = rng.normal(w, o["arg_periastron_error"], 4000)
    gaps = np.array([predicted_gap(x, y) for x, y in zip(es, ws, strict=True)])
    if order[0] != 90.0:
        gaps = 1 - gaps
    lo, high = np.percentile(gaps, [16, 84])
    return {
        "period_minus_dr4_sigma": round(
            (res["period_d"] - per) / float(np.hypot(o["period_error"], res["period_err_d"])), 2
        ),
        "dr4_second_phase": round(best, 4),
        "dr4_second_phase_err": round(float((high - lo) / 2), 4),
        "m1_sin3i_msun": round(m1, 3),
        "m1_err_msun": round(float(m1 * np.sqrt(b1**2 + (b2 + s2 / k2) ** 2 + ecc**2)), 3),
        "m2_sin3i_msun": round(m2, 3),
        "m2_err_msun": round(float(m2 * np.sqrt((b1 + s1 / k1) ** 2 + b2**2 + ecc**2)), 3),
        "a_sini_rsun": round(
            float(86400 * per * (k1 + k2) * np.sqrt(e2) / (2 * np.pi) / 695700), 2
        ),
    }


def conjunction(o: dict, target_deg: float) -> float:
    """Time (BTJD) at which true anomaly + omega equals target_deg on the DR4 orbit."""
    e = o["eccentricity"]
    nu = np.radians(target_deg - o["arg_periastron"])
    ecc = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
    # Gaia DR4 t_periastron: days from J2017.5 (BJD 2457936.875).
    tp = 2457936.875 + o["t_periastron"] - 2457000.0
    return float(tp + (ecc - e * np.sin(ecc)) / (2 * np.pi) * o["period"])


def timing(res: dict, o: dict) -> tuple[dict, tuple]:
    """TESS eclipse times minus the DR4 conjunction times, carried forward with the DR4 period.

    The error samples the DR4 periastron time, period, e and omega (correlations ignored).
    """
    per = o["period"]
    times = (res["t_first_btjd"], res["t_first_btjd"] + res["second_phase"] * res["period_d"])
    best = order = None
    for targets in ((90.0, 270.0), (270.0, 90.0)):
        off = [
            (t - conjunction(o, g) + per / 2) % per - per / 2
            for t, g in zip(times, targets, strict=True)
        ]
        if best is None or sum(map(abs, off)) < sum(map(abs, best)):
            best, order = off, targets
    cycles = (res["t_first_btjd"] - conjunction(o, order[0])) / per
    rng = np.random.default_rng(2)
    errs = []
    for target in order:
        draws = []
        for _ in range(2000):
            x = dict(o)
            for key in ("t_periastron", "period", "eccentricity", "arg_periastron"):
                x[key] = rng.normal(o[key], o[f"{key}_error"])
            x["eccentricity"] = min(abs(x["eccentricity"]), 0.99)
            # Same DR4 cycle for every draw, so the period error grows with the cycle count.
            base = conjunction(x, target)
            draws.append(base + round(float(cycles)) * x["period"])
        d = np.array(draws)
        d = (d - np.median(d) + per / 2) % per - per / 2
        lo, high = np.percentile(d, [16, 84])
        errs.append(round(float((high - lo) / 2), 4))
    out = {
        "tess_minus_dr4_time_d": [round(float(x), 4) for x in best],
        "dr4_time_err_d": errs,
        "dr4_cycles": round(float(cycles)),
    }
    return out, order


def by_sector(star: dict, data: Path, res: dict, column: str) -> list[dict]:
    """Depth and time shift of each eclipse in one sector, with the shape of the joint fit."""
    t, f, sec = light_curve(star, data, column)
    rows = []
    for s in star["sectors"]:
        row = {"sector": int(s)}
        for i, label in enumerate(("first", "second")):
            per = res["period_d"]
            mid = res["t_first_btjd"] + i * res["second_phase"] * per
            dur = res["durations_h"][i] / 24
            m = sec == s
            d = (t[m] - mid + per / 2) % per - per / 2
            if (np.abs(d) < 0.3 * dur).sum() < 2:
                continue
            tt, ff, cc = windows(t[m], f[m], per, mid, dur)
            if not tt.size:
                continue

            frac = res["ingress_fractions"][i]

            def residual(p, tt=tt, ff=ff, cc=cc, mid=mid, dur=dur, per=per, frac=frac):
                return ff - 1 + shape(tt, mid + p[1] + cc * per, p[0], dur, frac)

            sol = least_squares(
                residual, [res["depths"][i], 0.0], bounds=([0.0, -0.1], [0.7, 0.1]),
                loss="soft_l1", f_scale=0.004,
            )
            row[f"{label}_depth"] = round(float(sol.x[0]), 4)
            row[f"{label}_shift_min"] = round(float(sol.x[1] * 1440), 1)
        rows.append(row)
    return rows


def per_eclipse(res: dict, both: list) -> list[dict]:
    """Depth and time shift of every single eclipse, with the shape of the joint fit."""
    rows = []
    for i, (label, ((t, f, c), mid, dur)) in enumerate(zip(("first", "second"), both, strict=True)):
        for cyc in np.unique(c):
            m = c == cyc
            d = t[m] - mid - cyc * res["period_d"]
            if (np.abs(d) < 0.5 * dur).sum() < 4:
                continue
            frac = res["ingress_fractions"][i]

            def residual(p, ff=f[m], d=d, dur=dur, frac=frac):
                return ff - 1 + shape(d, p[1], p[0], dur, frac)

            sol = least_squares(
                residual, [res["depths"][i], 0.0], bounds=([0.0, -0.05], [0.7, 0.05]),
                loss="soft_l1", f_scale=0.004,
            )
            rows.append({
                "eclipse": label,
                "cycle": int(cyc),
                "btjd": round(float(mid + cyc * res["period_d"]), 3),
                "points": int((np.abs(d) < 0.5 * dur).sum()),
                "depth": round(float(sol.x[0]), 4),
                "shift_min": round(float(sol.x[1] * 1440), 1),
            })
    return rows


def frame_counts(star: dict, data: Path, res: dict) -> list[dict]:
    """Every predicted eclipse inside a sector: frames taken during it and frames without a flag."""
    ra, dec = json.loads((HERE / "coords.json").read_text())[str(star["tic"])]
    rows = []
    for s in star["sectors"]:
        with fits.open(cutout(star["tic"], s, ra, dec, data)) as hdul:
            d = hdul[1].data
            t, good = d["TIME"].astype(float), d["QUALITY"] == 0
        per = res["period_d"]
        for i, label in enumerate(("first", "second")):
            mid = res["t_first_btjd"] + i * res["second_phase"] * per
            half = res["durations_h"][i] / 48
            first = int(np.ceil((np.nanmin(t) - mid) / per))
            last = int(np.floor((np.nanmax(t) - mid) / per))
            for cyc in range(first, last + 1):
                near = np.abs(t - mid - cyc * per) < half
                rows.append({"eclipse": label, "cycle": cyc, "frames": int(near.sum()),
                             "unflagged": int((near & good).sum())})
    return rows


def figure(panels: list) -> None:
    size = (7, max(2.4, 1.35 * len(panels)))
    fig, axes = plt.subplots(len(panels), 2, figsize=size, squeeze=False)
    for row, (star, res, both) in zip(axes, panels, strict=True):
        for ax, ((t, f, c), mid, dur), label in zip(row, both, ("first", "second"), strict=True):
            ax.plot((t - mid - c * res["period_d"]) * 24, f, ".", ms=1.2, c="C0")
            ax.set_xlim(-dur * 36, dur * 36)
            ax.set_title(f"TIC {star['tic']} {label}", fontsize=7)
            ax.tick_params(labelsize=6)
    axes[-1, 0].set_xlabel("hours from mid-eclipse", fontsize=7)
    axes[-1, 1].set_xlabel("hours from mid-eclipse", fontsize=7)
    fig.tight_layout()
    assets = HERE.parent.parent / "assets" / HERE.name
    fig.savefig((assets if assets.is_dir() else HERE) / "eclipses.webp", dpi=90)


def main(data: Path) -> None:
    data.mkdir(parents=True, exist_ok=True)
    results, panels = [], []
    for star in json.loads((HERE / "stars.json").read_text()):
        t, f, _ = light_curve(star, data)
        res, both = fit(t, f, star)
        times, order = timing(res, star["dr4"])
        res |= compare(res, star["dr4"], order) | times
        res["omega_plus_nu_deg"] = list(order)
        res["per_eclipse"] = per_eclipse(res, both)
        res["frame_counts"] = frame_counts(star, data, res)
        res["by_sector"] = {
            c: by_sector(star, data, res, c)
            for c in ("3x3", "5x5")
        }
        results.append({"tic": star["tic"], "name": star["name"],
                        "gaia_dr4_source_id": star["gaia_dr4_source_id"],
                        "sectors": star["sectors"], **res})
        panels.append((star, res, both))
        print(json.dumps({k: v for k, v in results[-1].items() if k not in ("by_sector", "per_eclipse", "frame_counts")}))
    (HERE / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    figure(panels)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
