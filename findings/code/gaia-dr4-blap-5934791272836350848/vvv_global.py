"""Fine-grid and look-elsewhere test of the VVV Ks period of a DR4 BLAP lead.

Usage: python vvv_global.py DIR SOURCEID RA DEC [N_SHUFFLE]
Times are barycentric (TDB plus light-travel time from Paranal), as in blap_check.py.
Uses Ks epochs with phot_flag 0 and no ambiguous match, weighted by 1/emag^2.
Grid step 2e-5 d^-1 (about 15 points per peak width 1/T) for the ranking, and
5e-5 d^-1 for the FAP, for the observed value and every shuffle alike; each
shuffle moves a magnitude together with its error; the FAP is the share of shuffles whose global maximum
over 1-100 d^-1 reaches the observed peak power within 0.02 d^-1 of F0.
"""
import sys

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
from astropy.timeseries import LombScargle

PARANAL = EarthLocation.from_geodetic(-70.4045 * u.deg, -24.6272 * u.deg, 2635 * u.m)

F0 = 65.2870
d, sid = sys.argv[1], sys.argv[2]
ra, dec = float(sys.argv[3]), float(sys.argv[4])
nsh = int(sys.argv[5]) if len(sys.argv) > 5 else 200
lc = pd.read_csv(f"{d}/lc_{sid}.csv")
k = lc[(lc["filter"] == "Ks") & (lc.phot_flag == 0) & (lc.ambiguous_match == 0)]
tm = Time(k.mjdobs.values, format="mjd", scale="utc", location=PARANAL)
t = (tm.tdb + tm.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd
y, e = k.mag.values - np.median(k.mag.values), k.emag.values
T = t.max() - t.min()


def power(ls, f, chunk=500000):
  """Fast LS in chunks: one call over millions of frequencies needs more than 3 GB."""
  return np.concatenate([ls.power(f[i:i + chunk], method="fast") for i in range(0, len(f), chunk)])


f = np.arange(1, 100, 2e-5)
p = power(LombScargle(t, y, e), f)
near = abs(f - F0) < 0.02
p0 = p[near].max()
print(f"n={len(t)} T={T:.1f} d width={1 / T:.2e} grid=2e-05 peak {f[near][np.argmax(p[near])]:.5f} "
      f"power {p0:.4f}")
best = []
for i in np.argsort(p)[::-1]:
  if all(abs(f[i] - b) > 0.05 for b, _ in best):
    best.append((f[i], p[i]))
  if len(best) == 8:
    break
for r, (fb, pb) in enumerate(best, 1):
  print(f"rank {r}: {fb:.4f} d^-1 power {pb:.4f}")
rng = np.random.default_rng(7)
fs = np.arange(1, 100, 5e-5)
# Same chunked pass as the shuffles: the fast method depends on the grid it is given.
p0 = power(LombScargle(t, y, e), fs)[abs(fs - F0) < 0.02].max()
print(f"peak power within 0.02 d^-1 of {F0} on the FAP grid {p0:.4f}")
hit = 0
for j in range(nsh):
  i = rng.permutation(len(y))
  if power(LombScargle(t, y[i], e[i]), fs).max() >= p0:
    hit += 1
  if (j + 1) % 20 == 0:
    print(f"shuffle {j + 1}/{nsh}: {hit} hits", flush=True)
print(f"global FAP {hit}/{nsh} = {hit / nsh:.4f} (max over 1-100 d^-1 >= {p0:.4f})")
