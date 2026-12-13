"""Plot the earlier mean-spectrum errors and the two DR4 epoch fluxes."""

import argparse
import csv
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pyarrow.parquet as pq

from archive import EVENTS, RV, SID
from exclusions import GRID, C, epochs
from previous_release import INTERIOR

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"


def run(cache):
    f, err, ok, hits = epochs(cache)
    table = pq.read_table(
        cache / (RV + "-region.parquet"),
        columns=["transit_id", "radial_velocity"],
        filters=[("source_id", "=", SID)],
    )
    velocity = dict(
        zip(table["transit_id"].to_pylist(), table["radial_velocity"].to_pylist())
    )
    data = np.genfromtxt(RESULTS / "dr3_target.csv", delimiter=",", names=True)
    x = data["rest_nm"]
    y = data["flux_error"] / np.median(data["flux_error"][INTERIOR])
    selected = np.argsort(-y[INTERIOR])[:6] + INTERIOR.start
    rows = []
    xmin, xmax = 865.435, 865.925
    ink = "#152E42"
    muted = "#44596B"
    green = "#007669"
    ochre = "#AF4921"
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 12,
            "text.color": ink,
            "axes.labelcolor": ink,
            "xtick.color": muted,
            "ytick.color": muted,
        }
    )
    fig, axes = plt.subplots(3, 1, figsize=(9, 8.4), sharex=True)
    fig.subplots_adjust(left=0.125, right=0.966, top=0.819, bottom=0.129, hspace=0.48)
    fig.text(
        0.047, 0.944, "Gaia measurements near 865.68 nm", fontsize=20, weight="bold"
    )
    fig.text(
        0.048,
        0.905,
        "TYC 5808-328-1   /   DR3 and DR4 include overlapping observations",
        color=muted,
        fontsize=12,
    )
    for ax in axes:
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DCE3E9", lw=0.7)
        ax.spines[:].set_visible(False)
        ax.axvspan(865.635, 865.725, color="#F9EAC8", lw=0, zorder=0)
        ax.axhline(1, lw=1, ls=(0, (4, 3)), color="#7E8C99")
        ax.set_xlim(xmin, xmax)
        ax.tick_params(length=0, pad=6, labelsize=11)
    ax = axes[0]
    ax.set_title(
        "DR3    Mean spectrum uncertainty",
        loc="left",
        fontsize=13,
        weight="bold",
        pad=9,
    )
    ax.plot(x, y, color=ink, lw=1.8, marker="o", ms=3.1)
    ax.scatter(
        x[selected],
        y[selected],
        s=44,
        color=ochre,
        zorder=4,
        edgecolors="white",
        lw=0.75,
    )
    ax.text(865.742, 1.62, "Six highest interior bins", color=ochre, fontsize=11)
    ax.plot([865.714, 865.736], [1.664, 1.664], color=ochre, lw=1)
    ax.set_ylim(0.56, 1.9)
    ax.set_yticks([0.6, 1, 1.4, 1.8])
    ax.set_ylabel("Error / median", fontsize=11)
    for ax, j, tid, date, color in zip(
        axes[1:], hits, EVENTS, ["14 Nov 2016", "31 Dec 2016"], [green, "#3959A8"]
    ):
        rest = GRID / (1 + velocity[tid] / C)
        inside = (rest >= xmin) & (rest <= xmax)
        assert ok[j, inside].all()
        for i in np.flatnonzero(inside):
            rows.append(
                [
                    tid,
                    date,
                    round(float(GRID[i]), 3),
                    round(float(rest[i]), 7),
                    float(f[j, i]),
                    float(err[j, i]),
                    velocity[tid],
                ]
            )
        ax.set_title(f"DR4    {date}", loc="left", fontsize=13, weight="bold", pad=9)
        ax.errorbar(
            rest[inside],
            f[j, inside],
            yerr=err[j, inside],
            fmt="o-",
            c=color,
            lw=1.75,
            ms=5.7,
            elinewidth=1.05,
            capsize=2.6,
        )
        ax.set_ylim(0.73, 1.48)
        ax.set_yticks([0.8, 1, 1.2, 1.4])
        ax.set_ylabel("Normalized flux", fontsize=11)
    axes[-1].set_xticks([865.48, 865.58, 865.68, 865.78, 865.88])
    axes[-1].xaxis.set_major_formatter(mpl.ticker.FormatStrFormatter("%.2f"))
    axes[-1].set_xlabel("Stellar rest wavelength (nm)", fontsize=12, labelpad=9)
    fig.text(
        0.048,
        0.021,
        "Shading marks the nine DR3 bins. Bars show the published DR4 flux errors.",
        fontsize=10.5,
        color=muted,
    )
    dest = HERE.parents[1] / "assets" / HERE.name
    dest.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest / "spectra.webp", dpi=164, pil_kwargs={"quality": 92, "method": 6})
    plt.close(fig)
    with (RESULTS / "events.csv").open("w", newline="") as fp:
        w = csv.writer(fp, lineterminator="\n")
        w.writerow(
            [
                "transit_id",
                "date",
                "barycentric_nm",
                "rest_nm",
                "flux",
                "flux_error",
                "radial_velocity_kms",
            ]
        )
        w.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "skydex-pr975"
    )
    run(parser.parse_args().cache)
