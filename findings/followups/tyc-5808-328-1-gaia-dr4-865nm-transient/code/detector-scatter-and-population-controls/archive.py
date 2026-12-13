"""Gaia archive constants and per-bin CCD counts."""

import numpy as np

SID = 6840450861648293504
EVENTS = (61549020668122675, 64137114522928796)
BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
MEAN = "RvsMeanSpectrum"
RV = "RvsEpochParametersSingle"
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
QUERY = f"SELECT * FROM gaiadr4.rvs_transit_description WHERE source_id={SID}"


def counts(row):
    n = np.full(961, row["combined_ccds"], dtype=int)
    if row["index"]:
        n[row["index"]] = row["combined_ccd_in_index"]
    return n
