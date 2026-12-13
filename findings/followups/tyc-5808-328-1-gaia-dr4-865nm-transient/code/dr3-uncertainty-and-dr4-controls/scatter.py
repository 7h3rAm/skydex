"""Indirect CCD dispersion diagnostic. See the accompanying methods for the approximations and limitations."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from alignment import test_alignment
from archive import EVENTS, SID, counts, get, tables
from scan import scan

X = np.arange(961)
WAVE = 846 + 0.025 * X
CENTER = 787  # nearest grid bin to 865.682 nm in the rest frame
HALF = 2
C = 299792.458


def resample(f, rv, method):
    """Sample barycentric epoch flux on the mean spectrum's rest-frame grid."""
    pos = (WAVE[None, :] * (1 + rv[:, None] / C) - 846) / 0.025

    def at(j):
        return np.where(
            (j >= 0) & (j < len(X)),
            np.take_along_axis(f, j.clip(0, 960), axis=1),
            np.nan,
        )

    if method == "nearest":
        return at(np.rint(pos).astype(int))
    k = np.floor(pos).astype(int)
    t = pos - k
    if method == "linear":
        return (1 - t) * at(k) + t * at(k + 1)
    if method == "cubic":
        return (
            -t * (t - 1) * (t - 2) * at(k - 1) / 6
            + (t + 1) * (t - 1) * (t - 2) * at(k) / 2
            - (t + 1) * t * (t - 2) * at(k + 1) / 2
            + (t + 1) * t * (t - 1) * at(k + 2) / 6
        )
    raise ValueError(method)


def window(v, half=HALF):
    return np.convolve(v, np.ones(2 * half + 1), mode="same")


def decompose(table, mean, velocities, method="linear"):
    n = table["combined_ccds"].to_numpy()
    rv = np.array([velocities.get(i, np.nan) for i in table["transit_id"].to_pylist()])
    if (
        mean["combination_method"] != 1
        or mean["combined_transits"] != len(n)
        or mean["combined_ccds"] != sum(n)
        or not np.all(np.isfinite(rv))
    ):
        return None
    f = np.asarray(table["flux"].to_pylist())
    mf, me = (np.asarray(mean[k]) for k in ("flux", "flux_error"))
    N = counts(mean)
    aligned = resample(f, rv, method)
    valid = (
        (N == n.sum())
        & np.isfinite(aligned).all(0)
        & np.isfinite(mf)
        & np.isfinite(me)
        & (mf > 0)
        & (X >= 25)
        & (X <= 935)
    )
    if valid.sum() < 10:
        return None
    # The published products were median-normalized separately.
    # Apply one global scale correction, not a wavelength-dependent fit.
    scale = np.median(np.average(aligned[:, valid], weights=n, axis=0) / mf[valid])
    aligned /= scale
    mu = np.average(aligned, axis=0, weights=n)
    between = np.sum(n[:, None] * (aligned - mu) ** 2, axis=0)
    total = (N * me) ** 2
    residual = total - between
    return {
        "flux": aligned,
        "counts": n,
        "coverage": N,
        "mean": mf,
        "error": me,
        "estimate": mu,
        "total": total,
        "between": between,
        "residual": residual,
        "valid": valid,
        "scale": scale,
        "rv": rv,
    }


def profiles(d, half=HALF):
    sums = window(d["residual"], half)
    full = window(d["valid"], half) == 2 * half + 1
    control = full & (abs(X - CENTER) > 10)
    return sums, full, control


def summarize(d, half=HALF):
    v, full, ctrl = profiles(d, half)
    assert full[CENTER]
    typical = np.median(v[ctrl])
    return {
        "bins": 2 * half + 1,
        "total": float(window(d["total"], half)[CENTER]),
        "between": float(window(d["between"], half)[CENTER]),
        "residual": float(v[CENTER]),
        "median_reference": float(typical),
        "ratio": float(v[CENTER] / typical),
        "reference_count": int(ctrl.sum()),
        "reference_max": float(np.max(v[ctrl])),
        "reference_as_high": int(np.sum(v[ctrl] >= v[CENTER])),
        "scale": float(d["scale"]),
    }


def continuum(d, ctrl):
    average = window(d["mean"]) / 5
    return ctrl & (average > 0.95) & (average < 1.05)


def comparison(sky, means, vel, candidate_ratio, continuum_ratio):
    ids = sky["source_id"].to_numpy()
    assert np.all(ids[1:] >= ids[:-1])
    rows = []
    for m in means.to_pylist():
        sid = m["source_id"]
        if sid == SID or m["combination_method"] != 1 or m["combined_transits"] < 8:
            continue
        # Like the target, require a valid star-frame spectrum and similar noise per CCD.
        noise = np.nanmedian(m["flux_error"]) * np.sqrt(m["combined_ccds"])
        if (
            not (0.05 <= noise <= 0.15)
            or m["invalid_radial_velocity"]
            or m["is_contaminated"]
        ):
            continue
        a, b = np.searchsorted(ids, [sid, sid + 1])
        d = decompose(sky.slice(int(a), int(b - a)), m, vel)
        if d is None:
            continue
        v, full, ctrl = profiles(d)
        if ctrl.sum() < 40:
            continue
        median = np.median(v[ctrl])
        if median <= 0:
            continue
        ratio = v / median
        cont = continuum(d, ctrl)
        local_ratio = None
        if (
            full[CENTER]
            and cont.sum() >= 20
            and 0.95 < np.mean(d["mean"][CENTER - 2 : CENTER + 3]) < 1.05
        ):
            local_ratio = float(v[CENTER] / np.median(v[cont]))
        rows.append(
            {
                "source_id": str(sid),
                "transits": int(b - a),
                "CCDs": m["combined_ccds"],
                "reference_windows": int(ctrl.sum()),
                "continuum_ratio": local_ratio,
                "noise": float(noise),
                "same_center_ratio": float(ratio[CENTER]) if full[CENTER] else None,
                "windows_ge_target": int(np.sum(ratio[ctrl] >= candidate_ratio)),
            }
        )
    similar = [r["continuum_ratio"] for r in rows if r["continuum_ratio"] is not None]
    same = [r["same_center_ratio"] for r in rows if r["same_center_ratio"] is not None]
    return {
        "stars": len(rows),
        "continuum_count": len(similar),
        "continuum_ge_target": sum(x >= continuum_ratio for x in similar),
        "full_center": len(same),
        "same_center_median": float(np.median(same)),
        "same_center_max": float(max(same)),
        "same_center_ge_target": sum(x >= candidate_ratio for x in same),
        "windows": sum(r["reference_windows"] for r in rows),
        "windows_ge_target": sum(r["windows_ge_target"] for r in rows),
    }, rows


def write_csv(path, rows):
    with path.open("w", newline="") as out:
        w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def run(cache, out):
    get(cache)
    sky, means, vel, t = tables(cache)
    out.mkdir(exist_ok=True, parents=True)
    (m,) = [r for r in means.to_pylist() if r["source_id"] == SID]
    d = decompose(t, m, vel)
    assert d is not None
    top = sorted(X[25:936], key=lambda i: d["total"][i], reverse=True)[:5]
    result = {
        "source_id": str(SID),
        "transits": len(t),
        "CCDs": int(d["counts"].sum()),
        "highest_total_scatter_nm": [float(WAVE[i]) for i in top],
    }
    result["methods"] = {}
    for method in ["linear", "cubic", "nearest"]:
        variant = decompose(t, m, vel, method)
        result["methods"][method] = summarize(variant)
        values, _, ctrl = profiles(variant)
        cont = continuum(variant, ctrl)
        base = np.median(values[cont])
        result["methods"][method]["continuum"] = dict(
            median=float(base),
            ratio=float(values[CENTER] / base),
            excess=float(values[CENTER] - base),
            maximum=float(values[cont].max()),
            **test_alignment(variant, t, cont, resample, method, WAVE, EVENTS),
        )
    result["width_check"] = [summarize(d, h) for h in (1, 3)]
    columns = ["coverage", "mean", "error", "estimate", "total", "between", "residual"]
    write_csv(
        out / "wavelengths.csv",
        [
            dict(wavelength_nm=round(WAVE[i], 3), **{k: d[k][i] for k in columns})
            for i in X[d["valid"]]
        ],
    )
    result["same_scan"], scan_rows = scan(sky)
    result["distinct_scan_controls"] = len(
        {r["source_id"] for r in scan_rows if r["source_id"] != str(SID)}
    )
    write_csv(out / "scan_controls.csv", scan_rows)
    result["other_stars"], comp = comparison(
        sky,
        means,
        vel,
        result["methods"]["linear"]["ratio"],
        result["methods"]["linear"]["continuum"]["ratio"],
    )
    write_csv(out / "comparison_stars.csv", comp)
    result["median_abs_flux_mismatch"] = float(
        np.median(np.abs(d["mean"] - d["estimate"])[d["valid"]])
    )
    result["feature_abs_flux_mismatch_max"] = float(
        np.max(np.abs(d["mean"] - d["estimate"])[CENTER - HALF : CENTER + HALF + 1])
    )
    text = json.dumps(result, indent=2, allow_nan=False)
    (out / "summary.json").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    ap.add_argument("--out", type=Path, default=Path(__file__).parent / "results")
    args = ap.parse_args()
    run(args.cache, args.out)
