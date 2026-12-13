"""Offline checks of the wider search, data products, and the conditional models."""

import csv
import json
import unittest

import numpy as np
from archive import EVENTS, SID
from population import local_fit, residual
from population_data import OUT


def read(name):
    with (OUT / name).open() as f:
        return list(csv.DictReader(f))


class TestExtended(unittest.TestCase):
    def test_leave_one_out(self):
        rng = np.random.default_rng(99)
        f = rng.integers(3, 15, (14, 70)).astype(float)
        good = rng.random(f.shape) > 0.16
        res, ref, n = residual(f, good)
        for i in range(14):
            for j in np.where(good[i] & (n >= 8))[0]:
                valid = good[:, j].copy()
                valid[i] = False
                self.assertAlmostEqual(res[i, j], f[i, j] - np.median(f[valid, j]))
                self.assertAlmostEqual(ref[j], np.median(f[good[:, j], j]))

    def test_injection_and_offsets(self):
        x = np.arange(33)
        center = np.array([14.5, 16.1])
        f = 0.04 + 0.3 * np.exp(-0.5 * ((x - center[:, None]) / 1.27) ** 2)
        z, a, q = local_fit(f, np.full(f.shape, 0.03), np.arange(2), center)
        np.testing.assert_allclose(a, 0.3)
        self.assertTrue(np.all(z > 10))
        self.assertTrue(np.all(q < 1.0e-20))

    def test_control_membership_and_repeat(self):
        hits = read("screened_peaks.csv")
        self.assertTrue(
            all(r["original"] == "True" for r in hits if int(r["source"]) == SID)
        )
        primary = [
            r for r in hits if int(r["source"]) == SID and float(r["score"]) >= 5
        ]
        self.assertEqual({int(r["transit_id"]) for r in primary}, set(EVENTS))
        for sign in (1, -1):
            unique = [
                (r["source"], r["day"]) for r in hits if sign * float(r["score"]) > 0
            ]
            self.assertEqual(len(unique), len(set(unique)))
        summary = json.loads((OUT / "population.json").read_text())
        self.assertEqual(summary["other_stars"], 4852)
        self.assertEqual(summary["other_visits"], 109749)
        self.assertTrue(all(v["repeat_4"] == 0 for v in summary["frames"].values()))
        self.assertEqual(
            sum(r["original"] == "False" and float(r["score"]) >= 5 for r in hits), 165
        )

    def test_variance(self):
        v = read("variance_comparison.csv")
        for method in ("linear", "nearest", "cubic"):
            row = next(
                r
                for r in v
                if r["selection"] == "all"
                and r["method"] == method
                and r["sign"] == "1"
                and float(r["score"]) == 5
            )
            self.assertEqual(int(row["events"]), 30)
            self.assertEqual(int(row["at_least_target"]), 7)
            self.assertTrue(1.28 < float(row["target_ratio"]) < 1.32)

    def test_geometry(self):
        a = read("geometry.csv")
        for r in read("drift.csv"):
            event = r["event"]
            geom = next(
                k for k in a if k["event"] == event and k["own_field"] == "True"
            )
            self.assertLess(
                abs(float(geom["scan_deg"]) - float(r["astrometric_pa"])), 0.02
            )
            self.assertGreater(float(r["onboard_closest"]), 5)
            self.assertEqual(r["projected_bright_5"], "0")

    def test_lines_and_coverage(self):
        ne = read("neon_branches.csv")
        self.assertAlmostEqual(
            sum(float(r["photons_per_primary"]) for r in ne if r["kind"] == "cascade"),
            1,
        )

        for r in ne:
            if r["kind"] == "same upper":
                self.assertAlmostEqual(
                    float(r["energy_per_primary"]),
                    float(r["A_per_second"])
                    / 4.06e7
                    * 865.67602
                    / float(r["rest_vacuum_nm"]),
                )

    def test_comparison_counts(self):
        details = read("blind_variance.csv")
        for method in ("linear", "cubic", "nearest"):
            complete = [
                r for r in details if r["method"] == method and r["complete"] == "True"
            ]
            (threshold,) = {
                float(r["ratio"])
                for r in complete
                if r["target"] == "True" and float(r["score"]) >= 5
            }
            controls = [
                r for r in complete if float(r["score"]) >= 5 and r["target"] == "False"
            ]
            self.assertEqual(len({r["source"] for r in controls}), 30)
            self.assertEqual(sum(float(r["ratio"]) >= threshold for r in controls), 7)
            flagged = [
                r
                for r in controls
                if r["variable"] == "NON_VARIABLE" and r["same_status"] == "True"
            ]
            self.assertEqual(len(flagged), 12)
            self.assertEqual(sum(float(r["ratio"]) >= threshold for r in flagged), 3)
            self.assertTrue(
                all(
                    float(r["ratio"]) < threshold
                    for r in complete
                    if float(r["score"]) <= -5 and r["target"] == "False"
                )
            )

    def test_pair_recovery(self):
        primary = [
            r
            for r in read("pair_recovery.csv")
            if float(r["first"]) == 0.236 and float(r["second"]) == 0.36
        ]
        self.assertEqual(len(primary), 6)
        for r in primary:
            self.assertAlmostEqual(
                float(r["paired_star_mean"]),
                0.41 if r["score"] == "4" else 0.29,
                delta=0.005,
            )


if __name__ == "__main__":
    unittest.main()
