#!/usr/bin/env python3
"""Independent TESS check of a ZTF eclipse ephemeris, with alias and random-ephemeris controls.

usage: python3 tess_check.py <star A|B> <cache dir> [--raw]

Downloads 15x15 FFI cutouts for sectors 14, 15, 41, 55 and 82 from MAST TESScut into one
folder per star under <cache dir> (FITS stay out of the repo), builds a 3x3-pixel light curve
with a 20th-percentile background from pixels > 5 px out, bins to 1 h and divides by a 3-d
running median.
Edge mask (added after inspecting the first run, disclosed): bins within 0.3 d of a segment edge and
segments shorter than 1.5 d are dropped, because comparison stars swing by 8-10 sigma there. --raw
disables it.
1. Blind dip scan: runs of bins below 1 - 5 robust sigma, each labelled on/off the ZTF ephemeris.
2. Window test: depth SNR in every predicted primary and secondary window (hit = SNR > 5) for the
   ZTF ephemeris, for 2P, P/2 and P+1%, and for 2000 random ephemerides (P 5-40 d, any t0).
Needs numpy, scipy and astropy.
"""

import glob
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter

STARS = {  # ra, dec, P (d), t0 (MJD, primary), secondary phase, window half-width (d)
    "A": (310.598069, 29.790129, 35.36928, 59074.59803, 0.750, 0.3),
    "B": (310.543763, 29.243603, 17.837786, 59050.36211, 0.708, 0.15),
}
SECTORS = (14, 15, 41, 55, 82)
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"


def cutouts(ra: float, dec: float, cache: Path) -> list[str]:
    cache.mkdir(parents=True, exist_ok=True)
    for s in SECTORS:
        if glob.glob(f"{cache}/tess-s{s:04d}-*.fits"):
            continue
        url = f"{TESSCUT}?ra={ra}&dec={dec}&y=15&x=15&sector={s}"
        with urllib.request.urlopen(url, timeout=600) as r:
            zipfile.ZipFile(io.BytesIO(r.read())).extractall(cache)
    return sorted(glob.glob(f"{cache}/tess-s*.fits"))


def light_curve(files: list[str], raw: bool) -> tuple[np.ndarray, np.ndarray]:
    T, F = [], []
    for f in files:
        with fits.open(f) as h:
            tab = h[1].data
        t, flux, q = tab["TIME"], tab["FLUX"], tab["QUALITY"]
        ok = (q == 0) & np.isfinite(t) & np.all(np.isfinite(flux), axis=(1, 2))
        t, flux = t[ok], flux[ok]
        ny, nx = flux.shape[1:]
        yy, xx = np.mgrid[:ny, :nx]
        ring = np.hypot(yy - ny // 2, xx - nx // 2) > 5
        sub = flux - np.percentile(flux[:, ring], 20, axis=1)[:, None, None]
        lc = sub[:, (abs(yy - ny // 2) <= 1) & (abs(xx - nx // 2) <= 1)].sum(axis=1)
        idx = np.digitize(t, np.arange(t.min(), t.max() + 1 / 24, 1 / 24))
        bt = np.array([t[idx == i].mean() for i in np.unique(idx)])
        bf = np.array([np.median(lc[idx == i]) for i in np.unique(idx)])
        cad = np.median(np.diff(bt))
        trend = median_filter(bf, size=max(5, int(3 / max(cad, 1 / 24)) | 1), mode="nearest")
        keep = np.ones(len(bt), bool)
        gap = np.where(np.diff(bt) > 0.5)[0]
        for a, b in zip(np.r_[0, gap + 1], np.r_[gap, len(bt) - 1], strict=True):
            if bt[b] - bt[a] < 1.5:
                keep[a : b + 1] = False
            keep[a : b + 1] &= (bt[a : b + 1] - bt[a] > 0.3) & (bt[b] - bt[a : b + 1] > 0.3)
        if raw:
            keep[:] = True
        T.append(bt[keep])
        F.append((bf / trend)[keep])
    return np.concatenate(T), np.concatenate(F)


def main() -> None:
    star, cache = sys.argv[1], Path(sys.argv[2]) / sys.argv[1].lower()  # one folder per star
    ra, dec, P, t0, sph, hw = STARS[star]
    t, f = light_curve(cutouts(ra, dec, cache), "--raw" in sys.argv)
    t0b = t0 - 56999.5  # MJD -> BTJD
    sig = 1.4826 * np.median(np.abs(f - np.median(f)))
    low = f < 1 - 5 * sig
    events, i = [], 0
    while i < len(t):
        if not low[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(t) and low[j + 1] and t[j + 1] - t[j] < 0.2:
            j += 1
        k = i + np.argmin(f[i : j + 1])
        ph = ((t[k] - t0b) / P) % 1
        on = (
            "primary"
            if min(ph, 1 - ph) * P < 2 * hw
            else "secondary"
            if abs(ph - sph) * P < 2 * hw
            else "OFF"
        )
        events.append({"btjd": round(float(t[k]), 3), "depth": round(1 - float(f[k]), 4), "on": on})
        i = j + 1

    def windows(per: float, tz: float, phases: tuple) -> tuple[int, int]:
        hits = n = 0
        for p0 in phases:
            for k in np.arange(
                np.ceil((t.min() - tz) / per - p0) - 1, np.floor((t.max() - tz) / per - p0) + 2
            ):
                w = np.abs(t - (tz + (k + p0) * per)) < hw
                if w.sum() >= 3:
                    n += 1
                    hits += (1 - f[w].mean()) / (sig / np.sqrt(w.sum())) > 5
        return int(hits), int(n)

    rng = np.random.default_rng(7)
    rand = [windows(rng.uniform(5, 40), rng.uniform(0, 40) + t0b, (0.0,)) for _ in range(2000)]
    print(
        json.dumps(
            {
                "star": star,
                "edge_mask": "--raw" not in sys.argv,
                "sigma_1h": round(float(sig), 5),
                "events": events,
                "n_off": sum(e["on"] == "OFF" for e in events),
                "ztf_ephemeris_hits_windows": windows(P, t0b, (0.0, sph)),
                "aliases": {
                    "2P": windows(2 * P, t0b, (0.0, sph / 2)),
                    "P/2": windows(P / 2, t0b, (0.0,)),
                    "P+1%": windows(P * 1.01, t0b, (0.0, sph)),
                },
                "random_all_windows_hit": sum(1 for h, n in rand if n >= 3 and h == n),
                "random_n": len(rand),
            }
        )
    )


if __name__ == "__main__":
    main()
