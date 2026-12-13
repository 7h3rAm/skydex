# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = [
#   "numpy==2.5.5", "pyarrow==26.0.1", "fsspec==2026.9.0",
#   "aiohttp==3.14.5", "requests==2.34.2", "matplotlib==3.11.2", "pillow==13.0.0"
# ]
# ///
"""Run the TYC 5808-328-1 archival checks from any working directory."""

import argparse
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    args = parser.parse_args()
    base = Path(__file__).resolve().parent

    def run(*argv):
        subprocess.run([sys.executable, "-B", *argv], check=True, cwd=base)

    run("-m", "unittest", "discover", "-v")
    for name in (
        "previous_release",
        "scatter",
        "exclusions",
        "recovery",
        "frame",
        "followup",
        "figure",
    ):
        print(f"Running {name}.py", flush=True)
        run(name + ".py", "--cache", str(args.cache.resolve()))


if __name__ == "__main__":
    main()
