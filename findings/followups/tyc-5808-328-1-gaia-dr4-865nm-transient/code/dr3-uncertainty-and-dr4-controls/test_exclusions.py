"""Synthetic and atomic consistency tests. No network or archive needed."""

import unittest

import numpy as np

from exclusions import GRID, data, fit, ratios, templates
from frame import calc


class LineTests(unittest.TestCase):
    def test_common_upper(self):
        for ion, expected in (("N III", 0.500082), ("S I", 5.547052)):
            lines = data()[ion]
            self.assertEqual(lines[0]["upper_cm"], lines[1]["upper_cm"])
            for t in (5000, 20000):
                self.assertAlmostEqual(ratios(lines, t)[1], expected, places=5)

    def test_overlapping_lines(self):
        for name in ("N III", "C III", "S I"):
            lines = data()[name]
            w = np.array([float(l["ritz_nm"]) for l in lines])
            r = ratios(lines, 10000)
            pix, model = templates(w, r, 865.59, 1.27, 5, True)
            f = np.ones((12, len(GRID)))
            f[:2, pix] += 0.32 * (model[:, 0] + model[:, 1])
            got = fit(
                (f, 0.05 * np.ones_like(f), np.ones_like(f, dtype=bool), [0, 1]),
                w,
                r,
                865.59,
                1.27,
                5,
                True,
            )
            self.assertAlmostEqual(got["primary"], 0.32)
            self.assertAlmostEqual(got["companion"], 0.32 * r[1])
            self.assertAlmostEqual(got["mismatch"], 0.0)

    def test_observer_sign(self):
        v = np.array([-30.0, -22.0])
        f = np.ones((12, len(GRID)))
        pos = 865.665 * (1 + v / 299792.458)
        f[:2] += 0.3 * np.exp(-0.5 * ((GRID - pos[:, None]) / (0.025 * 1.27)) ** 2)
        got = calc(
            (f, 0.05 * np.ones_like(f), np.ones_like(f, dtype=bool), [0, 1]),
            v,
            1.27,
            5,
            False,
        )
        self.assertGreater(got["fitted_delta_pm"], 22)
        self.assertLess(got["delta_chi2_observer"], 0.01)
        self.assertGreater(got["delta_chi2_bary"], 1)
