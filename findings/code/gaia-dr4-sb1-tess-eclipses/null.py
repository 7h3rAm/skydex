"""Expected false accepts in the screened parent sample. Usage: null.py catalog.csv ...

A random orbit phase keeps the dip spacing, so a star passes by accident only if it already
passes every cut but timing (DR4 class, depth, spacing, events, width) and the shifted phases land in tolerance, which
happens for a fraction chance_phase of random orbit phases, given the observed dip spacing.
Summed over every parent star.
"""

import csv
import sys

rows = [r for f in sys.argv[1:] for r in csv.DictReader(open(f))]
rows = list({r["gaia_dr3"]: r for r in rows}.values())
folded = [r for r in rows if r.get("chance_phase")]


def other_cuts(r):
    return (
        r["dr4_class"] == "ECL"
        and r["dr4_eb_solution"] == "False"
        and r["above_floor"] == "True"
        and abs(float(r["spacing_tess"]) - float(r["spacing_dr4"])) < 3 * float(r["spacing_sd"]) + 0.01
        and r["two_events_each"] == "True"
        and max(float(r["width1"]), float(r["width2"])) < 0.18
        and float(r["chance_phase"]) < 0.5
    )


acc = [r for r in folded if r["accepted"] == "True"]
passed = [r for r in folded if other_cuts(r)]
exp = sum(float(r["chance_phase"]) for r in passed)  # upper bound: every passer is a candidate
# Estimate: stars that fail the timing test are the sample of unrelated dips.
est = sum(float(r["chance_phase"]) / (1 - float(r["chance_phase"])) for r in passed if r["accepted"] != "True")
print(f"parent={len(rows)} folded={len(folded)} accepted={len(acc)} accidental_upper={exp:.1f} accidental_estimate={est:.1f}")
