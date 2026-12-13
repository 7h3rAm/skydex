"""Apply the detector-scatter check at blind excursions in additional stars."""

import csv
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
from archive import BASE, MEAN, SID
from population_data import AREAS, GOLD, HOME, OUT, D, download, prepare_vel
from population_report import save
from scatter import WAVE, C, X, decompose, window


def pull(task):
    url, path, ids, temporary, md5 = task
    small = D / ("sub_" + path.name)
    if small.exists():
        return pq.read_table(small)
    if small.with_suffix(".empty").exists():
        return None
    download(url, path, md5)
    parts = []
    for b in pq.ParquetFile(path).iter_batches(batch_size=5000):
        sub = b.filter(pc.is_in(b["source_id"], value_set=pa.array(ids)))
        if len(sub):
            parts.append(sub)
    if parts:
        tab = pa.Table.from_batches(parts)
        pq.write_table(tab, small)
    else:
        small.with_suffix(".empty").touch()
    if temporary:
        path.unlink()
    return tab if parts else None


def check(area, indexes, method):
    with (OUT / "screened_peaks.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if abs(float(r["score"])) >= 4.5]
    ids = {int(r["source"]) for r in rows}
    tasks = []
    checks = {
        p[2:]: h
        for h, p in (
            row.split() for row in (D / "rvs_checksums.txt").read_text().splitlines()
        )
    }
    wanted = []
    for n in indexes:
        stem = f"{area}_001_{n:03}"
        these = sorted(ids.intersection(np.load(D / (stem + ".npz"))["source"]))
        wanted.extend(these)
        if not these:
            continue
        rel = (
            f"data/region={area}/sector_001/RvsEpochSpectrumGoldenSample_{stem}.parquet"
        )
        path = {
            "B313_001_005": HOME / "sky.parquet",
            "B313_001_004": D / "control004.parquet",
        }.get(stem, D / (stem + "-epochs.parquet"))
        tasks.append((GOLD + rel, path, these, not path.exists(), checks[rel]))
    split = len(tasks)
    for ix in [1, 2, 3] if area == "B313" else [1, 2]:
        stem = f"{area}_001_{ix:03}"
        name = MEAN + "_" + stem + ".parquet"
        url = BASE + f"Spectroscopy/{MEAN}/data/region={area}/sector_001/" + name
        path = D / ("b313mean.parquet" if stem == "B313_001_001" else name)
        tasks.append((url, path, wanted, not path.exists(), None))
    with ThreadPoolExecutor(2) as pool:
        tabs = list(pool.map(pull, tasks))
    epochs = pa.concat_tables([t for t in tabs[:split] if t is not None])
    means = {
        r["source_id"]: r for t in tabs[split:] if t is not None for r in t.to_pylist()
    }
    vel = pq.read_table(
        prepare_vel(area),
        columns=["source_id", "transit_id", "radial_velocity"],
        filters=[("source_id", "in", wanted)],
    )
    vmap = {
        r["transit_id"]: r["radial_velocity"]
        for r in vel.to_pylist()
        if r["radial_velocity"] is not None
    }
    print(area, len(wanted), len(means), flush=True)
    output = []
    for r in rows:
        sid = int(r["source"])
        if sid not in wanted:
            continue
        tid = int(r["transit_id"])
        tab = epochs.filter(pc.equal(epochs["source_id"], sid))
        mean = means.get(sid)
        d = decompose(tab, mean, vmap, method) if mean else None
        row = {
            "source": str(sid),
            "method": method,
            "noise": float(r["noise"]),
            "original_file": r["original"] == "True",
            "transit": str(tid),
            "bary_nm": r["bary_nm"],
            "score": r["score"],
            "amplitude": r["amp"],
            "variable": r["variability"],
            "same_status": r["status"] == "2097152,2097152,2097152",
            "target": sid == SID,
            "transits": len(tab),
            "complete": False,
            "local_ccds": None,
            "all_ccds": None,
            "controls": None,
            "ratio": None,
            "excess": None,
            "baseline": None,
            "control_ge": None,
            "one_ccd_added": None,
        }
        output.append(row)
        if d is None:
            continue
        rest = float(r["bary_nm"]) / (1 + vmap[tid] / C)
        k = np.argmin(abs(WAVE - rest))
        full = window(d["valid"]) == 5
        cont = window(d["mean"]) / 5
        ref = full & (abs(X - k) > 10) & (cont > 0.95) & (cont < 1.05)
        row.update(
            local_ccds=min(d["coverage"][k - 2 : k + 3]),
            all_ccds=d["counts"].sum(),
            controls=ref.sum(),
        )
        if not (full[k] and ref.sum() >= 20 and 0.95 < cont[k] < 1.05):
            continue
        y = window(d["residual"])
        base = np.median(y[ref])
        if base <= 0:
            continue
        profile = float(r["amp"]) * np.exp(
            -0.5 * ((WAVE[k - 2 : k + 3] - rest) / (0.025 * 1.27)) ** 2
        )
        row.update(
            complete=True,
            ratio=y[k] / base,
            excess=y[k] - base,
            baseline=base,
            control_ge=sum(y[ref] >= y[k]),
            one_ccd_added=6 * np.sum(profile**2),
        )
    return output


def compare(rows):
    target = [r for r in rows if r["target"] and float(r["score"]) >= 5]
    assert len(target) == 2 and target[0]["ratio"] == target[1]["ratio"]
    tr = target[0]["ratio"]
    # Both target events contribute to the same window. Count the excess only once.
    fraction = target[0]["excess"] / sum(r["one_ccd_added"] for r in target)
    out = []
    for mode in [
        "all",
        "new_files",
        "same_status_nonvariable",
        "same_status_nonvariable_similar_noise",
    ]:
        for th in (4.5, 5.0):
            for sign in (1, -1):
                keep = [
                    r
                    for r in rows
                    if not r["target"]
                    and r["complete"]
                    and sign * float(r["score"]) >= th
                    and (mode != "new_files" or not r["original_file"])
                    and (
                        "same_status" not in mode
                        or r["same_status"]
                        and r["variable"] == "NON_VARIABLE"
                    )
                    and ("similar_noise" not in mode or 0.045 <= r["noise"] <= 0.10)
                ]
                if not keep:
                    continue
                scaled = np.array([r["excess"] / r["one_ccd_added"] for r in keep])
                out.append(
                    {
                        "method": target[0]["method"],
                        "selection": mode,
                        "sign": sign,
                        "score": th,
                        "events": len(keep),
                        "stars": len({r["source"] for r in keep}),
                        "median_ratio": np.median([r["ratio"] for r in keep]),
                        "target_ratio": tr,
                        "at_least_target": sum(r["ratio"] >= tr for r in keep),
                        "median_fraction": np.median(scaled),
                        "target_fraction": fraction,
                        "at_least_fraction": sum(scaled >= fraction),
                    }
                )
    return out


if __name__ == "__main__":
    total = []
    details = []
    for method in ["linear", "cubic", "nearest"]:
        rows = check("B313", AREAS["B313"], method) + check("3221", [5], method)
        details.extend(rows)
        total.extend(compare(rows))
    save("blind_variance.csv", details)
    save("variance_comparison.csv", total)
