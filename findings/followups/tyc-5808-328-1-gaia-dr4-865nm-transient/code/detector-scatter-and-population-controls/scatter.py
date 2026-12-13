"""Same decomposition as the DR3 and DR4 control note, applied to other stars."""

import numpy as np
from archive import counts

X = np.arange(961)
WAVE = 846 + 0.025 * X
HALF = 2
C = 299792.458


def resample(f, rv, method):
    """Sample barycentric epoch flux on the mean spectrum's rest-frame grid."""
    pos = (WAVE[None, :] * (1 + rv[:, None] / C) - 846) / 0.025

    def at(j):
        return np.where(
            (j >= 0) & (j < len(X)),
            np.take_along_axis(f, j.clip(0, 960), axis=1),
            np.nan,
        )

    if method == "nearest":
        return at(np.rint(pos).astype(int))
    k = np.floor(pos).astype(int)
    t = pos - k
    if method == "linear":
        return (1 - t) * at(k) + t * at(k + 1)
    if method == "cubic":
        return (
            -t * (t - 1) * (t - 2) * at(k - 1) / 6
            + (t + 1) * (t - 1) * (t - 2) * at(k) / 2
            - (t + 1) * t * (t - 2) * at(k + 1) / 2
            + (t + 1) * t * (t - 1) * at(k + 2) / 6
        )
    raise ValueError(method)


def window(v, half=HALF):
    return np.convolve(v, np.ones(2 * half + 1), mode="same")


def decompose(table, mean, velocities, method="linear"):
    n = table["combined_ccds"].to_numpy()
    rv = np.array([velocities.get(i, np.nan) for i in table["transit_id"].to_pylist()])
    if (
        mean["combination_method"] != 1
        or mean["combined_transits"] != len(n)
        or mean["combined_ccds"] != sum(n)
        or not np.all(np.isfinite(rv))
    ):
        return None
    f = np.asarray(table["flux"].to_pylist())
    mf, me = (np.asarray(mean[k]) for k in ("flux", "flux_error"))
    N = counts(mean)
    aligned = resample(f, rv, method)
    valid = (
        (N == n.sum())
        & np.isfinite(aligned).all(0)
        & np.isfinite(mf)
        & np.isfinite(me)
        & (mf > 0)
        & (X >= 25)
        & (X <= 935)
    )
    if valid.sum() < 10:
        return None
    # The published products were median-normalized separately.
    # Apply one global scale correction, not a wavelength-dependent fit.
    scale = np.median(np.average(aligned[:, valid], weights=n, axis=0) / mf[valid])
    aligned /= scale
    mu = np.average(aligned, axis=0, weights=n)
    between = np.sum(n[:, None] * (aligned - mu) ** 2, axis=0)
    total = (N * me) ** 2
    residual = total - between
    return {
        "flux": aligned,
        "counts": n,
        "coverage": N,
        "mean": mf,
        "error": me,
        "estimate": mu,
        "total": total,
        "between": between,
        "residual": residual,
        "valid": valid,
        "scale": scale,
        "rv": rv,
    }
