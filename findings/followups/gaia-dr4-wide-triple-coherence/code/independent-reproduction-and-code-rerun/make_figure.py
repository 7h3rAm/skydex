#!/usr/bin/env python3
"""Draw the three-panel summary figure from audit.py's output and the parent's committed results.json.

Usage: python3 make_figure.py <audit_results.json> <parent_results.json> <out.webp>
"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(AXIS)
    ax.tick_params(colors=INK2, labelsize=9, length=3, color=AXIS)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def points(ax, x, y, e, color, marker, label, ls="none"):
    ax.errorbar(x, y, yerr=e, color=color, marker=marker, ms=7.5, mec="white", mew=1.0, lw=1.6 if ls != "none" else 0,
                ls=ls, elinewidth=1.3, capsize=0, label=label, zorder=3)


def main(audit_path, parent_path, out_path):
    a, pub = json.load(open(audit_path)), json.load(open(parent_path))
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "text.color": INK, "axes.labelcolor": INK2})
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15.0, 4.7), gridspec_kw={"width_ratios": [1.4, 1.0, 1.1]})

    # (a) co-rotation against projected separation
    style(ax1)
    ax1.axhline(50, color=AXIS, lw=1.2, zorder=1)
    pb = pub["bins_bary_combined"]
    points(ax1, [b["med_au"] * 0.94 for b in pb], [100 * b["f_pro"] for b in pb], [100 * b["se"] for b in pb],
           BLUE, "o", "Parent entry, as published")
    for key, color, marker, label, shift in (("bary", ORANGE, "s", "This audit, barycentre-corrected motion", 1.0),
                                             ("rp", AQUA, "^", "This audit, catalogue motion difference", 1.065)):
        bb = [b for b in a["bins"][key]["bins"] if b["n"] >= 20]
        points(ax1, [b["median_au"] * shift for b in bb], [100 * b["f"] for b in bb], [100 * b["se"] for b in bb],
               color, marker, label)
    ob = [b for b in a["optical_null"]["bins"] if b["n"] >= 20]
    points(ax1, [b["median_au"] for b in ob], [100 * b["f"] for b in ob], [100 * b["se"] for b in ob],
           INK2, "D", "This audit, chance-alignment pairs (null)", ls=(0, (4, 3)))
    ax1.set_xscale("log")
    ax1.set_xlim(60, 26000)
    ax1.set_ylim(44, 84)
    ax1.set_xticks([100, 300, 1000, 3000, 10000])
    ax1.set_xticklabels(["100", "300", "1,000", "3,000", "10,000"])
    ax1.minorticks_off()
    ax1.set_yticks([50, 60, 70, 80])
    ax1.set_yticklabels(["50%", "60%", "70%", "80%"])
    ax1.set_xlabel("Projected separation of the outer pair (AU)")
    ax1.set_title("(a) Share of triples whose inner and outer orbits turn the same way", loc="left", fontsize=10.5, color=INK)
    ax1.legend(frameon=False, fontsize=9, loc="upper right", labelcolor=INK2, handletextpad=0.4, borderaxespad=0.2)
    ax1.text(64, 45.4, "50% = no preferred sense", ha="left", fontsize=8.5, color=INK2)

    # (b) inclination sign convention
    style(ax2)
    rows = a["convention_check"]["by_period"]
    labels = ["under 1", "1 – 2.7", "2.7 – 5.5", "5.5 – 8.2", "over 8.2"]
    vals = [100 * r["snr3"]["f"] for r in rows]
    bars = ax2.bar(range(len(rows)), vals, width=0.5, color=BLUE, zorder=3)
    ax2.axhline(50, color=AXIS, lw=1.2, zorder=1)
    for i, (r, v) in enumerate(zip(rows, vals)):
        s = r["snr3"]
        text = "100%" if s["k"] == s["n"] else (f"{v:.0f}%" if v < 99.5 else f"{v:.2f}%")
        ax2.text(i, v + 2, text, ha="center", fontsize=9.5, color=INK)
    ax2.set_xticks(range(len(rows)))
    ax2.set_xticklabels([f"{lab}\nn = {r['snr3']['n']:,}" for lab, r in zip(labels, rows)], fontsize=8.5)
    ax2.set_xlim(-0.5, 5.05)
    ax2.set_ylim(0, 112)
    ax2.set_yticks([0, 50, 100])
    ax2.set_yticklabels(["0%", "50%", "100%"])
    ax2.set_xlabel("Inner orbital period (years)")
    ax2.set_title("(b) Catalogue inclination below 90° agrees\nwith motion seen turning counter-clockwise", loc="left",
                  fontsize=10.5, color=INK)
    ax2.text(4.33, 52, "coin flip", ha="left", fontsize=8.5, color=INK2)

    # (c) co-rotation by inner period
    style(ax3)
    ax3.axhline(50, color=AXIS, lw=1.2, zorder=1)
    ranges = list(a["splits"].keys())

    def merged(rng, keys):
        k = sum(a["splits"][rng][x]["k"] for x in keys)
        n = sum(a["splits"][rng][x]["n"] for x in keys)
        f = k / n
        return 100 * f, 100 * (f * (1 - f) / n) ** 0.5

    for keys, color, marker, label, dx in ((["inner P < 1 yr"], BLUE, "o", "Inner period under 1 year", -0.2),
                                           (["inner P 1 - 2.7 yr", "inner P 2.7 - 5.5 yr"], ORANGE, "s", "1 to 5.5 years", 0.0),
                                           (["inner P > 5.5 yr"], AQUA, "^", "Over 5.5 years (not fully covered)", 0.2)):
        ys = [merged(r, keys) for r in ranges]
        points(ax3, [i + dx for i in range(len(ranges))], [y[0] for y in ys], [y[1] for y in ys], color, marker, label)
    ax3.set_xticks(range(len(ranges)))
    ax3.set_xticklabels(["50 – 350", "350 – 1,000", "1,000 – 1,800", "over 1,800"])
    ax3.set_xlim(-0.55, len(ranges) - 0.45)
    ax3.set_ylim(44, 84)
    ax3.set_yticks([50, 60, 70, 80])
    ax3.set_yticklabels(["50%", "60%", "70%", "80%"])
    ax3.set_xlabel("Projected separation of the outer pair (AU)")
    ax3.set_title("(c) Same share, split by inner orbital period", loc="left", fontsize=10.5, color=INK)
    ax3.legend(frameon=False, fontsize=9, loc="upper right", labelcolor=INK2, handletextpad=0.4, borderaxespad=0.2)

    fig.tight_layout(w_pad=2.2)
    fig.savefig(out_path, dpi=110, facecolor="white", pil_kwargs={"quality": 88} if out_path.endswith(".webp") else {})
    print("wrote", out_path)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
