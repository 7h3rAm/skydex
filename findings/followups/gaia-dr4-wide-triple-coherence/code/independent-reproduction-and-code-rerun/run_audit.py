#!/usr/bin/env python3
"""Run the whole audit: fetch the public Gaia DR4 samples, compute every number, draw the figure.

Usage: python3 run_audit.py [data_dir]      (default: ./wide_triple_audit_data)
Needs requests, numpy, matplotlib and pillow. About 15 minutes and 60 MB of downloads.
Outputs go to data_dir: audit_results.json and corotation_audit.webp.

To repeat the comparison with the parent's own pipeline, copy findings/code/gaia-dr4-wide-triple-coherence/
to a scratch folder, run its fetch_catalogs.py and then analyze.py there, and pass the committed and the
regenerated results.json to compare_rerun.py.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT_RESULTS = HERE.parents[3] / "code" / "gaia-dr4-wide-triple-coherence" / "results.json"


def main():
    data = Path(sys.argv[1] if len(sys.argv) > 1 else "wide_triple_audit_data").resolve()
    data.mkdir(parents=True, exist_ok=True)
    out = data / "audit_results.json"
    for args in (["fetch_samples.py", str(data)],
                 ["audit.py", str(data), str(out)],
                 ["make_figure.py", str(out), str(PARENT_RESULTS), str(data / "corotation_audit.webp")]):
        subprocess.run([sys.executable, str(HERE / args[0]), *args[1:]], check=True)


if __name__ == "__main__":
    main()
