"""Prepare an independent reduction of further Gaia DR4 Golden Sample files."""

import hashlib
import os
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
import requests
from archive import BASE, RV, counts

HOME = Path(os.environ.get("TYC_CACHE", Path.home() / ".cache" / "skydex-tyc-controls"))
D = HOME / "extended"
D.mkdir(exist_ok=True, parents=True)
OUT = Path(__file__).parent / "results"
OUT.mkdir(exist_ok=True, parents=True)
GOLD = BASE + "Golden_sample/RvsEpochSpectrumGoldenSample/"
PARAM = BASE + "Spectroscopy/" + RV + "/"
# All files in target sector. Elsewhere use fixed indices in six disjoint regions.
AREAS = {
    "B313": range(1, 13),
    **{k: (1, 3, 5, 7) for k in ("000", "1130", "3221", "803", "A300", "51203")},
}


def download(url, path, md5=None):
    if path.exists():
        return
    part = path.with_suffix(".part")
    for i in range(3):
        try:
            h = hashlib.md5(usedforsecurity=False)
            with requests.get(url, stream=True, timeout=(10, 95)) as r:
                r.raise_for_status()
                with part.open("wb") as fp:
                    for b in r.iter_content(1 << 20):
                        fp.write(b)
                        h.update(b)
            if md5 and md5 != h.hexdigest():
                raise ValueError("checksum mismatch")
            if path.suffix == ".parquet":
                pq.read_metadata(part)
            part.replace(path)
            return
        except Exception as e:
            if i == 2:
                raise
            print("Retry", url, str(e)[:120], flush=True)
            time.sleep(3 * (i + 1))


def prepare_vel(region):
    name = RV + "_" + region + "_001_001.parquet"
    path = D / name
    download(PARAM + f"data/region={region}/sector_001/" + name, path)
    return path


def prepare(task):
    area, idx, checks = task
    stem = f"{area}_001_{idx:03}"
    dest = D / (stem + ".npz")
    if dest.exists():
        return
    t0 = time.monotonic()
    rel = f"data/region={area}/sector_001/RvsEpochSpectrumGoldenSample_{stem}.parquet"
    path = D / (stem + ".parquet")
    original = stem == "B313_001_005"
    if original:
        path = HOME / "sky.parquet"
    temporary = not path.exists()
    download(GOLD + rel, path, checks[rel])
    with path.open("rb") as fp:
        if hashlib.file_digest(fp, "md5").hexdigest() != checks[rel]:
            raise ValueError(stem)
    tab = pq.read_table(path)
    raw = len(tab)
    stars = tab["source_id"].to_numpy()
    first, last = stars.min(), stars.max()
    flag = (
        (tab["combined_ccds"].to_numpy() == 3)
        & (tab["deblended_ccds"].to_numpy() == 0)
        & ~tab["is_contaminated"].to_numpy()
        & (tab["normalisation_method"].to_numpy() == 3)
    )
    tab = tab.filter(flag)
    ids = tab["source_id"].to_numpy()
    err = np.asarray(tab["flux_error"].combine_chunks().values).reshape(-1, 961)
    core = err[:, 25:936]
    noise = np.empty(len(ids))
    finite = np.isfinite(core).all(axis=1)
    noise[finite] = np.median(core[finite], axis=1)
    if not finite.all():
        noise[~finite] = np.nanmedian(core[~finite], axis=1)
    keep = np.isin(ids, np.unique(ids[noise <= 0.125]))
    cut = tab.filter(keep)
    flux = np.asarray(cut["flux"].combine_chunks().values).reshape(-1, 961)
    good = np.isfinite(flux) & np.isfinite(err[keep]) & (err[keep] > 0)
    for i, r in enumerate(
        cut.select(["combined_ccds", "index", "combined_ccd_in_index"]).to_pylist()
    ):
        if r["index"]:
            good[i] &= counts(r) == 3
    with dest.with_suffix(".tmp").open("wb") as fp:
        np.savez(
            fp,
            source=ids[keep],
            transit=cut["transit_id"].to_numpy(),
            time=cut["obs_time_rv"].to_numpy(),
            flux=flux,
            err=err[keep],
            noise=noise[keep],
            mask=np.packbits(good, axis=1),
            coverage=[first, last, raw, len(tab)],
        )
    dest.with_suffix(".tmp").replace(dest)
    print(
        stem,
        raw,
        len(tab),
        len(flux),
        np.sum(noise <= 0.125),
        round(time.monotonic() - t0, 1),
        flush=True,
    )
    if not original and temporary:
        path.unlink()


def main():
    manifest = D / "rvs_checksums.txt"
    download(GOLD + "_MD5SUM.txt", manifest)
    checks = {
        p[2:]: h for h, p in (row.split() for row in manifest.read_text().splitlines())
    }
    tasks = [(k, i, checks) for k, idx in AREAS.items() for i in idx]
    with ThreadPoolExecutor(3) as pool:
        fs = [pool.submit(prepare_vel, k) for k in AREAS] + [
            pool.submit(prepare, t) for t in tasks
        ]
        for f in fs:
            f.result()


if __name__ == "__main__":
    main()
