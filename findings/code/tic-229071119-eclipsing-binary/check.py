#!/usr/bin/env python3
"""TIC 229071119: time the TESS QLP eclipses and compare them with the Gaia DR4 orbit.

Usage: check.py DATA_DIR   (downloads the QLP light curves there if they are missing)
Needs numpy, scipy, astropy and matplotlib. Writes results.json next to this file.
"""

import json
import sys
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import matplotlib
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
from scipy.optimize import least_squares

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402

TIC, GAIA = 229071119, 2325656762797819136
SECTORS = (2, 29, 69, 96)
MAST = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp"
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"
RA, DEC = 354.3324379, -31.9509602
APERTURES = ("SAP_FLUX", "DET_FLUX_SML", "DET_FLUX_LAG", "KSPSAP_FLUX_SML", "KSPSAP_FLUX_LAG")
BTJD0 = 2457000.0
HERE = Path(__file__).resolve().parent


def fetch(sector: int, data: Path) -> Path:
    path = data / f"s{sector:04d}.fits"
    if not path.exists():
        t = f"{TIC:016d}"
        url = (
            f"{MAST}/s{sector:04d}/{t[:4]}/{t[4:8]}/{t[8:12]}/{t[12:]}/"
            f"hlsp_qlp_tess_ffi_s{sector:04d}-{t}_tess_v01_llc.fits"
        )
        with urllib.request.urlopen(url, timeout=120) as resp:
            path.write_bytes(resp.read())
    return path


def orbit() -> dict:
    path = HERE / "dr4.json"
    if not path.exists():
        q = f"select * from gaiadr4.nss_two_body_orbit where source_id={GAIA}"
        form = urllib.parse.urlencode(
            {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q}
        ).encode()
        with urllib.request.urlopen(TAP, form, timeout=120) as resp:
            got = json.load(resp)
        names = [c["name"] for c in got["metadata"]]
        rows = [dict(zip(names, row, strict=True)) for row in got["data"]]
        path.write_text(json.dumps(rows, indent=1) + "\n")
    rows = json.loads(path.read_text())
    (row,) = [r for r in rows if r.get("semi_amplitude_secondary") is not None]
    return row


def light_curve(path: Path) -> tuple[np.ndarray, np.ndarray]:
    with fits.open(path) as hdul:
        d = hdul[1].data
        good = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]) & np.isfinite(d["SAP_FLUX"])
        t, f = d["TIME"][good].astype(float), d["SAP_FLUX"][good].astype(float)
    return t, f / np.median(f)


def aperture_depths(path: Path, mid: float) -> dict:
    """Median depth within 0.012 d of mid-eclipse, for each QLP aperture column."""
    out = {}
    with fits.open(path) as hdul:
        d = hdul[1].data
        t = d["TIME"].astype(float)
        for name in (n for n in APERTURES if n in d.columns.names):
            f = d[name].astype(float)
            good = (d["QUALITY"] == 0) & np.isfinite(f)
            core = good & (np.abs(t - mid) < 0.012)
            side = good & (np.abs(t - mid) > 0.1) & (np.abs(t - mid) < 0.4)
            out[name] = round(float(1 - np.median(f[core]) / np.median(f[side])), 4)
    return out


def pixels(sector: int, mid: float, data: Path) -> dict:
    """Difference image from a TESScut 11x11 cutout: where the light goes and how much."""
    path = data / f"cut-s{sector:04d}.fits"
    if not path.exists():
        url = f"{TESSCUT}?ra={RA}&dec={DEC}&y=11&x=11&sector={sector}"
        archive = data / f"cut-s{sector:04d}.zip"
        with urllib.request.urlopen(url, timeout=300) as resp:
            archive.write_bytes(resp.read())
        with zipfile.ZipFile(archive) as z:
            path.write_bytes(z.read(z.namelist()[0]))
    with fits.open(path) as hdul:
        d = hdul[1].data
        t, cube = d["TIME"].astype(float), d["FLUX"].astype(float)
        good = (d["QUALITY"] == 0) & np.isfinite(t)
        x, y = WCS(hdul[2].header).all_world2pix(RA, DEC, 0)
    core = good & (np.abs(t - mid) < 0.012)
    side = good & (np.abs(t - mid) > 0.1) & (np.abs(t - mid) < 0.4)
    ref = np.nanmedian(cube[side], axis=0)
    diff = ref - np.nanmedian(cube[core], axis=0)
    yy, xx = np.mgrid[0:11, 0:11]
    iy, ix = np.unravel_index(np.nanargmax(diff), diff.shape)
    box = (abs(yy - iy) <= 2) & (abs(xx - ix) <= 2)
    w = np.where(box, np.clip(diff - np.nanmedian(diff), 0, None), 0)
    offset = np.hypot((w * xx).sum() / w.sum() - x, (w * yy).sum() / w.sum() - y)
    ap = (abs(yy - round(float(y))) <= 1) & (abs(xx - round(float(x))) <= 1)
    sky = np.nanpercentile(ref, 20)
    return {
        "frames_in_eclipse": int(core.sum()),
        "difference_centroid_offset_px": round(float(offset), 2),
        "depth_3x3": round(float(diff[ap].sum() / (ref[ap] - sky).sum()), 4),
    }


def trapezoid(p: np.ndarray, t: np.ndarray) -> np.ndarray:
    """p: mid time, depth, full duration, ingress fraction, baseline, slope."""
    mid, depth, dur, frac, base, slope = p
    half = dur / 2
    ramp = np.clip((half - np.abs(t - mid)) / (frac * dur), 0, 1)
    return base + slope * (t - mid) - depth * ramp


def eclipses(t: np.ndarray, f: np.ndarray, sector: int) -> list[dict]:
    """Every dip below -3 per cent of the running level, fitted with a trapezoid."""
    cadence = np.median(np.diff(t))
    level = median_filter(f, size=int(1.5 / cadence) | 1, mode="nearest")
    low = np.flatnonzero(f / level - 1 < -0.03)
    out = []
    for group in np.split(low, np.flatnonzero(np.diff(t[low]) > 0.5) + 1) if low.size else []:
        if group.size < 2:
            continue
        guess = t[group[np.argmin(f[group])]]
        win = np.abs(t - guess) < 0.4
        fit = least_squares(
            lambda p: f[win] - trapezoid(p, t[win]),
            [guess, 0.15, 0.2, 0.3, 1.0, 0.0],
            bounds=(
                [guess - 0.1, 0.01, 0.03, 0.02, 0.9, -0.2],
                [guess + 0.1, 0.6, 0.6, 0.5, 1.1, 0.2],
            ),
            loss="soft_l1",
            f_scale=0.005,
        )
        res = f[win] - trapezoid(fit.x, t[win])
        cov = np.linalg.pinv(fit.jac.T @ fit.jac) * np.var(res)
        mid, depth, dur, frac, base, slope = fit.x
        out.append(
            {
                "sector": sector,
                "mid_btjd": round(float(mid), 5),
                "mid_err_d": round(float(np.sqrt(abs(cov[0, 0]))), 5),
                "depth": round(float(depth / base), 4),
                "baseline": round(float(base), 4),
                "slope_per_d": round(float(slope), 4),
                "duration_h": round(float(dur * 24), 2),
                "ingress_fraction": round(float(frac), 2),
                "points_in_eclipse": int(np.sum(np.abs(t[win] - mid) < dur / 2)),
                "residual_rms": round(float(np.std(res)), 5),
            }
        )
    return out


def conjunction(o: dict, target_deg: float) -> tuple[float, float]:
    """Time (BTJD) and separation / a where true anomaly + omega equals target_deg."""
    e, per = o["eccentricity"], o["period"]
    nu = np.radians(target_deg - o["arg_periastron"])
    ecc = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan(nu / 2))
    mean = ecc - e * np.sin(ecc)
    # Gaia DR4 t_periastron: days from J2017.5 (BJD 2457936.875).
    tp = 2457936.875 + o["t_periastron"] - BTJD0
    return float(tp + mean / (2 * np.pi) * per), float(1 - e * np.cos(ecc))


def deepest_bin(curves: list, per: float, when: float) -> dict:
    """Lowest 2 h bin within 0.75 d of the predicted other conjunction, per sector."""
    out = {}
    for s, t, f in curves:
        d = (t - when + per / 2) % per - per / 2
        win = np.abs(d) < 0.75
        if win.sum() < 10:
            out[s] = None
            continue
        rel = f[win] / np.median(f[win]) - 1
        bins = np.floor((d[win] + 0.75) / (2 / 24)).astype(int)
        means = [float(rel[bins == b].mean()) for b in np.unique(bins) if (bins == b).sum() >= 2]
        out[s] = {"bins": len(means), "lowest_bin": round(min(means), 5)}
    return out


def figure(curves: list, events: list, zero: float, per: float, other: float) -> None:
    fig, axes = plt.subplots(2, 1, figsize=(7, 5.4), sharey=True)
    for ax, ref, title in (
        (axes[0], zero, "Eclipse (near periastron)"),
        (axes[1], other, "Other conjunction (Gaia DR4 orbit)"),
    ):
        for (s, t, f), colour in zip(curves, ("C0", "C1", "C2", "C3"), strict=True):
            d = (t - ref + per / 2) % per - per / 2
            near = np.abs(d) < 0.3
            if near.any():
                side = f[(np.abs(d) > 0.15) & (np.abs(d) < 0.75)]
                ax.plot(d[near] * 24, f[near] / np.median(side), ".", ms=3, c=colour, label=f"S{s}")
        ax.set_title(title, fontsize=10)
        ax.set_ylabel("relative flux")
        ax.set_xlim(-7.2, 7.2)
    axes[1].set_xlabel(f"hours from mid-time (P = {per:.6f} d)")
    axes[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "eclipses.png", dpi=110)


def main(data: Path) -> None:
    data.mkdir(parents=True, exist_ok=True)
    o = orbit()
    events, coverage, curves = [], {}, []
    for s in SECTORS:
        t, f = light_curve(fetch(s, data))
        coverage[s] = [round(float(t[0]), 2), round(float(t[-1]), 2), int(t.size)]
        curves.append((s, t, f))
        events += eclipses(t, f, s)

    per0 = o["period"]
    t0 = events[0]["mid_btjd"]
    n = np.array([round((e["mid_btjd"] - t0) / per0) for e in events])
    times = np.array([e["mid_btjd"] for e in events])
    weights = 1 / np.array([e["mid_err_d"] for e in events])
    (per, zero), cov = np.polyfit(n, times, 1, w=weights, cov="unscaled")
    for e, k, res in zip(events, n, times - (zero + per * n), strict=True):
        e["cycle"], e["o_minus_c_d"] = int(k), round(float(res), 5)

    conj = {}
    for name, deg in (("omega_plus_nu_90", 90.0), ("omega_plus_nu_270", 270.0)):
        tc, sep = conjunction(o, deg)
        shift = (t0 - tc) / per
        conj[name] = {
            "separation_over_a": round(sep, 3),
            "offset_from_eclipse_cycles": round(float(shift - round(shift)), 4),
            "time_btjd": round(tc, 4),
        }

    # Where the other conjunction falls, on the TESS ephemeris.
    seen = min(conj.values(), key=lambda c: abs(c["offset_from_eclipse_cycles"]))
    other = max(conj.values(), key=lambda c: abs(c["offset_from_eclipse_cycles"]))
    other_time = zero + (other["time_btjd"] - seen["time_btjd"])
    k1, k2 = o["semi_amplitude_primary"], o["semi_amplitude_secondary"]
    e2 = 1 - o["eccentricity"] ** 2
    common = 1.036149e-7 * e2**1.5 * (k1 + k2) ** 2 * per0
    results = {
        "tic": TIC,
        "gaia_dr4_source_id": str(GAIA),
        "sectors": coverage,
        "eclipses": events,
        "ephemeris": {
            "t0_btjd": round(float(zero), 5),
            "period_d": round(float(per), 6),
            "rms_o_minus_c_d": round(float(np.std(times - (zero + per * n))), 5),
        },
        "dr4_orbit": {
            "solution": o["solution_type"],
            "period_d": per0,
            "period_err_d": o["period_error"],
            "eccentricity": o["eccentricity"],
            "arg_periastron_deg": o["arg_periastron"],
            "k1_km_s": k1,
            "k2_km_s": k2,
            "m1_sin3i_msun": round(common * k2, 3),
            "m2_sin3i_msun": round(common * k1, 3),
        },
        "conjunctions": conj,
        "other_conjunction": {
            "predicted_btjd_mod_period": round(float(other_time), 4),
        },
    }
    conj_sep = seen["separation_over_a"]
    # One error per input (K1, K2, e), so no term is counted twice; correlations are ignored.
    s1, s2 = o["semi_amplitude_primary_error"], o["semi_amplitude_secondary_error"]
    ecc_term = 3 * o["eccentricity"] * o["eccentricity_error"] / e2
    both1, both2 = 2 / (k1 + k2) * s1, 2 / (k1 + k2) * s2
    m1_err = common * k2 * np.sqrt(both1**2 + (both2 + s2 / k2) ** 2 + ecc_term**2)
    m2_err = common * k1 * np.sqrt((both1 + s1 / k1) ** 2 + both2**2 + ecc_term**2)
    results["dr4_orbit"]["m1_err_msun"] = round(float(m1_err), 3)
    results["dr4_orbit"]["m2_err_msun"] = round(float(m2_err), 3)
    a_sini = 86400 * per0 * (k1 + k2) * np.sqrt(e2) / (2 * np.pi) / 695700
    results["dr4_orbit"]["a_sini_rsun"] = round(float(a_sini), 2)
    results["ephemeris"]["period_err_d"] = float(f"{np.sqrt(cov[0, 0]):.2g}")
    results["other_conjunction"]["search"] = deepest_bin(curves, per, float(other_time))
    tic = json.loads((HERE / "tic.json").read_text())
    results["tic_radius_combined_rsun"] = tic["Rad"]
    results["radius_sum_if_equal_stars_rsun"] = round(float(tic["Rad"] * np.sqrt(2)), 2)
    old = json.loads((HERE / "dr3.json").read_text())[0]
    span = events[-1]["mid_btjd"] - events[0]["mid_btjd"]
    middle = events[1]["mid_btjd"] - events[0]["mid_btjd"]
    results["dr3_orbit"] = {
        "period_d": old["period"],
        "cycles_between_eclipses": [round(float(middle / old["period"]), 2),
                                    round(float(span / old["period"]), 2)],
    }
    for e in events:
        e["aperture_depths"] = aperture_depths(fetch(e["sector"], data), e["mid_btjd"])
        e["pixels"] = pixels(e["sector"], e["mid_btjd"], data)
    gap = zero + per * round((np.mean(coverage[29][:2]) - zero) / per)
    with fits.open(fetch(29, data)) as hdul:
        d = hdul[1].data
        near = np.abs(d["TIME"].astype(float) - gap) < 0.07
        results["sector_29_gap"] = {
            "predicted_btjd": round(float(gap), 3),
            "rows_within_0.07_d": int(near.sum()),
            "rows_with_quality_0": int((near & (d["QUALITY"] == 0)).sum()),
        }
    results["inclination_min_deg"] = {}
    for radius_sum in (2.02, 3.0):
        r_close = conj_sep * a_sini
        i_min = np.degrees(np.arctan(r_close / radius_sum))
        results["inclination_min_deg"][str(radius_sum)] = {
            "i": round(float(i_min), 2),
            "mass_excess_percent": round(float(100 * (np.sin(np.radians(i_min)) ** -3 - 1)), 2),
        }
    for key in ("gof", "astrometric_n_obs_al", "astrometric_n_good_obs_al", "inclination", "inclination_error"):
        results["dr4_orbit"][key] = o.get(key)
    figure(curves, events, zero, per, float(other_time))
    (HERE / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
