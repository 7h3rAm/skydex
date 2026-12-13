# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Cross-check the bounds against exact small examples and fresh random permutations."""

import csv
import math
import sys
from collections import Counter
from itertools import permutations
from pathlib import Path

import numpy as np

from reproduce import SEP, TICKS, Pair, Q, bounds, dominance, read


def tiny():
    # All 8! assignments. Use edge sets whose degrees and overlaps vary.
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (4, 5), (6, 7), (2, 5), (3, 7)]
    pairs = [Pair(0, 0, i, j) for i, j in edges]
    for slots, limits, triangle in [
        ([(0, 1), (2, 3), (4, 5), (6, 7)], [1, 3, 5, 7], False),
        ([(0, 1), (2, 3), (4, 5)], [4, 4, 4], False),
        ([(0, 1), (0, 2), (1, 2), (3, 4)], [6, 6, 6, 6], True),
    ]:
        lo, hi = bounds(8, pairs, limits, triangle)
        hits = 0
        for draw in permutations(range(8)):
            hits += any(
                tuple(sorted((draw[i], draw[j]))) in edges[:lim]
                for (i, j), lim in zip(slots, limits, strict=True)
            )
        assert lo * math.factorial(8) <= hits <= hi * math.factorial(8)
    ties = [Pair(0, 3, 0, 1), Pair(1, 3, 0, 2), Pair(1, 3, 1, 2), Pair(2, 5, 1, 3)]
    assert dominance(ties) == [1, 3, 3, 1]
    print("Exhaustive small examples and ties passed.")


def simulate(trials):
    rows, pairs = read()
    n = len(rows)
    idx = np.array(pairs)
    q2 = np.array([r["score"] ** 2 for r in rows])
    x = np.array([r["fit"] for r in rows])
    shape = np.array([r["ok"] for r in rows])
    acq = np.array([r["tid"] >> 17 for r in rows])
    gaps = abs(acq[idx[:, 0]] - acq[idx[:, 1]])
    when = np.searchsorted(np.sort(gaps), gaps, side="right")
    timed = gaps <= TICKS
    # Independent construction of the candidate set by unsorted index pairs.
    a, b = np.triu_indices(n, 1)
    keep = shape[a] & shape[b] & (abs(x[a] - x[b]) <= 2000000)
    i, j = a[keep], b[keep]
    del a, b, keep
    d = abs(x[i] - x[j])
    q = q2[i] + q2[j]
    fixed = (d * 25 <= SEP * 1e6) & (q >= (Q * 1e6) ** 2)
    # Direct comparison counts; includes ties on *both* axes.
    rank = np.array(
        [np.count_nonzero((d <= di) & (q >= qi)) for di, qi in zip(d, q, strict=True)]
    )
    assert (len(d), fixed.sum(), (rank <= fixed.sum()).sum()) == (24100, 1970, 6858)
    lookup = np.full((n, n), 10**8, dtype=np.int32)
    lookup[i, j] = lookup[j, i] = rank
    mask = np.zeros((n, n), bool)
    mask[i, j] = mask[j, i] = fixed
    rng = np.random.default_rng(3282026)
    counts = Counter()
    base = np.arange(n, dtype=np.int32)
    for k in range(0, trials, 128):
        draws = rng.permuted(np.broadcast_to(base, (min(trials - k, 128), n)), axis=1)
        a, b = draws[:, idx[:, 0]], draws[:, idx[:, 1]]
        f = mask[a, b]
        ranks = lookup[a, b]
        for label, m in [
            ("Fitted 7.411 pm, score 7.611", f),
            ("Rank within 50 pm", ranks <= fixed.sum()),
            ("Fixed with fixed time cut", f & timed),
            ("Rank within 50 pm with fixed time cut", (ranks <= fixed.sum()) & timed),
            (
                "Rank including time within 50 pm",
                ranks * when <= fixed.sum() * timed.sum(),
            ),
        ]:
            counts[label] += int(m.any(axis=1).sum())
    with Path(__file__).with_name("rates.csv").open() as f:
        expected = {
            r["selection"]: float(r["lower_pct"]) / 100 for r in csv.DictReader(f)
        }
    for label, count in counts.items():
        p = expected[label]
        se = math.sqrt(p * (1 - p) / trials)
        print(
            f"{label}: {count}/{trials} ({count / trials:.4%}), MC standard error {se:.4%}"
        )
        assert abs(count / trials - p) < 6 * se + 0.00022


if __name__ == "__main__":
    tiny()
    simulate(int(sys.argv[1]) if len(sys.argv) > 1 else 400000)
