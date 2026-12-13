"""Measure frame-specific frequencies and recovery for ordered pairs of visits."""

import csv
import json

import numpy as np
from archive import EVENTS, SID
from population import FRAMES, OFFSETS
from population_data import AREAS, OUT, D


def save(path, rows):
    with (OUT / path).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def records():
    scores = []
    metadata = []
    peaks = []
    for area in AREAS:
        dat = np.load(D / (area + "-unique.npz"))
        scores.append(dat["score"])
        metadata.append(dat["meta"])
        with (D / (area + "-unique.csv")).open() as f:
            peaks.extend(csv.DictReader(f))
    return np.concatenate(metadata), np.concatenate(scores), peaks


def frame_scan(m, s, w):
    rows = []
    strong = []
    info = {}
    for j, frame in enumerate(FRAMES):
        rates = []
        for k, d in enumerate(OFFSETS):
            z = s[:, j, k, 0]
            elig = w & np.isfinite(z)
            zz = z[elig]
            sid = m["sid"][elig]

            def pairs(th, sid=sid, zz=zz):
                return int(np.sum(np.unique(sid[zz >= th], return_counts=True)[1] > 1))

            row = {
                "frame": frame,
                "offset_nm": d,
                "visits": len(zz),
                "stars": len(np.unique(sid)),
                "positive_3": int(sum(zz >= 3)),
                "positive_4": int(sum(zz >= 4)),
                "negative_4": int(sum(zz <= -4)),
                "positive_5": int(sum(zz >= 5)),
                "repeat_3": pairs(3),
                "repeat_4": pairs(4),
                "max": float(max(zz)),
            }
            rates.append(row["positive_4"] / len(zz))
            rows.append(row)
            if k != 20:
                continue
            base = row
            for ix in np.flatnonzero(
                (elig | np.isin(m["tid"], EVENTS)) & (abs(z) >= 3.5)
            ):
                r = m[ix]
                strong.append(
                    {
                        "frame": frame,
                        "source": str(r["sid"]),
                        "transit": str(r["tid"]),
                        "rv": float(r["rv"]),
                        "bary_corr": float(r["bc"]),
                        "score": float(z[ix]),
                        "amplitude": float(s[ix, j, k, 1]),
                        "chi2": float(s[ix, j, k, 2]),
                        "noise": float(r["noise"]),
                        "is_target": bool(r["sid"] == SID),
                    }
                )
        rates = np.array(rates)
        ctrl = np.delete(rates, 20)
        info[frame] = {
            **base,
            "controls_ge": int(sum(ctrl >= rates[20])),
            "controls_median_per_100k": float(1e5 * np.median(ctrl)),
            "target_per_100k": float(1e5 * rates[20]),
        }
    return info, rows, strong


def recovery(m, s):
    sides = []
    out = []
    for j, frame in enumerate(FRAMES):
        score, amp, _ = s[:, j, 20].T.astype(float)
        test = np.isfinite(score) & ~m["original"] & (amp != 0)
        sid = m["sid"][test]
        ids, ix, k = np.unique(sid, return_inverse=True, return_counts=True)
        assert np.all(m["sid"][test] == ids[ix])
        weight = score[test] / amp[test]
        assert (weight > 0).all()

        def count(a, ix=ix, ids=ids):
            return np.bincount(ix, weights=a, minlength=len(ids))

        for a, b in [(0.10, 0.10), (0.236, 0.36), (0.25, 0.35), (0.35, 0.35)]:
            for cut in (4, 5):
                ok1 = score[test] + a * weight >= cut
                ok2 = score[test] + b * weight >= cut
                # Ordered distinct visits with no change to masks or reference spectra.
                good = count(ok1) * count(ok2) - count(ok1 & ok2)
                denom = k * (k - 1)
                elig = k >= 2
                sides.append(
                    {
                        "frame": frame,
                        "first": a,
                        "second": b,
                        "score": cut,
                        "stars": elig.sum(),
                        "first_recovered": ok1.mean(),
                        "second_recovered": ok2.mean(),
                        "paired_star_mean": np.mean(good[elig] / denom[elig]),
                        "paired_visit_weighted": good.sum() / denom.sum(),
                    }
                )
        for sid in (6839776379983847808, 2099261267029013504, SID):
            idx = np.flatnonzero((m["sid"] == sid) & np.isfinite(score))
            idx = idx[np.argsort(-score[idx])]
            out.append(
                {
                    "frame": frame,
                    "source": str(sid),
                    "usable": len(idx),
                    "best": score[idx[0]],
                    "next": score[idx[1]],
                    "third": score[idx[2]],
                    "best_transit": str(m["tid"][idx[0]]),
                    "row": (m["tid"][idx[0]] >> 12) & 7,
                }
            )
    save("pair_recovery.csv", sides)
    save("other_leads.csv", out)


def main():
    m, s, peaks = records()
    w = ~m["original"]
    assert not np.any(m["sid"][w] == SID)
    assert len(np.unique(m[["sid", "day"]])) == len(m)
    result, rows, strong = frame_scan(m, s, w)
    save("frames_population.csv", rows)
    save("strong.csv", strong)
    recovery(m, s)
    files = [
        f"{k}_001_{n:03}" for k, v in AREAS.items() for n in v if (k, n) != ("B313", 5)
    ]
    raw = sum(int(np.load(D / (stem + ".npz"))["coverage"][2]) for stem in files)
    out = {
        "new_files": len(files),
        "raw_visits": raw,
        "other_visits": int(w.sum()),
        "other_stars": len(np.unique(m["sid"][w])),
        "frames": result,
    }
    (OUT / "population.json").write_text(json.dumps(out, indent=2) + "\n")
    selected = [
        r
        for r in peaks
        if abs(float(r["score"])) >= 4.5
        and float(r["chi"]) <= 1.5
        and int(r["out"]) <= 1
    ]
    save(D / "peaks.csv", selected)


if __name__ == "__main__":
    main()
