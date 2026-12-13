"""Get Gaia transit metadata, nearby detections and variability flags from ESA TAP."""

import csv
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor

import requests
from archive import EVENTS, QUERY, TAP
from population_data import D
from population_report import save

CENTERS = {
    "target": (329.553383, -13.903026),
    "field1": (82.78, -18.95),
    "field2": (230.58, 58.63),
}


def fields():
    yield "ccd", QUERY
    for k, (r, d) in CENTERS.items():
        radius = 0.058 if k == "target" else 0.16
        yield (
            k,
            f"SELECT TOP 5000 source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,phot_rp_mean_mag,ref_epoch FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},{radius}))",
        )
    for i, event in enumerate(EVENTS, 1):
        for name, table, width in (
            ("af", "onboard_detection_af_xp", 10000),
            ("onboard", "onboard_detection_rvs", 20000),
        ):
            low = ((event >> 17) - width) << 17
            high = ((event >> 17) + width) << 17
            yield (
                f"{name}{i}",
                f"SELECT TOP 5000 * FROM gaiadr4.{table} WHERE transit_id BETWEEN {low} AND {high}",
            )


def metadata(peaks):
    for name, key, cols, table in [
        (
            "status",
            "transit_id",
            "source_id,transit_id,ccd_status",
            "rvs_transit_description",
        ),
        ("variable", "source", "source_id,phot_variable_flag", "all_source_flags"),
    ]:
        ids = sorted({r[key] for r in peaks}, key=int)
        for i in range(0, len(ids), 180):
            group = ",".join(ids[i : i + 180])
            field = "source_id" if key == "source" else key
            yield (
                f"{name}_{hashlib.sha256(group.encode()).hexdigest()[:16]}",
                f"SELECT {cols} FROM gaiadr4.{table} WHERE {field} IN ({group})",
            )


def obtain(job):
    name, query = job
    dest = D / (name + ".csv")
    if dest.exists():
        return
    for n in range(3):
        try:
            response = requests.get(
                TAP,
                params={
                    "QUERY": query,
                    "LANG": "ADQL",
                    "REQUEST": "doQuery",
                    "FORMAT": "csv",
                    "MAXREC": 5000,
                },
                timeout=(12, 90),
            )
            response.raise_for_status()
            body = response.text
            lines = body.splitlines()
            if not 2 <= len(lines) <= 5000 or not (
                {"source_id", "transit_id"} & set(lines[0].split(","))
            ):
                raise ValueError(f"Check response for {name}")
            dest.write_text(body)
            return
        except (requests.RequestException, ValueError):
            if n == 2:
                raise
            time.sleep(2**n)


def main():
    with (D / "peaks.csv").open() as f:
        peaks = list(csv.DictReader(f))
    tasks = list(metadata(peaks))
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(obtain, list(fields()) + tasks))
    statuses = {}
    flags = {}
    for name, _ in tasks:
        with (D / (name + ".csv")).open() as f:
            for r in csv.DictReader(f):
                if name.startswith("status"):
                    statuses[r["source_id"], r["transit_id"]] = (
                        r["ccd_status"].strip("() ").replace(" ", "")
                    )
                else:
                    flags[r["source_id"]] = r["phot_variable_flag"]
    for r in peaks:
        r["variability"] = flags[r["source"]]
        r["status"] = statuses[r["source"], r["transit_id"]]
    save("screened_peaks.csv", peaks)


if __name__ == "__main__":
    main()
