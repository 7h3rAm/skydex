"""Conditional companion-line tests for the two TYC 5808-328-1 events.

Parameters and limits are documented in the accompanying methods. All wavelengths in vacuum nm.
"""

import argparse
import csv
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

from archive import EVENTS, SID, counts, get

HERE = Path(__file__).parent
GRID = 846 + np.arange(961) * 0.025
C = 299792.458


def data():
    by_ion = {}
    with (HERE / "transitions.csv").open() as fp:
        for line in csv.DictReader(fp):
            by_ion.setdefault(line["ion"], []).append(line)
    return by_ion


def weight(line):
    if line["ion"] == "H I":
        return 2 * float(line["upper_config"]) ** 2
    return 2 * float(Fraction(line["upper_J"])) + 1


def ratios(lines, temp):
    """Energy flux ratios under optically thin spontaneous emission."""

    def strength(l):
        return float(l["A_per_s"]) * weight(l) / float(l["ritz_nm"])

    energies = np.array([float(l["upper_cm"]) for l in lines])
    rates = np.array([strength(l) for l in lines])
    return rates / rates[0] * np.exp(-1.438776877 * (energies - energies[0]) / temp)


def epochs(cache):
    get(cache)
    t = pq.read_table(cache / "sky.parquet", filters=[("source_id", "=", SID)]).sort_by(
        "obs_time_rv"
    )
    hit = [t["transit_id"].to_pylist().index(e) for e in EVENTS]
    f, err = [np.asarray(t[k].to_pylist(), dtype=float) for k in ("flux", "flux_error")]
    n = np.array(
        [
            counts(r)
            for r in t.select(
                ["combined_ccds", "index", "combined_ccd_in_index"]
            ).to_pylist()
        ]
    )
    valid = (t["deblended_ccds"].to_numpy() == 0) & ~t["is_contaminated"].to_numpy()
    ok = valid[:, None] & (n == 3) & np.isfinite(f) & np.isfinite(err) & (err > 0)
    return f, err, ok, hit


def templates(waves, ratios_, centroid, width, pad, tilt):
    shifted = waves * (centroid / waves[0])
    centers = np.rint((shifted - 846) / 0.025).astype(int)
    mask = np.any(abs(np.arange(961)[:, None] - centers) <= pad, axis=1)
    pix = np.flatnonzero(mask)
    profiles = np.exp(-0.5 * ((GRID[pix, None] - shifted) / (0.025 * width)) ** 2)
    # Unit amplitude for the primary and a separate fitted scale for all companions.
    cols = [profiles[:, 0], profiles[:, 1:] @ ratios_[1:]]
    for group in np.split(pix, np.flatnonzero(np.diff(pix) > 1) + 1):
        part = np.isin(pix, group)
        cols.append(part.astype(float))
        if tilt:
            cols.append(part * (pix - np.mean(group)) / pad)
    return pix, np.stack(cols, axis=1)


def fit(obs, waves, r, centroid, width, pad, tilt):
    f, err, ok, hit = obs
    pix, model = templates(waves, r, centroid, width, pad, tilt)
    use = ok[:, pix].all(axis=1)
    if not use[hit].all():
        raise ValueError("Incomplete event window")
    use[hit] = False
    assert use.sum() >= 8
    ctrl = f[use][:, pix]
    base = np.median(ctrl, axis=0)
    # Epoch errors with approximate median noise shared by the two visits.
    ref_var = (np.pi / 2) * np.median(err[use][:, pix] ** 2, axis=0) / use.sum()
    response = []
    vals = []
    variances = []
    for j in hit:
        var = err[j, pix] ** 2
        wt = 1 / (var + ref_var)
        response_j = np.linalg.solve(model.T @ (model * wt[:, None]), model.T * wt)[:2]
        response.append(response_j)
        vals.append(response_j @ (f[j, pix] - base))
        variances.append((response_j * var) @ response_j.T)
    # Average the two epochs with equal weights for both lines to preserve ratios.
    avg = np.mean(vals, axis=0)
    influence = np.mean(response, axis=0)
    cov = sum(variances) / 4 + (influence * ref_var) @ influence.T
    contrast = np.array([1.0, -1.0])
    diff_err = np.sqrt(contrast @ cov @ contrast)
    return {
        "ref_visits": int(use.sum()),
        "primary": avg[0],
        "companion": avg[1] * r[1],
        "model_companion": avg[0] * r[1],
        "primary_err": np.sqrt(cov[0, 0]),
        "companion_err": np.sqrt(cov[1, 1]) * r[1],
        "contrast_error": diff_err,
        "mismatch": (avg[0] - avg[1]) / diff_err,
        "first_difference": vals[0][0] - vals[0][1],
        "second_difference": vals[1][0] - vals[1][1],
    }


def evaluate(obs, ion, lines):
    waves = np.array([float(l["ritz_nm"]) for l in lines])
    same = all(
        all(
            l[k] == lines[0][k]
            for k in ("upper_config", "upper_term", "upper_cm", "upper_J")
        )
        for l in lines
    )
    temps = [10000] if same else [5000, 10000, 20000]
    results = []
    for temp in temps:
        r = ratios(lines, temp)
        for pos, width, pad, tilt in product(
            [865.590, 865.583, 865.597], [1.27, 1.10, 1.45], [5, 8], [False, True]
        ):
            fit_result = fit(obs, waves, r, pos, width, pad, tilt)
            results.append(
                dict(
                    ion=ion,
                    assumption="common upper" if same else "Boltzmann",
                    primary_rest_nm=waves[0],
                    companion_rest_nm=waves[1],
                    companion_bary_nm=waves[1] * pos / waves[0],
                    temperature="any" if same else temp,
                    ratio=r[1],
                    center_nm=pos,
                    sigma_bins=width,
                    half_window_bins=pad,
                    slope=tilt,
                    **fit_result,
                )
            )
    # The baseline model always uses T=10,000 K when a temperature is needed.
    base = next(r for r in results if r["temperature"] in ("any", 10000))
    return results, dict(
        **base,
        smallest_mismatch=min(r["mismatch"] for r in results),
        largest_mismatch=max(r["mismatch"] for r in results),
        both_visits_positive=all(
            r["first_difference"] > 0 and r["second_difference"] > 0 for r in results
        ),
    )


def run(cache, out):
    obs = epochs(cache)
    full, summary = [], []
    for ion, lines in data().items():
        if any(not r["A_per_s"] for r in lines):
            print(ion, " No tabulated transition probabilities for this test")
            continue
        # Each neon line separately. Carbon's overlapping lines must be fitted together.
        sets = [[lines[0], r] for r in lines[1:]] if ion == "Ne I" else [lines]
        for test in sets:
            rows, base = evaluate(obs, ion, test)
            full.extend(rows)
            summary.append(base)
    out.mkdir(exist_ok=True, parents=True)
    for name, rows in [("line_tests", summary), ("line_sensitivity", full)]:
        with (out / (name + ".csv")).open("w", newline="") as fp:
            w = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print("Tests", len(summary), "configurations", len(full))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    ap.add_argument("--out", type=Path, default=HERE / "results")
    args = ap.parse_args()
    run(args.cache, args.out)
