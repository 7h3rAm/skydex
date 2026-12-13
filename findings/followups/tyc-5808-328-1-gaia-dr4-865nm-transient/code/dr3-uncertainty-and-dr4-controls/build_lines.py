"""Extract the tested transitions from NIST ASD. Wavelengths are vacuum nm."""

import argparse
import csv
import time
from pathlib import Path

import requests

IONS = {
    "N III": [865.673, 865.531],
    "S I": [865.755, 867.0822],
    "Ne I": [865.67602, 849.7694, 859.36185, 863.70188, 868.18765],
    "C III": [865.590, 865.495, 865.463, 865.452, 865.531, 865.542],
    "Ba I": [865.6455, 856.235],
    "Cr I": [865.5957, 855.12011, 858.52638],
    "Ca II": [866.452, 854.444],
    "H I": [866.7398, 860.0754],
}


def fetch(ion, path):
    params = {
        "spectra": ion,
        "limits_type": 0,
        "low_w": 845,
        "upp_w": 872,
        "unit": 1,
        "submit": "Retrieve Data",
        "de": 0,
        "format": 3,
        "line_out": 0,
        "remove_js": "on",
        "en_unit": 0,
        "output": 0,
        "bibrefs": 1,
        "page_size": 2000,
        "show_obs_wl": 1,
        "show_calc_wl": 1,
        "order_out": 0,
        "show_av": 3,
        "tsb_value": 0,
        "A_out": 0,
        "intens_out": "on",
        "allowed_out": 1,
        "forbid_out": 1,
        "conf_out": "on",
        "term_out": "on",
        "enrg_out": "on",
        "J_out": "on",
    }
    resp = requests.get(
        "https://physics.nist.gov/cgi-bin/ASD/lines1.pl", params=params, timeout=45
    )
    resp.raise_for_status()
    if "Ek(cm-1)" not in resp.text:
        raise ValueError(ion)
    path.write_text(resp.text)
    time.sleep(0.75)


def build(cache):
    cache.mkdir(exist_ok=True, parents=True)
    rows = []
    for ion, waves in IONS.items():
        path = cache / (ion.replace(" ", "") + "_lines.tsv")
        if not path.exists():
            fetch(ion, path)
        with path.open() as fp:
            data = list(csv.DictReader(fp, delimiter="\t"))
        for w in waves:
            (row,) = [
                r
                for r in data
                if r["ritz_wl_vac(nm)"]
                and abs(float(r["ritz_wl_vac(nm)"].strip("+[] ")) - w) < 0.00001
            ]
            rows.append(
                {
                    "ion": ion,
                    "ritz_nm": w,
                    "observed_nm": row["obs_wl_vac(nm)"],
                    "A_per_s": row["Aki(s^-1)"],
                    "accuracy": row["Acc"],
                    "upper_cm": row["Ek(cm-1)"].strip("[]"),
                    "upper_config": row["conf_k"],
                    "upper_term": row.get("term_k", ""),
                    "upper_J": row.get("J_k", ""),
                    "transition_ref": row["tp_ref"],
                }
            )
    with Path(__file__).with_name("transitions.csv").open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    build(ap.parse_args().cache)
