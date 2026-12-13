"""Public Gaia DR4 extracts for the TYC 5808-328-1 analysis. No credentials required."""

import csv

import fsspec
import numpy as np
import pyarrow.compute as pc
import pyarrow.parquet as pq
import requests

SID = 6840450861648293504
EVENTS = (61549020668122675, 64137114522928796)
BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
EPOCHS = (
    BASE
    + "Golden_sample/RvsEpochSpectrumGoldenSample/data/region=B313/sector_001/RvsEpochSpectrumGoldenSample_B313_001_005.parquet"
)
MEAN = "RvsMeanSpectrum"
RV = "RvsEpochParametersSingle"
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
QUERY = f"SELECT * FROM gaiadr4.rvs_transit_description WHERE source_id={SID}"


def get(cache):
    """Retrieve a full sky shard and only the two auxiliary row groups containing SID."""
    cache.mkdir(parents=True, exist_ok=True)
    sky = cache / "sky.parquet"
    if not sky.exists():
        with requests.get(EPOCHS, stream=True, timeout=120) as resp:
            resp.raise_for_status()
            with sky.with_suffix(".part").open("wb") as fp:
                for piece in resp.iter_content(1 << 20):
                    fp.write(piece)
        pq.read_metadata(sky.with_suffix(".part"))
        sky.with_suffix(".part").replace(sky)
    for name in (MEAN, RV):
        path = cache / (name + "-region.parquet")
        if not path.exists():
            url = (
                BASE
                + f"Spectroscopy/{name}/data/region=B313/sector_001/{name}_B313_001_001.parquet"
            )
            with fsspec.open(url, "rb", block_size=262144, cache_type="bytes") as f:
                p = pq.ParquetFile(f)
                for i in range(p.num_row_groups):
                    g = p.metadata.row_group(i)
                    col = next(
                        g.column(j)
                        for j in range(g.num_columns)
                        if g.column(j).path_in_schema == "source_id"
                    )
                    if col.statistics.min <= SID <= col.statistics.max:
                        tab = p.read_row_group(i)
                        assert SID in tab["source_id"].to_numpy()
                        pq.write_table(tab, path.with_suffix(".part"))
                        path.with_suffix(".part").replace(path)
                        break
                else:
                    raise ValueError(f"Missing source in {name}")
    path = cache / "ccd.csv"
    if not path.exists():
        res = requests.get(
            TAP,
            params={
                "QUERY": QUERY,
                "REQUEST": "doQuery",
                "LANG": "ADQL",
                "FORMAT": "csv",
            },
            timeout=90,
        )
        res.raise_for_status()
        assert "ccd_used_in_combine" in res.text
        path.write_text(res.text)


def validate_ccds(cache, epochs):
    with (cache / "ccd.csv").open() as fp:
        meta = {int(r["transit_id"]): r for r in csv.DictReader(fp)}
    counts = {
        i: r["ccd_used_in_combine"].lower().count("true") for i, r in meta.items()
    }
    assert {i: c for i, c in counts.items() if c} == dict(
        zip(epochs["transit_id"].to_pylist(), epochs["combined_ccds"].to_pylist())
    )
    for i in EVENTS:
        assert (
            counts[i] == 3
            and meta[i]["ccd_status"].strip("() ").replace(" ", "")
            == "2097152,2097152,2097152"
        )


def tables(cache):
    sky = pq.read_table(cache / "sky.parquet").combine_chunks()
    keys = sky["source_id"].chunk(0)

    def local(name, columns=None):
        t = pq.read_table(cache / (name + "-region.parquet"), columns=columns)
        return t.filter(pc.is_in(t["source_id"], value_set=keys))

    means = local(MEAN)
    rv = local(RV, ["source_id", "transit_id", "radial_velocity", "rad_vel_bary_corr"])
    velocities = {
        r["transit_id"]: r["radial_velocity"]
        for r in rv.to_pylist()
        if r["radial_velocity"] is not None
    }
    assert sky["source_id"].to_numpy().min() <= SID <= sky["source_id"].to_numpy().max()
    target = sky.filter(pc.equal(sky["source_id"], SID)).sort_by("obs_time_rv")
    validate_ccds(cache, target)
    assert len(target) == 42
    return sky, means, velocities, target


def counts(row):
    n = np.full(961, row["combined_ccds"], dtype=int)
    if row["index"]:
        n[row["index"]] = row["combined_ccd_in_index"]
    return n
