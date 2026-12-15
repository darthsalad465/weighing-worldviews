"""
Revision X Bayesian Model: Incorporating Naturalistic Simulation and
Separating Three Ultimate Questions (Q1, Q2, Q3).

Reproduces the Revision IX baseline (Table 48-50, 9.13) to full precision,
then splits Physicalist Naturalism (prior 0.31) into:
  - Unsimulated physicalist naturalism (default prior 0.27)
  - Naturalistic simulation (default prior 0.04)
and evaluates:
  Q1: Probability that our observable universe was intentionally created
  Q2: Probability that ultimate reality has an intelligent foundation
  Q3: Probability that at least one deity exists (with simulator classification sensitivity)

Also runs full sensitivity sweeps over:
  - Simulation prior share within physicalism (0.01 to 0.20, plus Bostrom demographic weighting)
  - Computational consciousness / Mind LR for simulation (0.50 to 1.10)
  - Simulation Order LR (1.00 to 1.38)
  - Simulation Mechanisms / rendering LR (0.60 to 1.00)
  - Joint biological central split (h = 0.5) combined with simulation
"""

import csv
import json
import math
import os

# Exact Revision IX Table 50 inputs:
# (name, prior, order, mind, pain, hidden, mech, hist, group_tags)
REV9_BRANCHES = [
    ("Physicalist naturalism",       0.31,    1.00, 1.00, 1.00, 1.00, 1.00, 1.00),
    ("Russellian naturalism",        0.07,    1.00, 1.35, 1.00, 1.00, 1.00, 1.00),
    ("Deism",                        0.07,    1.21, 1.20, 0.85, 1.00, 0.90, 1.00),
    ("Limited cosmic mind",          0.07,    1.21, 1.50, 0.80, 0.90, 0.86, 1.00),
    ("Idealism incl. Advaita",       0.06,    1.10, 1.50, 0.90, 1.00, 0.75, 0.96),
    ("Axiarchism",                   0.02,    1.38, 1.30, 0.40, 1.00, 1.00, 1.00),
    ("Traditional Buddhism",         0.02,    1.00, 1.10, 1.00, 1.00, 1.00, 0.85),
    ("Jainism",                      0.01,    1.00, 1.10, 1.00, 1.00, 1.00, 0.80),
    ("Vindication only",             0.0112,  1.38, 1.60, 0.50, 0.80, 0.82, 2.00),
    ("Prophetic, non-Nicene",        0.00448, 1.38, 1.60, 0.50, 0.60, 0.82, 1.60),
    ("Nicene, no stronger text claim", 0.00672, 1.38, 1.60, 0.50, 0.60, 0.82, 1.60),
    ("Inspired, fallible Nicene",    0.00672, 1.38, 1.60, 0.50, 0.60, 0.82, 1.28),
    ("Strict inerrancy, Nicene",     0.00448, 1.38, 1.60, 0.50, 0.60, 0.82, 0.32),
    ("Islam",                        0.0336,  1.38, 1.60, 0.50, 0.60, 0.82, 0.60),
    ("Classical Judaism",            0.0196,  1.38, 1.60, 0.50, 0.80, 0.82, 0.50),
    ("Moderate Judaism",             0.0140,  1.38, 1.60, 0.50, 0.80, 0.82, 0.90),
    ("Theistic Vedānta",             0.0224,  1.38, 1.60, 0.50, 0.75, 0.82, 0.72),
    ("Sikhism",                      0.0112,  1.38, 1.60, 0.50, 0.75, 0.82, 0.80),
    ("Bahá’í Faith",                 0.0112,  1.38, 1.60, 0.50, 0.60, 0.82, 1.00),
    ("Latter-day Saints",            0.0112,  1.38, 1.60, 0.50, 0.60, 0.82, 0.10),
    ("No specified revelation",      0.1232,  1.38, 1.60, 0.50, 0.80, 0.82, 1.00),
]

PERFECT_THEISM_NAMES = {
    "Vindication only", "Prophetic, non-Nicene", "Nicene, no stronger text claim",
    "Inspired, fallible Nicene", "Strict inerrancy, Nicene", "Islam",
    "Classical Judaism", "Moderate Judaism", "Theistic Vedānta",
    "Sikhism", "Bahá’í Faith", "Latter-day Saints", "No specified revelation"
}
PURPOSIVE_ULTIMATE_NAMES = PERFECT_THEISM_NAMES | {"Deism", "Limited cosmic mind"}
FINITE_GOD_NAMES = {"Traditional Buddhism", "Jainism"}
DEITY_REF_NAMES = PURPOSIVE_ULTIMATE_NAMES | FINITE_GOD_NAMES
NICENE_NAMES = {"Nicene, no stronger text claim", "Inspired, fallible Nicene", "Strict inerrancy, Nicene"}
KNOWN_MASS = 0.91
UNKNOWN_MASS = 0.09


def evaluate_model(branches, sim_is_deity=False, h_bio=1.0):
    """
    Evaluate posterior distribution and the three separated questions.
    h_bio: fraction of original log mechanisms score retained on purposive branches
           (h_bio=1.0 is baseline; h_bio=0.5 is the Revision IX central biological split).
    """
    rows = []
    for name, prior, order, mind, pain, hidden, mech, hist in branches:
        eff_mech = mech ** h_bio if name in PURPOSIVE_ULTIMATE_NAMES else mech
        prod = order * mind * pain * hidden * eff_mech * hist
        rows.append({
            "name": name,
            "prior": prior,
            "order": order,
            "mind": mind,
            "pain": pain,
            "hidden": hidden,
            "mech": eff_mech,
            "hist": hist,
            "product": prod,
            "weighted": prior * prod,
        })

    sum_known_weighted = sum(r["weighted"] for r in rows)
    u_ratio = sum_known_weighted / KNOWN_MASS
    total_z = sum_known_weighted + UNKNOWN_MASS * u_ratio

    for r in rows:
        r["posterior"] = r["weighted"] / total_z
    unknown_post = (UNKNOWN_MASS * u_ratio) / total_z

    post_map = {r["name"]: r["posterior"] for r in rows}

    # Named aggregates
    p_unsim_phys = post_map.get("Unsimulated physicalist naturalism", post_map.get("Physicalist naturalism", 0.0))
    p_sim = post_map.get("Naturalistic simulation", 0.0)
    p_russ = post_map["Russellian naturalism"]
    p_naturalism_all = p_unsim_phys + p_sim + p_russ
    p_perfect = sum(post_map[n] for n in PERFECT_THEISM_NAMES)
    p_deism = post_map["Deism"]
    p_limited = post_map["Limited cosmic mind"]
    p_purposive_ult = sum(post_map[n] for n in PURPOSIVE_ULTIMATE_NAMES)
    p_finite_gods = sum(post_map[n] for n in FINITE_GOD_NAMES)
    p_nicene = sum(post_map[n] for n in NICENE_NAMES)

    # Three separated questions (named only and with proportional residual allocation):
    # Q1: Observable universe intentionally created = Purposive ultimate + Naturalistic simulation
    q1_named = p_purposive_ult + p_sim
    q1_prop = q1_named / KNOWN_MASS

    # Q2: Ultimate reality has an intelligent foundation = Purposive ultimate ONLY
    q2_named = p_purposive_ult
    q2_prop = q2_named / KNOWN_MASS

    # Q3: At least one deity exists
    deity_names = DEITY_REF_NAMES | ({"Naturalistic simulation"} if sim_is_deity else set())
    q3_named = sum(post_map.get(n, 0.0) for n in deity_names)
    q3_prop = q3_named / KNOWN_MASS

    # Prior and Bayes factors for Q1, Q2, Q3 (proportional residual = conditioned on named 91%)
    prior_map = {r["name"]: r["prior"] for r in rows}
    q1_prior = (sum(prior_map[n] for n in PURPOSIVE_ULTIMATE_NAMES) + prior_map.get("Naturalistic simulation", 0.0)) / KNOWN_MASS
    q2_prior = sum(prior_map[n] for n in PURPOSIVE_ULTIMATE_NAMES) / KNOWN_MASS
    q3_prior = sum(prior_map.get(n, 0.0) for n in deity_names) / KNOWN_MASS

    def bf(post, prior):
        return (post / (1.0 - post)) / (prior / (1.0 - prior))

    return {
        "rows": rows,
        "u_ratio": u_ratio,
        "unknown_post": unknown_post,
        "naturalism_all": p_naturalism_all,
        "unsim_phys": p_unsim_phys,
        "sim": p_sim,
        "russellian": p_russ,
        "perfect_theism": p_perfect,
        "deism": p_deism,
        "limited_mind": p_limited,
        "purposive_ultimate": p_purposive_ult,
        "finite_gods": p_finite_gods,
        "nicene": p_nicene,
        "q1_named": q1_named, "q1_prop": q1_prop, "q1_prior": q1_prior, "q1_bf": bf(q1_prop, q1_prior),
        "q2_named": q2_named, "q2_prop": q2_prop, "q2_prior": q2_prior, "q2_bf": bf(q2_prop, q2_prior),
        "q3_named": q3_named, "q3_prop": q3_prop, "q3_prior": q3_prior, "q3_bf": bf(q3_prop, q3_prior),
    }


def make_rev10_branches(sim_prior=0.04, sim_order=1.08, sim_mind=0.80, sim_pain=0.90, sim_hidden=1.00, sim_mech=0.85, sim_hist=1.00):
    """Split Physicalist naturalism (0.31) into Unsimulated (0.31 - sim_prior) and Naturalistic simulation (sim_prior)."""
    unsim_prior = round(0.31 - sim_prior, 8)
    assert unsim_prior > 0
    out = [
        ("Unsimulated physicalist naturalism", unsim_prior, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00),
        ("Naturalistic simulation",            sim_prior,   sim_order, sim_mind, sim_pain, sim_hidden, sim_mech, sim_hist),
    ]
    out.extend(REV9_BRANCHES[1:])
    return out


def main():
    os.makedirs("outputs", exist_ok=True)

    # 1. Verify exact Revision IX reproduction
    r9 = evaluate_model(REV9_BRANCHES, sim_is_deity=False, h_bio=1.0)
    r9_bio = evaluate_model(REV9_BRANCHES, sim_is_deity=False, h_bio=0.5)
    print("=== REVISION IX VERIFICATION ===")
    print(f"U ratio:       {r9['u_ratio']:.7f} (expected 0.9213822)")
    print(f"Naturalism:    {r9['naturalism_all']*100:.2f}% (expected 43.90%)")
    print(f"Perfect:       {r9['perfect_theism']*100:.2f}% (expected 18.62%)")
    print(f"Purposive:     {r9['purposive_ultimate']*100:.2f}% (expected 35.59%)")
    print(f"Nicene:        {r9['nicene']*100:.2f}% (expected 1.23%)")
    print(f"Any deity:     {r9['q3_prop']*100:.2f}% (expected 42.39%), BF={1/r9['q3_bf']:.2f} against")
    print(f"Bio split h=.5:{r9_bio['q3_prop']*100:.2f}% (expected 44.27%)")
    print()

    # 2. Revision X Reference Model (sim_prior=0.04, Order=1.08, Mind=0.80, Pain=0.90, Hidden=1.00, Mech=0.85, Hist=1.00)
    # Product = 1.08 * 0.80 * 0.90 * 1.00 * 0.85 * 1.00 = 0.66096
    b10 = make_rev10_branches()
    r10 = evaluate_model(b10, sim_is_deity=False, h_bio=1.0)
    r10_deity = evaluate_model(b10, sim_is_deity=True, h_bio=1.0)
    r10_bio = evaluate_model(b10, sim_is_deity=False, h_bio=0.5)
    r10_bio_deity = evaluate_model(b10, sim_is_deity=True, h_bio=0.5)

    print("=== REVISION X REFERENCE MODEL (sim_prior=0.04, prod=0.66096) ===")
    print(f"U ratio:       {r10['u_ratio']:.7f}")
    print(f"Naturalism all:{r10['naturalism_all']*100:.2f}% (Unsim phys {r10['unsim_phys']*100:.2f}%, Sim {r10['sim']*100:.2f}%, Russ {r10['russellian']*100:.2f}%)")
    print(f"Perfect theism:{r10['perfect_theism']*100:.2f}% | Deism: {r10['deism']*100:.2f}% | Limited: {r10['limited_mind']*100:.2f}%")
    print(f"Purposive ult: {r10['purposive_ultimate']*100:.2f}% | Nicene: {r10['nicene']*100:.2f}%")
    print("--- THREE SEPARATED QUESTIONS (Reference, Proportional Residual) ---")
    print(f"Q1 (Observable universe intentionally created): named {r10['q1_named']*100:.2f}%, prop {r10['q1_prop']*100:.2f}% (prior {r10['q1_prior']*100:.2f}%, BF={r10['q1_bf']:.3f})")
    print(f"Q2 (Ultimate reality has intelligent foundation): named {r10['q2_named']*100:.2f}%, prop {r10['q2_prop']*100:.2f}% (prior {r10['q2_prior']*100:.2f}%, BF={r10['q2_bf']:.3f})")
    print(f"Q3 (Any deity, simulator EXCLUDED): named {r10['q3_named']*100:.2f}%, prop {r10['q3_prop']*100:.2f}% (prior {r10['q3_prior']*100:.2f}%, BF={r10['q3_bf']:.3f}, 1/BF={1/r10['q3_bf']:.2f})")
    print(f"Q3* (Any deity, simulator INCLUDED as creator-god): named {r10_deity['q3_named']*100:.2f}%, prop {r10_deity['q3_prop']*100:.2f}% (BF={r10_deity['q3_bf']:.3f})")
    print("--- WITH BIOLOGICAL CENTRAL SPLIT (h = 0.5) ---")
    print(f"Q1 (prop): {r10_bio['q1_prop']*100:.2f}% | Q2 (prop): {r10_bio['q2_prop']*100:.2f}% | Q3 excl: {r10_bio['q3_prop']*100:.2f}% | Q3 incl: {r10_bio_deity['q3_prop']*100:.2f}%")
    print()

    # 3. Sensitivity Scenarios
    scenarios = [
        ("Conservative simulation prior (1%)",      dict(sim_prior=0.01)),
        ("Reference Revision X (4%)",               dict(sim_prior=0.04)),
        ("Moderate simulation prior (10%)",         dict(sim_prior=0.10)),
        ("Bostrom demographic high prior (20%)",    dict(sim_prior=0.20)),
        ("Computational functionalism favored",     dict(sim_prior=0.04, sim_mind=1.00, sim_mech=0.95)),
        ("Strong simulation fit (generous LRs)",    dict(sim_prior=0.10, sim_order=1.25, sim_mind=1.00, sim_pain=1.00, sim_mech=0.95)),
        ("Hard biological consciousness barrier",   dict(sim_prior=0.04, sim_mind=0.40, sim_mech=0.70)),
        ("Strict compute / rendering bottleneck",   dict(sim_prior=0.04, sim_mech=0.50)),
    ]

    print("=== SENSITIVITY TABLE ===")
    print(f"{'Scenario':42s} | {'Sim%':6s} | {'Nat%':6s} | {'Q1%':6s} | {'Q2%':6s} | {'Q3ex%':6s} | {'Q3in%':6s}")
    sens_rows = []
    for label, kw in scenarios:
        br = make_rev10_branches(**kw)
        res = evaluate_model(br, sim_is_deity=False)
        res_in = evaluate_model(br, sim_is_deity=True)
        print(f"{label:42s} | {res['sim']*100:5.2f}% | {res['naturalism_all']*100:5.2f}% | {res['q1_prop']*100:5.2f}% | {res['q2_prop']*100:5.2f}% | {res['q3_prop']*100:5.2f}% | {res_in['q3_prop']*100:5.2f}%")
        sens_rows.append({
            "scenario": label,
            "sim_pct": round(res["sim"]*100, 2),
            "nat_pct": round(res["naturalism_all"]*100, 2),
            "q1_pct": round(res["q1_prop"]*100, 2),
            "q2_pct": round(res["q2_prop"]*100, 2),
            "q3_excl_pct": round(res["q3_prop"]*100, 2),
            "q3_incl_pct": round(res_in["q3_prop"]*100, 2),
        })

    # Write CSV outputs
    with open("outputs/rev10_branches.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Branch", "Prior", "Order", "Mind", "Pain", "Hidden", "Mech", "Hist", "Product", "Posterior"])
        for r in r10["rows"]:
            w.writerow([r["name"], r["prior"], r["order"], r["mind"], r["pain"], r["hidden"], r["mech"], r["hist"], f"{r['product']:.5f}", f"{r['posterior']:.5f}"])
        w.writerow(["Unconceived alternatives", UNKNOWN_MASS, "", "", "", "", "", "", f"{r10['u_ratio']:.5f}", f"{r10['unknown_post']:.5f}"])

    with open("outputs/rev10_summary.json", "w", encoding="utf-8") as f:
        json.dump({
            "rev9": {k: v for k, v in r9.items() if k != "rows"},
            "rev10_ref": {k: v for k, v in r10.items() if k != "rows"},
            "rev10_sim_deity": {k: v for k, v in r10_deity.items() if k != "rows"},
            "rev10_bio": {k: v for k, v in r10_bio.items() if k != "rows"},
            "rev10_bio_deity": {k: v for k, v in r10_bio_deity.items() if k != "rows"},
            "sensitivity": sens_rows,
        }, f, indent=2)
    print("\nSaved outputs/rev10_branches.csv and outputs/rev10_summary.json")


if __name__ == "__main__":
    main()
