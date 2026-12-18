#!/usr/bin/env python3
"""ZTF period search, ephemeris fit and night-shuffle null for the two eclipsing binaries.

usage:
  python3 analyze.py                 # search + ephemeris fit for both stars (from ztf_lc.csv)
  python3 analyze.py --null 30       # also run 30 night-shuffle null draws per star
  python3 analyze.py --fetch         # first re-download ztf_lc.csv from IRSA (ZTF lightcurve API)
  python3 analyze.py --plot          # also print the r-band phase points plotted on the Skydex page

Search settings are frozen as used in the discovery run: dip duration 0.2 d, trial periods
0.5-40 d, faint threshold 0.15 mag above the per-band median. Needs numpy, pandas and scipy.
"""

import argparse
import io
import json
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

HERE = Path(__file__).resolve().parent
LC = HERE / "ztf_lc.csv"
IRSA = "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves"
DUR, PMIN, PMAX, THR = 0.2, 0.5, 40.0, 0.15


def fetch() -> None:
    old = pd.read_csv(LC, dtype=str)
    out = []
    for gid, oids in old.groupby("gaia_dr3").oid.unique().items():
        for oid in oids:
            q = urllib.parse.urlencode({"ID": oid, "FORMAT": "CSV", "BAD_CATFLAGS_MASK": "32768"})
            with urllib.request.urlopen(f"{IRSA}?{q}", timeout=600) as r:
                lc = pd.read_csv(io.BytesIO(r.read()), dtype=str)
            lc = lc[lc.filtercode.isin(["zg", "zr"])][
                ["oid", "mjd", "filtercode", "mag", "magerr", "catflags"]
            ]
            lc.insert(0, "gaia_dr3", gid)
            out.append(lc)
    pd.concat(out).to_csv(LC, index=False)


def esearch(lc: pd.DataFrame, top: int = 8) -> list[tuple[float, float]]:
    """Eclipse coincidence: faint epochs must share phase bins that hold no baseline epochs."""
    dm = (lc.mag - lc.groupby("filtercode").mag.transform("median")).to_numpy()
    t = lc.mjd.to_numpy() - lc.mjd.min()
    faint, base, T = dm > THR, dm < THR / 3, t.max()
    f, fs = 1 / PMAX, []
    while f < 1 / PMIN:
        fs.append(f)
        f += 0.2 * DUR * f / T
    fs = np.array(fs)
    nbmax = int(np.ceil(PMAX / DUR)) + 1
    scores = np.zeros(len(fs))
    for lo in range(0, len(fs), 1500):
        fc = fs[lo : lo + 1500]
        nb = np.maximum(np.round(1 / (DUR * fc)).astype(int), 4)
        best = np.zeros(len(fc))
        for off in (0.0, 0.5):
            b = np.floor((np.outer(fc, t) % 1.0) * nb[:, None] + off).astype(int) % nb[:, None]
            idx = b + (np.arange(len(fc)) * nbmax)[:, None]
            n = len(fc) * nbmax
            hit = np.bincount(idx[:, faint].ravel(), minlength=n).reshape(len(fc), nbmax)
            con = np.bincount(idx[:, base].ravel(), minlength=n).reshape(len(fc), nbmax)
            s = np.clip(hit - 3 * con, 0, None)
            s[hit < 3] = 0
            best = np.maximum(best, s.sum(1))
        scores[lo : lo + 1500] = best
    out: list[tuple[float, float]] = []
    for i in np.argsort(scores)[::-1]:
        p = 1 / fs[i]
        if all(abs(p / q - 1) > 0.002 for q, _ in out):
            out.append((round(float(p), 5), float(scores[i])))
        if len(out) == top:
            break
    return out


def ephemeris(lc: pd.DataFrame, P0: float) -> dict:
    """Two Gaussian dips (primary, secondary) with per-band depths; start from the search peak."""
    dm = (lc.mag - lc.groupby("filtercode").mag.transform("median")).to_numpy()
    t, e = lc.mjd.to_numpy(), np.hypot(lc.magerr.to_numpy(), 0.01)
    g = (lc.filtercode == "zg").to_numpy()
    t00 = t[np.argmax(dm)]
    t00 += np.round((np.median(t) - t00) / P0) * P0
    ph = ((t - t00) / P0) % 1
    far = (ph > 0.1) & (ph < 0.9)
    s0 = ph[far][np.argmax(dm[far])]

    def dip(tt, c, P, sig):
        d = ((tt - c) / P + 0.5) % 1 - 0.5
        return np.exp(-0.5 * (d * P / sig) ** 2)

    def model(tt, t0, P, dg, dr, sig, phs, sg, sr, sig2):
        return dip(tt, t0, P, sig) * np.where(g, dg, dr) + dip(
            tt, t0 + phs * P, P, sig2
        ) * np.where(g, sg, sr)

    p0 = [t00, P0, 0.5, 0.45, 0.06, s0, 0.1, 0.1, 0.06]
    popt, pcov = curve_fit(model, t, dm, p0=p0, sigma=e, maxfev=40000)
    perr = np.sqrt(np.diag(pcov))
    names = "t0_mjd P_d depth_g depth_r sigma_d sec_phase sec_g sec_r sigma2_d".split()
    res = {
        n: [round(float(v), 6), round(float(s), 6)]
        for n, v, s in zip(names, popt, perr, strict=True)
    }
    r = (dm - model(t, *popt)) / e
    res["chi2_dof"] = round(float(np.sum(r**2) / (len(t) - len(popt))), 2)
    res["n"] = int(len(t))
    return res


def night_shuffle(lc: pd.DataFrame, seed: int) -> float:
    """Move each ZTF night to another night's date: keeps in-night clustering, kills periodicity."""
    rng = np.random.default_rng(seed)
    night = np.floor(lc.mjd.to_numpy())
    nights = np.unique(night)
    new = dict(zip(nights, rng.permutation(nights), strict=True))
    return esearch(lc.assign(mjd=lc.mjd - night + np.vectorize(new.get)(night)), top=1)[0][1]


def phase_points(lc: pd.DataFrame, eph: dict) -> list[list[float]]:
    """Every ZTF r epoch folded on the fitted ephemeris: [phase in -0.15..0.85, r - median r]."""
    r = lc[lc.filtercode == "zr"]
    ph = ((r.mjd.to_numpy() - eph["t0_mjd"][0]) / eph["P_d"][0] + 0.15) % 1 - 0.15
    dm = (r.mag - r.mag.median()).to_numpy()
    return sorted([round(float(x), 4), round(float(y), 4)] for x, y in zip(ph, dm, strict=True))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--null", type=int, default=0)
    ap.add_argument("--plot", action="store_true")
    a = ap.parse_args()
    if a.fetch:
        fetch()
    data = pd.read_csv(LC)
    for gid, lc in data.groupby("gaia_dr3", sort=False):
        peaks = esearch(lc)
        out = {
            "gaia_dr3": str(gid),
            "top_peaks": peaks[:3],
            "ephemeris": ephemeris(lc, peaks[0][0]),
        }
        if a.plot:
            out["phase_r"] = phase_points(lc, out["ephemeris"])
        if a.null:
            null = np.array([night_shuffle(lc, 1000 + i) for i in range(a.null)])
            out["night_null"] = {
                "n": a.null,
                "max": float(null.max()),
                "median": float(np.median(null)),
                "n_ge_real": int((null >= peaks[0][1]).sum()),
            }
        print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
