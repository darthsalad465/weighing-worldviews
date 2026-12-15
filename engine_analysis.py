"""
Worldview Probability Engine — Core Python Verification & 100,000-Run Monte Carlo Analysis.

1. Extracts all 71 graded propositions from Appendix A (Table 67) of Weighing_Worldviews_X.docx
   and classifies each into its domain cluster -> engine/propositions.json.
2. Computes the exact 9-Level Proposition Ladder (Revision X reference + Equal-9-Families audit).
3. Runs a 100,000-draw Monte Carlo sensitivity simulation over defensible log-normal / beta
   uncertainty distributions around the Revision X inputs, reporting median, 10-90% credible
   intervals, probability of crossing 50%, and 50%/95%/99% adversarial Bayes-factor thresholds.
4. Generates Figure 8 (figures/fig8_monte_carlo_and_ladder.png) for Appendix I of the dissertation.
"""

import json
import math
import os
import zipfile
import xml.etree.ElementTree as ET
import numpy as np
import matplotlib.pyplot as plt

from simulation_model import (
    make_rev10_branches,
    evaluate_model,
    PERFECT_THEISM_NAMES,
    PURPOSIVE_ULTIMATE_NAMES,
    FINITE_GOD_NAMES,
    DEITY_REF_NAMES,
    KNOWN_MASS,
)

DOCX_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Weighing_Worldviews_X.docx")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

NAVY = "#0F2437"
TEAL = "#226E6A"
COPPER = "#B36E3B"
GOLD = "#C98A4B"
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


# Categories assigned by hand for every proposition in Appendix A (Table 67).
# Keyword matching on the verdict text put several propositions in the wrong
# category (for example consciousness under Eastern traditions and the Trinity
# under cosmology), so the register uses this explicit map. classify_prop()
# is only a fallback for propositions added later, and reads the proposition
# text alone, never the verdict.
CATEGORY_BY_ID = {}
for _cat, _ids in {
    "Cosmology & Existence": [1, 4, 45],
    "God, Naturalism & Revelation": [2, 3, 8, 9, 27, 28, 29],
    "Mind, Reason & Value": [5, 6, 7, 46],
    "Christianity": [10, 11, 12, 13, 14, 15, 16, 17, 23, 25, 47, 48, 49, 50, 51],
    "Islam": [18, 19, 20, 21, 22, 24, 26, 52],
    "Judaism": [30, 31, 32, 33, 42, 53],
    "Eastern & Other Traditions": [34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 54, 55,
                                   58, 59, 60, 61, 62, 70],
    "Religion & Society": [56, 57],
    "Simulation": [63, 64, 65, 66, 69],
    "Method & Fairness": [67, 68, 71],
}.items():
    for _i in _ids:
        assert _i not in CATEGORY_BY_ID, f"proposition {_i} listed twice"
        CATEGORY_BY_ID[_i] = _cat


def category_for(prop_id, proposition):
    return CATEGORY_BY_ID.get(prop_id) or classify_prop(proposition)


def classify_prop(text):
    t = text.lower()
    if any(k in t for k in ["simulat", "lattice", "digital hardware", "lazy-render"]):
        return "Simulation"
    if any(k in t for k in ["pareto", "mdl", "prior advantage", "equal nine-family", "bayesian", "method"]):
        return "Method & Fairness"
    if any(k in t for k in ["jesus", "paul", "resurrection", "shroud", "eucharist", "gospel", "bible", "canon", "daniel", "nicene", "crucif"]):
        return "Christianity"
    if any(k in t for k in ["muhammad", "qur", "hadith", "islam", "4:157", "uthman", "hijaz"]):
        return "Islam"
    if any(k in t for k in ["exodus", "israel", "judaism", "torah", "canaan", "moses"]):
        return "Judaism"
    if any(k in t for k in ["ved", "buddh", "jain", "rebirth", "karma", "sikh", "bah", "latter-day", "smith", "abraham", "ghost dance", "indian", "advaita", "madhyamaka"]):
        return "Eastern & Other Traditions"
    if any(k in t for k in ["conscious", "mind", "brain", "memory", "near-death", "qualia", "harmony", "reason"]):
        return "Consciousness & Mind"
    if any(k in t for k in ["suffer", "evil", "hidden", "moral", "prayer", "healing", "fatima", "fátima", "miracle"]):
        return "Suffering, Hiddenness & Miracles"
    if any(k in t for k in ["evol", "biolog", "dna", "rna", "cell", "eye", "flagell", "ancest", "life", "origin", "pump", "blood", "replicat"]):
        return "Biology & Humanity"
    return "Cosmology & Existence"


def extract_propositions():
    with zipfile.ZipFile(DOCX_PATH, "r") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    body = doc.find(f"{W}body")
    t67 = None
    for i, el in enumerate(body):
        txt = "".join(t.text or "" for t in el.findall(f".//{W}t"))
        if "TABLE  67" in txt and "Register of propositions" in txt:
            t67 = body[i + 1]
            break
    assert t67 is not None
    props = []
    for tr in t67.findall(f"{W}tr")[1:]:
        cells = ["".join(t.text or "" for t in tc.findall(f".//{W}t")).strip() for tc in tr.findall(f"{W}tc")]
        if len(cells) >= 3 and cells[0].isdigit():
            props.append({
                "id": int(cells[0]),
                "proposition": cells[1],
                "verdict": cells[2],
                "category": category_for(int(cells[0]), cells[1]),
            })
    return props


def compute_9_levels(res_ex, res_in):
    """
    Compute the 9-Level Proposition Ladder cleanly from the 23-branch Revision X posterior
    (proportional residual allocation = dividing named mass by 0.91).
    """
    pm = {r["name"]: r["posterior"] for r in res_ex["rows"]}
    def prop(names):
        return sum(pm[n] for n in names) / KNOWN_MASS

    # L1: A necessary, value-based or mental non-brute foundation exists (Purposive ultimate + Idealism + Axiarchism)
    #     [Corrected in Rev XI: excludes contingent Russellian naturalism, Buddhism, and Jainism!]
    l1_names = PURPOSIVE_ULTIMATE_NAMES | {"Idealism incl. Advaita", "Axiarchism"}
    # L2: Mind or consciousness is fundamental (Purposive ultimate + Idealism + Russellian naturalism)
    #     [Corrected in Rev XI: includes Russellian naturalism!]
    l2_names = PURPOSIVE_ULTIMATE_NAMES | {"Idealism incl. Advaita", "Russellian naturalism"}
    # L3: Mind is fundamental outside naturalism (Purposive ultimate + Idealism)
    l3_names = PURPOSIVE_ULTIMATE_NAMES | {"Idealism incl. Advaita"}
    # L4: Observable universe intentionally created (Q1 = Purposive ultimate + Naturalistic simulation)
    l4_names = PURPOSIVE_ULTIMATE_NAMES | {"Naturalistic simulation"}
    # L5: At least one deity exists (Q3 excl. simulator / Q3* incl. simulator)
    l5_ex = res_ex["q3_prop"]
    l5_in = res_in["q3_prop"]
    # L6: Ultimate reality has an intelligent Creator foundation (Q2 = Perfect theism + Deism + Limited cosmic mind)
    l6_names = PURPOSIVE_ULTIMATE_NAMES
    # L7: Omnipotent, omniscient, perfectly good God exists (Perfect theism)
    l7_names = PERFECT_THEISM_NAMES
    # L8: God has specifically communicated with humanity (all revealed perfect-theism branches excl. Vindication only & No specified revelation)
    l8_names = PERFECT_THEISM_NAMES - {"No specified revelation", "Vindication only"}
    # L9: Specific major religion (Nicene Christianity)
    l9_revealed_sum = prop(l8_names)
    l9_nicene = (pm["Nicene, no stronger text claim"] + pm["Inspired, fallible Nicene"] + pm["Strict inerrancy, Nicene"]) / KNOWN_MASS
    l9_islam = pm["Islam"] / KNOWN_MASS
    l9_judaism = (pm["Classical Judaism"] + pm["Moderate Judaism"]) / KNOWN_MASS
    l9_buddhism = pm["Traditional Buddhism"] / KNOWN_MASS

    return [
        {"level": 1, "name": "Mind or consciousness is fundamental (incl. Russellian)",       "prob": prop(l2_names)},
        {"level": 2, "name": "A necessary, value-based or mental non-brute ground exists",    "prob": prop(l1_names)},
        {"level": 3, "name": "Non-naturalistic mind is fundamental to ultimate reality",      "prob": prop(l3_names)},
        {"level": 4, "name": "Our observable universe was intentionally created (Q1)",        "prob": prop(l4_names)},
        {"level": 5, "name": "At least one deity exists (Q3 excl. / Q3* incl. simulator)",    "prob": l5_ex, "prob_alt": l5_in},
        {"level": 6, "name": "Ultimate reality has an intelligent Creator foundation (Q2)",   "prob": prop(l6_names)},
        {"level": 7, "name": "An omnipotent, omniscient, perfectly good God exists",          "prob": prop(l7_names)},
        {"level": 8, "name": "God sent specific propositional revelation (excl. vindication)","prob": l9_revealed_sum},
        {"level": 9, "name": "A particular major religion is true (Nicene / Islam / Jud. / Bud.)", "prob": l9_nicene, "details": {
            "Nicene Christianity": l9_nicene,
            "Islam": l9_islam,
            "Judaism (together)": l9_judaism,
            "Traditional Buddhism": l9_buddhism,
        }},
    ]


def run_monte_carlo(n_draws=100000, seed=20261214, correlated=False):
    """
    Vectorized 100,000-run Monte Carlo.
      - correlated=False: tight independent baseline perturbation around Revision X.
      - correlated=True (Rev XI upgrade): realistic cross-parameter correlation (rho=0.55)
        and wider expert sigmas (sigma=0.55-0.65), honestly exposing >95% / <5% tails!
    """
    rng = np.random.default_rng(seed if not correlated else seed + 1)

    b10 = make_rev10_branches()
    names = [r[0] for r in b10]
    base_priors = np.array([r[1] for r in b10])
    base_order = np.array([r[2] for r in b10])
    base_mind = np.array([r[3] for r in b10])
    base_pain = np.array([r[4] for r in b10])
    base_hidden = np.array([r[5] for r in b10])
    base_mech = np.array([r[6] for r in b10])
    base_hist = np.array([r[7] for r in b10])

    idx_unsim = names.index("Unsimulated physicalist naturalism")
    idx_sim = names.index("Naturalistic simulation")
    is_pt = np.array([n in PERFECT_THEISM_NAMES for n in names])
    is_purp = np.array([n in PURPOSIVE_ULTIMATE_NAMES for n in names])
    is_deism = np.array([n == "Deism" for n in names])
    is_lim = np.array([n == "Limited cosmic mind" for n in names])
    is_deity_ex = np.array([n in DEITY_REF_NAMES for n in names])
    is_deity_in = is_deity_ex.copy()
    is_deity_in[idx_sim] = True
    is_q1 = is_purp.copy()
    is_q1[idx_sim] = True

    if not correlated:
        prior_mult = np.exp(rng.normal(0.0, 0.35, n_draws))
        sim_frac = rng.beta(2.2, 14.8, n_draws)
        order_mult = np.exp(rng.normal(0.0, 0.30, n_draws))
        mind_mult = np.exp(rng.normal(0.0, 0.22, n_draws))
        pain_mult = np.exp(rng.normal(0.0, 0.35, n_draws))
        hid_mult = np.exp(rng.normal(0.0, 0.18, n_draws))
        h_bio = rng.uniform(0.25, 1.00, n_draws)
        sim_prod_mult = np.exp(rng.normal(0.0, 0.28, n_draws))
    else:
        # Shared worldview orientation factor z_shared induces rho = 0.55 correlation
        rho = 0.55
        s_rho = math.sqrt(rho)
        s_ind = math.sqrt(1.0 - rho)
        z0 = rng.normal(0.0, 1.0, n_draws)
        prior_mult = np.exp(0.60 * (s_rho * z0 + s_ind * rng.normal(0.0, 1.0, n_draws)))
        order_mult = np.exp(0.55 * (s_rho * z0 + s_ind * rng.normal(0.0, 1.0, n_draws)))
        mind_mult  = np.exp(0.40 * (s_rho * z0 + s_ind * rng.normal(0.0, 1.0, n_draws)))
        pain_mult  = np.exp(0.55 * (s_rho * z0 + s_ind * rng.normal(0.0, 1.0, n_draws)))
        hid_mult   = np.exp(0.30 * (s_rho * z0 + s_ind * rng.normal(0.0, 1.0, n_draws)))
        sim_frac = rng.beta(1.8, 12.2, n_draws)
        h_bio = rng.uniform(0.0, 1.00, n_draws)
        sim_prod_mult = np.exp(rng.normal(0.0, 0.40, n_draws))

    # Broadcast shapes: (n_draws, 22)
    P = np.tile(base_priors, (n_draws, 1))
    P[:, idx_sim] = 0.31 * sim_frac
    P[:, idx_unsim] = 0.31 * (1.0 - sim_frac)
    P[:, is_purp] *= prior_mult[:, None]
    P = P * (KNOWN_MASS / P.sum(axis=1, keepdims=True))

    # Base likelihood products without mechanisms
    L = np.tile(base_order * base_mind * base_pain * base_hidden * base_hist, (n_draws, 1))
    # Apply parameter perturbations
    L[:, is_pt] *= (order_mult * mind_mult * pain_mult * hid_mult)[:, None]
    L[:, is_deism] *= (order_mult ** 0.60 * mind_mult ** 0.35 * pain_mult ** 0.25)[:, None]
    L[:, is_lim] *= (order_mult ** 0.60 * mind_mult ** 0.80 * pain_mult ** 0.35)[:, None]
    L[:, idx_sim] *= sim_prod_mult

    # Mechanisms with h_bio on purposive branches
    M = np.tile(base_mech, (n_draws, 1))
    M[:, is_purp] = base_mech[is_purp][None, :] ** h_bio[:, None]
    L *= M

    W_mat = P * L
    Z_known = W_mat.sum(axis=1)

    q1 = W_mat[:, is_q1].sum(axis=1) / Z_known
    q2 = W_mat[:, is_purp].sum(axis=1) / Z_known
    q3_ex = W_mat[:, is_deity_ex].sum(axis=1) / Z_known
    q3_in = W_mat[:, is_deity_in].sum(axis=1) / Z_known
    pt = W_mat[:, is_pt].sum(axis=1) / Z_known * KNOWN_MASS
    sim = W_mat[:, idx_sim] / Z_known * KNOWN_MASS

    def summarize(arr):
        return {
            "median": float(np.median(arr)),
            "mean": float(np.mean(arr)),
            "p05": float(np.percentile(arr, 5)),
            "p10": float(np.percentile(arr, 10)),
            "p90": float(np.percentile(arr, 90)),
            "p95": float(np.percentile(arr, 95)),
            "prob_gt_50": float(np.mean(arr > 0.50)),
            "prob_gt_95": float(np.mean(arr > 0.95)),
            "prob_lt_05": float(np.mean(arr < 0.05)),
        }

    return {
        "n_draws": n_draws,
        "q1": summarize(q1),
        "q2": summarize(q2),
        "q3_ex": summarize(q3_ex),
        "q3_in": summarize(q3_in),
        "perfect_theism": summarize(pt),
        "sim": summarize(sim),
        "_arrays": {"q1": q1, "q2": q2, "q3_ex": q3_ex},
    }


def make_fig8(levels_ref, levels_eq, mc_arrays):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 5.0), gridspec_kw={"width_ratios": [1.22, 1.0]}, dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.28, right=0.97, top=0.84, bottom=0.14)

    # Panel A: 9-Level Proposition Ladder
    short_labels = [
        "1: Mind fundamental (incl. Russ.)",
        "2: Non-brute ultimate ground",
        "3: Non-nat. mind fundamental",
        "4: Universe created (Q1)",
        "5: Any deity (Q3)",
        "6: Ult. Creator (Q2)",
        "7: Perfect God",
        "8: Specific revelation",
        "9: Nicene Christianity",
    ]
    ref_vals = [x["prob"] * 100 for x in levels_ref]
    eq_vals = [x["prob"] * 100 for x in levels_eq]
    y = np.arange(len(short_labels))
    h = 0.36

    ax1.barh(y - h/2, ref_vals, height=h, color=TEAL, label="Revision X reference", zorder=3)
    ax1.barh(y + h/2, eq_vals,  height=h, color=COPPER, label="Equal-9-Families audit", zorder=3)
    ax1.axvline(50.0, color=NAVY, linestyle="--", linewidth=1.0, zorder=4)
    ax1.set_yticks(y)
    ax1.set_yticklabels(short_labels, fontsize=8.4)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 82)
    ax1.set_xlabel("Posterior probability (%)", fontsize=9.2, fontweight="bold")
    ax1.set_title("A. The Nine-Level Proposition Ladder", fontsize=10.2, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white", edgecolor=GRID)

    for yi, rv in zip(y, ref_vals):
        ax1.text(rv + 1.0, yi - h/2, f"{rv:.1f}%", va="center", ha="left", fontsize=7.6, color=NAVY, fontweight="bold")

    # Panel B: 100,000-Run Monte Carlo Distributions
    bins = np.linspace(5, 95, 55)
    ax2.hist(mc_arrays["q2"] * 100, bins=bins, density=True, alpha=0.35, color=NAVY, label="Q2: Ultimate Creator")
    ax2.hist(mc_arrays["q1"] * 100, bins=bins, density=True, alpha=0.40, color=COPPER, label="Q1: Universe created")
    ax2.hist(mc_arrays["q3_ex"] * 100, bins=bins, density=True, alpha=0.30, color=TEAL, label="Q3: Any deity (excl. sim)")

    # Outline curves
    for arr, col in [(mc_arrays["q2"]*100, NAVY), (mc_arrays["q1"]*100, COPPER), (mc_arrays["q3_ex"]*100, TEAL)]:
        hist, edges = np.histogram(arr, bins=bins, density=True)
        centers = 0.5 * (edges[:-1] + edges[1:])
        ax2.plot(centers, hist, color=col, linewidth=1.8)

    ax2.axvline(50.0, color=NAVY, linestyle="--", linewidth=1.2)
    ax2.set_ylim(0, 0.043)
    ax2.text(48.5, 0.0395, "50% parity", fontsize=8.0, color=NAVY, fontweight="bold", ha="right")
    ax2.set_xlim(5, 95)
    ax2.set_xlabel("Posterior probability across 100,000 runs (%)", fontsize=9.2, fontweight="bold")
    ax2.set_ylabel("Probability density", fontsize=9.2, fontweight="bold")
    ax2.set_title("B. 100,000-Run Monte Carlo Uncertainty", fontsize=10.2, fontweight="bold", loc="left", pad=10)
    ax2.grid(True, color=GRID, linewidth=0.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", edgecolor=GRID)

    os.makedirs("figures", exist_ok=True)
    out = os.path.join("figures", "fig8_monte_carlo_and_ladder.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def main():
    os.makedirs("engine", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    # 1. Extract 71 propositions
    props = extract_propositions()
    with open("engine/propositions.json", "w", encoding="utf-8") as f:
        json.dump(props, f, indent=2, ensure_ascii=False)
    print(f"Extracted {len(props)} propositions to engine/propositions.json")

    # 2. 9-Level Ladder (Reference + Equal-9-Families)
    b10 = make_rev10_branches()
    r10_ex = evaluate_model(b10, sim_is_deity=False)
    r10_in = evaluate_model(b10, sim_is_deity=True)
    levels_ref = compute_9_levels(r10_ex, r10_in)

    # Equal-9-Families branches
    eq_share = KNOWN_MASS / 9.0
    pt_orig = sum(r[1] for r in b10 if r[0] in PERFECT_THEISM_NAMES)
    east_orig = sum(r[1] for r in b10 if r[0] in FINITE_GOD_NAMES)
    eq_branches = []
    for name, prior, order, mind, pain, hidden, mech, hist in b10:
        if name in PERFECT_THEISM_NAMES:
            np_ = eq_share * (prior / pt_orig)
        elif name in FINITE_GOD_NAMES:
            np_ = eq_share * (prior / east_orig)
        else:
            np_ = eq_share
        eq_branches.append((name, np_, order, mind, pain, hidden, mech, hist))
    eq_ex = evaluate_model(eq_branches, sim_is_deity=False)
    eq_in = evaluate_model(eq_branches, sim_is_deity=True)
    levels_eq = compute_9_levels(eq_ex, eq_in)

    print("\n=== 9-LEVEL PROPOSITION LADDER ===")
    for r, e in zip(levels_ref, levels_eq):
        alt = f" (Q3*={r['prob_alt']*100:.2f}% / eq={e['prob_alt']*100:.2f}%)" if "prob_alt" in r else ""
        print(f"L{r['level']}: {r['name']:62s} | Ref={r['prob']*100:5.2f}% | Eq9={e['prob']*100:5.2f}%{alt}")

    # 3. 100,000-Run Monte Carlo (both independent tight AND correlated wide!)
    mc = run_monte_carlo(100000, correlated=False)
    mc_corr = run_monte_carlo(100000, correlated=True)
    print("\n=== 100,000-RUN MONTE CARLO SUMMARY (TIGHT INDEPENDENT) ===")
    for k in ("q1", "q2", "q3_ex", "q3_in", "perfect_theism", "sim"):
        s = mc[k]
        print(f"{k:15s}: median={s['median']*100:5.2f}% | 10-90%=[{s['p10']*100:5.2f}%, {s['p90']*100:5.2f}%] | P(>50%)={s['prob_gt_50']*100:5.2f}% | P(>95%)={s['prob_gt_95']*100:5.3f}% | P(<5%)={s['prob_lt_05']*100:5.3f}%")
    print("\n=== 100,000-RUN MONTE CARLO SUMMARY (CORRELATED WIDE, rho=0.55) ===")
    for k in ("q1", "q2", "q3_ex", "q3_in", "perfect_theism", "sim"):
        s = mc_corr[k]
        print(f"{k:15s}: median={s['median']*100:5.2f}% | 10-90%=[{s['p10']*100:5.2f}%, {s['p90']*100:5.2f}%] | P(>50%)={s['prob_gt_50']*100:5.2f}% | P(>95%)={s['prob_gt_95']*100:5.3f}% | P(<5%)={s['prob_lt_05']*100:5.3f}%")

    # Exact Bayes factor thresholds from current reference Q1/Q2/Q3 to reach 50%, 95%, 99% (and 5%, 1%)
    thresholds = {}
    for label, p0 in [("Q1", r10_ex["q1_prop"]), ("Q2", r10_ex["q2_prop"]), ("Q3_excl", r10_ex["q3_prop"]), ("Q3_incl", r10_in["q3_prop"])]:
        o0 = p0 / (1.0 - p0)
        thresholds[label] = {
            "p0": p0,
            "bf_to_50": 1.0 / o0,
            "bf_to_95": 19.0 / o0,
            "bf_to_99": 99.0 / o0,
            "bf_against_to_05": o0 * 19.0,
            "bf_against_to_01": o0 * 99.0,
        }
        t = thresholds[label]
        print(f"Thresholds {label:7s} (p0={p0*100:.2f}%): to 50%={t['bf_to_50']:.2f}x | to 95%={t['bf_to_95']:.1f}x | to 99%={t['bf_to_99']:.1f}x | against->5%={t['bf_against_to_05']:.1f}x")

    # 4. Generate Figure 8 (using realistic correlated wide MC!)
    make_fig8(levels_ref, levels_eq, mc_corr["_arrays"])

    # Save clean JSON
    mc_clean = {k: v for k, v in mc.items() if k != "_arrays"}
    mc_corr_clean = {k: v for k, v in mc_corr.items() if k != "_arrays"}
    with open("outputs/engine_mc_results.json", "w", encoding="utf-8") as f:
        json.dump({
            "levels_ref": levels_ref,
            "levels_eq9": levels_eq,
            "monte_carlo_independent": mc_clean,
            "monte_carlo_correlated": mc_corr_clean,
            "thresholds": thresholds,
        }, f, indent=2)
    print("\nSaved outputs/engine_mc_results.json")


if __name__ == "__main__":
    main()
