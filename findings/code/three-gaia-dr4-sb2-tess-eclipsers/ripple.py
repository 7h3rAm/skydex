#!/usr/bin/env python3
"""Which star carries the 5.7 h ripple of TIC 168995190?

Usage: ripple.py DATA_DIR, after check.py and pixels.py. Writes ripple.json.
"""

import json
import sys
from pathlib import Path

import check
import numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle
from astropy.wcs import WCS

HERE = Path(__file__).resolve().parent
TIC = 168995190


def out_of_eclipse(t: np.ndarray, r: dict) -> np.ndarray:
    per = r["period_d"]
    keep = np.ones(t.size, bool)
    for k, mid in enumerate((r["t_first_btjd"], r["t_first_btjd"] + r["second_phase"] * per)):
        keep &= np.abs((t - mid + per / 2) % per - per / 2) > 0.7 * r["durations_h"][k] / 24
    return keep


def main(data: Path) -> None:
    star = next(s for s in json.loads((HERE / "stars.json").read_text()) if s["tic"] == TIC)
    r = next(x for x in json.loads((HERE / "results.json").read_text()) if x["tic"] == TIC)
    ra, dec = json.loads((HERE / "coords.json").read_text())[str(TIC)]
    freqs = np.linspace(0.5, 24, 40000)
    sectors = []
    for column in ("SAP_FLUX", "KSPSAP_FLUX_SML"):
        for s in (41, 54, 55):
            t, f = check.light_curve(dict(star, sectors=[s]), data, column)[:2]
            keep = np.isfinite(f) & out_of_eclipse(t, r)
            t, f = t[keep], f[keep]
            best = freqs[np.argmax(LombScargle(t, f).power(freqs))]
            model = LombScargle(t, f).model(t, best)
            sectors.append(
                {
                    "column": column,
                    "sector": s,
                    "freq_per_d": round(float(best), 4),
                    "semi_amplitude": round(float(np.ptp(model) / 2), 4),
                }
            )
    freq = float(np.median([x["freq_per_d"] for x in sectors]))
    with fits.open(data / f"cut-{TIC}-55.fits") as hdul:
        d = hdul[1].data
        t, cube = d["TIME"].astype(float), d["FLUX"].astype(float)
        good = (d["QUALITY"] == 0) & np.isfinite(t)
        x, y = WCS(hdul[2].header).all_world2pix(ra, dec, 0)
    cube = cube - np.nanpercentile(cube, 20, axis=(1, 2), keepdims=True)
    good &= out_of_eclipse(t, r)
    t, pix = t[good], cube[good].reshape(int(good.sum()), -1)
    # One quadratic per orbit half of the sector (split at the data gap), plus the sinusoid.
    gap = t[np.argmax(np.diff(t))]
    tt = t - t.mean()
    cols = [np.sin(2 * np.pi * freq * t), np.cos(2 * np.pi * freq * t)]
    cols += [tt**i * (t <= gap) for i in range(3)] + [tt**i * (t > gap) for i in range(3)]
    co = np.linalg.lstsq(np.array(cols).T, np.nan_to_num(pix), rcond=None)[0]
    amp = np.hypot(co[0], co[1]).reshape(11, 11)
    ref = np.nanmedian(cube[good], axis=0)
    by, bx = np.unravel_index(np.nanargmax(ref), ref.shape)
    iy, ix = np.unravel_index(np.argmax(amp), amp.shape)
    out = {
        "sectors": sectors,
        "pixel_sector": 55,
        "target_xy": [round(float(x), 2), round(float(y), 2)],
        "brightest_star_pixel": [int(bx), int(by)],
        "max_amplitude_pixel": [int(ix), int(iy)],
        "amplitude_at_max": round(float(amp.max()), 1),
        "amplitude_at_target": round(float(amp[round(float(y)), round(float(x))]), 1),
    }
    (HERE / "ripple.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
