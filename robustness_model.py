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


def main():
    os.makedirs("outputs", exist_ok=True)
    result = {"A_dependence": stage_a()}
    with open(os.path.join("outputs", "robustness.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    for k, v in result["A_dependence"].items():
        print(f"{k:16s}", v)


if __name__ == "__main__":
    main()
