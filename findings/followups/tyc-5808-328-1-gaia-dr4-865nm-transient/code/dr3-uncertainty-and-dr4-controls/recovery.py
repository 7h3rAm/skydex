"""Inject paired lines into real non-event visits. An estimator check, not a detector simulation."""

import argparse
import csv
from pathlib import Path

import numpy as np

from exclusions import HERE, data, epochs, fit, ratios, templates


def trial(obs, lines):
    f, err, ok, hits = obs
    waves = np.array([float(l["ritz_nm"]) for l in lines])
    r = ratios(lines, 10000)
    pix, design = templates(waves, r, 865.590, 1.27, 5, False)
    keep = ok[:, pix].all(1)
    keep[hits] = False
    ix = np.flatnonzero(keep)
    # Nonoverlapping pairs sorted by time. Never use the real event observations.
    cases = []
    test_ok = ok.copy()
    test_ok[hits] = False
    for i, j in zip(ix[::2], ix[1::2]):
        injected = f.copy()
        amp = np.array([0.25, 0.35])
        injected[np.ix_([i, j], pix)] += amp[:, None] * (design[:, 0] + design[:, 1])
        got = fit((injected, err, test_ok, [i, j]), waves, r, 865.590, 1.27, 5, False)
        cases.append(got)
    y = np.array([c["companion"] for c in cases])
    return {
        "ion": lines[0]["ion"],
        "companion_nm": waves[1],
        "pairs": len(y),
        "companion_added": 0.30 * r[1],
        "median_recovered": np.median(y),
        "smallest_recovered": np.min(y),
        "largest_recovered": np.max(y),
        "positive": int((y > 0).sum()),
        "largest_abs_mismatch": max(abs(c["mismatch"]) for c in cases),
    }


def run(cache, out):
    obs = epochs(cache)
    results = []
    for ion, lines in data().items():
        if not all(l["A_per_s"] for l in lines):
            continue
        sets = [[lines[0], x] for x in lines[1:]] if ion == "Ne I" else [lines]
        for pair in sets:
            results.append(trial(obs, pair))
    out.mkdir(exist_ok=True, parents=True)
    with (out / "line_recovery.csv").open("w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=list(results[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(results)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    ap.add_argument("--out", type=Path, default=HERE / "results")
    args = ap.parse_args()
    run(args.cache, args.out)
