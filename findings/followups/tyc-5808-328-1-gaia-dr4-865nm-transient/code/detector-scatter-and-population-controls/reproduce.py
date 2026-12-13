# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = [
#   "numpy==2.5.5", "pyarrow==26.0.1", "fsspec==2026.9.0", "scipy==1.18.1",
#   "aiohttp==3.14.5", "requests==2.34.2", "matplotlib==3.11.2", "pillow==13.0.0"
# ]
# ///
"""Check the included tables or rerun the archival analysis with --full."""

import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full",
        action="store_true",
        help="Reduce public Gaia and NIST data, about 16 GB of transfers on first run",
    )
    parser.add_argument(
        "--cache", type=Path, help="Reusable directory for downloaded survey products"
    )
    args = parser.parse_args()
    env = os.environ.copy()
    if args.cache:
        env["TYC_CACHE"] = str(args.cache.resolve())

    def run(*cmd):
        subprocess.run([sys.executable, "-B", *cmd], cwd=HERE, env=env, check=True)

    if args.full:
        for stage in [
            "population_data",
            "population",
            "population_report",
            "archive_checks",
            "control_variance",
            "geometry",
            "neon",
        ]:
            print(f"Running {stage}.py", flush=True)
            run(stage + ".py")
    run("-m", "unittest", "discover", "-v")
    run("figure.py")


if __name__ == "__main__":
    main()
