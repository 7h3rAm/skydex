"""Use empirical AF1 time and across-scan mappings for BOTH fields, plus RVS logs."""

import ast
import csv

import fsspec
import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
from archive import BASE, EVENTS, SID
from population_data import OUT, D, download
from population_report import save


def coords(v):
    return float(v["ra_low_precision"]), float(v["dec_low_precision"])


def offset(ra, dec, r0, d0):
    return np.column_stack(
        [
            (np.array(ra) - r0) * 3600 * np.cos(np.deg2rad(d0)),
            (np.array(dec) - d0) * 3600,
        ]
    )


def fit(center, rows, target):
    # Estimate mapping locally from detections on the same row and field.
    xy = offset(*zip(*(coords(r) for r in rows)), *center)
    design = np.column_stack((np.ones(len(xy)), xy))
    ref = int(target["transit_id"])

    def detector(row):
        v = int(row["transit_id"])
        t = ((v >> 17) - (ref >> 17)) * 0.0002048 + (
            int(row["res_ref_time"]) - int(target["res_ref_time"])
        ) * 5.0e-8
        return t * 60, ((v & 4095) - (ref & 4095)) * 0.1768

    obs = np.array([detector(row) for row in rows])
    keep = np.ones(len(rows), bool)
    for _ in range(4):
        model = np.linalg.lstsq(design[keep], obs[keep], rcond=None)[0]
        delta = np.linalg.norm(design @ model - obs, axis=1)
        keep = delta < max(0.6, 4 * np.median(delta))
    assert keep.sum() > 12
    return model, obs, np.percentile(delta[keep], 95), int(keep.sum())


def main():
    summaries = []
    nearby = []
    encounters = []
    for i, targetid in enumerate(EVENTS, 1):

        def read(name):
            with (D / name).open() as f:
                return list(csv.DictReader(f))

        af = read(f"af{i}.csv")
        rv = read(f"onboard{i}.csv")
        target = next(r for r in af if int(r["transit_id"]) == targetid)
        info = next(r for r in rv if int(r["transit_id"]) == targetid)
        field = (targetid >> 15) & 3
        for side in [field, 1 - field]:

            def select(r, side=side, targetid=targetid):
                v = int(r["transit_id"])
                return (
                    not int(r["virtual_object_flag"])
                    and (v >> 15) & 3 == side
                    and (v >> 12) & 7 == (targetid >> 12) & 7
                )

            rows = [r for r in af if select(r)]
            r0, d0 = np.median([coords(r) for r in rows], axis=0)
            model, _obs, err, num = fit((r0, d0), rows, target)
            cen = -model[0] @ np.linalg.inv(model[1:])
            rcen = r0 + cen[0] / (3600 * np.cos(np.deg2rad(d0)))
            dcen = d0 + cen[1] / 3600
            same = field == side
            stars = read("target.csv" if same else f"field{i}.csv")
            year = [2016.87, 2017.0][i - 1]
            east, north = offset(
                [float(s["ra"]) for s in stars],
                [float(s["dec"]) for s in stars],
                r0,
                d0,
            ).T
            for j, s in enumerate(stars):
                east[j] += float(s["pmra"] or 0) * (year - float(s["ref_epoch"])) / 1000
                north[j] += (
                    float(s["pmdec"] or 0) * (year - float(s["ref_epoch"])) / 1000
                )
            est = np.column_stack((np.ones(len(stars)), east, north)) @ model
            close = []
            for (al, ac), s in zip(est, stars):
                if int(s["source_id"]) == 6840450861648293504:
                    continue
                if abs(al) <= 90 and abs(ac) <= 60:
                    close.append((abs(ac), float(s["phot_g_mean_mag"] or np.nan)))
                    nearby.append(
                        {
                            "event": i,
                            "own_field": same,
                            "source": s["source_id"],
                            "G": s["phot_g_mean_mag"],
                            "RP": s["phot_rp_mean_mag"],
                            "along_proxy": al,
                            "across_proxy": ac,
                        }
                    )
            for r in rv:
                if not select(r) or int(r["transit_id"]) == targetid:
                    continue
                v = int(r["transit_id"])
                dt = ((v >> 17) - (targetid >> 17)) * 0.0002048 + (
                    int(r["res_ref_time"]) - int(info["res_ref_time"])
                ) * 5.0e-8
                corrected = (
                    dt - (int(r["rvs_offset"]) - int(info["rvs_offset"])) * 0.0009828
                )
                encounters.append(
                    {
                        "event": i,
                        "own_field": same,
                        "transit": str(v),
                        "G_RVS": 21 - int(r["rvs_mag"]) / 64,
                        "dt": dt,
                        "adjusted_dt": corrected,
                        "along_proxy": corrected * 60,
                        "across_proxy": ((v & 4095) - (targetid & 4095)) * 0.1768,
                        "ra": r["ra_low_precision"],
                        "dec": r["dec_low_precision"],
                    }
                )
            inside = [
                r
                for r in encounters
                if r["event"] == i
                and r["own_field"] == same
                and abs(r["along_proxy"]) < 90
            ]
            summaries.append(
                {
                    "event": i,
                    "own_field": same,
                    "row": targetid >> 12 & 7,
                    "fit_count": num,
                    "residual95": err,
                    "ra_center": rcen,
                    "dec_center": dcen,
                    "scan_deg": np.degrees(np.arctan2(model[1, 0], model[2, 0])),
                    "near_RVS": len(inside),
                    "minimum_rvs_ac": min(
                        [abs(r["across_proxy"]) for r in inside], default=None
                    ),
                    "catalog_inside_5": sum(ac <= 5 for ac, g in close),
                    "catalog_bright_inside_5": sum(
                        ac <= 5 and g < 16 for ac, g in close
                    ),
                    "catalog_closest": min(close, default=(None, None))[0],
                }
            )
    for path, v in [
        ("geometry.csv", summaries),
        ("projected.csv", nearby),
        ("onboard.csv", encounters),
    ]:
        save(path, v)


def extract(name, sid=SID, region="B313", field=False):
    url = BASE + "Golden_sample/" + name + "/"
    path = D / (name + ("-" + region if field else "-star") + ".parquet")
    if path.exists():
        return pq.read_table(path)
    manifest = D / (name + ".txt")
    download(url + "_MD5SUM.txt", manifest)
    files = [
        s.split()[1][2:]
        for s in manifest.read_text().splitlines()
        if f"region={region}/" in s
    ]
    low = 0
    high = len(files)
    while low < high:
        i = (low + high) // 2
        with fsspec.open(
            url + files[i], "rb", block_size=262144, cache_type="bytes"
        ) as fp:
            p = pq.ParquetFile(fp)
            parts = []
            for j in range(p.num_row_groups):
                group = p.metadata.row_group(j)
                c = next(
                    group.column(k)
                    for k in range(group.num_columns)
                    if group.column(k).path_in_schema == "source_id"
                )
                if c.statistics.min <= sid <= c.statistics.max:
                    t = p.read_row_group(j)
                    if field:
                        side = 1 if region == "5021" else 2
                        with (D / f"field{side}.csv").open() as f:
                            ids = [int(r["source_id"]) for r in csv.DictReader(f)]

                        parts.append(
                            t.filter(pc.is_in(t["source_id"], value_set=pa.array(ids)))
                        )
                    else:
                        parts.append(t.filter(pc.equal(t["source_id"], sid)))
            if parts:
                table = pa.concat_tables(parts)
                assert len(table) > 0
                pq.write_table(table, path)
                return table
            if sid > c.statistics.max:
                low = i + 1
            else:
                high = i
    raise ValueError(name)


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def drift():
    obs = extract("EpochAstrometryGoldenSample").to_pylist()
    rvs = {int(r["transit_id"]): r for r in read(D / "ccd.csv")}
    summary = []
    rows = []
    for i, (sid, reg, t) in enumerate(
        zip([2968937929099373184, 1614697941389954560], ["5021", "230"], EVENTS), 1
    ):
        target = next(r for r in obs if r["transit_id"] == t)
        opposite = extract("EpochAstrometryGoldenSample", sid, reg, True)
        others = [
            r
            for r in opposite.to_pylist()
            if abs((r["transit_id"] >> 17) - (t >> 17)) < 50000
            and r["transit_id"] >> 12 & 7 == t >> 12 & 7
            and (r["transit_id"] >> 15 & 1) != (t >> 15 & 1)
        ]
        rate = np.median([r["ac_rate"] for r in others])
        own = target["ac_rate"]
        # OBMT seconds since AF1 reference. Relative AC rate assumed constant over ~76 s.
        dt = (
            np.array(ast.literal_eval(rvs[t]["ccd_obs_times"])) * 1.0e-9
            - (t >> 17) * 0.0002048
        )
        delta = (rate - own) * dt * 0.1768
        for name in ["projected", "onboard"]:
            for v in read(OUT / (name + ".csv")):
                if int(v["event"]) != i or abs(float(v["along_proxy"])) > 90:
                    continue
                same = v["own_field"] == "True"
                across = float(v["across_proxy"]) + delta * (not same)
                rows.append(
                    {
                        "event": i,
                        "table": name,
                        "own_field": same,
                        "id": v.get("source", v.get("transit")),
                        "magnitude": v.get("G", v.get("G_RVS")),
                        "along": v["along_proxy"],
                        "af1_ac": v["across_proxy"],
                        "rvs1_ac": across[0],
                        "rvs2_ac": across[1],
                        "rvs3_ac": across[2],
                        "min_sep": np.min(abs(across)),
                    }
                )
        r = {
            "event": i,
            "transit": t,
            "astrometric_pa": np.nanmedian(target["scan_pos_angle"]),
            "blended": target["blended"],
            "multipeak": target["multipeak"],
            "used_al": sum(target["used_by_agis_al"]),
            "same_rate": own,
            "other_rate": rate,
            "other_traces": len(others),
            "other_rate_std": np.std([a["ac_rate"] for a in others]),
            "first_dt": dt[0],
            "last_dt": dt[2],
            "first_shift": delta[0],
            "last_shift": delta[2],
        }
        for name in ["onboard", "projected"]:
            subset = [v for v in rows if v["event"] == i and v["table"] == name]
            r[name + "_closest"] = min(v["min_sep"] for v in subset)
            r[name + "_closest_opposite"] = min(
                v["min_sep"] for v in subset if not v["own_field"]
            )
            r[name + "_bright_5"] = sum(
                v["min_sep"] < 5 and float(v["magnitude"] or 99) < 16 for v in subset
            )
        summary.append(r)
    save("drift.csv", summary)
    save("drift_neighbours.csv", rows)


if __name__ == "__main__":
    main()
    drift()
