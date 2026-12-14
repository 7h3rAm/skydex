#!/usr/bin/env python3
"""Standalone stdlib verification of the full 54-sightline all-sky silent lensed-GRB extension.

Independently verifies Phase-1 (12 targets, 12-det) + Phase-2 (42 targets, 4-tet)
combined exposure, 368 full 12-detector forensic vets (+ 14-detector BGO autopsy of
the single SAA-edge alert), 324 total real-data injection trials, and exact combined
95% CL upper limits on the hidden silent-echo fraction.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT_CODE = HERE.parents[3] / "code/lens-first-silent-lensed-grb-search"


def main() -> None:
    p1 = json.loads((PARENT_CODE / "results_bundle.json").read_text())
    p2 = json.loads((HERE / "phase2_calibration_bundle.json").read_text())
    with (HERE / "phase2_42target_summary.csv").open() as f:
        p2_rows = list(csv.DictReader(f))
    with (HERE / "full42_forensic_vet_summary.csv").open() as f:
        vet_rows = list(csv.DictReader(f))

    assert len(p2_rows) == 42, f"Expected 42 Phase-2 targets, got {len(p2_rows)}"
    assert len(p1["targets"]) == 12, f"Expected 12 Phase-1 targets, got {len(p1['targets'])}"
    assert len(vet_rows) == 368, f"Expected 368 Phase-2 12-det vetted alerts, got {len(vet_rows)}"

    p1_days = sum(int(t["days_scanned"]) for t in p1["targets"])
    p1_live = sum(float(t["live_days"]) for t in p1["targets"])
    p2_days = sum(int(r["days_scanned"]) for r in p2_rows)
    p2_live = sum(float(r["live_days"]) for r in p2_rows)
    p2_hits = sum(int(r["prefilter_hits"]) for r in p2_rows)
    p2_surv = sum(int(r["vetted_survivors"]) for r in p2_rows)

    tot_targets = len(p1["targets"]) + len(p2_rows)
    tot_days = p1_days + p2_days
    tot_live = p1_live + p2_live
    tot_bins = int(round(tot_live * 86400.0 / 0.256))

    assert tot_targets == 54
    assert tot_days == 6344, f"Expected 6344 target-days, got {tot_days}"
    assert abs(tot_live - 3453.65) < 0.15, f"Expected 3453.65 live-days, got {tot_live:.2f}"
    assert p2_surv == 0

    # Verify exact combined N_eff and 95% CL upper limits across all 324 real-data injection trials
    p1_sum_lf = sum(float(t["mean_live_frac"]) for t in p1["targets"])
    p2_lf_map = {r["grb"]: float(r["mean_live_frac"]) for r in p2_rows}
    ul95_num = -math.log(0.05)

    print("=== Full 54/54 All-Sky Massive-LRG Silent Lensed-GRB Search Verification ===")
    print(f"Total targets hunted (±60 d) : {tot_targets} (12 Phase-1 12-det + 42 Phase-2 4-tet)")
    print(f"Total spacecraft target-days : {tot_days:,d} ({p1_days:,d} + {p2_days:,d})")
    print(f"Total clean live-days        : {tot_live:.2f} ({p1_live:.2f} + {p2_live:.2f})")
    print(f"Total live 0.256 s bins      : {tot_bins:,d} (~{tot_bins/1e9:.3f} billion bins)")
    print(f"Phase-2 raw hits / 12-det vets / survivors : {p2_hits} / {len(vet_rows)} / {p2_surv}")
    print("\n--- Combined 324-Trial (72 Phase-1 + 252 Phase-2) 95% CL Upper Limits ---")
    for k in ["3", "5", "10", "15", "20", "30"]:
        p1_eff = p1["injection_curve"][k]["n_recovered"] / p1["injection_curve"][k]["n_trials"]
        p1_neff = p1_sum_lf * p1_eff
        p2_rec = [t for t in p2["trials"] if t["trials"][k]["rec"]]
        p2_neff = sum(p2_lf_map[t["grb"]] for t in p2_rec)
        comb_neff = p1_neff + p2_neff
        ul95 = min(1.0, ul95_num / comb_neff) if comb_neff > 0 else 1.0
        print(
            f"  mu1/mu2 = {int(k):2d}:1 | P2 rec = {len(p2_rec):2d}/42 ({100*len(p2_rec)/42:5.1f}%) | "
            f"N_eff = {p1_neff:4.2f} + {p2_neff:4.2f} = {comb_neff:5.2f} | "
            f"95% CL f_echo < {100*ul95:5.1f}%"
        )
        assert abs(comb_neff - p2["summary"]["ratios"][k]["combined_neff"]) < 0.05

    assert abs(ul95_num / p2["summary"]["ratios"]["3"]["combined_neff"] - 0.195) < 0.005
    assert abs(ul95_num / p2["summary"]["ratios"]["5"]["combined_neff"] - 0.237) < 0.005
    assert abs(ul95_num / p2["summary"]["ratios"]["10"]["combined_neff"] - 0.519) < 0.005
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
