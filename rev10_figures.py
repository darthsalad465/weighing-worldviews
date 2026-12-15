"""
Generate publication-grade diagrams for Weighing Worldviews Revision X.
Matches Revision IX's exact visual aesthetic:
  - Navy:   #0F2437
  - Teal:   #226E6A
  - Slate:  #5D8A8D
  - Copper: #B36E3B
  - Gold:   #C98A4B
  - Grid:   #D5DDE5
"""

import os
import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from simulation_model import make_rev10_branches, evaluate_model

NAVY = "#0F2437"
TEAL = "#226E6A"
SLATE = "#5B8689"
COPPER = "#B36E3B"
GOLD = "#C98A4B"
GRID = "#D8E0E8"
BG_SOFT = "#F6F8FA"
TEXT_MUTED = "#475569"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "text.color": NAVY,
    "axes.labelcolor": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

OUT_DIR = "figures"
os.makedirs(OUT_DIR, exist_ok=True)


def fig_existence_cascade():
    """
    Two-panel diagram for §4.14.3 showcasing the scale of how rare it is to be alive:
      Top panel: Linear orders of magnitude (-log10 p) across 3 color-coded reference classes.
      Bottom panel: Double-logarithmic scale (log10(-log10 p)) revealing the chasm to
                    10-generation pedigree (14,900 digits), 250kyr lineage (102,314 digits),
                    and Penrose's initial entropy (10^123 digits).
    """
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(10.5, 8.2), gridspec_kw={"height_ratios": [1.55, 1.0]}, dpi=300
    )
    fig.subplots_adjust(hspace=0.42, left=0.29, right=0.92, top=0.93, bottom=0.08)

    # --- TOP PANEL ---
    items = [
        ("Habitable-zone rocky planet",      0.51,   TEAL,   "1 in 3.2 (per star)"),
        ("6-step evolutionary transition",   8.89,   TEAL,   "1 in 7.8 × 10⁸"),
        ("Slow abiogenesis (1 Gyr trial)",   9.00,   TEAL,   "1 in 10⁹"),
        ("Exact gamete pair (retrospective)",11.01,  NAVY,   "1 in 1.02 × 10¹¹"),
        ("Meeting + exact gamete pair",      14.56,  NAVY,   "1 in 3.66 × 10¹⁴"),
        ("Slow life × rare sentience",       15.00,  TEAL,   "1 in 10¹⁵"),
        ("Higgs hierarchy (linear y)",       16.00,  COPPER, "1 in 10¹⁶"),
        ("Higgs hierarchy (quadratic y²)",   32.00,  COPPER, "1 in 10³²"),
        ("Vacuum energy (Barnes bound)",     90.00,  COPPER, "1 in 10⁹⁰"),
        ("Vacuum energy (observed width)",  120.00,  COPPER, "1 in 10¹²⁰"),
    ]
    labels = [x[0] for x in items]
    vals = [x[1] for x in items]
    colors = [x[2] for x in items]
    notes = [x[3] for x in items]
    y = np.arange(len(items))

    ax1.barh(y, vals, height=0.62, color=colors, edgecolor="none", zorder=3)
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=9.5)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 162)
    ax1.set_xlabel("Orders of magnitude of improbability  (−log₁₀ p)", fontsize=10, fontweight="bold")
    ax1.set_title("A. Cosmic, Biological and Single-Birth Scales (Linear Orders of Magnitude)", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="x", color=GRID, linestyle="-", linewidth=0.7, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    for yi, v, note in zip(y, vals, notes):
        ax1.text(v + 2.0, yi, f"{v:.2f}  ({note})", va="center", ha="left", fontsize=8.5, color=NAVY)

    legend_handles = [
        mpatches.Patch(color=COPPER, label="Cosmic & physical preconditions (independently specified)"),
        mpatches.Patch(color=TEAL,   label="Planetary, biological & evolutionary filters"),
        mpatches.Patch(color=NAVY,   label="Personal birth specificity (retrospective target)"),
    ]
    ax1.legend(handles=legend_handles, loc="upper right", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.3)

    # --- BOTTOM PANEL: DOUBLE-LOG SCALE ---
    dl_items = [
        ("Meeting + exact gamete pair",      math.log10(14.56),     NAVY,   "14.6 digits"),
        ("Vacuum energy (observed width)",   math.log10(120.0),     COPPER, "120 digits"),
        ("10-generation binary pedigree",    math.log10(14899.4),   NAVY,   "14,899 digits"),
        ("250,000-yr single lineage",        math.log10(102314.0),  NAVY,   "102,314 digits"),
        ("Penrose initial entropy (Ωᵢ/Ωₘ)",  123.0,                 COPPER, "10¹²³ digits (double exp.)"),
    ]
    dl_labels = [x[0] for x in dl_items]
    dl_vals = [x[1] for x in dl_items]
    dl_colors = [x[2] for x in dl_items]
    dl_notes = [x[3] for x in dl_items]
    y2 = np.arange(len(dl_items))

    ax2.barh(y2, dl_vals, height=0.58, color=dl_colors, edgecolor="none", zorder=3)
    ax2.set_yticks(y2)
    ax2.set_yticklabels(dl_labels, fontsize=9.5)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 178)
    ax2.set_xlabel("Logarithm of the number of digits  (log₁₀(−log₁₀ p))", fontsize=10, fontweight="bold")
    ax2.set_title("B. The Double-Exponential Chasm (Pedigrees & Initial Entropy)", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="x", color=GRID, linestyle="-", linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    for yi, v, note in zip(y2, dl_vals, dl_notes):
        ax2.text(v + 1.8, yi, f"{v:.2f}  —  {note}", va="center", ha="left", fontsize=8.5, color=NAVY)

    path = os.path.join(OUT_DIR, "fig1b_existence_cascade.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print("Saved", path)


def fig_pedigree_collapse():
    """
    Two-panel diagram for §4.14.7:
      Left: Binary ancestor slots 2^G vs. historical world population (pedigree collapse).
      Right: Sensitivity of 10-generation pedigree exponent to contact pool k and distinct draws (Table 8).
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.5), dpi=300)
    fig.subplots_adjust(wspace=0.34, left=0.09, right=0.97, top=0.84, bottom=0.15)

    # --- LEFT PANEL ---
    gens = np.arange(1, 41)
    binary_slots = 2.0 ** gens
    # Approximate historical world population over last ~1,076 years (26.9 yr/gen, 2026 back to ~950 CE)
    years_ago = gens * 26.9
    # Smooth historical curve: ~8e9 today -> ~1e9 at 220 yr -> ~5e8 at 500 yr -> ~3e8 at 1000 yr
    world_pop = 8.0e9 * np.exp(-years_ago / 140.0) + 2.8e8

    ax1.semilogy(gens, binary_slots, color=COPPER, linewidth=2.4, label="Theoretical binary slots (2ᴳ)")
    ax1.semilogy(gens, world_pop, color=TEAL, linewidth=2.4, linestyle="--", label="Approx. global population")
    ax1.fill_between(gens, world_pop, binary_slots, where=(binary_slots > world_pop),
                     color=COPPER, alpha=0.14, label="Impossible without shared ancestors")

    # Find crossing
    cross_idx = np.where(binary_slots > world_pop)[0][0]
    ax1.scatter([gens[cross_idx]], [binary_slots[cross_idx]], color=NAVY, s=45, zorder=5)
    ax1.annotate(
        f"Crossing ≈ G={gens[cross_idx]}\n(~{int(years_ago[cross_idx])} yrs ago)",
        xy=(gens[cross_idx], binary_slots[cross_idx]),
        xytext=(15, 3e10),
        arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.0),
        fontsize=8.5, color=NAVY, fontweight="bold"
    )
    ax1.annotate(
        "G = 40:\n1.10 trillion slots",
        xy=(40, 2**40), xytext=(27, 4e11),
        fontsize=8.5, color=COPPER, fontweight="bold"
    )

    ax1.set_xlim(1, 41)
    ax1.set_ylim(1, 5e12)
    ax1.set_xlabel("Generations back (G, at 26.9 yrs/gen)", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Number of individuals (log scale)", fontsize=9.5, fontweight="bold")
    ax1.set_title("A. Binary Tree vs. Global Population", fontsize=10.5, fontweight="bold", loc="left", pad=8)
    ax1.grid(True, which="major", color=GRID, linewidth=0.7)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white", edgecolor=GRID)

    # --- RIGHT PANEL (Table 8 data) ---
    contacts = ["k = 100\ncontacts", "k = 1,000\ncontacts", "k = 10,000\ncontacts"]
    exp_1023 = [15922.40, 14899.40, 13876.40]
    exp_900 = [14007.98, 13107.98, 12207.98]
    x = np.arange(len(contacts))
    w = 0.34

    b1 = ax2.bar(x - w/2, exp_1023, width=w, color=NAVY, label="1,023 distinct conceptions", zorder=3)
    b2 = ax2.bar(x + w/2, exp_900, width=w, color=TEAL, label="900 distinct conceptions", zorder=3)

    for bar in list(b1) + list(b2):
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, h + 220, f"{h:,.0f}",
                 ha="center", va="bottom", fontsize=8.0, color=NAVY, fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels(contacts, fontsize=9)
    ax2.set_ylim(0, 18500)
    ax2.set_ylabel("Exponent magnitude  (−log₁₀ p)", fontsize=9.5, fontweight="bold")
    ax2.set_title("B. 10-Generation Exponent Sensitivity (Table 8)", fontsize=10.5, fontweight="bold", loc="left", pad=8)
    ax2.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", edgecolor=GRID)

    path = os.path.join(OUT_DIR, "fig1c_pedigree_collapse.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print("Saved", path)


def fig_many_sites_and_targets():
    """
    Two-panel diagram for §4.15.3 & §4.15.5:
      Left: Poisson saturation across 10 billion eligible stars (Table 6).
      Right: Retrospective cancellation (w_i = 1/K -> LR = 1) vs. independently specified target class.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.4), dpi=300)
    fig.subplots_adjust(wspace=0.32, left=0.09, right=0.97, top=0.84, bottom=0.16)

    # --- LEFT PANEL ---
    N_eff = 1e10 * 0.37  # 3.7 billion habitable-zone candidates
    log_f = np.linspace(-13, -7, 400)
    f_vals = 10.0 ** log_f
    p_at_least_one = 1.0 - np.exp(-N_eff * f_vals)

    ax1.plot(log_f, p_at_least_one * 100, color=TEAL, linewidth=2.6, zorder=3)
    ax1.fill_between(log_f, 0, p_at_least_one * 100, color=TEAL, alpha=0.10)

    # Mark Table 6 points + 50% threshold
    pts = [
        (-12.0, (1 - math.exp(-N_eff * 1e-12))*100, "f = 10⁻¹²\n(0.37%)", (-12.7, 18)),
        (math.log10(math.log(2)/N_eff), 50.0, "50% threshold\nf = 1.87 × 10⁻¹⁰", (-12.5, 62)),
        (-8.0, 100.0, "f = 10⁻⁸\n(≈ 100%)", (-9.2, 78)),
    ]
    for lx, py, txt, xytext in pts:
        ax1.scatter([lx], [py], color=COPPER, s=48, zorder=5)
        ax1.annotate(txt, xy=(lx, py), xytext=xytext,
                     arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.9),
                     fontsize=8.2, color=NAVY, fontweight="bold")

    ax1.axhline(50, color=GRID, linestyle="--", linewidth=1.0)
    ax1.set_xlim(-13, -7)
    ax1.set_ylim(-3, 108)
    ax1.set_xlabel("Log₁₀ joint per-planet success chance  (log₁₀ f)", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("P(at least one observer-bearing world) %", fontsize=9.5, fontweight="bold")
    ax1.set_title("A. Many-Sites Saturation (3.7 Billion Candidates)", fontsize=10.5, fontweight="bold", loc="left", pad=8)
    ax1.grid(True, color=GRID, linewidth=0.7)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # --- RIGHT PANEL ---
    # Likelihood ratio BF = K * w_i across target types
    categories = [
        "Exact retrospective\nbiography\n(wᵢ = 1/K)",
        "Generic life-permitting\nclass (broad prior,\nBF ≈ 2)",
        "Independently specified\ntarget (1% share,\nBF ≈ 20)",
        "Strong prior promise\nor narrow target\n(BF ≈ 100)",
    ]
    lrs = [1.0, 2.0, 20.0, 100.0]
    bar_colors = [NAVY, SLATE, TEAL, COPPER]
    y = np.arange(len(categories))

    ax2.barh(y, lrs, height=0.55, color=bar_colors, zorder=3)
    ax2.set_xscale("log")
    ax2.set_xlim(0.5, 350)
    ax2.axvline(1.0, color=NAVY, linestyle="--", linewidth=1.1, zorder=4)
    ax2.set_yticks(y)
    ax2.set_yticklabels(categories, fontsize=8.5)
    ax2.invert_yaxis()
    ax2.set_xlabel("Evidential likelihood ratio  (K · wᵢ, log scale)", fontsize=9.5, fontweight="bold")
    ax2.set_title("B. Retrospective Cancellation vs. Specified Targets", fontsize=10.5, fontweight="bold", loc="left", pad=8)
    ax2.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    labels_lr = ["LR = 1.0 (cancels!)", "LR = 2.0", "LR = 20", "LR = 100"]
    for yi, v, lbl in zip(y, lrs, labels_lr):
        ax2.text(v * 1.18, yi, lbl, va="center", ha="left", fontsize=8.5, fontweight="bold", color=NAVY)

    path = os.path.join(OUT_DIR, "fig1d_many_sites_and_targets.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print("Saved", path)


def fig_three_questions():
    """
    Revision X Chapter 9 (§9.22) diagram comparing the Three Separated Questions
    under the Reference model (h=1.0) and Biological Central Split (h=0.5).
    """
    b10 = make_rev10_branches()
    r10 = evaluate_model(b10, sim_is_deity=False, h_bio=1.0)
    r10_d = evaluate_model(b10, sim_is_deity=True, h_bio=1.0)
    r10_b = evaluate_model(b10, sim_is_deity=False, h_bio=0.5)
    r10_bd = evaluate_model(b10, sim_is_deity=True, h_bio=0.5)

    labels = [
        "Q2: Ultimate reality has\nan intelligent foundation",
        "Q1: Observable universe\nintentionally created",
        "Q3: At least one deity\n(simulator excluded)",
        "Q3*: At least one deity\n(simulator as creator-god)",
    ]
    ref_vals = [r10["q2_prop"]*100, r10["q1_prop"]*100, r10["q3_prop"]*100, r10_d["q3_prop"]*100]
    bio_vals = [r10_b["q2_prop"]*100, r10_b["q1_prop"]*100, r10_b["q3_prop"]*100, r10_bd["q3_prop"]*100]

    fig, ax = plt.subplots(figsize=(9.6, 4.9), dpi=300)
    fig.subplots_adjust(left=0.31, right=0.95, top=0.78, bottom=0.14)
    y = np.arange(len(labels))
    h = 0.34

    ax.barh(y - h/2, ref_vals, height=h, color=TEAL, label="Revision X reference (h = 1.0)", zorder=3)
    ax.barh(y + h/2, bio_vals, height=h, color=COPPER, label="With biological central split (h = 0.5)", zorder=3)

    ax.axvline(50.0, color=NAVY, linestyle="--", linewidth=1.2, zorder=4)
    ax.text(50.7, -0.45, "50% parity", fontsize=8.5, color=NAVY, fontweight="bold")

    for yi, rv, bv in zip(y, ref_vals, bio_vals):
        ax.text(rv + 0.7, yi - h/2, f"{rv:.2f}%", va="center", ha="left", fontsize=8.8, fontweight="bold", color=NAVY)
        ax.text(bv + 0.7, yi + h/2, f"{bv:.2f}%", va="center", ha="left", fontsize=8.8, fontweight="bold", color=COPPER)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 58)
    ax.set_xlabel("Posterior probability (%, proportional residual allocation)", fontsize=9.8, fontweight="bold")
    ax.set_title("Three Separated Questions (Reference Simulation Prior = 4%)", fontsize=10.8, fontweight="bold", loc="left", pad=30)
    ax.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.01), ncol=2, frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.8)

    path = os.path.join(OUT_DIR, "fig5_three_questions.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print("Saved", path)


def fig_simulation_sensitivity():
    """
    Revision X Chapter 9 (§9.22) sensitivity sweep showing how increasing the
    prior weight on Naturalistic Simulation (within physicalism's 0.31)
    drives Q1 (observable universe intentionally created) past 50% while
    Q2 (ultimate reality has an intelligent foundation) remains near 40%.
    """
    priors = np.linspace(0.005, 0.25, 60)
    q1s, q2s, q3ex, q3in = [], [], [], []
    for sp in priors:
        br = make_rev10_branches(sim_prior=float(sp))
        r_ex = evaluate_model(br, sim_is_deity=False)
        r_in = evaluate_model(br, sim_is_deity=True)
        q1s.append(r_ex["q1_prop"] * 100)
        q2s.append(r_ex["q2_prop"] * 100)
        q3ex.append(r_ex["q3_prop"] * 100)
        q3in.append(r_in["q3_prop"] * 100)

    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=300)
    fig.subplots_adjust(left=0.10, right=0.95, top=0.86, bottom=0.14)

    ax.plot(priors * 100, q3in, color=GOLD, linewidth=2.2, linestyle=":", label="Q3*: Any deity (simulator counted as creator-god)")
    ax.plot(priors * 100, q1s,  color=COPPER, linewidth=2.8, label="Q1: Observable universe intentionally created")
    ax.plot(priors * 100, q3ex, color=TEAL, linewidth=2.2, linestyle="--", label="Q3: Any deity (simulator excluded)")
    ax.plot(priors * 100, q2s,  color=NAVY, linewidth=2.8, label="Q2: Ultimate reality has an intelligent foundation")

    ax.axhline(50.0, color=TEXT_MUTED, linestyle="--", linewidth=1.0, alpha=0.8)
    ax.axvline(4.0, color=GRID, linestyle="-", linewidth=1.4, zorder=1)
    ax.text(4.3, 33.5, "Ref. prior (4%)", fontsize=8.5, color=TEXT_MUTED, fontweight="bold")
    ax.text(0.8, 50.8, "50% threshold", fontsize=8.5, color=TEXT_MUTED)

    ax.fill_between(priors * 100, q2s, q1s, color=COPPER, alpha=0.10, label="Gap: created universe with naturalistic base")

    ax.set_xlim(0, 25.5)
    ax.set_ylim(32, 72)
    ax.set_xlabel("Prior mass assigned to Naturalistic Simulation (within 31% physicalism, %)", fontsize=9.8, fontweight="bold")
    ax.set_ylabel("Posterior probability (%)", fontsize=9.8, fontweight="bold")
    ax.set_title("How Simulation Prior Separates Intentional Creation (Q1) from Ultimate Foundation (Q2)", fontsize=10.8, fontweight="bold", loc="left", pad=12)
    ax.grid(True, color=GRID, linewidth=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=GRID, fontsize=8.4)

    path = os.path.join(OUT_DIR, "fig6_simulation_sensitivity.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print("Saved", path)


if __name__ == "__main__":
    fig_existence_cascade()
    fig_pedigree_collapse()
    fig_many_sites_and_targets()
    fig_three_questions()
    fig_simulation_sensitivity()
    print("All 5 Revision X figures generated.")
