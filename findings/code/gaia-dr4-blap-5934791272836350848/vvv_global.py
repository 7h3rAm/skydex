"""Fine-grid and look-elsewhere test of the VVV Ks period of a DR4 BLAP lead.

Usage: python -I vvv_global.py DIR SOURCEID [N_SHUFFLE]
Same epochs and weights as vvv_fold.py (Ks, phot_flag 0, no ambiguous match).
Grid step 2e-5 d^-1 (about 15 points per peak width 1/T) for the ranking, and
5e-5 d^-1 for each shuffle; the FAP is the share of shuffles whose global maximum
over 1-100 d^-1 reaches the observed power at the Gaia frequency.
"""
import sys

import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

F0 = 65.2870
d, sid = sys.argv[1], sys.argv[2]
nsh = int(sys.argv[3]) if len(sys.argv) > 3 else 200
lc = pd.read_csv(f"{d}/lc_{sid}.csv")
k = lc[(lc["filter"] == "Ks") & (lc.phot_flag == 0) & (lc.ambiguous_match == 0)]
t, y, e = k.mjdobs.values, k.mag.values - np.median(k.mag.values), k.emag.values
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
hit = 0
for j in range(nsh):
  if power(LombScargle(t, rng.permutation(y), e), fs).max() >= p0:
    hit += 1
  if (j + 1) % 20 == 0:
    print(f"shuffle {j + 1}/{nsh}: {hit} hits", flush=True)
print(f"global FAP {hit}/{nsh} = {hit / nsh:.4f} (max over 1-100 d^-1 >= {p0:.4f})")
