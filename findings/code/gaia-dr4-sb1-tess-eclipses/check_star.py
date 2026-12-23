"""Three checks on the claimed star that use no Gaia orbit value.

  python3 check_star.py --cache DIR [--catalog out/catalog.csv] [--out check_star.json]
1. Period search (box least squares, 0.5 to 30 d) on the TESS QLP light curve.
2. Difference image per sector: where the flux is lost during the primary eclipse.
3. Gaia DR3 sources within 45 arcsec and bright ones (G<13) within 60 arcsec;
   DR4 G and RUWE for the star and every DR3 source in the 45 arcsec list.
Needs numpy and astropy. Run from the folder that holds sb1_eclipses.py.
"""

import argparse
import csv
import io
import json
import zipfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.timeseries import BoxLeastSquares
from astropy.wcs import WCS
from sb1_eclipses import get, light_curve, tap

TIC, RA, DEC, GAIA = 48755017, 100.433682, -20.227350, 2927196619424959744
CUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"


def search(t, f):
    """Best BLS period: a coarse grid, then a fine grid around the peak."""
    bls = BoxLeastSquares(t, f)
    durations = [0.05, 0.1, 0.2]
    freq = np.arange(1 / 30, 1 / 0.5, 2e-5)
    p = bls.power(1 / freq, durations, objective="snr")
    best = p.period[np.argmax(p.power)]
    fine = np.linspace(best * 0.999, best * 1.001, 2001)
    p = bls.power(fine, durations, objective="snr")
    i = np.argmax(p.power)
    return float(p.period[i]), float(p.transit_time[i]), float(p.duration[i])


def centroid(sector, period, t0, duration, cache):
    """Offset (pixels, arcsec) of the difference-image centroid from the star."""
    path = cache / f"cut_{TIC}_{sector}.fits"
    if not path.exists():
        blob = get(f"{CUT}?ra={RA}&dec={DEC}&y=15&x=15&sector={sector}", timeout=600)
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            path.write_bytes(z.read(z.namelist()[0]))
    with fits.open(path) as h:
        d = h[1].data
        flux = d["FLUX"].astype(float)
        t = d["TIME"].astype(float)
        ok = (d["QUALITY"] == 0) & np.isfinite(t) & np.isfinite(flux).all(axis=(1, 2))
        x, y = WCS(h[2].header).all_world2pix(RA, DEC, 0)
    t, flux = t[ok], flux[ok]
    dt = (t - t0 + period / 2) % period - period / 2
    images = []
    for n in np.unique(np.round((t - t0) / period)):
        near = np.round((t - t0) / period) == n
        inside = near & (np.abs(dt) < 0.4 * duration)
        outside = near & (np.abs(dt) > 0.8 * duration) & (np.abs(dt) < 2.5 * duration)
        if inside.sum() >= 2 and outside.sum() >= 4:
            images.append(np.median(flux[outside], axis=0) - np.median(flux[inside], axis=0))
    if not images:
        return None
    diff = np.mean(images, axis=0)
    peak = np.unravel_index(np.argmax(diff), diff.shape)
    yy, xx = np.mgrid[-1:2, -1:2]
    box = diff[peak[0] - 1 : peak[0] + 2, peak[1] - 1 : peak[1] + 2]
    box = np.clip(box - np.median(diff), 0, None)
    cy = peak[0] + (yy * box).sum() / box.sum()
    cx = peak[1] + (xx * box).sum() / box.sum()
    off = float(np.hypot(cx - x, cy - y))
    return {"sector": sector, "events": len(images), "offset_pix": round(off, 2), "offset_arcsec": round(off * 21, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, required=True)
    ap.add_argument("--catalog", type=Path, default=Path("catalog.csv"))
    ap.add_argument("--out", type=Path, default=Path("check_star.json"))
    a = ap.parse_args()
    t, f, s = light_curve(TIC, RA, DEC, a.cache)
    period, t0, duration = search(t, f)
    row = next(r for r in csv.DictReader(a.catalog.open()) if r["tic"] == str(TIC))
    out = {
        "tess_only_period_d": round(period, 6),
        "tess_only_t0_btjd": round(t0, 4),
        "tess_only_duration_d": duration,
        "dr4_period_d": float(row["period_d"]),
        "dr4_period_err_d": float(row["period_err_d"]),
        "difference_images": [centroid(int(k), period, t0, duration, a.cache) for k in sorted(set(s))],
    }
    q = (
        "SELECT source_id, phot_g_mean_mag, ruwe, DISTANCE(POINT(ra,dec), POINT(%f,%f))*3600 AS sep "
        "FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE(%f,%f,0.0125)) ORDER BY sep"
    ) % (RA, DEC, RA, DEC)
    out["gaia_within_45arcsec"] = tap(q)
    out["gaia_bright_within_60arcsec"] = tap(q.replace("0.0125))", "%f)) AND phot_g_mean_mag<13" % (60 / 3600)))
    ids = ",".join(r["source_id"] for r in out["gaia_within_45arcsec"])
    out["gaia_dr4_same_ids"] = tap(f"SELECT source_id, phot_g_mean_mag, ruwe FROM gaiadr4.gaia_source WHERE source_id IN ({ids})")
    text = json.dumps(out, indent=2, default=str)
    a.out.write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
