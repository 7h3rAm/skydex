#!/usr/bin/env python3
"""Fetch the three public Gaia DR4 samples used by audit.py (ESA Gaia archive TAP, no login).

  triples_*.csv   resolved pairs (nss_resolved_pair, any model except ResolvedPairFixed) in which either
                  component has an astrometric orbit in nss_two_body_orbit, joined to gaia_source for both
                  stars. No quality cuts in the query; audit.py applies them.
  accel_*.csv     primaries that carry both an inner orbit and an acceleration fitted by the resolved-pair
                  pipeline (DiverseAcceleration / DiverseJerk). Used to check the inclination sign convention.
  optical_*.csv   chance-alignment pairs (optical_pair) in which one star has an astrometric orbit. Null test.

Usage: python3 fetch_samples.py <data_dir>
Queries are sliced by parallax because the synchronous endpoint silently truncates at 50,000 rows.
"""
import os
import sys
import time

import requests

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
UA = {"User-Agent": "research-audit-script/1.0"}
ROW_CAP = 50000
ORBIT_TYPES = "('Orbital','AstroSpectroSB1','AstroSpectroSB2')"


def run(adql, timeout=600):
    for attempt in range(4):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                              headers=UA, timeout=timeout)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return r.text
            print("  bad response", r.status_code, r.text[:200].replace("\n", " "), flush=True)
        except Exception as e:  # network errors: retry
            print("  error", repr(e)[:200], flush=True)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError("Gaia archive query failed after 4 attempts")


def fetch(out_dir, name, adql):
    fn = os.path.join(out_dir, name)
    if os.path.exists(fn) and os.path.getsize(fn) > 100:
        n = sum(1 for _ in open(fn)) - 1
        print(f"{name}: {n} rows (cached)", flush=True)
        return n
    t0 = time.time()
    txt = run(adql)
    n = txt.count("\n") - 1
    if n >= ROW_CAP:
        raise RuntimeError(f"{name}: {n} rows reaches the {ROW_CAP}-row cap; use narrower parallax slices")
    with open(fn, "w") as f:
        f.write(txt)
    print(f"{name}: {n} rows in {time.time() - t0:.0f} s", flush=True)
    return n


TRIPLE_COLS = """rp.source_id AS sid1, rp.source_id_secondary AS sid2, rp.solution_type AS rp_type, rp.separation,
 rp.separation_au, rp.position_angle, rp.pmra_diff, rp.pmdec_diff, rp.pmra_diff_error, rp.pmdec_diff_error,
 t.solution_type AS tb_type, t.period, t.eccentricity, t.significance, t.inclination, t.inclination_error,
 t.a_thiele_innes AS ti_a, t.b_thiele_innes AS ti_b, t.f_thiele_innes AS ti_f, t.g_thiele_innes AS ti_g,
 t.pmra AS tb_pmra, t.pmdec AS tb_pmdec, t.pmra_error AS tb_epmra, t.pmdec_error AS tb_epmdec,
 t.parallax AS tb_plx, t.parallax_error AS tb_eplx,
 g1.ra AS ra1, g1.dec AS dec1, g1.pmra AS pmra1, g1.pmdec AS pmdec1, g1.pmra_error AS epmra1, g1.pmdec_error AS epmdec1,
 g2.ra AS ra2, g2.dec AS dec2, g2.pmra AS pmra2, g2.pmdec AS pmdec2, g2.pmra_error AS epmra2, g2.pmdec_error AS epmdec2"""
TRIPLE_SLICES = [(1, 1.5), (1.5, 2), (2, 2.5), (2.5, 3), (3, 4), (4, 5), (5, 7), (7, 10), (10, 20), (20, 100000)]
ACCEL_SLICES = [(1, 1.5), (1.5, 2), (2, 3), (3, 5), (5, 100000)]
OPTICAL_SLICES = [(1, 1.5), (1.5, 2.5), (2.5, 5), (5, 100000)]


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    total = {"triples": 0, "accel": 0, "optical": 0}
    for side, col in (("P", "source_id"), ("S", "source_id_secondary")):
        for lo, hi in TRIPLE_SLICES:
            total["triples"] += fetch(out_dir, f"triples_{side}_{lo}_{hi}.csv", f"""SELECT {TRIPLE_COLS}
              FROM gaiadr4.nss_resolved_pair rp
              JOIN gaiadr4.nss_two_body_orbit t ON rp.{col} = t.source_id
              JOIN gaiadr4.gaia_source g1 ON rp.source_id = g1.source_id
              JOIN gaiadr4.gaia_source g2 ON rp.source_id_secondary = g2.source_id
              WHERE rp.solution_type <> 'ResolvedPairFixed' AND t.solution_type IN {ORBIT_TYPES}
                AND rp.parallax >= {lo} AND rp.parallax < {hi}""")
    for lo, hi in ACCEL_SLICES:
        total["accel"] += fetch(out_dir, f"accel_P_{lo}_{hi}.csv", f"""SELECT rp.source_id AS sid1,
              rp.solution_type AS rp_type, rp.pmra_primary, rp.pmdec_primary, rp.pmra_primary_error, rp.pmdec_primary_error,
              rp.acceleration_ra_primary AS acc_ra, rp.acceleration_dec_primary AS acc_dec,
              rp.acceleration_ra_primary_error AS eacc_ra, rp.acceleration_dec_primary_error AS eacc_dec,
              t.period, t.inclination, t.inclination_error, t.significance, t.pmra AS tb_pmra, t.pmdec AS tb_pmdec
              FROM gaiadr4.nss_resolved_pair rp JOIN gaiadr4.nss_two_body_orbit t ON rp.source_id = t.source_id
              WHERE rp.solution_type IN ('DiverseAcceleration','DiverseJerk') AND t.solution_type IN {ORBIT_TYPES}
                AND rp.parallax >= {lo} AND rp.parallax < {hi}""")
    for side, col, other in (("P", "source_id", "source_id_secondary"), ("S", "source_id_secondary", "source_id")):
        for lo, hi in OPTICAL_SLICES:
            total["optical"] += fetch(out_dir, f"optical_{side}_{lo}_{hi}.csv", f"""SELECT t.source_id AS host,
              g2.source_id AS other, t.ra, t.dec, t.pmra, t.pmdec, t.pmra_error, t.pmdec_error, t.parallax, t.parallax_error,
              t.inclination, t.inclination_error, t.significance, t.period, g2.ra AS ra2, g2.dec AS dec2,
              g2.pmra AS pmra2, g2.pmdec AS pmdec2, g2.pmra_error AS epmra2, g2.pmdec_error AS epmdec2
              FROM gaiadr4.optical_pair op JOIN gaiadr4.nss_two_body_orbit t ON op.{col} = t.source_id
              JOIN gaiadr4.gaia_source g2 ON op.{other} = g2.source_id
              WHERE t.solution_type IN {ORBIT_TYPES} AND t.inclination IS NOT NULL
                AND t.parallax >= {lo} AND t.parallax < {hi} AND g2.pmra IS NOT NULL""")
    print("rows fetched:", total)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
