#!/usr/bin/env python3
"""Independent audit of the Gaia DR4 wide-triple co-rotation result (Skydex: gaia-dr4-wide-triple-coherence).

Reads the CSVs written by fetch_samples.py and prints / stores:
  1. co-rotation fraction against projected separation, for two proper-motion differences
  2. the parity null (radial instead of tangential motion), an unbinned logistic fit, and robustness splits
  3. a check of the nss_two_body_orbit inclination sign convention against accelerations fitted by the
     resolved-pair pipeline for the same stars
  4. the same statistic on chance-alignment (optical) pairs

Conventions. u = (uE, uN) is the unit vector from primary to secondary, taken from gaia_source positions.
For a relative proper motion (dE, dN) of the secondary with respect to the primary,
    v_tan = uN*dE - uE*dN  > 0  <=>  position angle increasing (counter-clockwise on the sky),
    v_rad = uE*dE + uN*dN       (carries no rotation sense; used as the parity null).
Co-rotation means sign(cos i_inner) * sign(v_tan) > 0, with i < 90 deg taken as counter-clockwise.
Section 3 tests that last assumption.

Usage: python3 audit.py <data_dir> <out.json>
"""
import csv
import glob
import json
import math
import os
import sys

import numpy as np

BINS = [(50, 120), (120, 200), (200, 350), (350, 600), (600, 1000), (1000, 1800), (1800, 4000), (4000, 20000)]
RANGES = [(50, 350), (350, 1000), (1000, 1800), (1800, 20000)]


def load(pattern, tag_side=True):
    rows = []
    for fn in sorted(glob.glob(pattern)):
        side = os.path.basename(fn).split("_")[1]
        with open(fn) as f:
            for r in csv.DictReader(f):
                if tag_side:
                    r["side"] = side
                rows.append(r)
    return rows


def column(rows, key):
    out = np.full(len(rows), np.nan)
    for i, r in enumerate(rows):
        try:
            out[i] = float(r[key])
        except (KeyError, ValueError, TypeError):
            pass
    return out


def stat(flags):
    """Binomial summary of a boolean array."""
    n = int(flags.size)
    if n == 0:
        return {"n": 0}
    k = int(flags.sum())
    f = k / n
    return {"n": n, "k": k, "f": round(f, 4), "se": round(math.sqrt(f * (1 - f) / n), 4),
            "z": round((k - n / 2) / math.sqrt(n / 4), 2)}


def show(label, s):
    if s["n"] == 0:
        print(f"   {label:<46} n=0")
    else:
        print(f"   {label:<46} n={s['n']:6d}  {s['f']:.3f} +/- {s['se']:.3f}  (z={s['z']:+.2f})")


def logit(X, y):
    b = np.zeros(X.shape[1])
    for _ in range(60):
        p = 1 / (1 + np.exp(-(X @ b)))
        H = X.T @ (X * (p * (1 - p))[:, None])
        b = b + np.linalg.solve(H, X.T @ (y - p))
    p = 1 / (1 + np.exp(-(X @ b)))
    return b, np.sqrt(np.diag(np.linalg.inv(H))), float(np.sum(y * np.log(p) + (1 - y) * np.log(1 - p)))


def triples(data_dir, res):
    rows = load(os.path.join(data_dir, "triples_[PS]_*.csv"))
    n = len(rows)
    A = {k: column(rows, k) for k in (
        "separation", "separation_au", "position_angle", "pmra_diff", "pmdec_diff", "pmra_diff_error", "pmdec_diff_error",
        "period", "significance", "inclination", "inclination_error", "ti_a", "tb_pmra", "tb_pmdec", "tb_epmra", "tb_epmdec",
        "tb_plx", "tb_eplx", "ra1", "dec1", "pmra1", "pmdec1", "epmra1", "epmdec1", "ra2", "dec2", "pmra2", "pmdec2",
        "epmra2", "epmdec2")}
    P = np.array([r["side"] == "P" for r in rows])
    rpt = np.array([r["rp_type"] for r in rows])
    pair = ["|".join(sorted((r["sid1"], r["sid2"]))) for r in rows]
    host = np.array([r["sid1"] if r["side"] == "P" else r["sid2"] for r in rows])
    inc, einc, per = A["inclination"], A["inclination_error"], A["period"]
    cosi = np.cos(np.radians(inc))
    print(f"[1] triples: {n} rows; with Thiele-Innes elements: {int(np.isfinite(A['ti_a']).sum())}; "
          f"inclination {np.nanmin(inc):.1f}..{np.nanmax(inc):.1f} deg, fraction below 90: {np.nanmean(inc < 90):.4f}")

    # outer geometry from gaia_source positions, primary -> secondary (mas)
    dE = (A["ra2"] - A["ra1"]) * np.cos(np.radians(A["dec1"])) * 3.6e6
    dN = (A["dec2"] - A["dec1"]) * 3.6e6
    sep = np.hypot(dE, dN)
    uE, uN = dE / sep, dN / sep
    plx = A["tb_plx"]
    s_au = sep / plx
    dpa = (np.degrees(np.arctan2(dE, dN)) - A["position_angle"] + 180) % 360 - 180
    geom = {"median_abs_pa_diff_deg": round(float(np.nanmedian(np.abs(dpa))), 4),
            "median_sep_ratio": round(float(np.nanmedian(sep / A["separation"])), 5),
            "median_s_au_ratio": round(float(np.nanmedian(s_au / A["separation_au"])), 4)}
    print("    my geometry against nss_resolved_pair columns:", geom)

    def motion(de, dn, ee, en):
        return {"vt": uN * de - uE * dn, "vr": uE * de + uN * dn, "evt": np.hypot(uN * ee, uE * en),
                "vk": 4.74047 * np.hypot(de, dn) / plx}

    var = {
        # 'rp': proper-motion difference published in nss_resolved_pair (secondary minus primary)
        "rp": motion(A["pmra_diff"], A["pmdec_diff"], A["pmra_diff_error"], A["pmdec_diff_error"]),
        # 'bary': companion's gaia_source proper motion against the barycentre proper motion of the orbit solution
        "bary": motion(np.where(P, A["pmra2"] - A["tb_pmra"], A["tb_pmra"] - A["pmra1"]),
                       np.where(P, A["pmdec2"] - A["tb_pmdec"], A["tb_pmdec"] - A["pmdec1"]),
                       np.where(P, np.hypot(A["epmra2"], A["tb_epmra"]), np.hypot(A["epmra1"], A["tb_epmra"])),
                       np.where(P, np.hypot(A["epmdec2"], A["tb_epmdec"]), np.hypot(A["epmdec1"], A["tb_epmdec"]))),
    }
    base = ((A["significance"] >= 10) & (plx / A["tb_eplx"] >= 10) & (np.abs(cosi) >= 0.10)
            & (np.abs(inc - 90.0) / np.maximum(einc, 1e-3) >= 3.0) & np.isfinite(s_au))
    vesc = 42.13 * np.sqrt(6.0 / s_au)   # km/s; escape speed of a 6 Msun system, as in the parent entry

    def select(name, snr=3.0, bound=1.2):
        m = var[name]
        ok = base & np.isfinite(m["vt"]) & (np.abs(m["vt"]) / m["evt"] >= snr) & (m["vk"] / vesc <= bound)
        seen, keep = set(), np.zeros(n, bool)
        for i in np.nonzero(ok)[0]:          # one row per pair
            if pair[i] not in seen:
                seen.add(pair[i])
                keep[i] = True
        return keep

    res["geometry_check"] = geom
    res["bins"] = {}
    for name in ("rp", "bary"):
        keep = select(name) & (s_au >= 50)
        pro = cosi * var[name]["vt"] > 0
        rad = cosi * var[name]["vr"] > 0
        print(f"\n    co-rotation by projected separation, '{name}' proper-motion difference, N={int(keep.sum())}")
        out = []
        for lo, hi in BINS:
            m = keep & (s_au >= lo) & (s_au < hi)
            s = dict(stat(pro[m]), lo=lo, hi=hi, median_au=round(float(np.median(s_au[m])), 0), parity_null=stat(rad[m]))
            out.append(s)
            show(f"{lo}-{hi} AU", s)
        res["bins"][name] = {"n": int(keep.sum()), "all": stat(pro[keep]), "parity_null_all": stat(rad[keep]), "bins": out}
        show("all separations", stat(pro[keep]))
        show("parity null (v_rad), all separations", stat(rad[keep]))

    # everything below uses the barycentric variant
    keep = select("bary") & (s_au >= 50)
    pro = cosi * var["bary"]["vt"] > 0
    res["sample"] = {"rows_fetched": n, "pairs_after_cuts": int(keep.sum()), "unique_orbit_hosts": len(set(host[keep]))}
    y = pro[keep].astype(float)
    ls, lp = np.log10(s_au[keep]) - 3.0, np.log10(per[keep] / 1000.0)
    one = np.ones_like(ls)
    b1, e1, l1 = logit(np.c_[one, ls], y)
    b2, e2, l2 = logit(np.c_[one, ls, lp], y)
    pc = y.mean()
    l_const = float(np.sum(y * math.log(pc) + (1 - y) * math.log(1 - pc)))
    res["logistic"] = {"n": int(y.size), "p_at_1000_au": round(1 / (1 + math.exp(-b1[0])), 4),
                       "slope_per_dex": round(float(b1[1]), 3), "slope_err": round(float(e1[1]), 3),
                       "slope_z": round(float(b1[1] / e1[1]), 2),
                       "d2lnL_vs_isotropic": round(2 * (l1 - y.size * math.log(0.5)), 1),
                       "d2lnL_vs_constant": round(2 * (l1 - l_const), 1),
                       "with_inner_period": {"slope_s": round(float(b2[1]), 3), "slope_s_err": round(float(e2[1]), 3),
                                             "slope_logP": round(float(b2[2]), 3), "slope_logP_err": round(float(e2[2]), 3),
                                             "slope_logP_z": round(float(b2[2] / e2[2]), 2), "d2lnL": round(2 * (l2 - l1), 1)}}
    print("\n    logistic fit of co-rotation on log10(separation):", res["logistic"])

    splits = {
        "all": np.ones(n, bool),
        "inner P < 1 yr": per < 365.25,
        "inner P 1 - 2.7 yr": (per >= 365.25) & (per < 1000),
        "inner P 2.7 - 5.5 yr": (per >= 1000) & (per < 2000),
        "inner P > 5.5 yr": per >= 2000,
        "inner significance >= 30": A["significance"] >= 30,
        "|cos i| >= 0.5 (nearer face-on)": np.abs(cosi) >= 0.5,
        "|cos i| < 0.5 (nearer edge-on)": np.abs(cosi) < 0.5,
        "orbit host is the primary": P,
        "orbit host is the secondary": ~P,
        "pair model ResolvedPairLinear": rpt == "ResolvedPairLinear",
        "pair model DiverseAcceleration/Jerk": np.isin(rpt, ["DiverseAcceleration", "DiverseJerk"]),
        "angular separation >= 2 arcsec": sep >= 2000,
        "angular separation < 1 arcsec": sep < 1000,
        "inner counter-clockwise (i < 90)": cosi > 0,
        "inner clockwise (i > 90)": cosi < 0,
        "Dec >= 0": A["dec1"] >= 0,
        "Dec < 0": A["dec1"] < 0,
    }
    res["splits"] = {}
    for lo, hi in RANGES:
        r = keep & (s_au >= lo) & (s_au < hi)
        print(f"\n    splits, {lo}-{hi} AU")
        res["splits"][f"{lo}-{hi}"] = {}
        for lab, m in splits.items():
            s = stat(pro[r & m])
            res["splits"][f"{lo}-{hi}"][lab] = s
            show(lab, s)

    res["stricter_cuts"] = []
    print("\n    stricter selections")
    for snr, bound in ((3, 1.2), (5, 1.2), (10, 1.2), (3, 0.6)):
        k2 = select("bary", snr=snr, bound=bound) & (s_au >= 50)
        row = {"vtan_snr_min": snr, "max_dv_over_vesc": bound,
               "ranges": {f"{lo}-{hi}": stat(pro[k2 & (s_au >= lo) & (s_au < hi)]) for lo, hi in RANGES}}
        res["stricter_cuts"].append(row)
        print(f"   v_tan S/N >= {snr}, dv <= {bound} v_esc: " + "  ".join(
            f"{k}: {v['f']:.3f}+/-{v['se']:.3f} (n={v['n']})" for k, v in row["ranges"].items()))

    res["long_period_at_1000au_plus"] = {}
    for name in ("bary", "rp"):
        k2 = select(name) & (s_au >= 1000)
        pro2 = cosi * var[name]["vt"] > 0
        a, b = stat(pro2[k2 & (per >= 2000)]), stat(pro2[k2 & (per < 2000)])
        res["long_period_at_1000au_plus"][name] = {
            "P_ge_2000d": a, "P_lt_2000d": b, "difference_z": round((a["f"] - b["f"]) / math.hypot(a["se"], b["se"]), 2)}
        print(f"\n    separations >= 1000 AU, '{name}': inner P >= 2000 d {a['f']:.3f}+/-{a['se']:.3f} (n={a['n']}), "
              f"shorter {b['f']:.3f}+/-{b['se']:.3f} (n={b['n']}), difference z = {res['long_period_at_1000au_plus'][name]['difference_z']:+.2f}")

    # do the two proper-motion differences give the same outer sense? (pairs passing both selections)
    both = select("rp") & select("bary") & (s_au >= 50)
    same = (var["rp"]["vt"] > 0) == (var["bary"]["vt"] > 0)
    res["rp_vs_bary_same_outer_sense"] = {"all": stat(same[both]), "inner_P_lt_2000d": stat(same[both & (per < 2000)]),
                                          "inner_P_ge_2000d": stat(same[both & (per >= 2000)])}
    print("\n    outer sense agrees between the two proper-motion differences:")
    for lab, s in res["rp_vs_bary_same_outer_sense"].items():
        show(lab, s)
    short = keep & (per < 2000)
    res["without_long_period"] = {f"{lo}-{hi}": stat(pro[short & (s_au >= lo) & (s_au < hi)]) for lo, hi in RANGES}
    print("\n    co-rotation with inner P < 2000 d only:")
    for lab, s in res["without_long_period"].items():
        show(lab + " AU", s)


def convention(data_dir, res):
    """For motion about a barycentre the position angle increases iff aE*vN - aN*vE > 0, where v is the velocity
    relative to the barycentre and a the acceleration. v = pair-pipeline proper motion of the primary minus the
    barycentre proper motion of the orbit solution; a = pair-pipeline acceleration of the primary."""
    rows = load(os.path.join(data_dir, "accel_P_*.csv"), tag_side=False)
    c = lambda k: column(rows, k)
    per, inc, einc = c("period"), c("inclination"), c("inclination_error")
    vE, vN = c("pmra_primary") - c("tb_pmra"), c("pmdec_primary") - c("tb_pmdec")
    aE, aN = c("acc_ra"), c("acc_dec")
    cross = aE * vN - aN * vE
    ecross = np.sqrt((vN * c("eacc_ra")) ** 2 + (vE * c("eacc_dec")) ** 2
                     + (aE * c("pmdec_primary_error")) ** 2 + (aN * c("pmra_primary_error")) ** 2)
    cosi = np.cos(np.radians(inc))
    ok = (np.isfinite(cross) & np.isfinite(cosi) & (c("significance") >= 10) & (np.abs(cosi) >= 0.1)
          & (np.abs(inc - 90) / np.maximum(einc, 1e-3) >= 3))
    agree = np.sign(cross) == np.sign(cosi)
    print(f"\n[3] sign convention: {len(rows)} primaries with an inner orbit and a fitted acceleration, {int(ok.sum())} usable")
    res["convention_check"] = {"rows": len(rows), "usable": int(ok.sum()), "by_period": []}
    for lo, hi in ((0, 365.25), (365.25, 1000), (1000, 2000), (2000, 3000), (3000, 1e9)):
        row = {"p_lo_d": lo, "p_hi_d": None if hi > 1e8 else hi}
        for snr in (0, 3, 5):
            row[f"snr{snr}"] = stat(agree[ok & (np.abs(cross) / ecross >= snr) & (per >= lo) & (per < hi)])
        res["convention_check"]["by_period"].append(row)
        show(f"inner P {lo:.0f}-{'inf' if hi > 1e8 else f'{hi:.0f}'} d, |v x a| S/N >= 3", row["snr3"])
    long3 = stat(agree[ok & (np.abs(cross) / ecross >= 3) & (per >= 2000)])
    res["convention_check"]["P_ge_2000d_snr3"] = long3
    show("inner P >= 2000 d, S/N >= 3", long3)


def optical(data_dir, res):
    rows = load(os.path.join(data_dir, "optical_[PS]_*.csv"))
    c = lambda k: column(rows, k)
    inc, einc, plx = c("inclination"), c("inclination_error"), c("parallax")
    cosi = np.cos(np.radians(inc))
    dE = (c("ra2") - c("ra")) * np.cos(np.radians(c("dec"))) * 3.6e6
    dN = (c("dec2") - c("dec")) * 3.6e6
    sep = np.hypot(dE, dN)
    uE, uN = dE / sep, dN / sep
    s_au = sep / plx
    de, dn = c("pmra2") - c("pmra"), c("pmdec2") - c("pmdec")
    vt = uN * de - uE * dn
    evt = np.hypot(uN * np.hypot(c("epmra2"), c("pmra_error")), uE * np.hypot(c("epmdec2"), c("pmdec_error")))
    ok = ((c("significance") >= 10) & (plx / c("parallax_error") >= 10) & (np.abs(cosi) >= 0.1)
          & (np.abs(inc - 90) / np.maximum(einc, 1e-3) >= 3) & (np.abs(vt) / evt >= 3) & np.isfinite(s_au))
    pro = cosi * vt > 0
    print(f"\n[4] chance-alignment pairs with an orbit on one member: {len(rows)} fetched, {int(ok.sum())} after cuts, "
          f"median separation {np.nanmedian(sep[ok]) / 1000:.2f} arcsec")
    res["optical_null"] = {"fetched": len(rows), "all": stat(pro[ok]),
                           "median_sep_arcsec": round(float(np.nanmedian(sep[ok]) / 1000), 2), "bins": []}
    show("all", res["optical_null"]["all"])
    for lo, hi in ((0, 350), (350, 1000), (1000, 1800), (1800, 4000), (4000, 1e9)):
        m = ok & (s_au >= lo) & (s_au < hi)
        s = dict(stat(pro[m]), lo=lo, hi=None if hi > 1e8 else hi)
        if s["n"]:
            s["median_au"] = round(float(np.median(s_au[m])), 0)
        res["optical_null"]["bins"].append(s)
        show(f"{lo}-{'inf' if hi > 1e8 else hi} AU (separation x distance of the orbit host)", s)
    res["optical_null"]["sep_lt_2arcsec"] = stat(pro[ok & (sep < 2000)])
    res["optical_null"]["inner_P_ge_2000d"] = stat(pro[ok & (c("period") >= 2000)])
    show("separation < 2 arcsec", res["optical_null"]["sep_lt_2arcsec"])
    show("inner P >= 2000 d", res["optical_null"]["inner_P_ge_2000d"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    results = {}
    triples(sys.argv[1], results)
    convention(sys.argv[1], results)
    optical(sys.argv[1], results)
    with open(sys.argv[2], "w") as f:
        json.dump(results, f, indent=1)
    print("\nwrote", sys.argv[2])
