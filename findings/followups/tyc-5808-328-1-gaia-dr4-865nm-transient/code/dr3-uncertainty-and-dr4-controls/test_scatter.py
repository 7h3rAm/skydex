"""Synthetic checks of the statistic and wavelength mapping, independent of ESA access."""

import unittest

import numpy as np
import pyarrow as pa

from scatter import CENTER, WAVE, decompose, resample


class CheckScatter(unittest.TestCase):
    def test_concentrated_signal(self):
        # Construct two data sets with identical epoch spectra but different CCD variance.
        for concentration in ([0.2, 0.2, 0.2], [0.6, 0.0, 0.0]):
            raw = np.ones((4, 3, 961))
            raw[0, :, CENTER] += concentration
            sample = raw.reshape(-1, 961)
            t = pa.table(
                {
                    "flux": raw.mean(1).tolist(),
                    "transit_id": range(4),
                    "combined_ccds": [3] * 4,
                }
            )
            m = {
                "combined_transits": 4,
                "combined_ccds": 12,
                "combination_method": 1,
                "index": None,
                "flux": sample.mean(0),
                "flux_error": sample.std(0) / np.sqrt(12),
            }
            d = decompose(t, m, dict.fromkeys(range(4), 0.0))
            expected = ((raw - raw.mean(1, keepdims=True)) ** 2).sum((0, 1))
            np.testing.assert_allclose(
                d["residual"][25:936], expected[25:936], atol=1e-11
            )
            self.assertAlmostEqual(
                d["residual"][CENTER], 0 if concentration[0] == 0.2 else 0.24
            )

    def test_rest_frame_sign(self):
        rv = np.array([-32.0, 10.0])
        sampled = WAVE[None, :] / (1 + rv[:, None] / 299792.458)
        for method in ("linear", "cubic"):
            s = resample(sampled, rv, method)
            np.testing.assert_allclose(
                s[:, 25:-25], np.tile(WAVE[25:-25], (2, 1)), rtol=1e-11
            )


if __name__ == "__main__":
    unittest.main()
