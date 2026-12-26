#!/usr/bin/env python3
"""Difference images from TESScut: where the light goes in each eclipse.

Usage: pixels.py DATA_DIR. Reads stars.json, results.json and coords.json; writes pixels.json.
"""

import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

HERE = Path(__file__).resolve().parent
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"


def cutout(tic: int, sector: int, ra: float, dec: float, data: Path) -> Path:
    path = data / f"cut-{tic}-{sector}.fits"
    if not path.exists():
        url = f"{TESSCUT}?ra={ra}&dec={dec}&y=11&x=11&sector={sector}"
        with urllib.request.urlopen(url, timeout=600) as resp:
            with zipfile.ZipFile(io.BytesIO(resp.read())) as z:
                path.write_bytes(z.read(z.namelist()[0]))
    return path


def centroid(img: np.ndarray, x0: float, y0: float) -> tuple[float, float]:
    """Flux centroid of the 3x3 pixels around the pixel nearest (x0, y0)."""
    yy, xx = np.mgrid[0:11, 0:11]
    near = (abs(yy - round(y0)) <= 1) & (abs(xx - round(x0)) <= 1)
    w = np.where(near, np.clip(img, 0, None), 0)
    return float((w * xx).sum() / w.sum()), float((w * yy).sum() / w.sum())


def difference(path: Path, ra: float, dec: float, per: float, mid: float, width: float) -> dict:
    """Out-of-eclipse minus in-eclipse image, built for each eclipse from the frames next to it."""
    with fits.open(path) as hdul:
        d = hdul[1].data
        t, cube = d["TIME"].astype(float), d["FLUX"].astype(float)
        good = (d["QUALITY"] == 0) & np.isfinite(t)
        x, y = (float(v) for v in WCS(hdul[2].header).all_world2pix(ra, dec, 0))
    # The sky background changes from frame to frame: remove it from each frame first.
    cube = cube - np.nanpercentile(cube, 20, axis=(1, 2), keepdims=True)
    cyc = np.round((t - mid) / per)
    dt = np.abs(t - mid - cyc * per)
    yy, xx = np.mgrid[0:11, 0:11]
    ap = (abs(yy - round(y)) <= 1) & (abs(xx - round(x)) <= 1)
    diffs, refs, frames, offsets = [], [], [], []
    for c in np.unique(cyc[good & (dt < 0.25 * width)]):
        core = good & (cyc == c) & (dt < 0.25 * width)
        side = good & (cyc == c) & (dt > 0.8 * width) & (dt < 2.5 * width)
        if core.sum() < 3 or side.sum() < 8:
            continue
        ref = np.nanmedian(cube[side], axis=0)
        diff = ref - np.nanmedian(cube[core], axis=0)
        diffs.append(diff)
        refs.append(ref)
        frames.append(int(core.sum()))
        (ax, ay), (bx, by) = centroid(diff, x, y), centroid(ref, x, y)
        offsets.append(float(np.hypot(ax - bx, ay - by)))
    diff = np.average(diffs, axis=0, weights=frames)
    ref = np.average(refs, axis=0, weights=frames)
    (ax, ay), (bx, by) = centroid(diff, x, y), centroid(ref, x, y)
    peak = np.unravel_index(np.nanargmax(diff), diff.shape)
    return {
        "eclipses": len(diffs),
        "frames_in_eclipse": int(sum(frames)),
        "net_flux_target": round(float(np.nansum(diff[ap]))),
        "depth_3x3_on_target": round(float(diff[ap].sum() / ref[ap].sum()), 4),
        "difference_peak_on_target_pixel": bool(peak == (round(y), round(x))),
        "difference_minus_direct_centroid_px": round(float(np.hypot(ax - bx, ay - by)), 2),
        "offset_each_eclipse_px": [round(v, 2) for v in offsets],
    }


def main(data: Path) -> None:
    coords = json.loads((HERE / "coords.json").read_text())
    res = {r["tic"]: r for r in json.loads((HERE / "results.json").read_text())}
    out = []
    for star in json.loads((HERE / "stars.json").read_text()):
        tic, r = star["tic"], res[star["tic"]]
        ra, dec = coords[str(tic)]
        for sector in star.get("pixel_sectors", star["sectors"]):
            path = cutout(tic, sector, ra, dec, data)
            mids = (r["t_first_btjd"], r["t_first_btjd"] + r["second_phase"] * r["period_d"])
            for label, mid, hours in zip(("first", "second"), mids, r["durations_h"], strict=True):
                row = {"tic": tic, "sector": sector, "eclipse": label}
                row |= difference(path, ra, dec, r["period_d"], mid, hours / 24)
                print(json.dumps(row), flush=True)
                out.append(row)
    (HERE / "pixels.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
