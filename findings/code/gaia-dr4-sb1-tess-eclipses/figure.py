"""Draw the figure from catalog.csv and the light-curve cache of sb1_eclipses.py.

  python3 figure.py catalog.csv --cache DIR --out fold_gallery.webp
Needs numpy, astropy and matplotlib. Run from the folder that holds sb1_eclipses.py.
"""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sb1_eclipses import BTJD, light_curve

ap = argparse.ArgumentParser()
ap.add_argument("catalog", type=Path)
ap.add_argument("--cache", type=Path, required=True)
ap.add_argument("--out", type=Path, required=True)
a = ap.parse_args()
rows = [r for r in csv.DictReader(a.catalog.open()) if r.get("accepted") == "True"]

# The star of the entry. Dashed lines mark the DR4 conjunction phases.
CLAIMED = ("48755017",)
picks = [r for r in rows if r["tic"] in CLAIMED]

r = picks[0]
t, f, _ = light_curve(int(r["tic"]), r["ra_deg"], r["dec_deg"], a.cache)
period = float(r["period_d"])
zero = (float(r["epoch_bjd"]) - BTJD) / period
phase = (t / period - zero + 0.25) % 1 - 0.25
conj = [(float(r[k]) + 0.25) % 1 - 0.25 for k in ("dr4_conj1", "dr4_conj2")]
lo = 1 - float(r["depth1"])
fig, axes = plt.subplots(1, 3, figsize=(10, 3), dpi=100, width_ratios=(2, 1, 1))
views = [((-0.25, 0.75), (lo - 0.3 * (1 - lo), 1 + 0.3 * (1 - lo)), f"TIC {r['tic']}  P={period:.4f} d  e={float(r['ecc']):.2f}")]
views += [
    ((c - 0.04, c + 0.04), ((lo - 0.02) if i == 0 else 1 - 2 * float(r["depth2"]), 1.01), ("Primary" if i == 0 else "Secondary") + " eclipse")
    for i, c in enumerate(sorted(conj, key=abs))
]
for ax, (xlim, ylim, title) in zip(axes, views, strict=True):
    ax.plot(phase, f, ".", ms=1, color="#1f4e79", alpha=0.35, rasterized=True)
    for x in conj:
        ax.axvline(x, color="#c0392b", lw=0.8, ls="--", zorder=3)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_title(title, fontsize=9)
    ax.tick_params(labelsize=8)
    ax.set_xlabel("phase at the DR4 period", fontsize=8)
axes[0].set_ylabel("TESS QLP flux (normalised)", fontsize=8)
fig.tight_layout()
a.out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(a.out, pil_kwargs={"quality": 80})
