"""Search for TYC-like excursions in three frames and blind to wavelength."""

import csv
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
from population_data import AREAS, D, prepare_vel
from scipy.ndimage import correlate1d, minimum_filter1d, uniform_filter1d

C = 299792.458
GRID = 846 + np.arange(961) * 0.025
OFFSETS = np.arange(-20, 21) * 0.125
FRAMES = ["stellar", "barycentric", "spacecraft"]
PROFILE = np.exp(-0.5 * (np.arange(-5, 6) / 1.27) ** 2)


def residual(f, good):
    # Exact median of the other usable measurements at each wavelength.
    counts = good.sum(0)
    ordered = np.sort(np.where(good, f, np.inf), axis=0)
    ii = np.arange(f.shape[1])

    def at(k):
        x = ordered[k, ii]
        return np.where(f <= x, ordered[k + 1, ii], x)

    n = counts.clip(2)
    ref = (at((n - 2) // 2) + at((n - 1) // 2)) * 0.5
    mid = (ordered[(n - 1) // 2, ii] + ordered[n // 2, ii]) * 0.5
    return (
        np.where(good & (counts >= 8), f - ref, 0.0),
        np.where(counts >= 8, mid, 0.0),
        counts,
    )


def local_fit(res, err, j, position):
    idx = np.rint(position).astype(int)
    pixels = idx[:, None] + np.arange(-5, 6)
    y = res[j[:, None], pixels]
    w = err[j[:, None], pixels] ** -2
    profile = np.exp(-0.5 * ((pixels - position[:, None]) / 1.27) ** 2)
    g = profile - (np.sum(w * profile, axis=1) / w.sum(1))[:, None]
    denom = np.sum(w * g * g, axis=1)
    amp = np.sum(w * g * y, axis=1) / denom
    r = y - profile * amp[:, None]
    r -= (np.sum(w * r, axis=1) / w.sum(1))[:, None]
    return amp * np.sqrt(denom), amp, np.sum(w * r * r, axis=1) / 9


def blind(res, err, good, valid):
    w = np.where(good, 1 / np.where(good, err, 1) ** 2, 0)

    def conv(v, p):
        return correlate1d(v, p, axis=-1)

    sw = uniform_filter1d(w, 11, axis=-1) * 11
    wg = conv(w, PROFILE)
    gw = wg / np.maximum(sw, 1.0)
    num = conv(w * res, PROFILE) - gw * uniform_filter1d(w * res, 11, axis=-1) * 11
    d = conv(w, PROFILE**2) - gw * wg
    z = np.where(valid, num / np.sqrt(np.maximum(d, 1.0e-10)), 0.0)
    # Keep the strongest peak of each sign per visit. Refine on a 0.05-bin grid.
    hits = []
    for sign in (1, -1):
        center = np.argmax(sign * z, axis=1)
        rows = np.flatnonzero(sign * z[np.arange(len(z)), center] >= 3.6)
        if not len(rows):
            continue
        pos = center[rows, None] + np.linspace(-0.5, 0.5, 21)
        # Keep one fixed 11-bin window while refining.
        pos[:, 0] += 0.00001
        pos[:, -1] -= 0.00001
        score, amp, chi = local_fit(res, err, np.repeat(rows, 21), pos.ravel())
        q = 21 * np.arange(len(rows)) + (sign * score).reshape(-1, 21).argmax(1)
        for k, b in zip(rows, q):
            if sign * score[b] < 4:
                continue
            wing = center[k] + np.r_[-20:-5, 6:21]
            out = int((abs(res[k, wing] / err[k, wing]) > 3.5).sum())
            hits.append(
                (k, 846 + 0.025 * pos.ravel()[b], score[b], amp[b], chi[b], out)
            )
    return hits


def velocities(area, files):
    ids = np.unique(np.concatenate([np.load(p)["source"] for p in files]))
    vel = {}
    p = prepare_vel(area)
    for b in pq.ParquetFile(p).iter_batches(
        batch_size=250000,
        columns=[
            "source_id",
            "transit_id",
            "radial_velocity",
            "rad_vel_bary_corr",
            "grvs_mag",
        ],
    ):
        keep = pc.is_in(b["source_id"], value_set=pa.array(ids))
        sub = b.filter(keep)
        for s, t, r, c, m in zip(
            *(v.to_numpy(zero_copy_only=False) for v in sub.columns)
        ):
            vel[(s, t)] = (r, c, m)
    return vel


def region(area):
    files = [D / f"{area}_001_{i:03}.npz" for i in AREAS[area]]
    if any(not p.exists() for p in files):
        raise FileNotFoundError(area)
    dest = D / (area + "-unique.npz")
    if dest.exists() and (D / (area + "-unique.csv")).exists():
        return
    vel = velocities(area, files)
    waves = []
    events = []
    meta = []
    seen = set()
    for path in files:
        dat = dict(np.load(path))
        first = path.stem == "B313_001_005"
        sources = dat["source"]
        assert not seen.intersection(set(sources))
        seen.update(sources)
        mask = np.unpackbits(dat["mask"], axis=1, count=961).astype(bool)
        assert (np.diff(sources) >= 0).all()
        for block in np.split(
            np.arange(len(sources)), np.flatnonzero(np.diff(sources)) + 1
        ):
            if len(block) < 8:
                continue
            # Different transit identifiers can represent precisely the same epoch.
            order = block[np.argsort(dat["transit"][block])]
            block = order[np.unique(dat["time"][order], return_index=True)[1]]
            if len(block) < 8:
                continue
            sid = sources[block[0]]
            ids = dat["transit"][block]
            aux = np.array([vel.get((sid, t), (np.nan,) * 3) for t in ids])
            if np.isfinite(aux[:, 0]).sum() < 3:
                continue
            rv = np.nanmedian(aux[:, 0])
            if abs(rv) > 700:
                continue
            correction = aux[:, 1]
            use = (
                np.isfinite(correction)
                & np.isfinite(aux[:, 2])
                & (aux[:, 2] >= 7.25)
                & (dat["noise"][block] <= 0.125)
                & (dat["noise"][block] >= 0.015)
            )
            if use.sum() < 8:
                continue
            good = mask[block]
            f = dat["flux"][block].astype(float)
            err = dat["err"][block].astype(float)
            res, ref, n = residual(f, good)
            cont = uniform_filter1d(ref, 11)
            valid = (
                (minimum_filter1d(good.astype("u1"), 51, axis=-1, mode="constant") == 1)
                & (minimum_filter1d(n, 11) >= 8)
                & (cont >= 0.95)
                & (cont <= 1.05)
                & use[:, None]
            )
            if valid.any(1).sum() < 8:
                continue
            centers = np.stack(
                [
                    (865.680 + OFFSETS)
                    * (1 + rv / C)
                    * np.ones_like(correction[:, None]),
                    (865.590 + OFFSETS) * np.ones_like(correction[:, None]),
                    (865.660 + OFFSETS) * (1 + correction[:, None] / C),
                ],
                axis=1,
            )
            px = (centers - 846) / 0.025
            idx = np.rint(np.nan_to_num(px)).astype(int).clip(0, 960)
            ok = valid[np.arange(len(f))[:, None, None], idx]
            j, u, v = np.where(ok)
            z, a, chi = local_fit(res, err, j, px[j, u, v])
            score = np.full((*idx.shape, 3), np.nan, dtype=np.float32)
            score[j, u, v] = np.column_stack([z, a, chi])
            use = valid.any(1)
            waves.append(score[use])
            for k in np.where(use)[0]:
                meta.append(
                    (
                        sid,
                        ids[k],
                        rv,
                        correction[k],
                        dat["noise"][block[k]],
                        first,
                        dat["time"][block[k]],
                        valid[k].sum(),
                    )
                )
            for k, w, z, a, h, o in blind(res, err, good, valid):
                events.append(
                    (
                        sid,
                        ids[k],
                        w,
                        z,
                        a,
                        h,
                        o,
                        dat["noise"][block[k]],
                        first,
                        dat["time"][block[k]],
                        rv,
                        correction[k],
                    )
                )
    if not meta:
        raise ValueError(area)
    meta = np.array(
        meta,
        dtype=[
            ("sid", "i8"),
            ("tid", "i8"),
            ("rv", "f8"),
            ("bc", "f8"),
            ("noise", "f8"),
            ("original", "?"),
            ("day", "f8"),
            ("windows", "i4"),
        ],
    )
    np.savez(dest, meta=meta, score=np.concatenate(waves))
    with (D / (area + "-unique.csv")).open("w") as fp:
        w = csv.writer(fp)
        w.writerow(
            [
                "source",
                "transit_id",
                "bary_nm",
                "score",
                "amp",
                "chi",
                "out",
                "noise",
                "original",
                "day",
                "rv",
                "bc",
            ]
        )
        w.writerows(events)
    print(area, len(np.unique(meta["sid"])), len(meta), len(events), flush=True)


if __name__ == "__main__":
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(region, AREAS))
