"""
Revision XII robustness tests for the Revision X reference model (§9.24).

Every test leaves the reference inputs of simulation_model.py untouched and
reports how the posteriors move when one contestable modelling choice changes:

  A. Dependence between likelihood columns (overlap discounts).
  B. Alternative partitions of the hypothesis space.
  C. Prior rationale and the smallest prior change that flips each headline result.
  D. Low / central / high ranges for the main likelihood ratios.
  E. Reconstruction of Revision IX sensitivity rows from published inputs.

Run:  python robustness_model.py   (writes outputs/robustness.json)
"""
import json
import math
import os

from simulation_model import (
    make_rev10_branches, PERFECT_THEISM_NAMES, PURPOSIVE_ULTIMATE_NAMES,
    DEITY_REF_NAMES, NICENE_NAMES, KNOWN_MASS,
)

COLS = ["order", "mind", "pain", "hidden", "mech", "hist"]
NATURALISM = ["Unsimulated physicalist naturalism", "Naturalistic simulation", "Russellian naturalism"]
JUDAISM = ["Classical Judaism", "Moderate Judaism"]


def to_rows(branches):
    return [dict(name=b[0], prior=b[1], **dict(zip(COLS, b[2:8])), extra=1.0) for b in branches]


def product(r):
    return r["order"] * r["mind"] * r["pain"] * r["hidden"] * r["mech"] * r["hist"] * r["extra"]


def evaluate(rows, known_mass=KNOWN_MASS):
    """Posterior shares of the full probability, with the unknown residual predicting
    at the weighted average of the known branches (the §9.12.1 convention)."""
    w = {r["name"]: r["prior"] * product(r) for r in rows}
    z = sum(w.values()) / known_mass
    post = {n: v / z for n, v in w.items()}
    s = lambda names: sum(post[n] for n in names)
    return {
        "naturalism": s(NATURALISM),
        "perfect_theism": s(PERFECT_THEISM_NAMES),
        "purposive": s(PURPOSIVE_ULTIMATE_NAMES),
        "any_deity_q3": s(DEITY_REF_NAMES) / known_mass,
        "nicene": s(NICENE_NAMES),
        "islam": post["Islam"],
        "judaism": s(JUDAISM),
        "buddhism": post["Traditional Buddhism"],
        "vedanta": post["Theistic Vedānta"],
        "deism": post["Deism"],
        "limited_mind": post["Limited cosmic mind"],
        "idealism": post["Idealism incl. Advaita"],
        "russellian": post["Russellian naturalism"],
        "_post": post,
    }


def reference_rows():
    return to_rows(make_rev10_branches())


def headline(res):
    return {k: round(v * 100, 2) for k, v in res.items() if not k.startswith("_")}


# ---------------------------------------------------------------- A. dependence
# Pairs of columns whose evidence plausibly overlaps given a worldview.
OVERLAP_PAIRS = [
    ("order", "mind", "Order and Mind both credit the fit between an intelligible world and minds able to grasp it."),
    ("pain", "mech", "Animal suffering arises through the evolutionary mechanisms that the Mech column already scores."),
    ("pain", "hidden", "The same greater-good reasons, such as free development, are offered for suffering and for hiddenness."),
]


def apply_overlap(rows, share, pairs=OVERLAP_PAIRS):
    """When two overlapping columns push the same way, remove `share` of the weaker
    factor's log so the shared evidence is counted once. Opposite pushes are left alone."""
    out = []
    for r in rows:
        r = dict(r)
        adj = 0.0
        for a, b, _ in pairs:
            la, lb = math.log(r[a]), math.log(r[b])
            if la * lb > 0:
                adj += share * math.copysign(min(abs(la), abs(lb)), la)
        r["extra"] = r["extra"] * math.exp(-adj)
        out.append(r)
    return out


def stage_a():
    ref = reference_rows()
    out = {"reference": headline(evaluate(ref))}
    for a, b, _ in OVERLAP_PAIRS:
        out[f"{a}_{b}_half"] = headline(evaluate(apply_overlap(ref, 0.5, [(a, b, "")])))
    out["all_half"] = headline(evaluate(apply_overlap(ref, 0.5)))
    out["all_full"] = headline(evaluate(apply_overlap(ref, 1.0)))
    return out


# ---------------------------------------------------------------- B. partitions
RELIGIONS = {"Nicene Christianity": list(NICENE_NAMES), "Islam": ["Islam"], "Judaism": JUDAISM,
             "Traditional Buddhism": ["Traditional Buddhism"], "Theistic Vedānta": ["Theistic Vedānta"],
             "Jainism": ["Jainism"], "Sikhism": ["Sikhism"], "Bahá’í Faith": ["Bahá’í Faith"],
             "Latter-day Saints": ["Latter-day Saints"]}


def summarize_partition(res, known_mass=KNOWN_MASS):
    post = res["_post"]
    rel = {k: sum(post.get(n, 0.0) for n in v) for k, v in RELIGIONS.items()}
    top = max(rel, key=rel.get)
    return {
        "naturalism": round(res["naturalism"] * 100, 2),
        "purposive": round(res["purposive"] * 100, 2),
        "perfect_theism": round(res["perfect_theism"] * 100, 2),
        "any_deity_q3": round(res["any_deity_q3"] * 100, 2),
        "largest_religion": top,
        "largest_religion_pct": round(rel[top] * 100, 2),
        "religion_order": [k for k, _ in sorted(rel.items(), key=lambda kv: -kv[1])[:4]],
    }


def collapse_theism(rows):
    """Replace the 13 perfect-theism rows by one row with their total prior and prior-weighted mean product."""
    pt = [r for r in rows if r["name"] in PERFECT_THEISM_NAMES]
    prior = sum(r["prior"] for r in pt)
    mean_prod = sum(r["prior"] * product(r) for r in pt) / prior
    one = dict(name="Perfect theism (one row)", prior=prior, order=1, mind=1, pain=1, hidden=1, mech=1, hist=1, extra=mean_prod)
    return [r for r in rows if r["name"] not in PERFECT_THEISM_NAMES] + [one]


def rescale_known(rows, known_mass):
    k = sum(r["prior"] for r in rows)
    return [dict(r, prior=r["prior"] * known_mass / k) for r in rows]


def equal_rows(rows, known_mass=KNOWN_MASS):
    return [dict(r, prior=known_mass / len(rows)) for r in rows]


def stage_b():
    from mdl_model import compute_equal_family_fairness_test
    ref = reference_rows()
    out = {}
    out["reference"] = summarize_partition(evaluate(ref))
    one_rows = collapse_theism(ref)
    w = {r["name"]: r["prior"] * product(r) for r in one_rows}
    z = sum(w.values()) / KNOWN_MASS
    p1 = {n: v / z for n, v in w.items()}
    pt1 = p1["Perfect theism (one row)"]
    out["theism_one_row"] = {"naturalism": round(sum(p1[n] for n in NATURALISM) * 100, 2),
                             "purposive": round((pt1 + p1["Deism"] + p1["Limited cosmic mind"]) * 100, 2),
                             "perfect_theism": round(pt1 * 100, 2)}
    for m in (0.05, 0.15):
        km = 1.0 - m
        out[f"unknown_{int(m * 100)}"] = summarize_partition(evaluate(rescale_known(ref, km), km), km)
    out["equal_per_row"] = summarize_partition(evaluate(equal_rows(ref)))
    res = evaluate(ref)
    out["idealism_counted_purposive"] = {"naturalism": round(res["naturalism"] * 100, 2),
                                         "purposive": round((res["purposive"] + res["idealism"]) * 100, 2)}
    out["russellian_outside_naturalism"] = {"naturalism": round((res["naturalism"] - res["russellian"]) * 100, 2),
                                            "purposive": round(res["purposive"] * 100, 2)}
    out["n_named_rows"] = len(ref)
    fair = compute_equal_family_fairness_test()
    for key in ("equal_9_families", "equal_5_macro", "equal_3_macro"):
        f = fair[key]
        out[key] = {"naturalism": round(f["naturalism_all"] * 100, 2),
                    "purposive": round(f["purposive_ultimate"] * 100, 2),
                    "perfect_theism": round(f["perfect_theism"] * 100, 2),
                    "any_deity_q3": round(f["q3_excl_prop"] * 100, 2)}
    return out


# ---------------------------------------------------------------- C. prior flips
FLIP_PAIRS = [
    ("Naturalism against the purposive family", NATURALISM, list(PURPOSIVE_ULTIMATE_NAMES)),
    ("Naturalism against perfect theism", NATURALISM, list(PERFECT_THEISM_NAMES)),
    ("Buddhism against Judaism", ["Traditional Buddhism"], JUDAISM),
    ("Judaism against Nicene Christianity", JUDAISM, list(NICENE_NAMES)),
    ("Nicene Christianity against Islam", list(NICENE_NAMES), ["Islam"]),
    ("Islam against theistic Vedānta", ["Islam"], ["Theistic Vedānta"]),
]


def prior_flip(rows, group_a, group_b):
    """Smallest move of prior mass from group A (now ahead) to group B that makes their
    posteriors equal, scaling rows inside each group proportionally."""
    pa = sum(r["prior"] for r in rows if r["name"] in group_a)
    pb = sum(r["prior"] for r in rows if r["name"] in group_b)
    wa = sum(r["prior"] * product(r) for r in rows if r["name"] in group_a)
    wb = sum(r["prior"] * product(r) for r in rows if r["name"] in group_b)
    la, lb = wa / pa, wb / pb
    delta = (pa * la - pb * lb) / (la + lb)
    # check by recomputing with the shifted priors
    shifted = []
    for r in rows:
        if r["name"] in group_a:
            shifted.append(dict(r, prior=r["prior"] * (pa - delta) / pa))
        elif r["name"] in group_b:
            shifted.append(dict(r, prior=r["prior"] * (pb + delta) / pb))
        else:
            shifted.append(r)
    post = evaluate(shifted)["_post"]
    gap = sum(post[n] for n in group_a) - sum(post[n] for n in group_b)
    assert abs(gap) < 1e-9, gap
    return {"prior_a": round(pa, 4), "prior_b": round(pb, 4),
            "odds_factor": round(wa / wb, 3),
            "points": round(delta * 100, 2),
            "new_prior_a": round(pa - delta, 4), "new_prior_b": round(pb + delta, 4)}


def deity_majority(rows):
    """Factor on the prior odds of the deity rows needed for Any deity (Q3) to reach one half."""
    q = evaluate(rows)["any_deity_q3"]
    return round((1 - q) / q, 3)


def stage_c():
    ref = reference_rows()
    out = {label: prior_flip(ref, a, b) for label, a, b in FLIP_PAIRS}
    deity = list(DEITY_REF_NAMES)
    rest = [r["name"] for r in ref if r["name"] not in deity]
    out["No deity against some deity (Q3)"] = prior_flip(ref, rest, deity)
    out["any_deity_to_half_odds_factor"] = deity_majority(ref)
    return out


def main():
    os.makedirs("outputs", exist_ok=True)
    result = {"A_dependence": stage_a(), "B_partition": stage_b(), "C_prior_flips": stage_c()}
    with open(os.path.join("outputs", "robustness.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    for stage, block in result.items():
        print("==", stage)
        for k, v in block.items():
            print(f"{k:28s}", v)


if __name__ == "__main__":
    main()
