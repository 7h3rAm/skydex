"""Reproducible optically thin Ne I branch, cascade and relative excitation checks."""

import csv

import requests
from population_data import D
from population_report import save


def data():
    path = D / "ne_all.tsv"
    if not path.exists():
        params = {
            "spectra": "Ne I",
            "limits_type": 0,
            "low_w": "",
            "upp_w": "",
            "unit": 1,
            "submit": "Retrieve Data",
            "de": 0,
            "format": 3,
            "line_out": 0,
            "remove_js": "on",
            "en_unit": 0,
            "output": 0,
            "bibrefs": 1,
            "page_size": 5000,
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
        r = requests.get(
            "https://physics.nist.gov/cgi-bin/ASD/lines1.pl", params=params, timeout=55
        )
        r.raise_for_status()
        assert "865.67602" in r.text
        path.write_text(r.text)
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    ne = data()
    primary = next(r for r in ne if r["ritz_wl_vac(nm)"] == "865.67602")
    out = []
    for kind, key in [("same upper", "Ek(cm-1)"), ("cascade", "Ei(cm-1)")]:
        sub = [r for r in ne if r["Ek(cm-1)"] == primary[key] and r["Aki(s^-1)"]]
        total = sum(float(r["Aki(s^-1)"]) for r in sub)
        for r in sub:
            wave = float(r["ritz_wl_vac(nm)"])
            a = float(r["Aki(s^-1)"])
            count = a / (float(primary["Aki(s^-1)"]) if kind == "same upper" else total)
            out.append(
                {
                    "kind": kind,
                    "rest_vacuum_nm": wave,
                    "upper_cm": r["Ek(cm-1)"],
                    "lower_cm": r["Ei(cm-1)"],
                    "A_per_second": a,
                    "accuracy": r["Acc"],
                    "ref": r["tp_ref"],
                    "photons_per_primary": count,
                    "energy_per_primary": count * 865.67602 / wave,
                }
            )
    save("neon_branches.csv", out)


if __name__ == "__main__":
    main()
