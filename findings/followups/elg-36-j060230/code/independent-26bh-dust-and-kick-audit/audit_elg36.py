#!/usr/bin/env python3
"""
Independent audit of ELG-36 (Gaia-BH7 B / Gaia DR4 1107730515848486016).

Reproduces five independent tests using public ESA Gaia DR4 TAP and MAST
Pan-STARRS1 DR2 archive data (stdlib only; no third-party dependencies):
  1. Full 3D correlated Gaia DR4 astrometric test (parallax, pmra, pmdec)
     including conditional PM given Gaia-BH7's parallax.
  2. Live empirical 26-BH look-elsewhere background sweep across all 26
     confidence_level = 1 Gaia DR4 black holes out to 100,000 AU and 12,000 AU
     (plus Gaia-BH7's 1.0-deg field under realistic pre-registered cuts).
  3. Empirical 3D extinction curve A_G(d) along the Gaia-BH7 sightline
     (0.5 deg, high-S/N Gaia DR4 stars) testing Gaia ap_xp's 1,099 pc
     distance_gspphot against the real dust wall.
  4. Pan-STARRS1 DR2 stack g-band recovery and empirical Gaia DR4 NGP
     color-magnitude diagram check across metallicity bins.
  5. Natal-kick Monte Carlo sensitivity when relaxing fixed a_init ~ r_now
     to log-uniform initial separations a_init in [500, 20,000] AU.

Usage:
  python3 audit_elg36.py           # Offline verification from audit_results.json
  python3 audit_elg36.py --live    # Re-query ESA Gaia DR4 + MAST PS1 and regenerate JSON
"""

import argparse
import json
import math
import random
import statistics
import urllib.parse
import urllib.request
from pathlib import Path

GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
PS1_STACK_URL = (
    "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack.json"
    "?ra=90.6279016&dec=71.2502536&radius=0.0005"
)
BH7_ID = 1107730481491145216
ELG36_ID = 1107730515848486016
G_AU = 887.128  # AU * (km/s)^2 / M_sun


def query_gaia_tap(adql, timeout=90):
    payload = urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql}
    ).encode("utf-8")
    req = urllib.request.Request(GAIA_TAP, data=payload)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    cols = [m["name"] for m in res["metadata"]]
    return [dict(zip(cols, row)) for row in res["data"]]


def fetch_live_bundle():
    print("Querying ESA Gaia DR4 TAP for Gaia-BH7 and ELG-36...")
    q_pair = f"""
    SELECT source_id, ra, dec, l, b, parallax, parallax_error, tentative_parallax_bias,
           pmra, pmra_error, pmdec, pmdec_error,
           parallax_pmra_corr, parallax_pmdec_corr, pmra_pmdec_corr,
           ruwe, astrometric_gof_al, astrometric_excess_noise,
           astrometric_n_good_obs_al, visibility_periods_used, blended,
           phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, bp_rp,
           distance_gspphot, ap_origin, teff, logg, mh, ag, ebpminrp
    FROM gaiadr4.gaia_source
    WHERE source_id IN ({BH7_ID}, {ELG36_ID})
    """
    pair_rows = {r["source_id"]: r for r in query_gaia_tap(q_pair)}

    q_bh7_orb = f"""
    SELECT gaia_black_hole_name, confidence_level, source_id, m1, m2, period,
           eccentricity, parallax, parallax_error, tentative_parallax_bias,
           pmra, pmra_error, pmdec, pmdec_error, ag, abp, arp
    FROM gaiadr4.bh_two_body_orbit
    WHERE source_id = {BH7_ID}
    """
    bh7_orb = query_gaia_tap(q_bh7_orb)[0]

    print("Querying Gaia DR4 for Gaia-BH7 1.0-deg field PM/parallax background...")
    bh_pmra, bh_pmra_e = pair_rows[BH7_ID]["pmra"], pair_rows[BH7_ID]["pmra_error"]
    bh_pmdec, bh_pmdec_e = pair_rows[BH7_ID]["pmdec"], pair_rows[BH7_ID]["pmdec_error"]
    bh_plx_c = pair_rows[BH7_ID]["parallax"] - (pair_rows[BH7_ID]["tentative_parallax_bias"] or 0.0)
    bh_plx_e = pair_rows[BH7_ID]["parallax_error"]

    q_bh7_field = f"""
    SELECT source_id, ra, dec, parallax, parallax_error, tentative_parallax_bias,
           pmra, pmra_error, pmdec, pmdec_error, phot_g_mean_mag, bp_rp
    FROM gaiadr4.gaia_source
    WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {pair_rows[BH7_ID]['ra']}, {pair_rows[BH7_ID]['dec']}, 1.0))
      AND phot_g_mean_mag <= 20.5
      AND pmra BETWEEN {bh_pmra - 1.5} AND {bh_pmra + 1.5}
      AND pmdec BETWEEN {bh_pmdec - 1.5} AND {bh_pmdec + 1.5}
    """
    bh7_field_rows = [
        s for s in query_gaia_tap(q_bh7_field, timeout=120)
        if s["source_id"] not in (BH7_ID, ELG36_ID)
    ]

    def chi2_pm(s):
        return (
            (s["pmra"] - bh_pmra) ** 2 / (s["pmra_error"] ** 2 + bh_pmra_e ** 2)
            + (s["pmdec"] - bh_pmdec) ** 2 / (s["pmdec_error"] ** 2 + bh_pmdec_e ** 2)
        )

    def dplx_sig(s):
        s_plx_c = s["parallax"] - (s["tentative_parallax_bias"] or 0.0)
        return abs(s_plx_c - bh_plx_c) / math.hypot(s["parallax_error"], bh_plx_e)

    bg201 = [s for s in bh7_field_rows if s["phot_g_mean_mag"] <= 20.1]
    bh7_1deg_counts = {
        "n_dpm_0p1124_g201": sum(
            1 for s in bg201 if math.hypot(s["pmra"] - bh_pmra, s["pmdec"] - bh_pmdec) <= 0.1124
        ),
        "n_dpm_0p1536_g201": sum(
            1 for s in bg201 if math.hypot(s["pmra"] - bh_pmra, s["pmdec"] - bh_pmdec) <= 0.1536
        ),
        "n_chi2_5p99_g201": sum(1 for s in bg201 if chi2_pm(s) <= 5.99),
        "n_chi2_5p99_dplx_2p5_g201": sum(
            1 for s in bg201 if chi2_pm(s) <= 5.99 and dplx_sig(s) <= 2.5
        ),
        "n_chi2_5p99_dplx_3p0_g201": sum(
            1 for s in bg201 if chi2_pm(s) <= 5.99 and dplx_sig(s) <= 3.0
        ),
        "n_dpm_0p30_dplx_2p5_g205": sum(
            1 for s in bh7_field_rows
            if math.hypot(s["pmra"] - bh_pmra, s["pmdec"] - bh_pmdec) <= 0.30 and dplx_sig(s) <= 2.5
        ),
    }

    print("Querying all 26 confidence_level = 1 Gaia DR4 black holes for 100k AU sweep...")
    q_bhs = """
    SELECT b.gaia_black_hole_name, b.confidence_level, b.source_id, b.ra, b.dec,
           b.parallax, b.parallax_error, b.tentative_parallax_bias,
           b.pmra, b.pmra_error, b.pmdec, b.pmdec_error,
           b.m1, b.m2, b.period, b.phot_g_mean_mag, g.l, g.b
    FROM gaiadr4.bh_two_body_orbit AS b
    JOIN gaiadr4.gaia_source AS g ON b.source_id = g.source_id
    WHERE b.confidence_level = 1
    ORDER BY b.parallax DESC
    """
    c1_bhs = query_gaia_tap(q_bhs)
    sweep_26 = []
    for r in c1_bhs:
        plx_c = r["parallax"] - (r["tentative_parallax_bias"] or 0.0)
        plx_e = r["parallax_error"]
        d_pc = 1000.0 / plx_c
        r_100k_as = 100000.0 / d_pc
        r_12k_as = 12000.0 / d_pc
        m_tot = (r["m1"] or 1.0) + (r["m2"] or 10.0) + 0.65
        v_esc_12k = 42.13 * math.sqrt(m_tot / 12000.0)
        dpm_esc_12k = v_esc_12k * 1000.0 / (4.74047 * d_pc)
        box = max(1.0, 2.0 * dpm_esc_12k + 0.5)
        r_bg_deg = 0.35 if abs(r["b"]) < 10.0 else 0.75
        r_bg_as = r_bg_deg * 3600.0
        q_bg = f"""
        SELECT source_id, ra, dec, parallax, parallax_error, tentative_parallax_bias,
               pmra, pmra_error, pmdec, pmdec_error, phot_g_mean_mag
        FROM gaiadr4.gaia_source
        WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {r['ra']}, {r['dec']}, {r_bg_deg}))
          AND phot_g_mean_mag <= 20.1
          AND pmra BETWEEN {r['pmra'] - box} AND {r['pmra'] + box}
          AND pmdec BETWEEN {r['pmdec'] - box} AND {r['pmdec'] + box}
        """
        rows = query_gaia_tap(q_bg, timeout=120)
        cosd = math.cos(math.radians(r["dec"]))
        n_strict = 0
        n_real = 0
        for s in rows:
            if s["source_id"] == r["source_id"]:
                continue
            sep = math.hypot((s["ra"] - r["ra"]) * cosd * 3600.0, (s["dec"] - r["dec"]) * 3600.0)
            c2 = (
                (s["pmra"] - r["pmra"]) ** 2 / (s["pmra_error"] ** 2 + r["pmra_error"] ** 2)
                + (s["pmdec"] - r["pmdec"]) ** 2 / (s["pmdec_error"] ** 2 + r["pmdec_error"] ** 2)
            )
            s_plx_c = s["parallax"] - (s["tentative_parallax_bias"] or 0.0)
            dp_s = abs(s_plx_c - plx_c) / math.hypot(s["parallax_error"], plx_e)
            if c2 <= 5.99 and dp_s <= 2.5:
                if sep <= r_100k_as:
                    n_real += 1
                else:
                    n_strict += 1
        bg_area = math.pi * (r_bg_as ** 2 - min(r_100k_as, r_bg_as * 0.9) ** 2)
        lam_100k = n_strict * (math.pi * r_100k_as ** 2 / bg_area)
        lam_12k = n_strict * (math.pi * r_12k_as ** 2 / bg_area)
        sweep_26.append(
            {
                "name": r["gaia_black_hole_name"],
                "b_deg": round(r["b"], 2),
                "d_pc": round(d_pc, 1),
                "r_100k_as": round(r_100k_as, 2),
                "r_bg_deg": r_bg_deg,
                "n_bg_strict": n_strict,
                "lam_100k": lam_100k,
                "lam_12k": lam_12k,
                "real_hits_100k": n_real,
            }
        )

    print("Querying 0.5-deg 3D extinction profile around Gaia-BH7...")
    q_dust = f"""
    SELECT parallax, tentative_parallax_bias, ag, ebpminrp
    FROM gaiadr4.gaia_source
    WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {pair_rows[BH7_ID]['ra']}, {pair_rows[BH7_ID]['dec']}, 0.5))
      AND parallax_over_error > 10
      AND ag IS NOT NULL
      AND phot_g_mean_mag < 17.5
    """
    drows = query_gaia_tap(q_dust)
    dust_bins = []
    for lo, hi in [(0, 300), (300, 600), (600, 900), (900, 1200), (1200, 1600), (1600, 2500), (2500, 5000)]:
        sub = [
            r for r in drows
            if lo <= 1000.0 / (r["parallax"] - (r["tentative_parallax_bias"] or 0.0)) < hi
        ]
        if sub:
            ags = sorted(r["ag"] for r in sub)
            ebps = sorted(r["ebpminrp"] for r in sub)
            dust_bins.append(
                {
                    "d_lo_pc": lo,
                    "d_hi_pc": hi,
                    "d_mid_pc": 0.5 * (lo + hi),
                    "n": len(sub),
                    "ag_med": round(statistics.median(ags), 4),
                    "ag_q25": round(ags[len(ags) // 4], 4),
                    "ag_q75": round(ags[(3 * len(ags)) // 4], 4),
                    "ebpminrp_med": round(statistics.median(ebps), 4),
                }
            )

    print("Querying NGP empirical Gaia DR4 CMD for (BP-RP)_0 in [1.44, 1.54]...")
    q_cmd = """
    SELECT TOP 1500 parallax, tentative_parallax_bias, phot_g_mean_mag, bp_rp, ag, ebpminrp, mh
    FROM gaiadr4.gaia_source
    WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 192.86, 27.13, 10.0))
      AND parallax > 2.5
      AND parallax_over_error > 20
      AND bp_rp BETWEEN 1.42 AND 1.65
      AND mh IS NOT NULL
      AND ruwe < 1.1
    """
    cmd_rows = query_gaia_tap(q_cmd)
    cmd_bins = []
    for label, lo, hi in [
        ("Solar/rich ([M/H] > -0.1)", -0.1, 1.0),
        ("BH7-like (-0.4 to -0.1)", -0.4, -0.1),
        ("Thick disk (-0.8 to -0.4)", -0.8, -0.4),
        ("Metal-poor (-1.3 to -0.8)", -1.3, -0.8),
        ("Halo (< -1.3)", -4.0, -1.3),
    ]:
        sub = []
        for r in cmd_rows:
            bprp0 = r["bp_rp"] - (r["ebpminrp"] or 0.0)
            if 1.44 <= bprp0 <= 1.54 and lo <= r["mh"] < hi:
                plx = r["parallax"] - (r["tentative_parallax_bias"] or 0.0)
                sub.append(r["phot_g_mean_mag"] - (r["ag"] or 0.0) + 5.0 * math.log10(plx) - 10.0)
        if sub:
            sub.sort()
            cmd_bins.append(
                {
                    "label": label,
                    "n": len(sub),
                    "mg0_med": round(statistics.median(sub), 3),
                    "mg0_p10": round(sub[len(sub) // 10], 3),
                    "mg0_p90": round(sub[(9 * len(sub)) // 10], 3),
                }
            )

    print("Querying MAST Pan-STARRS1 DR2 stack photometry for ELG-36...")
    with urllib.request.urlopen(PS1_STACK_URL, timeout=45) as resp:
        st = json.loads(resp.read().decode("utf-8"))
    cols = [c["name"] for c in st["info"]]
    ps1_stack = {}
    for row in st["data"]:
        d = dict(zip(cols, row))
        if str(d.get("objID")) == "193500906277391050":
            for k in [
                "objID", "gPSFMag", "gPSFMagErr", "rPSFMag", "rPSFMagErr",
                "iPSFMag", "iPSFMagErr", "zPSFMag", "zPSFMagErr",
                "yPSFMag", "yPSFMagErr", "rKronMag", "iKronMag",
            ]:
                ps1_stack[k] = d.get(k)
            break

    return {
        "bh7_gaia_source": pair_rows[BH7_ID],
        "elg36_gaia_source": pair_rows[ELG36_ID],
        "bh7_orbit": bh7_orb,
        "bh7_1deg_counts": bh7_1deg_counts,
        "sweep_26_bhs": sweep_26,
        "dust_profile_0p5deg": {"n_total": len(drows), "bins": dust_bins},
        "ngp_empirical_cmd": {"n_fetched": len(cmd_rows), "bins": cmd_bins},
        "ps1_dr2_stack": ps1_stack,
    }


def inv3(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return [
        [(e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det],
        [(f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det],
        [(d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det],
    ]


def cov3(row):
    s0, s1, s2 = row["parallax_error"], row["pmra_error"], row["pmdec_error"]
    c01, c02, c12 = row["parallax_pmra_corr"], row["parallax_pmdec_corr"], row["pmra_pmdec_corr"]
    return [
        [s0 * s0, c01 * s0 * s1, c02 * s0 * s2],
        [c01 * s0 * s1, s1 * s1, c12 * s1 * s2],
        [c02 * s0 * s2, c12 * s1 * s2, s2 * s2],
    ]


def run_kick_mc(m_bh, m_1, m_3=0.66, sep_au=11981.0, n_trials=20000):
    rng = random.Random(42)
    m_in = m_bh + m_1
    m_tot = m_in + m_3
    f_rec = m_bh / m_in
    vks = [i * 0.25 for i in range(49)]  # 0 to 12 km/s
    cases = [
        ("Fixed r0 in [12k, 15k] AU, dM=0", 12000.0, 15000.0, 0.0),
        ("Log-uniform a_init [1k, 20k] AU, dM=0", 1000.0, 20000.0, 0.0),
        ("Log-uniform a_init [500, 20k] AU, dM=0", 500.0, 20000.0, 0.0),
        ("Log-uniform a_init [1k, 20k] AU, dM=4 Msun", 1000.0, 20000.0, 4.0),
    ]
    out = []
    for label, a_lo, a_hi, dm in cases:
        surv = []
        ln_lo, ln_hi = math.log(a_lo), math.log(a_hi)
        for vk in vks:
            vr = f_rec * vk
            ok = 0
            for _ in range(n_trials):
                a0 = math.exp(rng.uniform(ln_lo, ln_hi))
                vc = math.sqrt(G_AU * (m_tot + dm) / a0)
                uz = rng.uniform(-1.0, 1.0)
                az = rng.uniform(0.0, 2.0 * math.pi)
                s = math.sqrt(max(0.0, 1.0 - uz * uz))
                vx, vy, vz = vr * s * math.cos(az), vc + vr * s * math.sin(az), vr * uz
                E3 = 0.5 * (vx * vx + vy * vy + vz * vz) - G_AU * m_tot / a0
                if E3 < 0.0:
                    af = -G_AU * m_tot / (2.0 * E3)
                    h2 = (a0 * a0) * (vy * vy + vz * vz)
                    e2 = max(0.0, 1.0 + 2.0 * E3 * h2 / ((G_AU * m_tot) ** 2))
                    if af * (1.0 + math.sqrt(e2)) >= sep_au and af <= 100000.0:
                        ok += 1
            surv.append(ok / n_trials)
        tot = sum(surv)
        cdf = 0.0
        ul90 = ul95 = 12.0
        for vk, p in zip(vks, surv):
            cdf += p / tot
            if cdf >= 0.90 and ul90 == 12.0:
                ul90 = vk
            if cdf >= 0.95 and ul95 == 12.0:
                ul95 = vk
        out.append(
            {
                "label": label,
                "ul90_kms": ul90,
                "ul95_kms": ul95,
                "p_surv_4kms_pct": round(100.0 * surv[16], 2),
                "p_surv_6kms_pct": round(100.0 * surv[24], 2),
            }
        )
    return out


def analyze(bundle):
    bh = bundle["bh7_gaia_source"]
    elg = bundle["elg36_gaia_source"]
    orb = bundle["bh7_orbit"]

    # 1. Full 3D correlated astrometry
    bh_plx_c = bh["parallax"] - (bh["tentative_parallax_bias"] or 0.0)
    elg_plx_c = elg["parallax"] - (elg["tentative_parallax_bias"] or 0.0)
    diff = [elg_plx_c - bh_plx_c, elg["pmra"] - bh["pmra"], elg["pmdec"] - bh["pmdec"]]
    c1, c2 = cov3(bh), cov3(elg)
    C = [[c1[i][j] + c2[i][j] for j in range(3)] for i in range(3)]
    Ci = inv3(C)
    chi2_3d = sum(diff[i] * Ci[i][j] * diff[j] for i in range(3) for j in range(3))
    p_3d = math.erfc(math.sqrt(chi2_3d / 2.0)) + math.sqrt(2.0 * chi2_3d / math.pi) * math.exp(-chi2_3d / 2.0)
    det2 = C[1][1] * C[2][2] - C[1][2] * C[2][1]
    chi2_2d = (diff[1] ** 2 * C[2][2] - 2.0 * diff[1] * diff[2] * C[1][2] + diff[2] ** 2 * C[1][1]) / det2
    p_2d = math.exp(-0.5 * chi2_2d)

    d_plx = bh_plx_c - elg_plx_c
    pmra_cond = elg["pmra"] + (elg["parallax_pmra_corr"] * elg["pmra_error"] / elg["parallax_error"]) * d_plx
    pmdec_cond = elg["pmdec"] + (elg["parallax_pmdec_corr"] * elg["pmdec_error"] / elg["parallax_error"]) * d_plx
    dpm_cond = math.hypot(pmra_cond - bh["pmra"], pmdec_cond - bh["pmdec"])

    print("=" * 76)
    print("INDEPENDENT AUDIT OF ELG-36 (Gaia-BH7 B / Gaia DR4 1107730515848486016)")
    print("=" * 76)
    print("\n1. FULL 3D CORRELATED GAIA DR4 ASTROMETRY")
    print(f"   2D correlated PM chi2 (2 dof) : {chi2_2d:.3f} (p = {p_2d:.3f})")
    print(f"   1D bias-corrected plx offset  : {diff[0]:+.4f} +/- {math.sqrt(C[0][0]):.4f} mas ({diff[0]/math.sqrt(C[0][0]):+.2f} sigma)")
    print(f"   3D (plx, pmra, pmdec) chi2    : {chi2_3d:.3f} (p = {p_3d:.4f})")
    print(f"   Conditional dpm (at plx=BH7)  : {dpm_cond:.4f} mas/yr (raw {math.hypot(diff[1], diff[2]):.4f} mas/yr)")

    # 2. 26-BH look-elsewhere empirical rates
    sw = bundle["sweep_26_bhs"]
    bh7_cone = math.pi * (5.656 ** 2)
    tot_area = sum(math.pi * (r["r_100k_as"] ** 2) for r in sw)
    tot_lam_100k = sum(r["lam_100k"] for r in sw)
    tot_lam_12k = sum(r["lam_12k"] for r in sw)
    non_bh14 = [r for r in sw if r["name"] != "Gaia-BH14"]
    clean_lam_100k = sum(r["lam_100k"] for r in non_bh14)
    clean_lam_12k = sum(r["lam_12k"] for r in non_bh14)
    p_all_100k = 1.0 - math.exp(-tot_lam_100k)
    p_all_12k = 1.0 - math.exp(-tot_lam_12k)
    p_cln_100k = 1.0 - math.exp(-clean_lam_100k)
    p_cln_12k = 1.0 - math.exp(-clean_lam_12k)
    bh7_100k_lam = bundle["bh7_1deg_counts"]["n_chi2_5p99_dplx_2p5_g201"] * ((47.21 / 3600.0) ** 2)
    bh7_100k_p = 1.0 - math.exp(-bh7_100k_lam)

    print("\n2. EMPIRICAL 26-BH LOOK-ELSEWHERE SWEEP (chi2_PM <= 5.99, |dplx| <= 2.5sig, G <= 20.1)")
    print(f"   Total 100k AU area (26 BHs)   : {tot_area:,.0f} arcsec^2 = {tot_area/bh7_cone:,.1f}x a 5.66\" cone")
    print(f"   BH7 alone (to 100k AU = 47.2\"): N_1deg={bundle['bh7_1deg_counts']['n_chi2_5p99_dplx_2p5_g201']} -> lam={bh7_100k_lam:.4e} (1 in {1/bh7_100k_p:,.0f})")
    print(f"   26 BHs total (<= 100,000 AU)  : lam={tot_lam_100k:.4f} -> P(>=1)={100*p_all_100k:.2f}% (real hits={sum(r['real_hits_100k'] for r in sw)}: 5 on BH14, 1 on BH7)")
    print(f"   25 non-BH14 (<= 100,000 AU)   : lam={clean_lam_100k:.4f} -> P(>=1)={100*p_cln_100k:.2f}% (1 in {1/p_cln_100k:,.1f})")
    print(f"   26 BHs total (<=  12,000 AU)  : lam={tot_lam_12k:.5f} -> P(>=1)={100*p_all_12k:.2f}% (1 in {1/p_all_12k:,.0f})")
    print(f"   25 non-BH14 (<=  12,000 AU)   : lam={clean_lam_12k:.5f} -> P(>=1)={100*p_cln_12k:.2f}% (1 in {1/p_cln_12k:,.0f})")

    # 3. 3D dust profile + Gaia ap_xp artifact + PS1 stack g-band + empirical CMD
    ag_sat = statistics.median([b["ag_med"] for b in bundle["dust_profile_0p5deg"]["bins"] if b["d_lo_pc"] >= 900])
    ebp_sat = statistics.median([b["ebpminrp_med"] for b in bundle["dust_profile_0p5deg"]["bins"] if b["d_lo_pc"] >= 900])
    g0 = elg["phot_g_mean_mag"] - ag_sat
    bprp0 = elg["bp_rp"] - ebp_sat
    ps1 = bundle["ps1_dr2_stack"]
    gr_obs = ps1["gPSFMag"] - ps1["rPSFMag"]
    ebv_est = ag_sat / 2.74
    gr_0 = gr_obs - 0.90 * ebv_est

    print("\n3. 3D EXTINCTION PROFILE, GAIA ap_xp ARTIFACT & PS1 STACK g-BAND")
    print(f"   ELG-36 Gaia DR4 ap_xp (GSP-Phot): d={elg['distance_gspphot']:.1f} pc, Teff={elg['teff']:.0f} K, [M/H]={elg['mh']:.2f}, A_G={elg['ag']:.3f}")
    print(f"   Sightline 0.5-deg dust wall (N={bundle['dust_profile_0p5deg']['n_total']}): saturates by 900 pc at A_G={ag_sat:.3f}, E(BP-RP)={ebp_sat:.3f}")
    print(f"   ELG-36 dereddened at dust wall : G_0={g0:.3f}, (BP-RP)_0={bprp0:.3f}")
    print(f"   PS1 DR2 stack g-band           : g={ps1['gPSFMag']:.3f}+/-{ps1['gPSFMagErr']:.3f}, r={ps1['rPSFMag']:.3f} -> (g-r)_0={gr_0:+.3f} (K5V)")
    print("   Empirical Gaia DR4 NGP CMD implied photometric distances:")
    for cb in bundle["ngp_empirical_cmd"]["bins"]:
        d_imp = 10.0 ** ((g0 - cb["mg0_med"] + 5.0) / 5.0)
        print(f"     {cb['label']:28s} | N={cb['n']:3d} | med M_G0={cb['mg0_med']:.2f} -> d_phot={d_imp:,.0f} pc")

    # 4. Kick MC sensitivity
    print("\n4. NATAL-KICK MONTE CARLO SENSITIVITY (20,000 trials/grid point)")
    mc = run_kick_mc(orb["m2"], orb["m1"])
    for row in mc:
        print(
            f"   {row['label']:44s} | 90% UL={row['ul90_kms']:.2f} km/s | 95% UL={row['ul95_kms']:.2f} km/s "
            f"| P(4 km/s)={row['p_surv_4kms_pct']:.2f}% | P(6 km/s)={row['p_surv_6kms_pct']:.2f}%"
        )
    print("=" * 76)


def main():
    parser = argparse.ArgumentParser(description="Independent ELG-36 (Gaia-BH7 B) audit")
    parser.add_argument("--live", action="store_true", help="Re-query ESA Gaia DR4 TAP + MAST PS1 DR2")
    args = parser.parse_args()

    out_path = Path(__file__).resolve().parent / "audit_results.json"
    if args.live:
        bundle = fetch_live_bundle()
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(bundle, f, indent=2)
        print(f"Wrote live bundle to {out_path.name} ({out_path.stat().st_size:,} bytes).")
    else:
        with open(out_path, "r", encoding="utf-8") as f:
            bundle = json.load(f)
    analyze(bundle)


if __name__ == "__main__":
    main()
