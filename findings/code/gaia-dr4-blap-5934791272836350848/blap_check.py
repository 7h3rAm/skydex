"""Fit an ephemeris to Gaia DR4 per-CCD G epochs alone, then score VVV Ks epochs against it.

Usage: python blap_check.py --cache DIR --out results.json --figure fold.png
Downloads Gaia DataLink EPOCH_PHOTOMETRY_CCD and VIRAC2 epochs (ESO TAP) into DIR.
The control star (a catalogued BLAP, VSX) runs through the same steps as the target.
"""

import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io.votable import parse
from astropy.time import Time

GAIA = ("https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{}"
        "&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY_CCD&LINKING_PARAMETER=SOURCE_ID")
ESO = "https://archive.eso.org/tap_cat/sync"
PARANAL = EarthLocation.from_geodetic(-70.4045 * u.deg, -24.6272 * u.deg, 2635 * u.m)
T0 = 2457400.0  # between the two data midpoints
TARGET = (5934791272836350848, 15406644000971, 65.2870, 244.867232, -51.441312)
CONTROL = (5941644911073703552, 15136211005671, 31.70681, 246.3023704521614, -47.66625731971836)


def download(url, path, data=None):
  if not path.exists() or not path.stat().st_size:
    path.write_bytes(urllib.request.urlopen(url, data=data, timeout=600).read())
  return path


def gaia_series(cache, sid):
  table = parse(str(download(GAIA.format(sid), cache / f"{sid}.xml"))).get_first_table().to_table()
  t, m = [], []
  for row in table:
    tm = np.ma.filled(np.ma.asarray(row["af_obs_time"], dtype=float), np.nan)
    mg = np.ma.filled(np.ma.asarray(row["af_mag"], dtype=float), np.nan)
    ok = np.isfinite(tm) & np.isfinite(mg)
    t.append(tm[ok])
    m.append(mg[ok])
  t, m = np.concatenate(t), np.concatenate(m)
  tdb = Time(t + 2455197.5, format="jd", scale="tcb").tdb.jd  # DR4 times are barycentric TCB
  return tdb, m - np.median(m)


def vvv_series(cache, virac, ra, dec):
  query = ("SELECT sourceid,mjdobs,filter,seeing,mag,emag,phot_flag,chi,objtype,ext,ambiguous_match "
           f"FROM safcat.VVVX_VIRAC_V2_LC WHERE sourceid={virac}")
  body = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query})
  lc = pd.read_csv(download(ESO, cache / f"lc_{virac}.csv", body.encode()))
  k = lc[(lc["filter"] == "Ks") & (lc.phot_flag == 0) & (lc.ambiguous_match == 0)]
  tm = Time(k.mjdobs.values, format="mjd", scale="utc", location=PARANAL)
  bary = (tm.tdb + tm.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd
  return bary, k.mag.values - np.median(k.mag.values)


def phase(t, f0, fdot):
  dt = t - T0
  return f0 * dt + 0.5 * fdot * dt * dt


def fit(t, y, f0, fdot):
  """(semi-amplitude, fraction of variance explained, phase of the sinusoid in cycles)."""
  w = 2 * np.pi * phase(t, f0, fdot)
  a = np.column_stack([np.ones_like(t), np.sin(w), np.cos(w)])
  c, *_ = np.linalg.lstsq(a, y, rcond=None)
  r = y - a @ c
  r2 = 1 - float(r @ r) / float(((y - y.mean()) ** 2).sum())
  return float(np.hypot(c[1], c[2])), r2, float(np.arctan2(c[2], c[1]) / (2 * np.pi))


def run(cache, star):
  sid, virac, f_prior, ra, dec = star
  tg, g = gaia_series(cache, sid)
  tk, k = vvv_series(cache, virac, ra, dec)
  freqs = np.arange(f_prior - 0.001, f_prior + 0.001, 2e-6)
  fdots = np.arange(-1.5e-6, 1.5e-6 + 1e-12, 1.5e-8)
  _, fq, fdq = max((fit(tg, g, f, d)[1], f, d) for f in freqs for d in fdots)
  _, fl = max((fit(tg, g, f, 0.0)[1], f) for f in freqs)
  quad, lin = fit(tk, k, fq, fdq), fit(tk, k, fl, 0.0)
  rng = np.random.default_rng(7)
  null = [fit(tk, rng.permutation(k), fq, fdq)[1] for _ in range(2000)]
  gq = fit(tg, g, fq, fdq)
  return {
    "gaia_id": str(sid), "virac_id": str(virac), "n_gaia": len(g), "n_ks": len(k),
    "linear_f": round(float(fl), 6), "quad_f0": round(float(fq), 6), "quad_fdot": float(f"{fdq:.4g}"),
    "frac_fdot_per_yr": float(f"{fdq * 365.25 / fq:.3g}"),
    "gaia_semi_amp": round(gq[0], 4), "gaia_r2_linear": round(fit(tg, g, fl, 0.0)[1], 4),
    "gaia_r2_quad": round(gq[1], 4),
    "ks_semi_amp_quad": round(quad[0], 4), "ks_r2_quad": round(quad[1], 4),
    "ks_semi_amp_linear": round(lin[0], 4), "ks_r2_linear": round(lin[1], 4),
    "ks_shuffle_r2_max": round(float(max(null)), 4), "shuffles": len(null),
    "shuffles_reaching_ks_r2": int(sum(n >= quad[1] for n in null)),
    "phase_ks_minus_g_cycles": round((quad[2] - gq[2] + 0.5) % 1 - 0.5, 3),
  }, (tg, g, tk, k, fq, fdq)


def figure(data, out):
  tg, g, tk, k, f0, fdot = data
  fig, axes = plt.subplots(2, 1, figsize=(4.2, 4.4), sharex=True)
  for ax, t, y, label in ((axes[0], tg, g, "Gaia DR4 G"), (axes[1], tk, k, "VVV Ks")):
    ph = phase(t, f0, fdot) % 1
    edges = np.linspace(0, 1, 17)
    med = [np.median(y[(ph >= a) & (ph < b)]) for a, b in zip(edges[:-1], edges[1:])]
    for s in (0, 1):
      ax.plot(ph + s, y, ".", ms=2, color="0.6")
      ax.plot((edges[:-1] + edges[1:]) / 2 + s, med, color="k", lw=1.4)
    ax.set_ylim(0.4, -0.4)
    ax.set_ylabel("mag - median")
    ax.text(0.02, 0.05, f"{label}, n={len(y)}", transform=ax.transAxes, fontsize=8)
  axes[1].set_xlabel("phase on the ephemeris fitted to Gaia alone")
  fig.tight_layout()
  fig.savefig(out, dpi=130)


if __name__ == "__main__":
  ap = argparse.ArgumentParser()
  ap.add_argument("--cache", type=Path, required=True)
  ap.add_argument("--out", type=Path, required=True)
  ap.add_argument("--figure", type=Path, required=True)
  args = ap.parse_args()
  args.cache.mkdir(parents=True, exist_ok=True)
  target, data = run(args.cache, TARGET)
  control, _ = run(args.cache, CONTROL)
  args.out.write_text(json.dumps({"target": target, "control": control}, indent=1) + "\n")
  print(args.out.read_text())
  figure(data, args.figure)
