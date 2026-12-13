"""Reconstruct the pair from Gaia samples without calling the discovery or audit code."""

import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.optimize import least_squares

DATA = Path(__file__).resolve().parents[1] / "independent-check-significance" / "data"
SID = 6840450861648293504
TIDS = (61549020668122675, 64137114522928796)


def sample_rows():
    with (DATA / "target_window.csv").open() as fp:
        by_id = {}
        for cell in csv.DictReader(fp):
            tid = int(cell["transit_id"])
            entry = by_id.setdefault(
                tid,
                {
                    "transit_id": tid,
                    "obs_time_rv": float(cell["obs_time_rv"]),
                    "combined_ccds": int(cell["combined_ccds"]),
                    "deblended_ccds": int(cell["deblended_ccds"]),
                    "is_contaminated": bool(int(cell["is_contaminated"])),
                    "flux": [],
                    "flux_error": [],
                    "counts": [],
                },
            )
            assert int(cell["bin"]) == 728 + len(entry["flux"])
            for key in ("flux", "flux_error"):
                entry[key].append(np.float32(cell[key]))
            entry["counts"].append(int(cell["contributors"]))
    return list(by_id.values())


def full_rows(parquet):
    import pyarrow.parquet as pq

    rows = pq.read_table(parquet, filters=[("source_id", "=", SID)]).to_pylist()
    for row in rows:
        counts = np.full(961, row["combined_ccds"], dtype=int)
        for k, n in zip(
            row["index"] or [], row["combined_ccd_in_index"] or [], strict=True
        ):
            counts[k] = n
        row["counts"] = counts
    # Match the deposited cutouts against all 42 visits, including rejected visits.
    by_id = {r["transit_id"]: r for r in rows}
    assert len(by_id) == 42
    for sub in sample_rows():
        src = by_id[sub["transit_id"]]
        for k in ("flux", "flux_error", "counts"):
            np.testing.assert_equal(
                np.asarray(src[k][728:839], float), np.asarray(sub[k], float)
            )
        for k in ("combined_ccds", "deblended_ccds", "is_contaminated"):
            assert src[k] == sub[k]
    return rows


def measure(parquet=None):
    rows = full_rows(parquet) if parquet else sample_rows()
    start = 0 if parquet else 728
    j = sorted(
        (
            r
            for r in rows
            if r["combined_ccds"] == 3
            and not r["deblended_ccds"]
            and not r["is_contaminated"]
        ),
        key=lambda r: r["obs_time_rv"],
    )
    assert (
        len(rows) == 42
        and len(j) == 32
        and np.diff([r["obs_time_rv"] for r in j]).min() > 0.001
    )
    f, e, n = (
        np.array([row[k] for row in j], float) for k in ("flux", "flux_error", "counts")
    )
    bad = (n != 3) | ~np.isfinite(f + e) | (e <= 0)

    def window(a, outside=False):
        return sliding_window_view(
            np.pad(a, [(0, 0), (25, 25)], mode="constant", constant_values=True)
            if outside
            else np.pad(a, [(0, 0), (25, 25)], mode="symmetric"),
            51,
            axis=1,
        )

    ok = ~window(bad, True).any(-1)
    if not parquet:
        ok[:, :30] = False
        ok[:, -30:] = False
    x = f - np.nanmedian(f, axis=0)
    r = x - np.nanmedian(window(x), axis=-1)
    t = np.arange(-5, 6)
    g = np.exp(-0.5 * (t / 1.27) ** 2)
    z = np.zeros_like(r)
    with np.errstate(invalid="ignore", divide="ignore"):
        z[:, 5:-5] = (sliding_window_view(r / e**2, 11, axis=1) @ g) / np.sqrt(
            sliding_window_view(1 / e**2, 11, axis=1) @ (g * g)
        )
    z[~ok | ~np.isfinite(z)] = 0
    if parquet:
        assert 1 / np.nanmedian(np.nanmedian(e, axis=1)) >= 8
    found = []
    for i in np.flatnonzero(z.max(axis=1) >= 5):
        b = int(np.argmax(z[i]))
        k = b - 2 + int(np.argmax(r[i, b - 2 : b + 3]))
        assert ok[i, k] and k + start == 783
        assert min(abs(k + start - line) for line in (161, 338, 818)) > 20
        assert z[i].min() > -5 and z[i, abs(np.arange(z.shape[1]) - b) > 10].max() < 5
        y, s = r[i, k + t], e[i, k + t]

        def err(p, y=y, s=s):
            width = p[2] if len(p) == 3 else 1.27
            return (p[0] * np.exp(-0.5 * ((t - p[1]) / width) ** 2) - y) / s

        fixed = least_squares(err, [y.max(), 0.0], ftol=1e-13, xtol=1e-13, gtol=1e-13)
        free = least_squares(
            err, [y.max(), 0.0, 1.27], ftol=1e-13, xtol=1e-13, gtol=1e-13
        )
        assert fixed.success and free.success
        w = np.where((abs(t) <= 2) & (y > 0.15 * y[5]), y, 0)
        center = np.average(t, weights=w)
        skew = (
            np.average((t - center) ** 3, weights=w)
            / np.average((t - center) ** 2, weights=w) ** 1.5
        )
        wing = k + np.r_[-20:-5, 6:21]
        out = int((abs(r[i, wing] / e[i, wing]) > 3.5).sum())
        assert (
            0.9 <= abs(free.x[2]) <= 1.7
            and 2 * fixed.cost / 9 <= 1.5
            and abs(skew) <= 0.60
            and out <= 1
        )
        found.append(
            {
                "transit": j[i]["transit_id"],
                "score": float(z[i, k]),
                "best": float(z[i, b]),
                "fit_nm": 846 + 0.025 * (k + start + float(fixed.x[1])),
                "core_nm": 846 + 0.025 * (k + start + float(center)),
            }
        )
    assert tuple(u["transit"] for u in found) == TIDS
    return found
