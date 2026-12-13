"""Controlled signal additions to measure an interpolation effect, not a full detector simulator."""

import numpy as np


def test_alignment(d, target, refs, resample, method, wave, events):
    # Place a smooth line in both event visits at otherwise unrelated wavelengths.
    # The same signal is added on each CCD of a given visit. Assess how much
    # scatter is left from reconstructing that line with a second interpolation.
    id_list = target["transit_id"].to_pylist()
    idx = [id_list.index(ev) for ev in events]
    rv = d["rv"][idx]
    n = d["counts"]
    assert np.all(n[idx] == 3)
    width = 0.025 * 1.27
    a = np.array([0.236, 0.360])[:, None]
    grid = wave[None, :] / (1 + rv[:, None] / 299792.458)

    def between(q):
        return np.sum((q - np.average(q, axis=0, weights=n)) ** 2 * n[:, None])

    added = []
    for i in np.flatnonzero(refs):
        bins = slice(i - 2, i + 3)
        center = wave[i] + 0.007
        rest = a * np.exp(-0.5 * ((wave[bins] - center) / width) ** 2)
        bary = a * np.exp(-0.5 * ((grid - center) / width) ** 2)
        approx = resample(bary, rv, method)[:, bins]
        exact = d["flux"][:, bins].copy()
        reconstructed = exact.copy()
        exact[idx] += rest
        reconstructed[idx] += approx
        added.append(between(exact) - between(reconstructed))
    return {
        "windows": len(added),
        "median_artificial_excess": float(np.median(added)),
        "maximum_artificial_excess": float(max(added)),
    }
