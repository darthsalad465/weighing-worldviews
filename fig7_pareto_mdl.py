"""
Generate Figure 7: The Epistemic Pareto Frontier and bit-cost gap (Revision X §9.23; uniform markers since Revision XII).
Matches Revision IX/X visual palette: Navy #0F2437, Teal #226E6A, Copper #B36E3B.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from mdl_model import compute_family_mdl

NAVY = "#0F2437"
TEAL = "#226E6A"
SLATE = "#5B8689"
COPPER = "#B36E3B"
GRID = "#D8E0E8"
TEXT_MUTED = "#475569"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "text.color": NAVY,
    "axes.labelcolor": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def make_fig7():
    ledger, top_10 = compute_family_mdl()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.9), gridspec_kw={"width_ratios": [1.3, 1.0]}, dpi=300)
    fig.subplots_adjust(wspace=0.34, left=0.07, right=0.97, top=0.84, bottom=0.15)

    # --- PANEL A: 2D EPISTEMIC PARETO FRONTIER ---
    # Plot diagonal iso-cost lines (L_prior + L_surp = const)
    xs_line = np.linspace(1.2, 7.2, 100)
    for const, lbl_x in [(2.0, 2.2), (3.5, 3.0), (5.0, 4.4), (6.5, 5.75)]:
        ys_line = const - xs_line
        ax1.plot(xs_line, ys_line, color=GRID, linestyle=":", linewidth=0.9, zorder=1)
        if -0.55 <= (const - lbl_x) <= 0.95:
            ax1.text(lbl_x, const - lbl_x + 0.03, f"{const:.1f} bits", fontsize=7.3, color=TEXT_MUTED, rotation=-32, ha="center")

    # Frontier curve connecting the 3 Pareto-optimal points sorted by L_prior
    frontier = sorted([x for x in top_10 if x["pareto_optimal"]], key=lambda d: d["l_prior"])
    fx = [d["l_prior"] for d in frontier]
    fy = [d["l_surp"] for d in frontier]
    ax1.plot(fx, fy, color=COPPER, linewidth=2.2, linestyle="-", zorder=3, label="Epistemic Pareto Frontier")

    # Custom label offsets so ZERO labels overlap!
    offsets = {
        "Perfect theism (all)":    (0.15,  0.08),
        "Unsimulated physicalism": (0.15,  0.08),
        "Russellian naturalism":   (0.15, -0.11),
        "Limited cosmic mind":     (0.15, -0.11),
        "Deism":                   (-0.68, -0.02),
        "Idealism incl. Advaita":  (0.15,  0.07),
        "Naturalistic simulation": (0.15,  0.07),
        "Traditional Buddhism":    (0.15, -0.11),
        "Axiarchism":              (0.15,  0.07),
        "Jainism":                 (-0.72, 0.11),
    }

    for d in top_10:
        is_opt = d["pareto_optimal"]
        c = COPPER if is_opt else TEAL
        s = 150  # uniform marker size (Patch Debt score removed in Revision XII)
        ax1.scatter([d["l_prior"]], [d["l_surp"]], s=s, color=c, alpha=0.88, edgecolor=NAVY, linewidth=0.9, zorder=5)
        dx, dy = offsets.get(d["family"], (0.12, 0.06))
        short_name = d["family"].replace(" (all)", "").replace(" incl. Advaita", "")
        ax1.text(d["l_prior"] + dx, d["l_surp"] + dy, short_name,
                 fontsize=8.0, fontweight=("bold" if is_opt else "normal"),
                 color=(NAVY if is_opt else TEXT_MUTED), va="center")

    ax1.axhline(0.0, color=NAVY, linestyle="--", linewidth=0.8, alpha=0.5, zorder=2)
    ax1.set_xlim(1.3, 7.2)
    ax1.set_ylim(-0.68, 1.05)
    ax1.set_xlabel("Upfront complexity cost  L_prior = −log₂(π)  [bits]", fontsize=9.0, fontweight="bold")
    ax1.set_ylabel("Predictive surprise  L_surp = −log₂(LR)  [bits]", fontsize=9.0, fontweight="bold")
    ax1.set_title("A. Epistemic Pareto Frontier", fontsize=10.2, fontweight="bold", loc="left", pad=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower left", fontsize=8.0, frameon=True, facecolor="white", edgecolor=GRID)

    # --- PANEL B: BIT GAP FROM LEADER (RICHTER SCALE) ---
    # Show key families + major revealed traditions sorted by Delta bits
    selected_names = [
        "Unsimulated physicalism",
        "Perfect theism (all)",
        "Russellian naturalism",
        "Limited cosmic mind",
        "Deism",
        "Idealism incl. Advaita",
        "Naturalistic simulation",
        "Traditional Buddhism",
        "Judaism (together)",
        "Nicene Christianity",
        "Islam",
        "Theistic Vedānta",
    ]
    sel = [next(x for x in ledger if x["family"] == nm) for nm in selected_names]
    sel.sort(key=lambda d: d["delta_bits"])

    y = np.arange(len(sel))
    vals = [d["delta_bits"] for d in sel]
    cols = [COPPER if d["family"] in ("Unsimulated physicalism", "Perfect theism (all)", "Russellian naturalism") else TEAL for d in sel]
    lbls = [d["family"].replace(" (all)", "").replace(" incl. Advaita", "") for d in sel]

    ax2.barh(y, vals, height=0.62, color=cols, zorder=3)
    ax2.set_yticks(y)
    ax2.set_yticklabels(lbls, fontsize=8.3)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 6.0)
    ax2.set_xlabel("Bit gap from leader  ΔL  (1 bit = 2:1 odds)", fontsize=9.0, fontweight="bold")
    ax2.set_title("B. Total Bit-Cost Gap (Lower = Better Compression)", fontsize=10.2, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    for yi, v in zip(y, vals):
        ax2.text(v + 0.09, yi, f"{v:.2f} b", va="center", ha="left", fontsize=8.0, color=NAVY, fontweight="bold")

    os.makedirs("figures", exist_ok=True)
    out = os.path.join("figures", "fig7_pareto_mdl.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig7()
