"""
Revision XII: rebuild the Revision IX sensitivity rows, grids and §§4.14-4.15 checks from the published inputs (§9.24.5).

The four Revision IX scripts (model.py, biology.py, deity.py, joint.py) were never published.
This script rebuilds their printed results from the Table 50 inputs in simulation_model.REV9_BRANCHES
and the rules stated in §§4.17, 9.8, 9.12-9.14, 9.17 and 9.20, and compares every number with the printed value.

Run:  python rev9_reproduce.py   (writes outputs/rev9_reproduction.json)
"""
import itertools
import json
import math
import os

from simulation_model import (REV9_BRANCHES, PERFECT_THEISM_NAMES, NICENE_NAMES,
                              FINITE_GOD_NAMES, KNOWN_MASS)

COL = {"prior": 1, "order": 2, "mind": 3, "pain": 4, "hidden": 5, "mech": 6, "hist": 7}
NAT = {"Physicalist naturalism", "Russellian naturalism"}
PT = set(PERFECT_THEISM_NAMES)
PURP = PT | {"Deism", "Limited cosmic mind"}
DEITY = PURP | set(FINITE_GOD_NAMES)
C04 = {"Vindication only", "Prophetic, non-Nicene"} | set(NICENE_NAMES)   # all Jesus-line rows
C14 = {"Prophetic, non-Nicene"} | set(NICENE_NAMES)                       # prophetic Christianity
NICENE_SPLIT = {"Nicene, no stronger text claim": 3, "Inspired, fallible Nicene": 3, "Strict inerrancy, Nicene": 2}


# ------------------------------------------------------------------ model
def base():
    return [list(b) for b in REV9_BRANCHES]


def posterior(b):
    """Posterior shares of the full probability; the unknown 9% predicts at the named average."""
    w = {r[0]: r[1] * r[2] * r[3] * r[4] * r[5] * r[6] * r[7] for r in b}
    z = sum(w.values()) / KNOWN_MASS
    return {n: v / z for n, v in w.items()}


def summary(b):
    p = posterior(b)
    s = lambda names: sum(p[n] for n in names)
    return {"naturalism": s(NAT), "theism": s(PT), "nicene": s(NICENE_NAMES), "islam": p["Islam"],
            "purpose": s(PURP), "any_deity": s(DEITY) / KNOWN_MASS, "_post": p}


def setv(b, names, col, value=None, mul=None, power=None):
    for r in b:
        if r[0] in names:
            if value is not None:
                r[COL[col]] = value
            elif mul is not None:
                r[COL[col]] *= mul
            else:
                r[COL[col]] = r[COL[col]] ** power
    return b


def renorm(b):
    s = sum(r[1] for r in b)
    for r in b:
        r[1] *= KNOWN_MASS / s
    return b


def scale_prior(b, names, f):
    return renorm(setv(b, names, "prior", mul=f))


def unspecified_share(b, share):
    """§9.12.1: set the no-revelation share of perfect theism and rescale the other theistic rows."""
    total = sum(r[1] for r in b if r[0] in PT)
    for r in b:
        if r[0] == "No specified revelation":
            r[1] = total * share
        elif r[0] in PT:
            r[1] *= (1 - share) / 0.56
    return b


def all_incarnation_nicene(b):
    x = next(r for r in b if r[0] == "Prophetic, non-Nicene")
    moved, x[1] = x[1], 0.0
    for r in b:
        if r[0] in NICENE_SPLIT:
            r[1] += moved * NICENE_SPLIT[r[0]] / 8
    return b


def remove_rebirth(b):
    setv(b, {"Traditional Buddhism", "Jainism", "Sikhism", "Idealism incl. Advaita"}, "hist", value=1.0)
    return setv(b, {"Theistic Vedānta"}, "hist", value=0.9)


def joint(b, testimony, eschatology, access, unspecified):
    setv(b, C04, "hist", mul=testimony / 2)
    setv(b, C14, "hist", mul=eschatology / 0.8)
    setv(b, C14 | {"Islam"}, "hidden", value=access)
    return unspecified_share(b, unspecified)


def ab_power(b, a_target=None, b_target=None):
    """§9.8.3: raise every leaf's order and mind to u, suffering and hiddenness to v."""
    if a_target is not None:
        u = math.log(a_target) / math.log(1.38 * 1.6)
        for r in b:
            r[2], r[3] = r[2] ** u, r[3] ** u
    if b_target is not None:
        v = math.log(1 / b_target) / math.log(0.5)
        for r in b:
            r[4], r[5] = r[4] ** v, r[5] ** v
    return b


def M(*fns):
    b = base()
    for fn in fns:
        b = fn(b)
    return b


# ------------------------------------------------------------------ Table 45
T45 = [
    ("Baseline", lambda b: b, [0.4390, 0.1862, 0.0123, 0.0119, 0.3559]),
    ("Double the naturalist prior", lambda b: scale_prior(b, NAT, 2), [0.5923, 0.1256, 0.0083, 0.0080, 0.2401]),
    ("Double the theistic prior", lambda b: scale_prior(b, PT, 2), [0.3645, 0.3091, 0.0203, 0.0197, 0.4500]),
    ("Q 4:157 denies execution, 0.30", lambda b: setv(b, {"Islam"}, "hist", 0.3), [0.4419, 0.1814, 0.0123, 0.0060, 0.3523]),
    ("Q 4:157 permits it, 1.20", lambda b: setv(b, {"Islam"}, "hist", 1.2), [0.4334, 0.1955, 0.0121, 0.0235, 0.3631]),
    ("Early testimony 5 instead of 2", lambda b: setv(b, C04, "hist", mul=2.5), [0.4157, 0.2247, 0.0290, 0.0113, 0.3854]),
    ("Early testimony 10 instead of 2", lambda b: setv(b, C04, "hist", mul=5), [0.3818, 0.2805, 0.0533, 0.0103, 0.4281]),
    ("Eschatology neutral, 1", lambda b: setv(b, C14, "hist", mul=1 / 0.8), [0.4370, 0.1894, 0.0152, 0.0118, 0.3584]),
    ("Definite failed expectation, 0.5", lambda b: setv(b, C14, "hist", mul=0.5 / 0.8), [0.4420, 0.1812, 0.0077, 0.0120, 0.3521]),
    ("Survival ×0.9 for both movements", lambda b: setv(b, C14 | {"Islam"}, "hist", mul=0.9), [0.4404, 0.1839, 0.0111, 0.0107, 0.3542]),
    ("Access 0.50 for both", lambda b: setv(b, C14 | {"Islam"}, "hidden", 0.5), [0.4413, 0.1824, 0.0103, 0.0100, 0.3530]),
    ("Access 0.75 for both", lambda b: setv(b, C14 | {"Islam"}, "hidden", 0.75), [0.4356, 0.1918, 0.0152, 0.0147, 0.3602]),
    ("All incarnation mass Nicene", all_incarnation_nicene, [0.4396, 0.1852, 0.0153, 0.0119, 0.3552]),
    ("Christian history ×0.8", lambda b: setv(b, NICENE_NAMES, "hist", mul=0.8), [0.4402, 0.1842, 0.0098, 0.0119, 0.3544]),
    ("Christian history ×1.5", lambda b: setv(b, NICENE_NAMES, "hist", mul=1.5), [0.4361, 0.1910, 0.0183, 0.0118, 0.3596]),
    ("Unspecified theism 30%", lambda b: unspecified_share(b, 0.30), [0.4431, 0.1794, 0.0155, 0.0150, 0.3507]),
    ("Unspecified theism 60%", lambda b: unspecified_share(b, 0.60), [0.4344, 0.1938, 0.0087, 0.0084, 0.3618]),
    ("Deist order 1.38", lambda b: setv(b, {"Deism"}, "order", 1.38), [0.4334, 0.1838, 0.0121, 0.0117, 0.3631]),
    ("Divine predictions to power 0.30",
     lambda b: [setv(b, PURP, c, power=0.3) for c in ("order", "mind", "pain", "hidden", "hist")][-1],
     [0.4340, 0.2203, 0.0141, 0.0224, 0.3623]),
    ("Theistic suffering 0.25", lambda b: setv(b, PT, "pain", 0.25), [0.4890, 0.1037, 0.0068, 0.0066, 0.2928]),
    ("Theistic mind 2", lambda b: setv(b, PT, "mind", 2), [0.4177, 0.2214, 0.0146, 0.0141, 0.3829]),
    ("Remove rebirth costs", remove_rebirth, [0.4326, 0.1880, 0.0121, 0.0117, 0.3553]),
    ("LDS history 0.01", lambda b: setv(b, {"Latter-day Saints"}, "hist", 0.01), [0.4393, 0.1857, 0.0123, 0.0119, 0.3556]),
    ("LDS history 0.25", lambda b: setv(b, {"Latter-day Saints"}, "hist", 0.25), [0.4385, 0.1870, 0.0122, 0.0119, 0.3565]),
    ("Bahá’í history 0.50", lambda b: setv(b, {"Bahá’í Faith"}, "hist", 0.5), [0.4406, 0.1835, 0.0123, 0.0119, 0.3539]),
    ("All theistic history ×1.19", lambda b: setv(b, PT, "hist", mul=1.19), [0.4226, 0.2132, 0.0140, 0.0136, 0.3767]),
    ("General theistic case 10", lambda b: ab_power(b, a_target=10), [0.2285, 0.3718, 0.0245, 0.0237, 0.5650]),
    ("Joint upward", lambda b: joint(b, 5, 1, 0.75, 0.30), [0.4003, 0.2501, 0.0546, 0.0169, 0.4049]),
    ("Joint downward", lambda b: joint(b, 1, 0.5, 0.5, 0.60), [0.4423, 0.1808, 0.0023, 0.0071, 0.3518]),
]
T45_KEYS = ["naturalism", "theism", "nicene", "islam", "purpose"]


# ------------------------------------------------------------------ checks
CHECKS = []


def check(where, label, computed, printed, decimals):
    ok = round(computed, decimals) == round(printed, decimals) or abs(computed - printed) <= 0.6 * 10 ** -decimals
    CHECKS.append({"where": where, "item": label, "printed": printed, "computed": round(computed, decimals + 3), "ok": ok})
    return ok


def table45():
    for label, fn, printed in T45:
        s = summary(M(fn))
        for k, p in zip(T45_KEYS, printed):
            check("Table 45", f"{label}: {k}", s[k], p, 4)


TABLE48 = {
    "Physicalist naturalism": (0.45392, 0.33645, 0.27931, 0.35656), "Russellian naturalism": (0.13837, 0.10256, 0.08514, 0.10869),
    "Vindication only": (0.01188, 0.01761, 0.02923, 0.01957), "Prophetic, non-Nicene": (0.00285, 0.00423, 0.00702, 0.00470),
    "Nicene, no stronger text claim": (0.00428, 0.00634, 0.01052, 0.00705), "Inspired, fallible Nicene": (0.00342, 0.00507, 0.00842, 0.00564),
    "Strict inerrancy, Nicene": (0.00057, 0.00085, 0.00140, 0.00094), "Islam": (0.00802, 0.01188, 0.01973, 0.01321),
    "Classical Judaism": (0.00520, 0.00770, 0.01279, 0.00856), "Moderate Judaism": (0.00668, 0.00990, 0.01644, 0.01101),
    "Theistic Vedānta": (0.00802, 0.01188, 0.01973, 0.01321), "Sikhism": (0.00445, 0.00660, 0.01096, 0.00734),
    "Bahá’í Faith": (0.00445, 0.00660, 0.01096, 0.00734), "Latter-day Saints": (0.00045, 0.00066, 0.00110, 0.00073),
    "No specified revelation": (0.06532, 0.09684, 0.16078, 0.10765), "Deism": (0.05693, 0.08439, 0.07006, 0.07046),
    "Limited cosmic mind": (0.05760, 0.08538, 0.07088, 0.07129), "Idealism incl. Advaita": (0.04697, 0.06963, 0.05780, 0.05813),
    "Axiarchism": (0.01051, 0.01558, 0.01293, 0.01301), "Traditional Buddhism": (0.01369, 0.02030, 0.01685, 0.01695),
    "Jainism": (0.00644, 0.00955, 0.00793, 0.00797),
}
TABLE49 = {
    "Naturalism": (NAT, (0.59229, 0.43901, 0.36445, 0.46525)),
    "Perfect theism": (PT, (0.12558, 0.18617, 0.30910, 0.20695)),
    "Any purposive mind": (PURP, (0.24010, 0.35594, 0.45004, 0.34869)),
    "Deism, limited mind, idealism": ({"Deism", "Limited cosmic mind", "Idealism incl. Advaita"}, (0.16149, 0.23940, 0.19874, 0.19988)),
    "Nicene Christianity": (set(NICENE_NAMES), (0.00827, 0.01225, 0.02035, 0.01362)),
    "Judaism together": ({"Classical Judaism", "Moderate Judaism"}, (0.01188, 0.01761, 0.02923, 0.01957)),
    "Sikh, Bahá’í and LDS": ({"Sikhism", "Bahá’í Faith", "Latter-day Saints"}, (0.00935, 0.01387, 0.02302, 0.01541)),
}


def table48_49():
    starts = {"Naturalist start": lambda b: scale_prior(b, NAT, 2), "Baseline": lambda b: b,
              "Theist start": lambda b: scale_prior(b, PT, 2)}
    p = {k: posterior(M(fn)) for k, fn in starts.items()}
    cols = list(starts) + ["Mean"]
    for name in TABLE48:
        vals = [p[c][name] for c in starts]
        vals.append(sum(vals) / 3)
        for col, v, printed in zip(cols, vals, TABLE48[name]):
            check("Table 48", f"{name}, {col}", v, printed, 5)
    for name, (names, printed_vals) in TABLE49.items():
        vals = [sum(p[c][n] for n in names) for c in starts]
        vals.append(sum(vals) / 3)
        for col, v, printed in zip(cols, vals, printed_vals):
            check("Table 49", f"{name}, {col}", v, printed, 5)


def section_913():
    s = summary(base())
    p = s["_post"]
    named_deity = sum(p[n] for n in DEITY)
    check("Table 53", "Perfect personal God", s["theism"] * 100, 18.62, 2)
    check("Table 53", "Assigned purposive source", s["purpose"] * 100, 35.59, 2)
    check("Table 53", "At least one deity", s["any_deity"] * 100, 42.39, 2)
    check("Table 53", "No deity", (1 - s["any_deity"]) * 100, 57.61, 2)
    for label, u, v in [("All without deities", 0, 38.58), ("One quarter", 0.25, 40.83), ("One half", 0.5, 43.08),
                        ("Three quarters", 0.75, 45.33), ("All with deities", 1, 47.58)]:
        check("Table 54", label, (named_deity + 0.09 * u) * 100, v, 2)
    check("§9.13.2", "Finite gods left out", sum(p[n] for n in PURP) / KNOWN_MASS * 100, 39.11, 2)
    check("§9.13.2", "Idealism counted as divine", (named_deity + p["Idealism incl. Advaita"]) / KNOWN_MASS * 100, 50.04, 2)
    check("§9.13.2", "Ceiling one minus naturalism", (1 - s["naturalism"]) * 100, 56.10, 2)
    # Table 55, stage by stage
    rows = base()
    weights = {r[0]: r[1] for r in rows}
    printed = [("Prior", 49.451), ("Order", 55.295), ("Mind", 61.997), ("Suffering", 51.069),
               ("Access", 46.359), ("Mechanisms", 43.668), ("History", 42.394)]
    cols = [None, 2, 3, 4, 5, 6, 7]
    for (label, v), c in zip(printed, cols):
        if c is not None:
            for r in rows:
                weights[r[0]] *= r[c]
        d = sum(weights[n] for n in DEITY)
        check("Table 55", f"Deity probability after {label}", d / sum(weights.values()) * 100, v, 3)
    q = s["any_deity"]
    K = (1 - q) / q
    check("§9.13.4", "Group factor to reach 50%", K, 1.359, 3)
    check("§9.13.3", "Evidence factor for no deity", 1 / ((q / (1 - q)) / (0.45 / 0.46)), 1.33, 2)
    for label, names, f_print, k_print in [("Purposive branches", PURP, 92.26, 1.389), ("Perfect theism", PT, 48.26, 1.744),
                                           ("Nicene Christianity", set(NICENE_NAMES), 3.18, 12.297), ("Islam", {"Islam"}, 3.08, 12.648)]:
        f = sum(p[n] for n in names) / named_deity
        check("Table 56", f"{label}: share of deity group", f * 100, f_print, 2)
        check("Table 56", f"{label}: factor to reach 50%", 1 + (K - 1) / f, k_print, 3)
    odds = q / (1 - q)
    check("§9.13.4", "Factor two for no deity", odds / 2 / (1 + odds / 2) * 100, 26.90, 2)
    check("§9.13.4", "Factor two for at least one", odds * 2 / (1 + odds * 2) * 100, 59.54, 2)
    z = 0.09 * 2 / (0.09 * 2 + 0.91)
    check("§9.13.6", "Residual share if unknown views fit twice as well", z * 100, 16.51, 2)
    g = named_deity / KNOWN_MASS
    check("§9.13.6", "All unknown views deity-bearing", ((1 - z) * g + z) * 100, 51.91, 2)
    check("§9.13.6", "No unknown views deity-bearing", (1 - z) * g * 100, 35.39, 2)
    # Table 58: any deity under Table 45 changes
    t45 = {label: fn for label, fn, _ in T45}
    for label, key, v in [("Naturalist prior", "Double the naturalist prior", 28.60), ("Theist prior", "Double the theistic prior", 52.18),
                          ("Skeptical symmetry", "Divine predictions to power 0.30", 43.05), ("Pain stronger", "Theistic suffering 0.25", 35.83),
                          ("Mind stronger", "Theistic mind 2", 45.20), ("Early testimony x10", "Early testimony 10 instead of 2", 49.90),
                          ("Joint upward", "Joint upward", 47.48), ("Joint downward", "Joint downward", 41.97)]:
        check("Table 58", f"{label}: any deity", summary(M(t45[key]))["any_deity"] * 100, v, 2)


def five_settings(m=1.0, order=1.38, mind=1.6, pain=0.5, access=1.0):
    b = base()
    lam = math.log(order) / math.log(1.38)
    for r in b:
        if r[0] in DEITY:
            r[1] *= m
        if r[0] in PT:
            r[2], r[3], r[4], r[5] = order, mind, pain, r[5] ** access
        elif r[0] in {"Deism", "Limited cosmic mind"}:
            r[2] = r[2] ** lam
    return summary(b)["any_deity"]


def crossing(name, lo, hi):
    f = lambda x: five_settings(**{name: x}) - 0.5
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def table57():
    check("Table 57", "Prior odds multiplier crossing", crossing("m", 0.5, 2), 1.359, 3)
    check("Table 57", "Purposive order anchor crossing", crossing("order", 1, 4), 2.066, 3)
    check("Table 57", "Theistic mind ratio crossing", crossing("mind", 1, 3), 2.790, 3)
    check("Table 57", "Theistic suffering ratio crossing", crossing("pain", 0.2, 1), 0.872, 3)
    c = crossing("access", 0, 2)
    CHECKS.append({"where": "Table 57", "item": "Access exponent crossing", "printed": "None in range",
                   "computed": "None in range" if c is None else round(c, 3), "ok": c is None})
    check("§9.13.5", "Order factor 2", five_settings(order=2) * 100, 49.37, 2)
    check("§9.13.5", "Order factor 4", five_settings(order=4) * 100, 62.88, 2)
    for label, kw, lo_print, hi_print in [("Prior odds", ("m", 0.5, 2), 26.9, 59.5), ("Order", ("order", 1, 4), 36.8, 62.9),
                                          ("Mind and value", ("mind", 1, 3), 37.6, 51.1), ("Suffering", ("pain", 0.2, 1), 34.3, 52.2),
                                          ("Access power", ("access", 2, 0), 39.4, 46.1)]:
        name, lo, hi = kw
        check("Figure 4", f"{label}: low end", five_settings(**{name: lo}) * 100, lo_print, 1)
        check("Figure 4", f"{label}: high end", five_settings(**{name: hi}) * 100, hi_print, 1)
    grid = [five_settings(*v) for v in itertools.product([0.5, 0.75, 1, 1.5, 2], [1, 1.21, 1.38, 2, 4], [1, 1.3, 1.6, 2, 3],
                                                         [0.2, 0.35, 0.5, 0.7, 1], [0, 0.5, 1, 1.5, 2])]
    check("§9.13.5", "Grid of 3,125: lowest", min(grid) * 100, 15.73, 2)
    check("§9.13.5", "Grid of 3,125: highest", max(grid) * 100, 92.10, 2)


def section_914_920():
    T, D, L = PT, {"Deism"}, {"Limited cosmic mind"}
    for label, t, d, l, printed in [("Continuity", 0.7, 0.95, 0.8, (47.97, 14.24, 0.94, 37.06)),
                                    ("Life intended", 2, 1, 1, (36.45, 30.91, 2.03, 52.18)),
                                    ("Shared aim", 1.6, 1.6, 1.6, (35.56, 24.12, 1.59, 53.34)),
                                    ("Mixed aims", 1.6, 1.1, 1.25, (37.99, 25.78, 1.70, 50.15)),
                                    ("Strong aim", 4, 2, 2, (24.39, 41.36, 2.72, 68.00))]:
        b = base()
        for r in b:
            r[7] *= t if r[0] in T else d if r[0] in D else l if r[0] in L else 1
        s = summary(b)
        for k, v in zip(["naturalism", "theism", "nicene", "any_deity"], printed):
            check("Table 60", f"{label}: {k}", s[k] * 100, v, 2)
    s = summary(setv(base(), {r[0] for r in REV9_BRANCHES}, "mech", 1.0))
    for k, v in zip(["naturalism", "theism", "nicene", "any_deity"], (40.06, 20.71, 1.36, 45.11)):
        check("Table 60", f"Omit mechanisms: {k}", s[k] * 100, v, 2)
    p = posterior(base())
    Y = sum(p[n] for n in DEITY)
    for label, names, S_print, k_print in [("All named deity-bearing views", DEITY, 0.38578, 1.3588),
                                           ("All named purposive views", PURP, 0.35594, 1.3889),
                                           ("Perfect theism alone", PT, 0.18617, 1.7436)]:
        S = sum(p[n] for n in names)
        check("Table 61", f"{label}: S", S, S_print, 5)
        check("Table 61", f"{label}: multiplier", 1 + (KNOWN_MASS - 2 * Y) / S, k_print, 4)
    k_p = 1 + (KNOWN_MASS - 2 * Y) / sum(p[n] for n in PURP)
    check("§9.14.4", "Fraction with a fourfold prediction (a little under 13%)", (k_p - 1) / 3 * 100, 13, 0)
    check("§9.14.4", "Fraction with a twofold prediction (about 39%)", (k_p - 1) * 100, 39, 0)
    for k_pos, f, v in [(0, 0.01, 0.0363), (0, 0.05, 0.0377), (1, 0.01, 0.402), (1, 0.05, 0.154),
                        (2, 0.01, 4.45), (2, 0.05, 0.633), (3, 0.01, 49.30), (3, 0.05, 2.59)]:
        bp = lambda prev: 0.8 * prev + f * (1 - prev)
        lr = (bp(0.2) ** k_pos * (1 - bp(0.2)) ** (20 - k_pos)) / (bp(0.01) ** k_pos * (1 - bp(0.01)) ** (20 - k_pos))
        decimals = 4 if v < 0.1 else 3 if v < 1 else 2
        check("Table 62", f"{k_pos} positives, {int(f * 100)}% false positives", lr, v, decimals)
    # Table 65 (§9.20): retained share h of the mechanisms log on purposive rows, times ab/0.4
    for label, a, bb, h, printed in [("Inherited", 0.5, 0.8, 1.0, (43.90, 18.62, 1.23, 35.59, 42.39)),
                                     ("Central split", 0.5, 0.8, 0.5, (42.47, 19.89, 1.31, 37.40, 44.27)),
                                     ("Reuse expected", 0.7, 0.8, 0.5, (36.47, 23.91, 1.57, 44.97, 52.14)),
                                     ("Constraints unexpected", 0.5, 0.4, 0.5, (53.45, 12.52, 0.82, 23.54, 29.86)),
                                     ("Both changes", 0.7, 0.4, 0.5, (48.44, 15.88, 1.05, 29.86, 36.43)),
                                     ("Strong joint fit", 0.7, 1.0, 0.5, (32.46, 26.60, 1.75, 50.03, 57.40)),
                                     ("Weak joint fit", 0.3, 0.4, 0.5, (59.62, 8.38, 0.55, 15.75, 21.76)),
                                     ("Replace fully", 0.5, 0.8, 0.0, (41.01, 21.21, 1.40, 39.24, 46.19))]:
        b = base()
        for r in b:
            if r[0] in PURP:
                r[6] = r[6] ** h * (a * bb / 0.4)
        s = summary(b)
        for k, v in zip(["naturalism", "theism", "nicene", "purpose", "any_deity"], printed):
            check("Table 65", f"{label}: {k}", s[k] * 100, v, 2)
    b = base()
    for r in b:
        if r[0] in PURP:
            r[6] = r[6] ** 0.5
    p = posterior(b)
    Y = sum(p[n] for n in DEITY)
    thr = 1 + (KNOWN_MASS - 2 * Y) / sum(p[n] for n in PURP)
    check("§9.20.1", "Threshold after the central split", thr, 1.279, 3)
    check("§9.20.1", "Joint probability ab needed", 0.4 * thr, 0.5115, 4)
    check("§9.20.1", "b needed when a = 0.7", 0.4 * thr / 0.7, 0.731, 3)


def section_983():
    for a, bb, printed in [(1.4, 1.5, (0.457, 0.192, 0.346)), (1.4, 4.0, (0.593, 0.063, 0.205)),
                           (3.0, 1.5, (0.341, 0.286, 0.458)), (3.0, 4.0, (0.500, 0.106, 0.283))]:
        r = summary(M(lambda b: ab_power(b, a_target=a, b_target=bb)))
        for k, v in zip(["naturalism", "theism", "purpose"], printed):
            check("Figure 2", f"A = {a}, B = {bb}: {k}", r[k], v, 3)
    s = summary(M(lambda b: ab_power(b, a_target=3, b_target=1.5)))
    CHECKS.append({"where": "§9.8.3", "item": "A = 3, B = 1.5: purpose leads naturalism",
                   "printed": "purpose leads", "computed": f"purpose {s['purpose'] * 100:.2f}%, naturalism {s['naturalism'] * 100:.2f}%",
                   "ok": s["purpose"] > s["naturalism"]})


def check_sci(where, label, log10_value, mantissa, exponent, decimals):
    """Compare a number given by its base-10 logarithm with a printed mantissa x 10^exponent."""
    computed_m = 10 ** (log10_value - exponent)
    ok = abs(computed_m - mantissa) <= 0.6 * 10 ** -decimals
    CHECKS.append({"where": where, "item": label, "printed": f"{mantissa} × 10^{exponent}",
                   "computed": f"{computed_m:.{decimals + 2}f} × 10^{exponent}", "ok": ok})


def section_414_415():
    lg = math.log10
    W = "§4.14"
    check(W, "Log-uniform share below the observed vacuum scale (eq. 8)", (150 - 120) / 150, 0.2, 2)
    check(W, "Width of the alpha window (eq. 10)", 0.018 - 0.000073, 0.017927, 6)
    check_sci(W, "At least one success with n = 10^120, p = 10^-120 (eq. 17)", lg(1 - math.exp(-1)), 6.32, -1, 2)
    check_sci(W, "Rocky-zone candidate, low (eq. 18)", lg(1 - math.exp(-0.37)), 3.09, -1, 2)
    check_sci(W, "Rocky-zone candidate, high (eq. 19)", lg(1 - math.exp(-0.60)), 4.51, -1, 2)
    check_sci(W, "Habitable Earth with f = 10^-6 (eq. 20)", lg(1 - math.exp(-0.37e-6)), 3.70, -7, 2)
    check_sci(W, "Habitable Earth with f = 10^-1 (eq. 21)", lg(1 - math.exp(-0.06)), 5.82, -2, 2)
    check_sci(W, "Life in a billion years, fast rate (eq. 24)", lg(1 - math.exp(-10)), 9.99955, -1, 5)
    check_sci(W, "Sentience with q = 0.5 (eq. 27)", lg(0.999955 * 0.5), 5.00, -1, 2)
    s_, o_ = 2.55e8, 4e2
    check_sci(W, "Specified sperm (eq. 29)", lg(1 / s_), 3.92, -9, 2)
    check_sci(W, "Specified ovulation (eq. 30)", lg(1 / o_), 2.50, -3, 2)
    g = 1 / (s_ * o_)
    check_sci(W, "Exact gamete pair (eq. 31; Table 04)", lg(g), 9.80, -12, 2)
    M_, k_ = 3596017, 1000
    m = k_ / M_
    check_sci(W, "Meeting probability, 1,000 contacts (eq. 33)", lg(m), 2.78, -4, 2)
    check_sci(W, "Meeting probability, 100 contacts", lg(100 / M_), 2.78, -5, 2)
    check_sci(W, "Meeting probability, 10,000 contacts", lg(10000 / M_), 2.78, -3, 2)
    p = m * g
    check_sci(W, "Meeting and pair (eq. 34)", lg(p), 2.72633, -15, 5)
    check_sci(W, "Meeting and pair (Table 04)", lg(p), 2.73, -15, 2)
    b = 2 ** 10 - 1
    check(W, "Conceptions in a ten-generation tree (eq. 36)", b, 1023, 0)
    check(W, "log10 P(tree) (eq. 37)", b * lg(p), -14899.404, 3)
    t = b * lg(p)
    check_sci(W, "P(tree) (eq. 38)", t, 3.95, -14900, 2)
    check_sci(W, "Gametes alone, pairings fixed", b * lg(g), 1.59, -11262, 2)
    links = round(250000 / 26.9)
    check(W, "Links in a 250,000-year line", links, 9294, 0)
    check(W, "log10 P(one line) (eq. 39)", 9294 * lg(g), -102313.930, 3)
    check_sci(W, "P(one line) (eq. 40)", 9294 * lg(g), 1.17, -102314, 2)
    check(W, "Years in ten generations", 10 * 26.9, 269, 0)
    check(W, "Ancestral slots at forty generations, trillions", 2 ** 40 / 1e12, 1.10, 2)
    check("§4.15", "Pass probability, uniform q (eq. 44)", (2 ** 4 - 0.5 ** 4) / (4 * (2 - 0.5)), 2.65625, 5)
    check("§4.15", "Pass probability, log-uniform q (eq. 45)", (2 ** 3 - 0.5 ** 3) / (3 * math.log(4)), 1.89354, 5)


def section_912():
    p = posterior(base())
    W = "§9.12"
    for label, names, v in [("Divine vindication C0-C4", C04, 0.034087), ("Prophetic Christianity C1-C4", C14, 0.016480),
                            ("Nicene Christianity C2-C4", set(NICENE_NAMES), 0.012254),
                            ("Nicene with inspiration C3-C4", {"Inspired, fallible Nicene", "Strict inerrancy, Nicene"}, 0.005916),
                            ("Nicene with inerrancy C4", {"Strict inerrancy, Nicene"}, 0.000845)]:
        check("Table 51", label, sum(p[n] for n in names), v, 6)
    nic = sum(p[n] for n in NICENE_NAMES)
    check(W, "Gap between Nicene Christianity and Islam, points", (nic - p["Islam"]) * 100, 0.037, 3)
    check(W, "Buddhism", p["Traditional Buddhism"] * 100, 2.03, 2)
    check(W, "Judaism together", (p["Classical Judaism"] + p["Moderate Judaism"]) * 100, 1.76, 2)
    check(W, "Nicene plus non-Nicene prophetic", sum(p[n] for n in C14) * 100, 1.65, 2)
    eq = posterior(setv(setv(base(), {"Traditional Buddhism"}, "prior", 0.015), {"Jainism"}, "prior", 0.015))
    check(W, "Equal Buddhist-Jain split: Buddhism", eq["Traditional Buddhism"] * 100, 1.52, 2)
    check(W, "Equal Buddhist-Jain split: Jainism", eq["Jainism"] * 100, 1.43, 2)
    check(W, "Relative change that reverses Nicene and Islam, percent", (nic / p["Islam"] - 1) * 100, 3, 0)
    R = sum(p[n] for n in NAT) / nic
    check(W, "Shared Nicene history multiplier R at the crossing (eq. 69)", R, 35.83, 2)
    check(W, "Mean Nicene historical ratio at the crossing", R * 1.6 * (3 * 1 + 3 * 0.8 + 2 * 0.2) / 8, 41.56, 2)
    check(W, "Early-testimony factor at the crossing", R * 2, 71.65, 2)
    check("§9.17", "Square root of the theistic mechanisms score", math.sqrt(0.82), 0.906, 3)


def section_4176():
    W = "Table 11"
    printed = {(0.90, 45): 0.873, (0.90, 100): 0.00266, (0.99, 45): 63.619, (0.99, 100): 36.603,
               (0.99, 1000): 0.00432, (0.999, 45): 95.598, (0.999, 100): 90.479, (0.999, 1000): 36.770}
    for (q, L), v in printed.items():
        got = 100 * q ** L
        check(W, f"{q:.1%} per position, {L} positions", got, v, 3 if v >= 0.01 else 5)
    check(W, "90.0% per position, 1,000 positions: below 0.000001", float(100 * 0.9 ** 1000 < 0.000001), 1.0, 0)
    check("§4.17.6", "Exact descendants from three attempts", 3 * 0.99 ** 100, 1.10, 2)
    check("§4.17.6", "With half lost", 1.5 * 0.99 ** 100, 0.55, 2)


def table52():
    """Sixth-revision column and the change column. The fifth-revision column is an input carried over."""
    s = summary(base())
    p = s["_post"]
    sixth = {"Naturalism": s["naturalism"], "Perfect theism": s["theism"], "Nicene Christianity": s["nicene"],
             "Islam": s["islam"], "Deism": p["Deism"], "Purpose": s["purpose"], "Unknown": 1 - KNOWN_MASS}
    printed = {"Naturalism": (0.449, 0.43901, -1.00), "Perfect theism": (0.171, 0.18617, 1.52),
               "Nicene Christianity": (0.013, 0.01225, -0.07), "Islam": (0.010, 0.01188, 0.19),
               "Deism": (0.098, 0.08439, -1.36), "Purpose": (0.356, 0.35594, -0.01), "Unknown": (0.094, 0.09000, -0.40)}
    for k, (fifth, six, change) in printed.items():
        check("Table 52", f"Sixth revision: {k}", sixth[k], six, 5)
        check("Table 52", f"Change in points: {k}", (round(sixth[k], 5) - fifth) * 100, change, 2)


# Printed Revision IX figures that no script can recompute, because their inputs were never published.
NOT_RERUNNABLE = [
    {"where": "Table 52", "item": "Fifth-revision column (seven values) and the unrounded fifth Nicene figure 1.3496%",
     "reason": "The fifth-revision inputs were not kept. The sixth-revision column and the change column are checked."},
]


def main():
    CHECKS.clear()
    table45()
    table48_49()
    section_913()
    table57()
    section_914_920()
    section_983()
    section_414_415()
    section_912()
    section_4176()
    table52()
    failed = [c for c in CHECKS if not c["ok"]]
    out = {"checked": len(CHECKS), "reproduced": len(CHECKS) - len(failed), "not_reproduced": failed,
           "not_rerunnable": NOT_RERUNNABLE, "checks": CHECKS}
    os.makedirs("outputs", exist_ok=True)
    with open(os.path.join("outputs", "rev9_reproduction.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    by_where = {}
    for c in CHECKS:
        w = by_where.setdefault(c["where"], [0, 0])
        w[0] += 1
        w[1] += c["ok"]
    for w, (n, ok) in by_where.items():
        print(f"{w:10s} {ok}/{n}")
    print(f"TOTAL {out['reproduced']}/{out['checked']}")
    for c in NOT_RERUNNABLE:
        print("NOT RERUNNABLE:", c["where"], c["item"])
    for c in failed:
        print("NOT REPRODUCED:", c["where"], c["item"], "printed", c["printed"], "computed", c["computed"])
    return out


if __name__ == "__main__":
    main()
