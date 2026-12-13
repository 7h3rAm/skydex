"""Local controls for a third occurrence and for the shapes of isolated excursions."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
from numpy.lib.stride_tricks import sliding_window_view

from archive import EVENTS, SID, counts, get
from exclusions import GRID, epochs

BIN = 783
SHIFT = 0.6
WIDTH = 1.27
X = np.arange(-5, 6)
HERE = Path(__file__).parent


def window_ok(ok, half):
    return np.pad(
        sliding_window_view(ok, 2 * half + 1, axis=1).all(axis=2),
        ((0, 0), (half, half)),
    )


def fit(y, err, shift=SHIFT):
    """Fit a Gaussian and a constant in windows ending along the last axis."""
    w = err**-2
    g = np.exp(-0.5 * ((X - shift) / WIDTH) ** 2)
    denom = w.sum(axis=-1)
    template = g - ((w @ g) / denom)[..., None]
    invvar = np.sum(w * template**2, axis=-1)
    a = np.sum(w * template * y, axis=-1) / invvar
    offset = np.sum(w * (y - a[..., None] * g), axis=-1) / denom
    resid = y - a[..., None] * g - offset[..., None]
    chi = np.sum(w * resid**2, axis=-1) / (len(X) - 2)
    return a, 1 / np.sqrt(invvar), chi


def leave_out(flux):
    """Median across all but one row at a time. No ties need special handling."""
    n = len(flux)
    ordered = np.sort(flux, axis=0)

    def rank(k):
        return np.where(flux <= ordered[k], ordered[k + 1], ordered[k])

    return (rank((n - 2) // 2) + rank((n - 1) // 2)) * 0.5


def recurrence(cache):
    f, err, ok, hits = epochs(cache)
    t = pq.read_table(cache / "sky.parquet", filters=[("source_id", "=", SID)]).sort_by(
        "obs_time_rv"
    )
    tids = t["transit_id"].to_numpy()
    clean = window_ok(ok, 5)
    strict = window_ok(ok, 25)
    clean[hits] = False
    strict[hits] = False

    def at(i, keep):
        js = np.flatnonzero(keep[:, i])
        local = f[js][:, i + X]
        amp, se, _ = fit(local - leave_out(local), err[js][:, i + X])
        return js, amp, se

    js, amp, se = at(BIN, clean)
    scores = amp / se
    ref = np.median(f[js][:, BIN + X], axis=0)
    a0, s0, _ = fit(f[hits][:, BIN + X] - ref, err[hits][:, BIN + X])
    rows = [
        {
            "transit_id": str(tids[j]),
            "strict": bool(strict[j, BIN]),
            "amplitude": float(a),
            "nominal_error": float(e),
            "score": float(a / e),
        }
        for j, a, e in zip(js, amp, se)
    ]
    comps = []
    for i in range(25, 936):
        if abs(i - BIN) <= 10 or abs(int(clean[:, i].sum()) - len(js)) > 1:
            continue
        level = np.median(f[clean[:, i]][:, i + X], axis=0).mean()
        if not 0.95 <= level <= 1.05:
            continue
        _, a, s = at(i, clean)
        comps.append(float(np.max(a / s)))
    out = {
        "events": [
            {"transit_id": str(tids[j]), "amplitude": float(a), "score": float(a / s)}
            for j, a, s in zip(hits, a0, s0)
        ],
        "other_visits": len(js),
        "strongest": rows[np.argmax(scores)],
        "comparison_wavelengths": len(comps),
        "as_large": int(np.sum(comps >= max(scores))),
        "median_comparison_max": float(np.median(comps)),
    }
    # Test only the exact period implied by one cycle and equal phase.
    days = t["obs_time_rv"].to_numpy()
    period = days[hits[1]] - days[hits[0]]
    phase = (days[js] - days[hits[0]] + period / 2) % period - period / 2
    before = np.argmax(np.where(phase < 0, phase, -np.inf))
    after = np.argmin(np.where(phase > 0, phase, np.inf))
    out["one_cycle_test"] = {
        "period_days": float(period),
        "closest_preceding_hours": float(-24 * phase[before]),
        "closest_following_hours": float(24 * phase[after]),
        "preceding": rows[before],
        "following": rows[after],
    }
    # Check excluded visits separately. They never enter the reference.
    lower = ~clean[:, BIN]
    lower[hits] = False
    lower &= np.all(
        np.isfinite(f[:, BIN + X])
        & np.isfinite(err[:, BIN + X])
        & (err[:, BIN + X] > 0),
        axis=1,
    )
    out["center_checks"] = []
    for nm in (865.583, 865.590, 865.597):
        shift = (nm - GRID[BIN]) / 0.025
        local = f[js][:, BIN + X]
        a, s, _ = fit(local - leave_out(local), err[js][:, BIN + X], shift)
        b, t2, _ = fit(f[lower][:, BIN + X] - ref, err[lower][:, BIN + X], shift)
        out["center_checks"].append(
            {
                "nm": nm,
                "clean_max": float(max(a / s)),
                "lower_quality_visits": int(lower.sum()),
                "lower_quality_max": float(max(b / t2)),
            }
        )
    j2, a2, s2 = at(BIN, strict)
    out["strict"] = {
        "other_visits": len(j2),
        "max_score": float(max(a2 / s2)),
        "strongest": str(tids[j2[np.argmax(a2 / s2)]]),
    }
    # Adding a profile to one test visit at a time leaves its reference unchanged.
    # The linear fit therefore gains the injected amplitude exactly.
    out["injections"] = [
        {
            "amplitude": float(d),
            "score_ge_3": int(np.sum((amp + d) / se >= 3)),
            "score_ge_4": int(np.sum((amp + d) / se >= 4)),
            "score_ge_5": int(np.sum((amp + d) / se >= 5)),
        }
        for d in [0.10, 0.15, 0.20, 0.236, 0.25, 0.35, 0.36, *a0]
    ]
    return out, rows


def search_star(f, err, ok, noise, sid, tids):
    # Use the same reference set in all eleven pixels of each window.
    valid = window_ok(ok, 5)
    test = window_ok(ok, 25) & (noise[:, None] <= 0.125) & (valid.sum(axis=0) >= 8)
    indices = np.flatnonzero(test.any(axis=0))
    if not len(indices):
        return [], 0, 0, np.array([], dtype=int)
    refs, group = np.unique(valid[:, indices].T, axis=0, return_inverse=True)
    resid = np.zeros((len(f), len(GRID), len(X)))
    continuum = np.zeros(len(GRID))
    for k, good in enumerate(refs):
        centers = indices[group == k]
        arr = f[good][:, centers[:, None] + X]
        continuum[centers] = np.median(arr, axis=0).mean(axis=1)
        resid[np.ix_(good, centers)] = arr - leave_out(arr)
    test &= (continuum >= 0.95) & (continuum <= 1.05)
    j, i = np.where(test)
    if not len(j):
        return [], 0, 0, np.array([], dtype=int)
    y = resid[j, i]
    e = err[j[:, None], i[:, None] + X]
    # Search at half-bin intervals with the same grid in every spectrum.
    fits = [fit(y, e, shift) for shift in (0.0, 0.5)]
    scores = np.stack([a / s for a, s, _ in fits], axis=1)
    rows = []
    for epoch in np.unique(j):
        idx = np.flatnonzero(j == epoch)
        for sign in (1, -1):
            best, b = np.unravel_index(np.argmax(scores[idx] * sign), (len(idx), 2))
            q = idx[best]
            z = scores[q, b]
            if sign * z < 4:
                continue
            amp, _, chi = fits[b]
            # Is there an unrelated extreme residual 6 to 20 bins away?
            wing = i[q] + np.r_[-20:-5, 6:21]
            wing_ok = ok[:, wing].all(axis=1)
            wing_ok[epoch] = False
            if wing_ok.sum() >= 7:
                excess = (
                    f[epoch, wing] - np.median(f[wing_ok][:, wing], axis=0)
                ) / err[epoch, wing]
                n_out = int(np.sum(abs(excess) > 3.5))
            else:
                n_out = None
            rows.append(
                {
                    "source_id": str(sid),
                    "transit_id": str(tids[epoch]),
                    "center_nm": float(GRID[i[q]] + b * 0.0125),
                    "score": float(z),
                    "amplitude": float(amp[q]),
                    "noise": float(noise[epoch]),
                    "reduced_chi2": float(chi[q]),
                    "wing_outliers": n_out,
                }
            )
    return rows, int(np.unique(j).size), len(j), np.unique(j)


def field(cache):
    sky = pq.read_table(cache / "sky.parquet")
    clean = (
        (sky["combined_ccds"].to_numpy() == 3)
        & (sky["deblended_ccds"].to_numpy() == 0)
        & ~sky["is_contaminated"].to_numpy()
    )
    sky = sky.filter(clean)
    sids = sky["source_id"].to_numpy()
    err = np.asarray(sky["flux_error"].combine_chunks().values).reshape(-1, len(GRID))
    noise = np.nanmedian(err[:, 25:936], axis=1)
    star_ids = np.unique(sids[noise <= 0.125])
    take = np.isin(sids, star_ids)
    sky = sky.filter(take)
    noise = noise[take]
    sids = sids[take]
    tids = sky["transit_id"].to_numpy()
    f, err = [
        np.asarray(sky[k].combine_chunks().values).reshape(-1, len(GRID)).astype(float)
        for k in ("flux", "flux_error")
    ]
    ok = np.isfinite(f) & np.isfinite(err) & (err > 0)
    for j, r in enumerate(
        sky.select(["combined_ccds", "index", "combined_ccd_in_index"]).to_pylist()
    ):
        ok[j] &= counts(r) == 3
    rows = []
    n = stars = bins = 0
    matched_n = matched_stars = 0
    for sid in star_ids:
        w = sids == sid
        if w.sum() < 8:
            continue
        res, num, n_bins, eligible = search_star(
            f[w], err[w], ok[w], noise[w], sid, tids[w]
        )
        rows.extend(res)
        if sid != SID and num:
            n += num
            stars += 1
            bins += n_bins
            matched = w & (noise >= 0.04) & (noise <= 0.10)
            if matched.any():
                # Count only visits that had at least one testable position.
                count = int(
                    np.sum((noise[w][eligible] >= 0.04) & (noise[w][eligible] <= 0.10))
                )
                matched_n += count
                matched_stars += int(count > 0)
    events = [r for r in rows if int(r["transit_id"]) in EVENTS and r["score"] > 0]
    assert len(events) == 2
    controls = [r for r in rows if int(r["source_id"]) != SID]
    report = {
        "comparison_sources": stars,
        "comparison_visits": n,
        "tested_bin_centers": bins,
        "events": events,
    }
    for threshold in (4, 4.5, 5, min(r["score"] for r in events)):
        for sign, side in ((1, "positive"), (-1, "negative")):
            high = [r for r in controls if r["score"] * sign >= threshold]
            report[f"{side}_ge_{threshold:.3f}"] = {
                "visits": len(high),
                "good_fit": sum(r["reduced_chi2"] <= 1.5 for r in high),
                "quiet_wings_and_good_fit": sum(
                    r["wing_outliers"] in (0, 1) and r["reduced_chi2"] <= 1.5
                    for r in high
                ),
            }
    match = {"sources": matched_stars, "visits": matched_n}
    for sign, side in ((1, "positive"), (-1, "negative")):
        high = [
            r
            for r in controls
            if 0.04 <= r["noise"] <= 0.10
            and r["score"] * sign >= min(e["score"] for e in events)
            and r["reduced_chi2"] <= 1.5
            and r["wing_outliers"] in (0, 1)
        ]
        match[side] = high
    report["noise_matched"] = match
    return report, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    cache = parser.parse_args().cache
    get(cache)
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    data = {}
    for name, func in (("recurrence", recurrence), ("field", field)):
        data[name], rows = func(cache)
        with (out / f"{name}.csv").open("w", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    result = json.dumps(data, indent=2)
    (out / "followup.json").write_text(result + "\n")
    print(result)


if __name__ == "__main__":
    main()
