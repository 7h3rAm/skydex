"""Small synthetic tests for repeated-event and earlier-release comparisons."""

import unittest

import numpy as np

from exclusions import GRID
from followup import BIN, SHIFT, WIDTH, X, fit, leave_out, search_star, window_ok
from previous_release import CENTER, WAVE, summary


class ControlTests(unittest.TestCase):
    def test_leave_out_with_ties(self):
        rng = np.random.default_rng(381)
        for n in (8, 9, 30, 31):
            vals = rng.integers(0, 10, (n, 5, 3)).astype(float)
            exact = np.array(
                [np.median(np.delete(vals, j, axis=0), axis=0) for j in range(n)]
            )
            np.testing.assert_array_equal(leave_out(vals), exact)

    def test_injection(self):
        rng = np.random.default_rng(80)
        y = rng.normal(0, 0.06, (30, 11))
        e = rng.uniform(0.04, 0.09, (30, 11))
        a0, s0, _ = fit(y, e)
        g = np.exp(-0.5 * ((X - SHIFT) / WIDTH) ** 2)
        a1, s1, _ = fit(y + 0.25 * g + 0.1, e)
        np.testing.assert_allclose(a1 - a0, 0.25)
        np.testing.assert_allclose(s0, s1)

    def test_mask(self):
        ok = np.ones((2, len(GRID)), dtype=bool)
        ok[0, BIN - 11] = False
        self.assertTrue(window_ok(ok, 5)[0, BIN])
        self.assertFalse(window_ok(ok, 25)[0, BIN])
        self.assertFalse(window_ok(ok, 25)[1, 24])
        self.assertTrue(window_ok(ok, 25)[1, 935])
        self.assertFalse(window_ok(ok, 25)[1, 936])

    def test_field_both_signs(self):
        f = np.ones((12, len(GRID)))
        g = np.exp(-0.5 * ((np.arange(len(GRID)) - BIN) / WIDTH) ** 2)
        f[0] += 0.4 * g
        f[1] -= 0.4 * g
        e = np.full_like(f, 0.06)
        rows, n, _, _ = search_star(
            f, e, np.ones_like(f, bool), e[:, 0], 17, np.arange(len(f))
        )
        self.assertEqual(n, len(f))
        # A strong line can create a spurious opposite-sign score next to it
        # when fitting a floating baseline. The shape test must reject those.
        self.assertTrue(
            all(r["reduced_chi2"] > 1.5 for r in rows if r["center_nm"] != GRID[BIN])
        )
        rows = [
            r for r in rows if r["reduced_chi2"] <= 1.5 and r["wing_outliers"] in (0, 1)
        ]
        self.assertEqual(len(rows), 2)
        self.assertAlmostEqual(rows[0]["score"], -rows[1]["score"])
        self.assertAlmostEqual(rows[0]["amplitude"], 0.4)
        self.assertAlmostEqual(rows[0]["center_nm"], GRID[BIN])

    def test_dr3_window(self):
        err = np.ones_like(WAVE)
        err[CENTER - 4 : CENTER + 5] = 1.7
        err[:60] = 10
        result = summary(err)
        self.assertAlmostEqual(result["window_ratio"], 1.7)
        self.assertAlmostEqual(result["largest_center_nm"], 865.68)
        err[CENTER] = np.nan
        self.assertIsNone(summary(err))
