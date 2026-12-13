"""Look for a feature shared by targets that crossed Gaia at about the same time."""

import numpy as np

from archive import EVENTS, SID, counts


def scan(sky):
    # AF1 acquisition times per DR4 transit_id definition. Same field of view.
    ids = sky["transit_id"].to_numpy()
    sids = sky["source_id"].to_numpy()
    ok = (
        (sky["combined_ccds"].to_numpy() == 3)
        & (sky["deblended_ccds"].to_numpy() == 0)
        & ~sky["is_contaminated"].to_numpy()
    )

    def near(v, ev):
        return (np.abs((v >> 17) - (ev >> 17)) * 0.0002048 <= 180) & (
            ((v >> 15) & 3) == ((ev >> 15) & 3)
        )

    near_ids = np.unique(sids[ok & (near(ids, EVENTS[0]) | near(ids, EVENTS[1]))])
    keep = ok & np.isin(sids, near_ids)
    cut = sky.filter(keep)
    part = cut["source_id"].to_numpy()
    bins = np.arange(778, 789)
    flux, sigma = [
        np.asarray(cut[k].combine_chunks().values).reshape(-1, 961)[:, bins]
        for k in ["flux", "flux_error"]
    ]
    ns = np.array(
        [
            counts(r)[bins]
            for r in cut.select(
                ["combined_ccds", "index", "combined_ccd_in_index"]
            ).to_pylist()
        ]
    )
    good = np.all(
        (ns == 3) & np.isfinite(flux) & np.isfinite(sigma) & (sigma > 0), axis=1
    )
    # Use the reported Gaussian center, fit an intercept and amplitude.
    # A relative score only. Adjacent bins are correlated and the template has noise.
    profile = np.exp(-0.5 * ((846 + bins * 0.025 - 865.590) / (0.025 * 1.27)) ** 2)
    tids = cut["transit_id"].to_numpy()
    rows = []
    for ev in EVENTS:
        for j in np.flatnonzero(good & near(tids, ev)):
            other = (part == part[j]) & good
            other[j] = False
            if other.sum() < 7:
                continue
            y = flux[j] - np.median(flux[other], axis=0)
            wt = 1.0 / sigma[j].astype(float) ** 2
            g = profile - np.average(profile, weights=wt)
            score = np.sum(wt * g * y) / np.sqrt(np.sum(g * g * wt))
            rows.append(
                {
                    "event": str(ev),
                    "source_id": str(part[j]),
                    "transit_id": str(tids[j]),
                    "same_row": bool(((tids[j] >> 12) & 7) == ((ev >> 12) & 7)),
                    "delta_seconds": float(((tids[j] >> 17) - (ev >> 17)) * 0.0002048),
                    "score": float(score),
                    "reference_visits": int(other.sum()),
                }
            )
    summary = []
    for ev in EVENTS:
        (target,) = [r for r in rows if r["transit_id"] == str(ev)]
        subset = [
            r for r in rows if r["event"] == str(ev) and r["source_id"] != str(SID)
        ]
        scores = np.array([r["score"] for r in subset])
        summary.append(
            {
                "event": str(ev),
                "score": target["score"],
                "control_visits": len(subset),
                "control_sources": len({r["source_id"] for r in subset}),
                "same_row": sum(r["same_row"] for r in subset),
                "control_median": float(np.median(scores)),
                "control_max": float(max(scores)),
                "at_least_as_high": int(np.sum(scores >= target["score"])),
            }
        )
    return summary, rows
