"""
Revision X Extension: Algorithmic Compression (MDL Bit-Ledger),
Epistemic Pareto Frontier, and Equal-Family Prior Fairness Audit.

Uses the exact Revision X 23-branch partition from simulation_model.py to compute:
  1. Exact Shannon-Bayes Bit-Ledger for every worldview family:
       - Prior Cost (bits):         L_prior = -log2(prior)
       - Predictive Surprise (bits): L_surp = -log2(L_product / L_ref)  [relative to unsimulated physicalism = 0.00 bits]
       - Total Bit Cost (bits):      L_total = L_prior + L_surp
       - Bit Gap from Leader:        Delta_bits = L_total - min(L_total)  [1 bit = 2:1 odds]
  2. Transparent Decomposition of Complexity into:
       - Base Ontology + Specificity Cost (L_prior)
       - Explicit Retroactive Patch Debt index (audited qualitative-to-bit estimate
         of post-hoc auxiliary hypotheses required to absorb awkward evidence)
  3. Exact 2D Epistemic Pareto Frontier:
       - Non-dominated worldviews on (Complexity Cost [bits], Predictive Surprise [bits])
  4. Structural Fairness Audit (§10.14):
       - Equal-Family Prior Test: assigns equal prior (0.91 / 9 = 10.111%) to each of
         the 9 major metaphysical families (removing naturalism's initial simplicity advantage)
         and recalculates Q1, Q2, Q3, Q3*, and family posteriors!
"""

import csv
import json
import math
import os
from simulation_model import (
    make_rev10_branches,
    evaluate_model,
    PERFECT_THEISM_NAMES,
    PURPOSIVE_ULTIMATE_NAMES,
    FINITE_GOD_NAMES,
    DEITY_REF_NAMES,
    NICENE_NAMES,
    KNOWN_MASS,
    UNKNOWN_MASS,
)


def bits(x):
    return -math.log2(x)


def compute_family_mdl():
    b10 = make_rev10_branches()
    r10 = evaluate_model(b10, sim_is_deity=False, h_bio=1.0)
    row_map = {r["name"]: r for r in r10["rows"]}

    # Aggregate into 12 clear comparative worldview families/traditions for the bit-ledger
    families = [
        ("Unsimulated physicalism", ["Unsimulated physicalist naturalism"], 0.60, "Brute constants/initial entropy; identity or emergence for qualia"),
        ("Naturalistic simulation", ["Naturalistic simulation"],            1.25, "Base-world fine-tuning + substrate independence + lazy-rendering hiding"),
        ("Russellian naturalism",   ["Russellian naturalism"],              0.45, "Intrinsic phenomenal properties + combination problem"),
        ("Perfect theism (all)",    list(PERFECT_THEISM_NAMES),             1.40, "Theodicies for animal/human suffering + divine hiddenness defenses"),
        ("Deism",                   ["Deism"],                              0.55, "Arbitrary creator indifference / non-intervention boundary"),
        ("Limited cosmic mind",     ["Limited cosmic mind"],                0.70, "Post-hoc tuning of power/goodness limits to match world"),
        ("Idealism incl. Advaita",  ["Idealism incl. Advaita"],             0.85, "Local brain-damage dependence of consciousness"),
        ("Axiarchism",              ["Axiarchism"],                         1.50, "Creative efficacy of abstract value + severe suffering tension"),
        ("Traditional Buddhism",    ["Traditional Buddhism"],               0.65, "Causal continuity without verified cross-life memory mechanism"),
        ("Jainism",                 ["Jainism"],                            0.70, "Surviving-subject continuity + traditional cosmology"),
        ("Nicene Christianity",     list(NICENE_NAMES),                     1.65, "Perfect-theism patches + Trinity/incarnation + textual harmonization"),
        ("Islam",                   ["Islam"],                              1.75, "Perfect-theism patches + Q 4:157 crucifixion tension + preservation"),
        ("Judaism (together)",      ["Classical Judaism", "Moderate Judaism"], 1.55, "Perfect-theism patches + Exodus/conquest archaeological gap"),
        ("Theistic Vedānta",        ["Theistic Vedānta"],                   1.60, "Perfect-theism patches + avatāra history + continuity"),
    ]

    ledger = []
    for label, members, patch_debt, patch_note in families:
        prior = sum(row_map[m]["prior"] for m in members)
        weighted = sum(row_map[m]["weighted"] for m in members)
        avg_lr = weighted / prior
        post = sum(row_map[m]["posterior"] for m in members)

        l_prior = bits(prior)          # upfront bits to specify hypothesis
        l_surp = -math.log2(avg_lr)    # surprise bits relative to unsimulated physicalism (0.00 = neutral, <0 = compression gain, >0 = surprise penalty)
        l_total = l_prior + l_surp     # exact Shannon-Bayes total bit cost (up to constant -log2 Z)
        ledger.append({
            "family": label,
            "prior": prior,
            "avg_lr": avg_lr,
            "posterior": post,
            "l_prior": l_prior,
            "l_surp": l_surp,
            "l_total": l_total,
            "patch_debt": patch_debt,
            "patch_note": patch_note,
        })

    min_total = min(x["l_total"] for x in ledger)
    for x in ledger:
        x["delta_bits"] = x["l_total"] - min_total
        x["odds_vs_leader"] = 2.0 ** x["delta_bits"]

    # Compute exact 2D Pareto Frontier on the 10 mutually exclusive top-level families
    top_10 = ledger[:10]
    for a in top_10:
        dominated = False
        dom_by = []
        for b in top_10:
            if a["family"] == b["family"]:
                continue
            # Lower l_prior (simpler) AND lower l_surp (better fit), with at least one strict
            if b["l_prior"] <= a["l_prior"] and b["l_surp"] <= a["l_surp"] and (b["l_prior"] < a["l_prior"] or b["l_surp"] < a["l_surp"]):
                dominated = True
                dom_by.append(b["family"])
        a["pareto_optimal"] = not dominated
        a["dominated_by"] = dom_by

    return ledger, top_10


def compute_equal_family_fairness_test():
    """
    §10.14 Structural Fairness Audit:
    Assign EQUAL prior (0.91 / 9 = 0.101111...) to each of the 9 major metaphysical families:
      1. Unsimulated physicalism
      2. Naturalistic simulation
      3. Russellian naturalism
      4. Perfect theism (preserving internal religious proportions)
      5. Deism
      6. Limited cosmic mind
      7. Idealism incl. Advaita
      8. Axiarchism
      9. Eastern non-theistic (Buddhism 2/3, Jainism 1/3)
    Removes naturalism's initial simplicity advantage completely!
    """
    b10 = make_rev10_branches()
    eq_share = KNOWN_MASS / 9.0  # 0.10111111...

    # Compute original total prior of Perfect Theism and Eastern non-theistic
    pt_orig = sum(r[1] for r in b10 if r[0] in PERFECT_THEISM_NAMES)
    east_orig = sum(r[1] for r in b10 if r[0] in FINITE_GOD_NAMES)

    eq_branches = []
    for name, prior, order, mind, pain, hidden, mech, hist in b10:
        if name in PERFECT_THEISM_NAMES:
            new_prior = eq_share * (prior / pt_orig)
        elif name in FINITE_GOD_NAMES:
            new_prior = eq_share * (prior / east_orig)
        else:
            new_prior = eq_share
        eq_branches.append((name, new_prior, order, mind, pain, hidden, mech, hist))

    assert abs(sum(r[1] for r in eq_branches) - KNOWN_MASS) < 1e-9
    res_ex = evaluate_model(eq_branches, sim_is_deity=False, h_bio=1.0)
    res_in = evaluate_model(eq_branches, sim_is_deity=True, h_bio=1.0)

    # Also test a 3-way Macro-Family Equal Prior:
    # 1/3 Naturalism (all 3), 1/3 Purposive Ultimate (Theism+Deism+Limited), 1/3 Non-naturalistic Impersonal/Eastern (Idealism+Axiarchism+Buddhism+Jainism)
    macro_share = KNOWN_MASS / 3.0
    nat_names = {"Unsimulated physicalist naturalism", "Naturalistic simulation", "Russellian naturalism"}
    other_names = {"Idealism incl. Advaita", "Axiarchism", "Traditional Buddhism", "Jainism"}
    nat_orig = sum(r[1] for r in b10 if r[0] in nat_names)
    purp_orig = sum(r[1] for r in b10 if r[0] in PURPOSIVE_ULTIMATE_NAMES)
    other_orig = sum(r[1] for r in b10 if r[0] in other_names)

    macro_branches = []
    for name, prior, order, mind, pain, hidden, mech, hist in b10:
        if name in nat_names:
            np_ = macro_share * (prior / nat_orig)
        elif name in PURPOSIVE_ULTIMATE_NAMES:
            np_ = macro_share * (prior / purp_orig)
        else:
            np_ = macro_share * (prior / other_orig)
        macro_branches.append((name, np_, order, mind, pain, hidden, mech, hist))
    assert abs(sum(r[1] for r in macro_branches) - KNOWN_MASS) < 1e-9
    m_ex = evaluate_model(macro_branches, sim_is_deity=False, h_bio=1.0)
    m_in = evaluate_model(macro_branches, sim_is_deity=True, h_bio=1.0)

    # Equal-5-Macro-Families Fairness Test (fixes the 3-slots-for-naturalism bias of Equal-9):
    #   1. Naturalism (all 3: unsim phys + sim + russellian)
    #   2. Perfect theism (all 13 branches)
    #   3. Deism & Limited cosmic mind
    #   4. Impersonal non-naturalism (Idealism + Axiarchism)
    #   5. Eastern non-theistic (Buddhism + Jainism)
    eq5_share = KNOWN_MASS / 5.0
    g_nat = {"Unsimulated physicalist naturalism", "Naturalistic simulation", "Russellian naturalism"}
    g_pt = PERFECT_THEISM_NAMES
    g_dl = {"Deism", "Limited cosmic mind"}
    g_imp = {"Idealism incl. Advaita", "Axiarchism"}
    g_east = FINITE_GOD_NAMES
    orig_sums = {
        "nat": sum(r[1] for r in b10 if r[0] in g_nat),
        "pt":  sum(r[1] for r in b10 if r[0] in g_pt),
        "dl":  sum(r[1] for r in b10 if r[0] in g_dl),
        "imp": sum(r[1] for r in b10 if r[0] in g_imp),
        "east":sum(r[1] for r in b10 if r[0] in g_east),
    }
    eq5_branches = []
    for name, prior, order, mind, pain, hidden, mech, hist in b10:
        if name in g_nat:    np_ = eq5_share * (prior / orig_sums["nat"])
        elif name in g_pt:   np_ = eq5_share * (prior / orig_sums["pt"])
        elif name in g_dl:   np_ = eq5_share * (prior / orig_sums["dl"])
        elif name in g_imp:  np_ = eq5_share * (prior / orig_sums["imp"])
        else:                np_ = eq5_share * (prior / orig_sums["east"])
        eq5_branches.append((name, np_, order, mind, pain, hidden, mech, hist))
    assert abs(sum(r[1] for r in eq5_branches) - KNOWN_MASS) < 1e-9
    e5_ex = evaluate_model(eq5_branches, sim_is_deity=False, h_bio=1.0)
    e5_in = evaluate_model(eq5_branches, sim_is_deity=True, h_bio=1.0)

    return {
        "equal_5_macro": {
            "naturalism_all": e5_ex["naturalism_all"],
            "perfect_theism": e5_ex["perfect_theism"],
            "purposive_ultimate": e5_ex["purposive_ultimate"],
            "sim": e5_ex["sim"],
            "q1_prop": e5_ex["q1_prop"],
            "q2_prop": e5_ex["q2_prop"],
            "q3_excl_prop": e5_ex["q3_prop"],
            "q3_incl_prop": e5_in["q3_prop"],
        },
        "equal_9_families": {
            "naturalism_all": res_ex["naturalism_all"],
            "perfect_theism": res_ex["perfect_theism"],
            "purposive_ultimate": res_ex["purposive_ultimate"],
            "sim": res_ex["sim"],
            "q1_prop": res_ex["q1_prop"],
            "q2_prop": res_ex["q2_prop"],
            "q3_excl_prop": res_ex["q3_prop"],
            "q3_incl_prop": res_in["q3_prop"],
        },
        "equal_3_macro": {
            "naturalism_all": m_ex["naturalism_all"],
            "perfect_theism": m_ex["perfect_theism"],
            "purposive_ultimate": m_ex["purposive_ultimate"],
            "sim": m_ex["sim"],
            "q1_prop": m_ex["q1_prop"],
            "q2_prop": m_ex["q2_prop"],
            "q3_excl_prop": m_ex["q3_prop"],
            "q3_incl_prop": m_in["q3_prop"],
        },
    }


def main():
    os.makedirs("outputs", exist_ok=True)
    ledger, top_10 = compute_family_mdl()
    fairness = compute_equal_family_fairness_test()

    print("=== MDL BIT-LEDGER (REVISION X) ===")
    print(f"{'Worldview / Tradition':26s} | {'L_prior':7s} | {'L_surp':7s} | {'L_total':7s} | {'Delta':6s} | {'Patch':5s} | {'Post%':6s}")
    for x in ledger:
        print(f"{x['family']:26s} | {x['l_prior']:7.2f} | {x['l_surp']:+7.2f} | {x['l_total']:7.2f} | {x['delta_bits']:6.2f} | {x['patch_debt']:5.2f} | {x['posterior']*100:5.2f}%")

    print("\n=== EPISTEMIC PARETO FRONTIER (10 EXCLUSIVE FAMILIES) ===")
    for x in top_10:
        status = "PARETO-OPTIMAL" if x["pareto_optimal"] else f"Dominated by {', '.join(x['dominated_by'])}"
        print(f"  {x['family']:26s}: {status}")

    # Macro bit gaps
    b10 = make_rev10_branches()
    r10 = evaluate_model(b10)
    gap_nat_purp = math.log2(r10["naturalism_all"] / r10["purposive_ultimate"])
    gap_q1_no = math.log2((1 - r10["q1_prop"]) / r10["q1_prop"])
    gap_q2_no = math.log2((1 - r10["q2_prop"]) / r10["q2_prop"])
    gap_pt_nicene = math.log2(r10["perfect_theism"] / r10["nicene"])
    print(f"\nKey bit gaps:")
    print(f"  Naturalism vs. Purposive ultimate: {gap_nat_purp:.2f} bits")
    print(f"  No-Q1 vs. Q1 (observable created): {gap_q1_no:.2f} bits")
    print(f"  No-Q2 vs. Q2 (ultimate mind):      {gap_q2_no:.2f} bits")
    print(f"  Perfect theism vs. Nicene Christ.: {gap_pt_nicene:.2f} bits")

    print("\n=== STRUCTURAL FAIRNESS AUDIT (§10.14) ===")
    for k, v in fairness.items():
        print(f"  {k}: Nat={v['naturalism_all']*100:.2f}%, Purp={v['purposive_ultimate']*100:.2f}%, Perf={v['perfect_theism']*100:.2f}%, Q1={v['q1_prop']*100:.2f}%, Q2={v['q2_prop']*100:.2f}%, Q3ex={v['q3_excl_prop']*100:.2f}%, Q3in={v['q3_incl_prop']*100:.2f}%")

    with open("outputs/mdl_ledger.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Family", "Prior", "Avg_LR", "Posterior", "L_prior_bits", "L_surp_bits", "L_total_bits", "Delta_bits", "Patch_debt_bits"])
        for x in ledger:
            w.writerow([x["family"], f"{x['prior']:.5f}", f"{x['avg_lr']:.5f}", f"{x['posterior']:.5f}", f"{x['l_prior']:.2f}", f"{x['l_surp']:.2f}", f"{x['l_total']:.2f}", f"{x['delta_bits']:.2f}", f"{x['patch_debt']:.2f}"])

    with open("outputs/mdl_and_fairness.json", "w", encoding="utf-8") as f:
        json.dump({"ledger": ledger, "fairness": fairness}, f, indent=2)
    print("\nSaved outputs/mdl_ledger.csv and outputs/mdl_and_fairness.json")


if __name__ == "__main__":
    main()
