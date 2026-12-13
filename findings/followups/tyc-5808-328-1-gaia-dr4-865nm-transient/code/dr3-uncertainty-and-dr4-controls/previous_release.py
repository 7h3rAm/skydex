"""Check the earlier Gaia DR3 combination for excess dispersion near 865.68 nm."""

import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
import requests

from archive import SID, get

HERE = Path(__file__).parent
FILE = "RvsMeanSpectrum_777231-778401.csv.gz"
URL = "https://cdn.gea.esac.esa.int/Gaia/gdr3/Spectroscopy/rvs_mean_spectrum/" + FILE
MD5 = "00bedb7dff31daa44d839ae8fa571aff"
WAVE = 846 + np.arange(2401) * 0.01
INTERIOR = slice(63, -63)
CENTER = 1968


def download(cache):
    path = cache / FILE
    if not path.exists():
        response = requests.get(URL, timeout=120)
        response.raise_for_status()
        path.with_suffix(".part").write_bytes(response.content)
        path.with_suffix(".part").replace(path)
    if hashlib.md5(path.read_bytes(), usedforsecurity=False).hexdigest() != MD5:
        raise ValueError(f"DR3 archive checksum mismatch: {path}")
    return path


def summary(err, half=4):
    """Mean published error / median interior error at fixed and best locations."""
    core = err[INTERIOR]
    if not np.all(np.isfinite(core) & (core > 0)):
        return None
    baseline = np.median(core)
    avg = (
        np.convolve(core, np.ones(2 * half + 1) / (2 * half + 1), mode="valid")
        / baseline
    )
    fixed = CENTER - INTERIOR.start - half
    return {
        "median_error": float(baseline),
        "window_ratio": float(avg[fixed]),
        "largest_ratio": float(avg.max()),
        "largest_center_nm": float(WAVE[avg.argmax() + INTERIOR.start + half]),
        "largest_single_ratio": float(core.max() / baseline),
    }


def compare(cache):
    get(cache)
    rows = []
    with gzip.open(download(cache), "rt") as stream:
        for row in csv.DictReader(line for line in stream if not line.startswith("#")):
            e = np.fromstring(row["flux_error"][1:-1], sep=",")
            assert len(e) == len(WAVE)
            info = summary(e)
            if info is None:
                continue
            record = {
                "source_id": row["source_id"],
                "ccds": int(row["combined_ccds"]),
                **info,
            }
            if int(row["source_id"]) == SID:
                candidate = record
                flux = np.fromstring(row["flux"][1:-1], sep=",")
                target_error = e
                dr3 = [
                    int(row[k])
                    for k in ("combined_transits", "combined_ccds", "deblended_ccds")
                ]
            rows.append(record)
    other = [r for r in rows if int(r["source_id"]) != SID]
    matched = [
        r for r in other if 30 <= r["ccds"] <= 60 and 0.01 <= r["median_error"] <= 0.02
    ]

    def characterize(pool):
        return {
            "stars": len(pool),
            "as_high_same_window": sum(
                r["window_ratio"] >= candidate["window_ratio"] for r in pool
            ),
            "as_high_any_window": sum(
                r["largest_ratio"] >= candidate["window_ratio"] for r in pool
            ),
            "highest_same_window": max(r["window_ratio"] for r in pool),
        }

    top = np.argsort(-target_error[INTERIOR])[:10] + INTERIOR.start
    # 2017-05-28 is the end of DR3. There is no visit on the boundary date.
    t = pq.read_table(cache / "sky.parquet", filters=[("source_id", "=", SID)])
    before = t.filter(
        t["obs_time_rv"].to_numpy()
        < float((np.datetime64("2017-05-29") - np.datetime64("2010-01-01")).astype(int))
    )
    dr4 = [
        len(before),
        sum(before["combined_ccds"].to_pylist()),
        sum(before["deblended_ccds"].to_pylist()),
    ]
    report = {
        "target": candidate,
        "dr3_transits_ccds_deblended": dr3,
        "dr4_same_dates_transits_ccds_deblended": dr4,
        "highest_error_bins_nm": np.round(WAVE[top], 2).tolist(),
        "other_stars": characterize(other),
        "matched_stars": characterize(matched),
    }
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    with (out / "dr3_target.csv").open("w", newline="") as fp:
        writer = csv.writer(fp, lineterminator="\n")
        writer.writerow(["rest_nm", "mean_flux", "flux_error"])
        writer.writerows(zip(WAVE.round(2), flux, target_error))
    with (out / "dr3_controls.csv").open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    txt = json.dumps(report, indent=2)
    (out / "dr3.json").write_text(txt + "\n")
    print(txt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    compare(parser.parse_args().cache)
