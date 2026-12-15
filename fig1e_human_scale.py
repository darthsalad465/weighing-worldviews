"""
Generate Figure 1e: What These Odds Actually Look Like at Human Scale.
Designed so ANY human reader viscerally grasps how unimaginably small
10^-11, 10^-15, 10^-120, 10^-14899, and 10^(-10^123) actually are:
  - Panel A: Literal 3-stage Dot-Field Zoom (1 in 100 -> 1 in 10,000 ->
             what 1 in 10^11 and 1 in 10^120 would require at the same dot size).
  - Panel B: Verified Real-World Physical Analogies from 1 in 3 up to Penrose's
             double exponential, explicitly marking the 10^80 Observable-Universe
             Atom Wall.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

NAVY = "#0F2437"
TEAL = "#226E6A"
SLATE = "#5B8689"
COPPER = "#B36E3B"
GOLD = "#D99B52"
GRID = "#D8E0E8"
BG_SOFT = "#F6F8FA"
TEXT_MUTED = "#475569"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "text.color": NAVY,
    "figure.facecolor": "white",
})


def make_fig1e():
    fig = plt.figure(figsize=(11.2, 8.6), dpi=300)
    # Top row: 3 literal zoom panels; Bottom row: Physical analogy visual ladder
    gs = fig.add_gridspec(2, 3, height_ratios=[1.0, 1.55], hspace=0.38, wspace=0.22,
                          left=0.05, right=0.96, top=0.92, bottom=0.05)

    fig.suptitle("What These Chances Actually Look Like at Human Scale",
                 fontsize=13.0, fontweight="bold", color=NAVY, y=0.97)

    # --- PANEL A1: 1 IN 100 (10x10 dot grid) ---
    ax1 = fig.add_subplot(gs[0, 0])
    gx, gy = np.meshgrid(np.arange(10), np.arange(10))
    ax1.scatter(gx.ravel(), gy.ravel(), s=22, color="#CBD5E1", edgecolor="none")
    ax1.scatter([6], [4], s=42, color=COPPER, edgecolor=NAVY, linewidth=0.7, zorder=5)
    ax1.set_xlim(-0.8, 9.8); ax1.set_ylim(-0.8, 9.8)
    ax1.set_aspect("equal")
    ax1.set_xticks([]); ax1.set_yticks([])
    for sp in ax1.spines.values(): sp.set_color(GRID); sp.set_linewidth(1.0)
    ax1.set_title("1 in 100  (10⁻²)", fontsize=10.0, fontweight="bold", color=NAVY, pad=6)
    ax1.set_xlabel("1 copper dot in a 10 × 10 grid\n(immediately visible)", fontsize=8.3, color=TEXT_MUTED, labelpad=6)

    # --- PANEL A2: 1 IN 10,000 (TRUE 100x100 = 10,000 dot grid) ---
    ax2 = fig.add_subplot(gs[0, 1])
    gx2, gy2 = np.meshgrid(np.linspace(0, 1, 100), np.linspace(0, 1, 100))
    ax2.scatter(gx2.ravel(), gy2.ravel(), s=0.35, color="#CBD5E1", edgecolor="none")
    # Highlight 1 single pinpoint out of 10,000
    ax2.scatter([0.63], [0.41], s=14, color=COPPER, zorder=5)
    circ = patches.Circle((0.63, 0.41), 0.085, fill=False, edgecolor=COPPER, linewidth=1.1, linestyle="--")
    ax2.add_patch(circ)
    ax2.set_xlim(-0.04, 1.04); ax2.set_ylim(-0.04, 1.04)
    ax2.set_aspect("equal")
    ax2.set_xticks([]); ax2.set_yticks([])
    for sp in ax2.spines.values(): sp.set_color(GRID); sp.set_linewidth(1.0)
    ax2.set_title("1 in 10,000  (10⁻⁴)", fontsize=10.0, fontweight="bold", color=NAVY, pad=6)
    ax2.set_xlabel("1 copper dot in a 100 × 100 grid\n(still 10,000,000× larger than 1 birth)", fontsize=8.3, color=TEXT_MUTED, labelpad=6)

    # --- PANEL A3: WHAT 1 IN 10^11 & 10^120 REQUIRE AT THE SAME DOT SIZE ---
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_xlim(0, 10); ax3.set_ylim(0, 10)
    ax3.set_xticks([]); ax3.set_yticks([])
    ax3.set_facecolor(BG_SOFT)
    for sp in ax3.spines.values(): sp.set_color(TEAL); sp.set_linewidth(1.2)
    ax3.set_title("At This Exact Same Dot Size...", fontsize=10.0, fontweight="bold", color=TEAL, pad=6)

    ax3.text(0.55, 8.3, "• Exact gamete pair (1 in 10¹¹):", fontsize=8.6, fontweight="bold", color=NAVY)
    ax3.text(0.85, 6.7, "Needs 10,000,000 more boxes —\na flat poster covering ~10 football\nfields hiding ONE microscopic dot.", fontsize=8.1, color=TEXT_MUTED)

    ax3.text(0.55, 4.3, "• Vacuum energy (1 in 10¹²⁰):", fontsize=8.6, fontweight="bold", color=COPPER)
    ax3.text(0.85, 2.2, "The poster would be ~10³⁰ times\nwider than the entire observable\nuniverse (93 billion light-years).", fontsize=8.1, color=TEXT_MUTED)
    ax3.set_xlabel("Why human intuition breaks\npast 1 in 10,000", fontsize=8.3, color=TEXT_MUTED, labelpad=6)

    # --- PANEL B: PHYSICAL ANALOGY CARDS (VISCERAL HUMAN-SCALE LADDER) ---
    axb = fig.add_subplot(gs[1, :])
    axb.set_xlim(0, 100)
    axb.set_ylim(0, 8.1)
    axb.axis("off")

    axb.text(0.0, 7.75, "Physical-World Equivalents of the Key Chances in §4.14 (Read Top to Bottom)",
             fontsize=10.8, fontweight="bold", color=NAVY)

    rows = [
        ("1 in 3.2",       "10⁻⁰·⁵¹",   TEAL,   "Habitable rocky planet",
         "Picking 1 marked card out of 3 playing cards laid face-down on a table."),
        ("1 in 102 billion","10⁻¹¹·⁰¹", NAVY,   "Exact gamete pair (your birth)",
         "Picking 1 specific star out of the entire Milky Way galaxy — blindfolded on the first try."),
        ("1 in 366 trillion","10⁻¹⁴·⁵⁶",NAVY,   "Parents meeting + exact gamete",
         "Picking 1 exact second out of the last 11.6 million years (back to the Miocene epoch)."),
        ("1 in 10¹²⁰",     "10⁻¹²⁰",    COPPER, "Vacuum energy window (Λ)",
         "Picking 1 specific atom out of the ENTIRE observable universe (10⁸⁰ atoms) — then beating 1-in-10⁴⁰ odds AGAIN."),
        ("1 in 10¹⁴,⁸⁹⁹",  "14,899 zeros", NAVY, "10-generation binary pedigree",
         "Just printing the denominator in 10-pt type would fill ~5 solid pages of uninterrupted zeros."),
        ("1 in 10¹⁰²,³¹⁴", "102,314 zeros",NAVY, "250,000-yr single lineage",
         "Printing the denominator alone would fill ~35 solid pages of uninterrupted zeros (still cancels to LR = 1.0)."),
        ("1 in 10^(10¹²³)","10¹²³ zeros",COPPER,"Penrose initial entropy (Ωᵢ/Ωₘ)",
         "Even if EVERY ATOM in the observable universe (10⁸⁰) were a tiny zero, you would need 10⁴³ MORE universes just to write the number."),
    ]

    y_positions = [6.95, 5.98, 5.01, 3.60, 2.63, 1.66, 0.69]
    for i, (odds_txt, exp_txt, col, title, desc) in enumerate(rows):
        y = y_positions[i]
        # Subtle card background
        bg_col = "#FDF6F0" if col == COPPER else ("#F0F6F5" if col == TEAL else "#F4F6F9")
        rect = patches.FancyBboxPatch((0.2, y - 0.36), 99.6, 0.74,
                                      boxstyle="round,pad=0.06,rounding_size=0.14",
                                      facecolor=bg_col, edgecolor=GRID, linewidth=0.8)
        axb.add_patch(rect)
        # Left colored pill
        pill = patches.FancyBboxPatch((0.8, y - 0.25), 16.5, 0.50,
                                      boxstyle="round,pad=0.03,rounding_size=0.12",
                                      facecolor=col, edgecolor="none")
        axb.add_patch(pill)
        axb.text(9.05, y + 0.01, odds_txt, ha="center", va="center",
                 fontsize=8.6, fontweight="bold", color="white")

        # Title + physical analogy
        axb.text(19.0, y + 0.14, f"{title}   ({exp_txt})", ha="left", va="center",
                 fontsize=9.0, fontweight="bold", color=NAVY)
        axb.text(19.0, y - 0.16, desc, ha="left", va="center",
                 fontsize=8.25, color=TEXT_MUTED)

    # Atom-wall divider callout cleanly centered in the wider gap between row 2 and row 3
    y_wall = 4.305
    axb.plot([0.5, 99.5], [y_wall, y_wall], color=COPPER, linestyle="--", linewidth=1.3)
    axb.text(50.0, y_wall, "  ▼  BELOW THIS LINE: EXCEEDS ALL ~10⁸⁰ ATOMS IN THE OBSERVABLE UNIVERSE  ▼  ",
             ha="center", va="center", fontsize=7.8, fontweight="bold", color=COPPER,
             bbox=dict(facecolor="white", edgecolor=COPPER, linewidth=0.8, boxstyle="round,pad=0.22"))

    os.makedirs("figures", exist_ok=True)
    out = os.path.join("figures", "fig1e_human_scale_intuition.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig1e()
