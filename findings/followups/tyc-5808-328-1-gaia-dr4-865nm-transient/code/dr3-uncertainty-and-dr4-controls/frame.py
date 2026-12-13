"""Fit stable wavelengths in the observatory and solar-system barycentric frames."""

import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

from archive import EVENTS, RV, SID
from exclusions import GRID, HERE, C, epochs


def calc(obs, correction, width, pad, tilt):
    f, err, ok, hit = obs
    bins = np.arange(783 - pad, 784 + pad)
    use = ok[:, bins].all(axis=1)
    assert use[hit].all()
    use[hit] = False
    base = np.median(f[use][:, bins], axis=0)
    ref_var = np.pi / 2 * np.median(err[use][:, bins] ** 2, axis=0) / use.sum()
    grid = np.arange(-800, 801) * 0.0001 + 865.59
    expected = (
        grid[:, None] * (1 + correction[None, :] / C) / (1 + correction.mean() / C)
    )

    def fit(j, mu):
        wt = (err[j, bins] ** 2 + ref_var) ** -0.5
        x = GRID[bins]
        bg = np.ones((len(x), 1))
        if tilt:
            bg = np.column_stack([bg, x - x.mean()])
        q, _ = np.linalg.qr(wt[:, None] * bg)
        design = wt * np.exp(-0.5 * ((x[None, :] - mu[:, None]) / (0.025 * width)) ** 2)
        design -= design @ q @ q.T
        y = wt * (f[j, bins] - base)
        y -= y @ q @ q.T
        return np.sum(y * y) - np.maximum(design @ y, 0) ** 2 / np.sum(
            design**2, axis=1
        )

    free = np.array([fit(j, grid) for j in hit])
    fixed = np.array([fit(j, mu) for j, mu in zip(hit, expected.T)])
    centers = grid[np.argmin(free, axis=1)]
    best = np.min(free, axis=1).sum()
    return {
        "width": width,
        "pad": pad,
        "slope": tilt,
        "first_nm": centers[0],
        "second_nm": centers[1],
        "fitted_delta_pm": round((centers[1] - centers[0]) * 1000, 3),
        "fixed_observer_delta_pm": round(
            (expected[800, 1] - expected[800, 0]) * 1000, 3
        ),
        "delta_chi2_bary": float(free.sum(axis=0).min() - best),
        "delta_chi2_observer": float(fixed.sum(axis=0).min() - best),
    }


def run(cache, out):
    obs = epochs(cache)
    rv = pq.read_table(
        cache / (RV + "-region.parquet"),
        columns=["transit_id", "rad_vel_bary_corr"],
        filters=[("source_id", "=", SID)],
    )
    corr = np.array(
        [
            rv["rad_vel_bary_corr"][rv["transit_id"].to_pylist().index(i)].as_py()
            for i in EVENTS
        ]
    )
    print("Gaia barycentric corrections, km/s", corr)
    rows = [
        calc(obs, corr, *p) for p in product([1.27, 1.10, 1.45], [5, 8], [False, True])
    ]
    out.mkdir(exist_ok=True, parents=True)
    with (out / "frames.csv").open("w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    ap.add_argument("--out", type=Path, default=HERE / "results")
    args = ap.parse_args()
    run(args.cache, args.out)
