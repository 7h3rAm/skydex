"""Plot all eligible positive controls from the linear-alignment reduction."""

import csv
from pathlib import Path

import matplotlib as mpl
import numpy as np

mpl.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent


def main():
    with (HERE / "results" / "blind_variance.csv").open() as f:
        rows = [
            r
            for r in csv.DictReader(f)
            if r["method"] == "linear"
            and r["complete"] == "True"
            and float(r["score"]) >= 5
        ]
    (target,) = {float(r["ratio"]) for r in rows if r["target"] == "True"}
    stars = [r for r in rows if r["target"] == "False"]
    assert len({r["source"] for r in stars}) == len(stars)
    y = np.sort([float(r["ratio"]) for r in stars])
    x = np.arange(1, len(y) + 1)
    above = y >= target
    ink, muted, teal, orange = "#152E42", "#44596B", "#007669", "#AA431A"
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": ink,
            "axes.labelcolor": ink,
            "xtick.color": muted,
            "ytick.color": muted,
        }
    )
    fig, ax = plt.subplots(figsize=(10, 5.75), dpi=160)
    fig.subplots_adjust(left=0.115, right=0.962, bottom=0.18, top=0.78)
    fig.text(
        0.047,
        0.908,
        "How unusual is the scatter at 865.68 nm?",
        fontsize=21,
        weight="bold",
    )
    fig.text(
        0.048,
        0.843,
        f"{above.sum()} of {len(y)} other stars show at least as much relative scatter at their own peaks.",
        fontsize=14,
        color=muted,
    )
    ax.set_xlim(0, len(x) + 1)
    ax.set_ylim(0.78, 1.68)
    ax.set_yticks([0.8, 1.0, 1.2, 1.4, 1.6])
    ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
    ax.tick_params(length=0, pad=8, labelsize=12)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color="#DCE4E9", lw=0.85)
    ax.set_axisbelow(True)
    ax.axhline(1, color=muted, lw=1, ls=(0, (4, 4)))
    ax.text(30.7, 1.025, "Continuum baseline", color=muted, ha="right", fontsize=11)
    ax.axhline(target, color=orange, lw=1.5)
    ax.text(
        0.65,
        target + 0.038,
        f"TYC 5808-328-1   {target:.4f}",
        fontsize=13,
        color=orange,
        weight="bold",
    )
    ax.scatter(
        x[~above],
        y[~above],
        s=62,
        marker="o",
        color=teal,
        linewidths=1,
        edgecolor="white",
        zorder=4,
    )
    ax.scatter(
        x[above],
        y[above],
        s=73,
        marker="D",
        color=orange,
        linewidths=1,
        edgecolor="white",
        zorder=4,
    )
    ax.set_ylabel("Residual scatter / baseline", fontsize=13, labelpad=8)
    ax.set_xlabel("Comparison stars, ranked by scatter ratio", fontsize=13, labelpad=10)
    fig.text(
        0.958,
        0.026,
        "Gaia DR4 RVS   /   Linear alignment   /   Peak score ≥ 5",
        fontsize=9.8,
        color=muted,
        ha="right",
    )
    path = HERE.parents[1] / "assets" / HERE.name / "scatter.webp"
    path.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(path, format="webp", pil_kwargs={"quality": 90, "method": 6})
    plt.close(fig)
    assert path.stat().st_size < 150000


if __name__ == "__main__":
    main()
