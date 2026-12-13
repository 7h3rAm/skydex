# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "pyarrow>=18", "matplotlib>=3.9", "pillow>=10"]
# ///
"""Audit of conditional Gaia RVS pair rates. Default run uses only in-repository data."""

import argparse
import csv
import hashlib
import math
from bisect import bisect_left, bisect_right, insort
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, groupby
from math import comb
from pathlib import Path
from typing import NamedTuple

import numpy as np

from target import DATA, SID, TIDS, measure

HERE = Path(__file__).resolve().parent
HASHES = {
    "offca_events.csv": "3cd0878037933d1cbcebb68e162dc4087df41deae30df3f8b683fc225a827c17",
    "offca_ids.csv": "d8e8dac8f77c0a49d65047bd015cfaf3210259e59b3716fafb1f26f8005a946e",
    "target_window.csv": "fe82ecff9f50d7973176371d8e5f9434a42eadeb604d6bc619ae8b4c7e83e51e",
}
MICRO = 10**6  # columns printed to 6 decimals in sample units
RADIUS = 2 * MICRO  # 0.050 nm
# Exact numerical cutoffs used for the 50,000 draws in PR 1050.
SEP = 7.410990280618535  # pm
Q = 7.611135876238621
TICKS = abs((TIDS[1] >> 17) - (TIDS[0] >> 17))


class Pair(NamedTuple):
    gap: int
    q2: int
    i: int
    j: int


def read():
    for name, digest in HASHES.items():
        assert hashlib.sha256((DATA / name).read_bytes()).hexdigest() == digest
    with (DATA / "offca_events.csv").open() as f, (DATA / "offca_ids.csv").open() as g:
        rows = []
        groups = defaultdict(list)
        stars = {}
        for e, s in zip(csv.DictReader(f), csv.DictReader(g), strict=True):
            assert e["star"] == s["star"]
            source = int(s["source_id"])
            previous = stars.setdefault(e["star"], source)
            assert source != SID and previous == source
            groups[source].append(len(rows))
            rows.append(
                {
                    "tid": int(s["transit_id"]),
                    "ok": e["shape"] == "1",
                    "score": round(float(e["b0"]) * MICRO),
                    "snr": float(e["snr"]),
                    "raw": int(e["bin"]),
                    "fit": round(float(e["lsf"]) * MICRO),
                    "core": round(float(e["core"]) * MICRO),
                }
            )
    assert len(stars) == len(groups) == 5312
    assert Counter(map(len, groups.values())) == {1: 5066, 2: 246}
    assert sum(x["ok"] for x in rows) == 3095
    doubles = [
        (i, j) for indices in groups.values() for i, j in combinations(indices, 2)
    ]
    assert all(rows[i]["snr"] == rows[j]["snr"] for i, j in doubles)
    return rows, doubles


def candidate_pairs(rows, field):
    # Sort by wavelength so we need only enumerate neighbors in the 50 pm window.
    order = sorted((r[field], i) for i, r in enumerate(rows) if r["ok"])
    out = []
    for a, (x, i) in enumerate(order):
        for b in range(a + 1, len(order)):
            y, j = order[b]
            if y - x > RADIUS:
                break
            out.append(Pair(y - x, rows[i]["score"] ** 2 + rows[j]["score"] ** 2, i, j))
    return sorted(out)


def dominance(pairs):
    # Count points at least as close AND at least as strong, including all ties.
    seen = []
    result = []
    for _, block in groupby(pairs, key=lambda p: p.gap):
        group = list(block)
        for p in group:
            insort(seen, p.q2)
        result.extend(len(seen) - bisect_left(seen, p.q2) for p in group)
    return result


def fixed(pairs, pm, q):
    return [p for p in pairs if p.gap * 25 <= pm * MICRO and p.q2 >= (q * MICRO) ** 2]


def bounds(n, edges, sizes, triangle=False):
    """First two exact inclusion-exclusion terms plus an upper bound on the third.

    For disjoint slots, the eligible edge sets must be prefixes of one list.
    For one triangle (the entry's 91 doubles + 1 triple), use identical cuts.
    """
    sizes = sorted(map(int, sizes))
    m = len(sizes)
    assert m and 0 <= sizes[0] <= sizes[-1] <= len(edges) and n >= 6
    a, b, c = [comb(n - k, 2) for k in (0, 2, 4)]
    deg = np.zeros(n, dtype=np.int64)
    total = np.zeros_like(deg)
    old = seen = disjoint = second = third = 0
    for k in sizes:
        for pair in edges[old:k]:
            deg[pair.i] += 1
            deg[pair.j] += 1
        # Earlier edges form subsets. A shared edge is subtracted twice by the dot product.
        disjoint += seen * (k + 1) - int(deg @ total)
        total += deg
        third += second * k
        second += seen * k
        seen += k
        old = k
    s1 = Fraction(seen, a)
    s2 = Fraction(disjoint, a * b)
    s3_max = Fraction(third, a * b * c)
    if triangle:
        assert all(k == old for k in sizes) and m >= 3
        # Three pairs of slots share one observation. For each, replace the
        # disjoint probability by the exact ordered wedge probability.
        adjacent = int(deg @ (deg - 1))
        wedge = Fraction(adjacent, n * (n - 1) * (n - 2))
        s2 += 3 * (wedge - Fraction(old * (old - 1) - adjacent, a * b))
        # Keep the overestimate for disjoint triples, add upper bounds for
        # wedge plus separate pair and for the one all-triangle intersection.
        s3_max += 3 * (m - 3) * wedge * Fraction(old, comb(n - 3, 2)) + wedge
    lower = max(Fraction(0), s1 - s2)
    upper = min(Fraction(1), s1, s1 - s2 + s3_max)
    return lower, upper


def assess(rows, doubles):
    n = len(rows)
    m = len(doubles)
    fit = candidate_pairs(rows, "fit")
    core = candidate_pairs(rows, "core")
    ref = fixed(fit, SEP, Q)
    old = fixed(core, 4, 7.661)
    assert len(ref) == 1970 and len(old) == 1042
    # Half a printed unit at either endpoint, for both positions and scores.
    for sign in [-1, 1]:
        assert fixed(fit, SEP + sign * 25 / MICRO, Q - sign / MICRO) == ref
    ranks = dominance(fit)
    accepted = [p for p, count in zip(fit, ranks, strict=True) if count <= len(ref)]
    assert set(ref) <= set(accepted)
    dt = sorted(
        abs((rows[i]["tid"] >> 17) - (rows[j]["tid"] >> 17)) for i, j in doubles
    )
    short = bisect_right(dt, TICKS)
    print(
        f"{n} peaks, {comb(n, 2):,} possible pairings, {m} actual pairs, {short} within the target time gap"
    )
    actual = [
        p
        for p in (
            Pair(
                abs(rows[i]["fit"] - rows[j]["fit"]),
                rows[i]["score"] ** 2 + rows[j]["score"] ** 2,
                i,
                j,
            )
            for i, j in doubles
        )
        if rows[p.i]["ok"] and rows[p.j]["ok"]
    ]
    strong = [p for p in actual if p.q2 >= (Q * MICRO) ** 2]
    print(
        f"Observed pairs passing shape: {len(actual)}, also passing score: {len(strong)}, minimum gap after both: {min(p.gap for p in strong) * 25 / MICRO:.6f} pm"
    )
    assert len(actual) == 87 and min(p.gap for p in actual) > RADIUS
    assert len(strong) == 50 and min(p.gap for p in strong) == 16057969
    assert short == 21 and bisect_right(dt, 86400 / 0.0002048) == 15
    assert len(fit) == 24100 and len(accepted) == 6858
    results = []

    def row(label, edges, pair_count=m, pool=None, triangle=False):
        if pool is None:
            lo, hi = bounds(n, edges, [len(edges)] * pair_count, triangle)
            size = n
        else:
            edges = [p for p in edges if p.i in pool and p.j in pool]
            lo, hi = subset_bounds(pool, edges, pair_count)
            size = len(pool)
        results.append((label, size, pair_count, len(edges), lo, hi))

    row("Core 4 pm, score 7.661, original pair counts", old, 94, triangle=True)
    row("Core 4 pm, score 7.661", old)
    row("Fitted 7.411 pm, score 7.611, original pair counts", ref, 94, triangle=True)
    row("Fitted 7.411 pm, score 7.611", ref)
    row(
        "Same raw peak bin also required",
        [p for p in ref if rows[p.i]["raw"] == rows[p.j]["raw"]],
    )
    row("Measured five-bin core and score", fixed(core, 10.0743314414, Q))
    row(
        "Only events from stars with two peaks",
        ref,
        m,
        {i for pair in doubles for i in pair},
    )
    row(
        "Only events from stars with one peak",
        ref,
        m,
        set(range(n)) - {i for pair in doubles for i in pair},
    )
    for gap in [12.5, 25, 50]:
        row(
            f"Rank within {gap:g} pm",
            [p for p in accepted if p.gap * 25 <= gap * MICRO],
        )
    for label, allowed in [("Fixed", ref), ("Rank within 50 pm", accepted)]:
        prob = [Fraction(1), Fraction(1)]
        within = 0
        for low, high in [(8, 12), (12, 20), (20, 40), (40, math.inf)]:
            ids = {a for a, v in enumerate(rows) if low <= v["snr"] < high}
            slots = sum(i in ids for i, j in doubles)
            selected = [p for p in allowed if p.i in ids and p.j in ids]
            within += len(selected)
            for k, p in enumerate(subset_bounds(ids, selected, slots)):
                prob[k] *= 1 - p
        results.append((label + " by SNR band", n, m, within, 1 - prob[0], 1 - prob[1]))
        row(label + " with fixed time cut", allowed, short)
    # Exploratory trade-off including time. Keep the 246 actual gaps attached
    # to the star positions and permute spectral records only.
    order = sorted(zip(ranks, fit, strict=True))
    sorted_ranks, ordered = zip(*order, strict=True)
    sizes = [
        bisect_right(sorted_ranks, len(ref) * short // bisect_right(dt, t)) for t in dt
    ]
    lo, hi = bounds(n, ordered, sizes)
    results.append(("Rank including time within 50 pm", n, m, "varies", lo, hi))
    return results, fit, ranks


def subset_bounds(pool, edges, slots):
    renumber = {a: k for k, a in enumerate(sorted(pool))}
    sub = [
        p._replace(i=renumber[p.i], j=renumber[p.j])
        for p in edges
        if p.i in pool and p.j in pool
    ]
    return bounds(len(pool), sub, [len(sub)] * slots)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--parquet",
        type=Path,
        help="also verify the full target spectra in the original ESA file",
    )
    p.add_argument(
        "--write", action="store_true", help="regenerate the rate table and plot"
    )
    args = p.parse_args()
    rows, doubles = read()
    hits = measure(args.parquet)
    for x in hits:
        print(x)
    d = abs(hits[0]["fit_nm"] - hits[1]["fit_nm"]) * 1000
    q = math.hypot(*(h["score"] for h in hits))
    assert abs(d - SEP) < 0.001 and abs(q - Q) < 1e-8
    results, fit, ranks = assess(rows, doubles)
    assert fixed(fit, d, q) == fixed(fit, SEP, Q)
    table = [
        [
            "selection",
            "pool",
            "pairs",
            "eligible_combinations",
            "lower_pct",
            "upper_pct",
        ]
    ]
    for label, pool, pairs, k, lo, hi in results:
        low = math.floor(lo * 10**8) / 10**6
        high = math.ceil(hi * 10**8) / 10**6
        print(f"{label:52s} {k!s:>8s}  {low:.6f} to {high:.6f}%")
        table.append(
            [label, str(pool), str(pairs), str(k), f"{low:.6f}", f"{high:.6f}"]
        )
    path = HERE / "rates.csv"
    if args.write:
        with path.open("w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(table)
        from figure import draw

        draw(fit, ranks)
    else:
        with path.open() as f:
            assert table == list(csv.reader(f))
        print("All table entries reproduced.")


if __name__ == "__main__":
    main()
