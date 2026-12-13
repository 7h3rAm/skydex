"""Regenerate the WebP figure in the accompanying Skydex note."""

from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def draw(fit, ranks):
    from reproduce import MICRO, SEP, Q

    dest = Path(__file__).resolve().parents[2] / "assets" / "pair-selection-audit"
    dest.mkdir(exist_ok=True, parents=True)
    gap = np.array([p.gap for p in fit]) * 25 / MICRO
    q = np.sqrt(np.array([p.q2 for p in fit])) / MICRO
    fixed = (gap <= SEP) & (q >= Q)
    extra = (np.asarray(ranks) <= fixed.sum()) & ~fixed
    other = ~fixed & ~extra
    fig = plt.figure(figsize=(10, 6), dpi=160, facecolor="white")
    ink = "#132942"
    quiet = "#43586e"
    fig.text(
        0.086,
        0.93,
        "What counts as a close match?",
        fontsize=20,
        color=ink,
        weight="bold",
    )
    fig.text(
        0.086,
        0.875,
        "Possible pairings of Gaia peaks that passed the shape tests",
        fontsize=12.5,
        color=quiet,
    )
    ax = fig.add_axes([0.09, 0.16, 0.55, 0.64])
    ax.set_xlim(0, 50)
    ax.set_ylim(5, 11.7)
    ax.set_xticks([0, 10, 20, 30, 40, 50])
    ax.set_yticks([5, 6, 7, 8, 9, 10, 11])
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e4eaf0", lw=0.8)
    ax.tick_params(axis="both", labelsize=10.5, colors=quiet, length=0, pad=7)
    ax.set_xlabel("Separation of fitted peaks (pm)", fontsize=12, color=ink, labelpad=9)
    ax.set_ylabel("Combined score", fontsize=12, color=ink, labelpad=7)
    ax.spines[["top", "right"]].set_visible(False)
    for side in ["left", "bottom"]:
        ax.spines[side].set_color("#aabaca")
    for select, col, alpha in [
        (other, "#9cacc2", 0.32),
        (extra, "#088270", 0.50),
        (fixed, "#4047aa", 0.66),
    ]:
        ax.scatter(gap[select], q[select], s=3.4, c=col, lw=0, alpha=alpha)
    ax.plot([0, SEP, SEP], [Q, Q, 11.7], color=ink, lw=1.15, ls="--")
    ax.scatter(
        [SEP],
        [Q],
        color="#ed642d",
        edgecolor="white",
        s=110,
        marker="D",
        zorder=9,
        lw=1.6,
    )
    ax.annotate(
        "TYC",
        (SEP, Q),
        xytext=(13, 7.45),
        color=ink,
        weight="bold",
        fontsize=12,
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "white", "edgecolor": "none"},
        arrowprops={"arrowstyle": "-", "color": ink, "lw": 1.25},
        ha="left",
        va="center",
    )

    def group(y, col, head, body):
        fig.text(0.685, y, head, color=col, fontsize=13, weight="bold")
        fig.text(
            0.685, y - 0.048, body, color=quiet, fontsize=11, va="top", linespacing=1.37
        )

    group(
        0.747,
        "#4047aa",
        f"{fixed.sum():,} fixed matches",
        "At least as close and as\nstrong as the TYC pair.",
    )
    group(
        0.55,
        "#087663",
        f"{extra.sum():,} additional pairs",
        "Equally rare or rarer when\nstrength and separation\ncan trade off.",
    )
    group(0.309, ink, "The TYC pair", "7.41 pm apart with a\ncombined score of 7.61.")
    fig.text(
        0.09,
        0.023,
        "Each dot represents a possible pairing. Of 246 observed pairs, none passed the shape tests for both peaks within 50 pm.",
        fontsize=9,
        color=quiet,
    )
    buf = BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    Image.open(buf).convert("RGB").save(dest / "pairs.webp", quality=81, method=6)
