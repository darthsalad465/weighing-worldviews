"""Text and tables for §9.24 (Revision XII robustness tests), built from robustness_model.py."""
import robustness_model as rm


def pct(v):
    return f"{v:.2f}%"


A_ROWS = [
    ("Naturalism (all three)", "naturalism"),
    ("Purposive family", "purposive"),
    ("Perfect theism", "perfect_theism"),
    ("Any deity (Q3)", "any_deity_q3"),
    ("Deism", "deism"),
    ("Limited cosmic mind", "limited_mind"),
    ("Idealism incl. Advaita", "idealism"),
    ("Russellian naturalism", "russellian"),
    ("Traditional Buddhism", "buddhism"),
    ("Judaism together", "judaism"),
    ("Nicene Christianity", "nicene"),
    ("Islam", "islam"),
    ("Theistic Vedānta", "vedanta"),
]


def section_a(H):
    a = rm.stage_a()
    ref, half, full = a["reference"], a["all_half"], a["all_full"]
    om, pm, ph = a["order_mind_half"], a["pain_mech_half"], a["pain_hidden_half"]
    els = [
        H.make_heading3("9.24.1 Dependence between the evidence columns"),
        H.make_para(
            "Multiplying the six columns of Table 50 is legitimate only if each column is judged given the ones before it. "
            "The fourth convention of §9.12.1 requires this, and §9.1.2 applies it inside the historical column. The text never "
            "showed it between columns, so a reader could fairly suspect that some evidence is counted twice. Six pairs of "
            "columns were checked."),
        H.make_para(
            "Three pairs plausibly share evidence. Order and Mind both credit the fit between an intelligible world and minds "
            "able to grasp it. Pain and Mech overlap because animal suffering arises through the evolutionary mechanisms that "
            "the Mech column already scores. Pain and Hidden overlap because the same greater-good reasons, such as free moral "
            "development, are offered for suffering and for hiddenness. Where §9.12.1 already weakened an access cost for an "
            "overlap, this discount may partly repeat it, and the full-overlap column shows the most that could matter.",
            lead_bold="Pairs that overlap. "),
        H.make_para(
            "Mind and Mech push in opposite directions on every purposive branch, so the mind and brain evidence is divided "
            "between them rather than counted twice. Hidden and Hist were separated by design: geography and sincere nonbelief "
            "enter access, while ambiguity in surviving documents enters history only (§9.12.1). Within Hist, the chain rule of "
            "§9.1.2 already conditions each later finding on the earlier ones.",
            lead_bold="Pairs kept as they are. "),
        H.make_para(
            "When both factors of an overlapping pair push the same way, the test removes a share of the weaker factor’s "
            "logarithm, so the shared part counts once. Half overlap removes half of it and full overlap removes all of it. "
            "Factors that push in opposite directions are left alone, because a shared piece of evidence cannot favor both "
            "sides at once.",
            lead_bold="The discount. "),
        H.make_caption_title("TABLE  65g     /     Posteriors with overlapping evidence counted once"),
        H.make_table(
            ["View", "Reference", "Order and Mind, half", "Pain and Mech, half", "Pain and Hidden, half", "All three, half", "All three, full"],
            [[label, pct(ref[k]), pct(om[k]), pct(pm[k]), pct(ph[k]), pct(half[k]), pct(full[k])] for label, k in A_ROWS],
            [2100, 1050, 1250, 1250, 1300, 1150, 1203],
        ),
        H.make_how_to_read(
            "Each column applies the stated discount to the Revision X reference inputs and recomputes every branch. Shares are "
            "of the full probability, including the unknown 9%; Any deity uses the proportional convention of Table 65c. "
            "Full output for all 22 named branches is written by robustness_model.py to outputs/robustness.json."),
        H.make_para(
            f"The overlaps run in both directions. Discounting Order and Mind helps naturalism, which rises from {pct(ref['naturalism'])} "
            f"to {pct(om['naturalism'])}. Discounting either suffering pair helps theism and lowers naturalism to about "
            f"{pm['naturalism']:.1f}%. With all three pairs at half overlap, naturalism falls to {pct(half['naturalism'])}, the purposive "
            f"family rises to {pct(half['purposive'])} and perfect theism to {pct(half['perfect_theism'])}. At full overlap the same "
            f"figures are {pct(full['naturalism'])}, {pct(full['purposive'])} and {pct(full['perfect_theism'])}."),
        H.make_para(
            "The size of each overlap is itself a judgment, and the three discounts partly cancel. The reference model is therefore "
            "kept as published, so that every earlier table can still be checked, and the dependence range enters the summary of "
            "§9.24.6."),
        H.make_callout(
            "Finding.",
            "Counting overlapping evidence once moves naturalism by at most about 2.5 points in either direction. No dependence "
            "setting tested reverses naturalism’s lead over the purposive family or the order of the four largest specific "
            "religions."),
    ]
    return els


def carvings(b):
    """The ten divisions of Table 65h, each as (label, results, largest religion)."""
    ref = b["reference"]
    dash = "not separate"
    ref_lr = f"Buddhism {pct(ref['largest_religion_pct'])}"
    rows = [
        ("Reference: 13 perfect-theism rows, unknown 9%", ref, ref["largest_religion"]),
        ("Perfect theism as one row", dict(b["theism_one_row"], any_deity_q3=ref["any_deity_q3"]), dash),
        ("Unknown residual 5%", b["unknown_5"], b["unknown_5"]["largest_religion"]),
        ("Unknown residual 15%", b["unknown_15"], b["unknown_15"]["largest_religion"]),
        ("Idealism counted as purposive", dict(b["idealism_counted_purposive"], perfect_theism=ref["perfect_theism"],
                                               any_deity_q3=ref["any_deity_q3"]), ref_lr),
        ("Russellian monism counted outside naturalism", dict(b["russellian_outside_naturalism"], perfect_theism=ref["perfect_theism"],
                                                              any_deity_q3=ref["any_deity_q3"]), ref_lr),
        (f"Equal prior for each of the {b['n_named_rows']} named rows", b["equal_per_row"], b["equal_per_row"]["largest_religion"]),
        ("Equal 9 families (Table 65f)", b["equal_9_families"], "not computed"),
        ("Equal 5 macro families (Table 65f)", b["equal_5_macro"], "not computed"),
        ("Equal 3 macro families (Table 65f)", b["equal_3_macro"], "not computed"),
    ]
    return rows


def section_b(H):
    b = rm.stage_b()
    ref = b["reference"]
    rows = carvings(b)
    ref = b["reference"]
    nat = [r[1]["naturalism"] for r in rows]
    pt = [r[1]["perfect_theism"] for r in rows]
    q3 = [r[1]["any_deity_q3"] for r in rows]
    lead = sum(1 for r in rows if r[1]["naturalism"] > r[1]["purposive"])
    epr = b["equal_per_row"]
    short = {"Traditional Buddhism": "Buddhism", "Nicene Christianity": "Nicene"}
    els = [
        H.make_heading3("9.24.2 Other ways of dividing the worldviews"),
        H.make_para(
            "A posterior depends on which hypotheses are listed and how the prior is shared among them. Perfect theism has 13 rows "
            "while each other view has one, the unknown residual was set at 9% by judgment, and some views could sit in more than "
            "one family. Table 65h recomputes the headline shares under each alternative that the text itself raises. The likelihood "
            "ratios are unchanged throughout; only the list of rows or the sharing of the prior changes."),
        H.make_para(
            "Merging the 13 perfect-theism rows into one row, with their total prior and their prior-weighted average likelihood, "
            "leaves every family total exactly as it was. This is a property of the arithmetic, not a coincidence of these numbers. "
            "The 13-way split decides only how perfect theism’s share is divided among particular religions.",
            lead_bold="Theism as one row. "),
        H.make_para(
            "The unknown residual predicts at the average of the named views, so changing its size rescales every named share by "
            "the same factor and leaves the proportional Q1 to Q3 unchanged. At 5% naturalism rises to "
            f"{pct(b['unknown_5']['naturalism'])}; at 15% it falls to {pct(b['unknown_15']['naturalism'])}. No ranking changes.",
            lead_bold="The unknown residual. "),
        H.make_para(
            "Chapter 4 says idealism receives the arguments from consciousness and harmony about as fully as theism, and Table 85 "
            "groups Russellian monism with the views on which mind is fundamental. Counting idealism as purposive, or Russellian "
            "monism as outside naturalism, changes no posterior but changes which family is larger.",
            lead_bold="Borderline views. "),
        H.make_para(
            "Giving each named row the same prior is the bluntest form of indifference. It rewards any tradition that the "
            "partition divides into several rows: Christianity has five, and Nicene Christianity becomes the largest particular "
            f"religion at {pct(epr['largest_religion_pct'])}. This carving shows the size of the carving effect rather than a "
            "better prior.",
            lead_bold="Equal prior per row. "),
        H.make_caption_title("TABLE  65h     /     Headline shares under ten ways of dividing the worldviews"),
        H.make_table(
            ["Carving", "Naturalism", "Purposive family", "Perfect theism", "Any deity (Q3)", "Largest religion"],
            [[label, pct(v["naturalism"]), pct(v["purposive"]), pct(v["perfect_theism"]), pct(v["any_deity_q3"]),
              (f"{short.get(lr, lr)} {pct(v['largest_religion_pct'])}" if "largest_religion_pct" in v else lr)]
             for label, v, lr in rows],
            [2900, 1250, 1300, 1250, 1250, 1353],
        ),
        H.make_how_to_read(
            "Shares are of the full probability, including the unknown residual; Any deity uses the proportional convention of "
            "Table 65c. The last three rows repeat Table 65f, which was computed by mdl_model.py and does not report particular "
            "religions. The other rows are computed by robustness_model.py."),
        H.make_para(
            "Three conclusions hold under every carving tested. Neither naturalism nor perfect theism reaches a majority: "
            f"naturalism ranges from {pct(min(nat))} to {pct(max(nat))} and perfect theism from {pct(min(pt))} to {pct(max(pt))}. "
            f"Where reported separately, every particular religion stays below 10%. The probability that some deity exists stays between {pct(min(q3))} and "
            f"{pct(max(q3))}, so no carving settles that question either way.",
            lead_bold="What survives. "),
        H.make_para(
            f"Naturalism’s lead over the purposive family holds in {lead} of the 10 carvings. It disappears when each row or each "
            "of five macro families gets an equal prior, when Russellian monism is counted outside naturalism, and it becomes a "
            "tie when idealism is counted as purposive. Naturalism’s lead over perfect theism fails only under an equal prior per "
            "row. The order of particular religions changes under that carving too.",
            lead_bold="What does not survive. "),
        H.make_callout(
            "Finding.",
            "The way the worldviews are divided moves the family totals far more than dependence between the columns does. The book’s "
            "claim that naturalism leads the purposive family holds in the reference partition and in several others, but it "
            "fails under some reasonable partitions. No complete worldview has a majority in these baseline partition tests. Where particular religions are reported separately, each is below 10%."),
    ]
    return els


PRIOR_RULES = [
    ("Top split",
     "Naturalism 0.38; perfect creator 0.28; deism 0.07; limited cosmic mind 0.07",
     "The simpler naturalist account starts ahead, about 1.36 to 1 over perfect theism. Perfect attributes are not priced as "
     "independent draws, because Swinburne’s argument that unlimited attributes are simple is disputed but not refuted.",
     "§9.12.1; App. E"),
    ("Added structure",
     "Russellian 0.07 against physicalism 0.31",
     "A view that adds structure to a simpler one starts at about a quarter of it. Russellian monism adds an intrinsic nature "
     "that physics does not require. The text does not derive the other rows from this rule.",
     "§9.12.1; App. E"),
    ("Simulation",
     "0.04 of physicalism’s 0.31",
     "About 13% of physicalism before evidence; Table 65d tests 1% to 20%.",
     "§9.22"),
    ("Other non-theistic views",
     "Idealism 0.06; axiarchism 0.02; Buddhism 0.02; Jainism 0.01",
     "One point each to two Buddhist families and one Jain account. The text gives no separate reason for 0.06 and 0.02, "
     "which are judgments.",
     "§9.12.1"),
    ("Unknown residual",
     "0.09",
     "Unconceived views are assumed to predict as well as the average named view; Table 65h tests 5% and 15%.",
     "§9.12.1"),
    ("Inside perfect theism",
     "12% each for the Jesus, Islamic and Jewish lines; 12% for Sikh, Bahá’í and LDS together; 8% Vedānta; 44% no "
     "specified revelation",
     "Each revealed family starts equal. A God who cares for persons gives some reason to expect revelation, so revealed forms "
     "keep about half. The text says these groupings favor prominent traditions and are not uniquely neutral.",
     "§9.12.1; App. E"),
    ("Inside the Jesus line",
     "Two thirds incarnational; a fifth of that non-Nicene; Nicene rows 3:3:2",
     "A specificity cost for the claim about divine persons; text commitments ranked by scope, not by counts of adherents.",
     "§9.12.1"),
    ("Inside Judaism",
     "Classical 7, moderate 5, of the Jewish 12%",
     "The text states the split without a separate reason.",
     "Table 50"),
]


def section_c(H):
    c = rm.stage_c()
    order = [label for label, _, _ in rm.FLIP_PAIRS] + ["No deity against some deity (Q3)"]

    def row(label):
        v = c[label]
        if v["points"] < 0.005:
            return [label, f"{v['prior_a']:.3f} vs {v['prior_b']:.3f}", "already tied", "1.00"]
        return [label, f"{v['prior_a']:.3f} vs {v['prior_b']:.3f}",
                f"{v['new_prior_a']:.3f} vs {v['new_prior_b']:.3f}", f"{v['odds_factor']:.2f}"]

    nat_p, nat_t = c["Naturalism against the purposive family"], c["Naturalism against perfect theism"]
    q3 = c["No deity against some deity (Q3)"]
    rel = [c[k]["points"] for k in ("Buddhism against Judaism", "Judaism against Nicene Christianity",
                                    "Nicene Christianity against Islam")]
    els = [
        H.make_heading3("9.24.3 Where the priors come from and what would reverse each result"),
        H.make_para(
            "The priors are judgments. The reasons for them are scattered across §9.12.1, §9.22 and the Appendix E record of "
            "review, and some rows have no stated reason. Table 65i collects every prior rule in one place with the reason the text "
            "gives, or says that none is given. Table 65j then asks the question a reader who rejects a prior most needs answered: "
            "how large a change in the prior would reverse each headline comparison?"),
        H.make_caption_title("TABLE  65i     /     Every prior rule and the reason given for it"),
        H.make_table(["Rule", "Values", "Reason given", "Where"],
                     [list(r) for r in PRIOR_RULES], [1500, 2500, 4103, 1200]),
        H.make_how_to_read(
            "Priors are shares of the whole probability. Percentages inside perfect theism are shares of its 0.28. Where the text "
            "gives no reason, the table says so rather than supplying one."),
        H.make_caption_title("TABLE  65j     /     The smallest prior change that ties each comparison"),
        H.make_table(["Comparison (leader first)", "Prior now", "Prior that ties", "Change in prior odds"],
                     [row(k) for k in order], [3203, 2000, 2000, 2100]),
        H.make_how_to_read(
            "Prior mass moves from the leader to the other side, with rows inside each side scaled in proportion and every "
            "likelihood ratio fixed. Any larger move reverses the order. The last column is the factor by which the second side’s "
            "prior odds against the first must grow. Computed by robustness_model.py, which checks each tie by recomputing the "
            "full model."),
        H.make_para(
            f"Naturalism’s lead over the purposive family disappears if {nat_p['points']:.1f} points of prior move from "
            f"naturalism to the purposive views, so that naturalism starts at about {nat_p['new_prior_a']:.2f} instead of 0.38. "
            "The stated reason for the top split, that the simpler account should start ahead, does not fix its size to that "
            "precision. A reader who gives naturalism a slightly smaller head start will find the two families tied.",
            lead_bold="Naturalism and the purposive family. "),
        H.make_para(
            f"Naturalism’s lead over perfect theism needs a much larger change: perfect theism would have to start at about "
            f"{nat_t['new_prior_b']:.2f} and naturalism at about {nat_t['new_prior_a']:.2f}, a factor of {nat_t['odds_factor']:.2f} "
            "in prior odds. That would reverse the stated reason for the top split rather than adjust it.",
            lead_bold="Naturalism and perfect theism. "),
        H.make_para(
            f"For some deity to reach one half, the deity rows would need {q3['points']:.1f} more points of prior, a factor of "
            f"{q3['odds_factor']:.2f} in prior odds.",
            lead_bold="Any deity. "),
        H.make_para(
            f"Each adjacent pair among the four largest particular religions is reversed by moving less than half a point of "
            f"prior ({min(rel):.2f} to {max(rel):.2f} points), and Islam and theistic Vedānta are exactly tied in the reference "
            "inputs. No reason in Table 65i is precise enough to settle differences that small.",
            lead_bold="The particular religions. "),
        H.make_callout(
            "Finding.",
            "The priors alone decide the order of the particular religions, and they decide naturalism’s lead over the purposive "
            "family by a small margin. Only naturalism’s lead over perfect theism would need a change in prior large enough to "
            "contradict the reason the text gives for it."),
    ]
    return els


LR_SOURCES = {
    "order": ("Collins 2009; Barnes 2020", "Friederich 2026; Adams 2019"),
    "mind": ("Swinburne 2004, ch. 9; Adams 1999", "Papineau 2020; Oppy 2006"),
    "pain": ("Stump 2010; Perrine 2023", "Draper 1989; Tooley 2015"),
    "hidden": ("Napier 2023; Howard-Snyder and Green 2022", "Schellenberg 2015"),
    "mech": ("Plantinga 2011", "Lowder 2012"),
    "jesus": ("Licona 2010; Wright 2002", "Ehrman 1999; Ehrman 2014"),
    "islam": ("Reynolds 2009; Mourad 2011", "Fatoohi 2023"),
    "judaism": ("Hendel 2001; Faust 2015", "Dever 2003; Killebrew 2020"),
    "rebirth": ("Stevenson 1974; Tucker 2008", "Edwards 1996; Angel 2015"),
    "lds": ("Bushman 2005 (the witness statements)", "Coe 1973"),
    "bahai": ("none examined", "none examined"),
}
SHORT_REL = {"nicene": "Nicene", "islam": "Islam", "judaism": "Judaism", "buddhism": "Buddhism", "vedanta": "Vedānta"}


def _num(v):
    return f"{v:.2f}"


def section_d(H):
    d = rm.stage_d()
    one, joint = d["one_at_a_time"], d["joint"]
    order = sorted(one, key=lambda k: -abs(one[k]["at_low"]["naturalism"] - one[k]["at_high"]["naturalism"]))
    defense_rows = [[one[k]["label"], _num(one[k]["central"]), f"{_num(one[k]['low'])} to {_num(one[k]['high'])}",
                     LR_SOURCES[k][0], LR_SOURCES[k][1]] for k in [j[0] for j in rm.LR_JUDGMENTS]]

    def span(k, key):
        return f"{pct(one[k]['at_low'][key])} to {pct(one[k]['at_high'][key])}"

    effect_rows = [[one[k]["label"], span(k, "naturalism"), span(k, "purposive"), span(k, "perfect_theism"),
                    f"{SHORT_REL[one[k]['at_low']['largest']]}, {SHORT_REL[one[k]['at_high']['largest']]}"] for k in order]
    joint_rows = [[label, pct(joint[key]["p5"]), pct(joint[key]["p50"]), pct(joint[key]["p95"])] for label, key in [
        ("Naturalism (all three)", "naturalism"), ("Purposive family", "purposive"), ("Perfect theism", "perfect_theism"),
        ("Any deity (Q3)", "any_deity_q3"), ("Traditional Buddhism", "buddhism"), ("Judaism together", "judaism"),
        ("Nicene Christianity", "nicene"), ("Islam", "islam"), ("Theistic Vedānta", "vedanta")]]
    from weight_examples import EXAMPLES
    pain = one["pain"]
    lead = d["share_naturalism_leads_purposive"]
    big = d["share_largest_religion"]
    els = [
        H.make_heading3("9.24.4 A range for each likelihood ratio"),
        H.make_para(
            "Table 50 holds 132 numbers, but they come from eleven judgments. Five set a column for every purposive view at once: "
            "how strongly order, mind, suffering, unequal access and ordinary mechanisms bear on a perfect creator, with the other "
            "purposive and mind-first views moving in proportion. Six set the historical record of particular traditions. Table 65k "
            "gives each judgment its central value, a low and a high value, and published work that pushes it each way. Most "
            "entries argue the point themselves; the Stanford Encyclopedia entries and the handbook chapter by Killebrew are "
            "surveys, cited for the case they set out on that side. Every source named is already in the book’s bibliography."),
        H.make_caption_title("TABLE  65k     /     The eleven likelihood judgments, their ranges and the principal work on each side"),
        H.make_table(["Judgment", "Central", "Range", "Pushes the ratio up", "Pushes the ratio down"],
                     defense_rows, [2600, 900, 1300, 2300, 2203]),
        H.make_how_to_read(
            "Each judgment is stated as the ratio for the row in brackets. Ranges use the alternatives this book already tested "
            "where they exist (order 2.0, mind 2.0, suffering 0.25 and 0.70, Q 4:157 at 0.3 and 1.2, a definite failed end-time "
            "expectation, and the two LDS readings 0.01 and 0.25). Elsewhere they move one step on the verbal scale of §9.12.1. "
            "A column judgment raises every purposive row’s factor in that column to the same power, so their ratios to one "
            "another are kept. Bahá’í history has no specialist literature examined in §7.7.10, so its range is the scale step alone."),
        H.make_caption_title("TABLE  65l     /     How far each judgment moves the headline shares"),
        H.make_table(["Judgment, largest effect first", "Naturalism", "Purposive family", "Perfect theism", "Largest religion"],
                     effect_rows, [2700, 1700, 1700, 1700, 1503]),
        H.make_how_to_read(
            "Each row moves one judgment from the low end of its range to the high end, with the other ten at their central "
            "values. The last column names the largest particular religion at the low end, then at the high end."),
        H.make_para(
            f"The suffering ratio matters most. At 0.25 naturalism rises to {pct(pain['at_low']['naturalism'])}, the only single "
            f"change in Table 65l that gives it more than half; at 0.70 it falls to {pct(pain['at_high']['naturalism'])} and the "
            f"purposive family rises to {pct(pain['at_high']['purposive'])}. The order and mind ratios come next. The historical "
            "judgments barely move the family totals, but those for the Jesus line, Islam and Judaism each change which particular religion is largest.",
            lead_bold="One at a time. "),
        *(H.make_para(body, lead_bold=label + " ") for label, body in EXAMPLES),
        H.make_para(
            f"To test the ranges together, {d['draws']:,} sets of values were drawn, each judgment independently from a "
            "triangular distribution on the logarithmic scale with its peak at the central value and its ends at the range. "
            "Table 65m gives the middle 90% of the results.",
            lead_bold="All together. "),
        H.make_caption_title("TABLE  65m     /     Headline shares with all eleven judgments varied together"),
        H.make_table(["View", "5th percentile", "Median", "95th percentile"], joint_rows, [3303, 2000, 2000, 2000]),
        H.make_how_to_read(
            f"Random seed {d['seed']}. Independence between the judgments is itself an assumption; §9.24.1 tests the main overlaps. "
            "Computed by robustness_model.py."),
        H.make_para(
            f"Naturalism leads the purposive family in {lead * 100:.0f}% of draws and leads perfect theism in "
            f"{d['share_naturalism_leads_perfect_theism'] * 100:.0f}%. Traditional Buddhism is the largest particular religion "
            f"in {big['buddhism'] * 100:.0f}% of draws, Judaism in {big['judaism'] * 100:.0f}%, Nicene Christianity in "
            f"{big['nicene'] * 100:.0f}% and Islam in {big['islam'] * 100:.0f}%. No particular religion passes "
            f"{max(joint[k]['p95'] for k in rm.RELIGION_KEYS):.1f}% at the 95th percentile."),
        H.make_para(
            "Several numbers in Table 50 have no defense of their own here. The deism, limited-mind, idealism, axiarchism, "
            "Russellian and non-theistic values move with their column rather than being argued separately. The simulation "
            "factors are tested in Table 65d. The Nicene text-commitment factors of 0.8 and 0.2 and the 0.9 for Vedānta’s "
            "avatāra claims are held at their central values. Each deserves its own range in a later revision.",
            lead_bold="What remains. "),
        H.make_callout(
            "Finding.",
            "Across the ranges, naturalism’s lead over perfect theism never fails, and its lead over the purposive family holds in "
            f"about {round(lead * 100 / 5) * 5:.0f}% of draws. The single most consequential judgment in the book is how heavily "
            "suffering counts against a perfect creator; at the harshest value tested, naturalism passes half. The order of the "
            "particular religions depends on historical judgments whose ranges overlap."),
    ]
    return els


E_GROUPS = [
    ("§§4.14–4.15", "Existence arithmetic: equations, tail probabilities, waiting times", ["§4.14", "§4.15"]),
    ("§4.17.6", "Table 11 and the copying example", ["Table 11", "§4.17.6"]),
    ("§9.8", "Table 45 sensitivity rows, Figure 2 and the general theistic case", ["Table 45", "Figure 2", "§9.8.3"]),
    ("§9.12", "Tables 48, 49 and 51, Table 52 (sixth revision) and the crossings", ["Table 48", "Table 49", "Table 51", "Table 52", "§9.12"]),
    ("§9.13", "Tables 53–58, Figure 4 and the 3,125-row deity grid", ["Table 53", "Table 54", "Table 55", "Table 56", "Table 57",
                                                                    "Table 58", "Figure 4", "§9.13.2", "§9.13.3", "§9.13.4",
                                                                    "§9.13.5", "§9.13.6"]),
    ("§9.14", "Tables 60–62 and the biology grid fractions", ["Table 60", "Table 61", "Table 62", "§9.14.4"]),
    ("§9.17", "The mechanisms square root", ["§9.17"]),
    ("§9.20", "Table 65 and the thresholds of §9.20.1", ["Table 65", "§9.20.1"]),
]

E_RULES = [
    ("Christian history ×0.8 and ×1.5 (Table 45)", "Multiply the history ratio of the three Nicene rows only."),
    ("Early testimony 5 or 10 (Table 45)", "Replaces the factor 2 in the history ratio of all five Jesus-line rows, including "
     "vindication only and non-Nicene prophetic Christianity."),
    ("Eschatology (Table 45)", "Applies to prophetic Christianity: the non-Nicene prophetic row and the three Nicene rows."),
    ("Survival and access (Table 45)", "Apply to prophetic Christianity and to Islam."),
    ("Divine predictions to power 0.30 (Table 45)", "Raises the order, mind, suffering, hiddenness and history ratios of perfect "
     "theism, deism and the limited cosmic mind to the power 0.3."),
    ("Doubling a prior (Table 45)", "The other named rows are scaled down so that the named rows still total 0.91."),
    ("General theistic case (§9.8.3)", "Every row’s order and mind ratios are raised to one common power, chosen so that perfect "
     "theism’s combined order and mind factor reaches the stated value."),
]

# Paragraphs inherited from the source text that §9.24.5 makes out of date.
E_TEXT_EDITS = [
    ("Use full inputs for close comparisons.",
     "Use full inputs for close comparisons. The fifth-revision figures are carried over from that revision and cannot be "
     "recomputed, because its inputs were not kept (§9.24.5)."),
]


def section_e(H):
    import contextlib
    import io
    import rev9_reproduce as r9
    with contextlib.redirect_stdout(io.StringIO()):
        out = r9.main()
    checks = out["checks"]
    rows, total, ok = [], 0, 0
    used = set()
    for where, what, keys in E_GROUPS:
        cs = [c for c in checks if c["where"] in keys]
        used.update(keys)
        n, k = len(cs), sum(c["ok"] for c in cs)
        total, ok = total + n, ok + k
        rows.append([where, what, str(n), str(k)])
    missing = {c["where"] for c in checks} - used
    if missing or total != out["checked"]:
        raise ValueError(f"Stage E groups do not cover every check: {missing}")
    if ok != total:
        raise ValueError(f"Stage E: {total - ok} Revision IX figures did not reproduce")
    rows.append(["Total", "", str(total), str(ok)])
    els = [
        H.make_heading3("9.24.5 Rebuilding the Revision IX figures"),
        H.make_para(
            "The four Revision IX scripts (model.py, deity.py, biology.py and joint.py) were never published, so earlier editions said "
            "that most sensitivity rows, the deity and biology grids and the §4.14 existence checks could not be rerun. Revision XII "
            "rebuilds them. The script rev9_reproduce.py starts from the Table 50 inputs and the rules stated in the text, recomputes "
            "each printed figure, and compares it with the printed value at the precision printed."),
        H.make_caption_title("TABLE  65n     /     Revision IX figures recomputed from published inputs"),
        H.make_table(["Where", "What was rebuilt", "Figures checked", "Reproduced"], rows, [1300, 5003, 1500, 1500]),
        H.make_how_to_read(
            "A figure counts as reproduced when the recomputed value rounds to the printed one. Every check, with the printed and "
            "recomputed value, is written to outputs/rev9_reproduction.json."),
        H.make_para(
            f"All {total} printed figures reproduce, so none had to be marked as unreproduced or removed. One set cannot be "
            "recomputed by any script: the fifth-revision column of Table 52, with its unrounded Nicene figure of 1.3496%, because "
            "the fifth-revision inputs were not kept. Table 52 now says so. Its sixth-revision column and its change column are "
            "checked. The 243-row joint grid of §9.21.2 printed no figures beyond the cases in Table 65, which are reproduced.",
            lead_bold="Result. "),
        H.make_para(
            "Several sensitivity rows change a particular set of branches that the earlier text did not name. Table 65o states "
            "the rule under which each such row matches its printed figures."),
        H.make_caption_title("TABLE  65o     /     Rules the printed sensitivity rows follow"),
        H.make_table(["Row", "Rule that reproduces the printed figures"], [list(r) for r in E_RULES], [3300, 6003]),
        H.make_how_to_read(
            "Each rule was found by recomputing the row under the readings the text allows and keeping the one that matches every "
            "printed column of that row."),
        H.make_callout(
            "Finding.",
            "Every Revision IX figure that the text prints can now be rerun from published code, and each one matches. The only "
            "figures without a rerun are the fifth-revision entries of Table 52, which record an earlier edition."),
    ]
    return els


# ------------------------------------------------------------------ Stage F: method (Chapter 10)
F_ANCHOR = "10.6 “Naturalism is the default”"

F_BIB = [
    ("Breen, John", "Bradley, Seamus. 2019. “Imprecise Probabilities.” In Stanford Encyclopedia of Philosophy. "
     "https://plato.stanford.edu/entries/imprecise-probabilities/."),
    ("Earman, John. 2000", "Earman, John. 1992. Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory. "
     "Cambridge, MA: MIT Press."),
    ("Elledge, C. D.", "Elga, Adam. 2010. “Subjective Probabilities Should Be Sharp.” Philosophers’ Imprint 10 (5): 1–11."),
    ("Kamali, Mohammad Hashim", "Joyce, James M. 2010. “A Defense of Imprecise Credences in Inference and Decision Making.” "
     "Philosophical Perspectives 24: 281–323."),
    ("Khalil, Mohammad Hassan. 2012", "Keynes, John Maynard. 1921. A Treatise on Probability. London: Macmillan."),
    ("Licona, Michael R. 2010", "Levi, Isaac. 1974. “On Indeterminate Probabilities.” Journal of Philosophy 71 (13): 391–418."),
    ("Walsh, Bryan", "Walley, Peter. 1991. Statistical Reasoning with Imprecise Probabilities. London: Chapman and Hall."),
    ("Whitehead, Alfred North", "White, Roger. 2010. “Evidential Symmetry and Mushy Credence.” In Oxford Studies in "
     "Epistemology, vol. 3, edited by Tamar Szabó Gendler and John Hawthorne, 161–186. Oxford: Oxford University Press."),
]


def section_f(H):
    rows = carvings(rm.stage_b())
    d = rm.stage_d()
    n_carv = len(rows)
    words = {6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
    carv_pt = words[sum(1 for r in rows if r[1]["naturalism"] > r[1]["perfect_theism"])]
    carv_purp = words[sum(1 for r in rows if r[1]["naturalism"] > r[1]["purposive"])]
    lead_purp = d["share_naturalism_leads_purposive"] * 100
    lead_pt = d["share_naturalism_leads_perfect_theism"] * 100
    return [
        H.make_heading3("10.5.3 A sharper objection: the numbers themselves mean nothing"),
        H.make_para(
            "The objection has a stronger form. A prior of 0.38 for naturalism, or a likelihood ratio of 0.5 for suffering, claims a "
            "precision that no one has. There is no frequency of universes to count, no market in which such bets settle and no "
            "panel whose forecasts have been scored. John Maynard Keynes held that many probabilities cannot be given numbers, and that "
            "some cannot even be ranked against each other (Keynes 1921). On this view, writing 0.38 where the honest report is “somewhat less likely than "
            "not” invents knowledge, and every result computed from it inherits the invention."),
        H.make_heading3("10.5.4 The reply: sets of values in place of single values"),
        H.make_para(
            "Work on imprecise probability gives a disciplined answer. Isaac Levi and Peter Walley argued that when evidence is "
            "thin, belief is better represented by a set of probability functions than by one (Levi 1974; Walley 1991). James Joyce "
            "defends this as the attitude that unspecific evidence supports (Joyce 2010), and Seamus Bradley surveys the theory and "
            "its costs (Bradley 2019). The view has serious critics. Adam Elga argued that an agent with imprecise credences can be "
            "led to refuse two bets that together guarantee a gain, so rational credences must be sharp (Elga 2010). Later work "
            "found decision rules that avoid this result, and Elga acknowledged it in an erratum (Bradley 2019). Roger White showed "
            "that an imprecise credence can widen on learning evidence that seems irrelevant, a result called dilation (White 2010). "
            "The debate is open."),
        H.make_para(
            "This book reads its numbers in the spirit of the imprecise view, and it can do so without settling that debate. Each "
            "prior and each likelihood ratio is one representative of a set of values that the evidence leaves open. Section 9.24 "
            "states the sets: Table 65i gives the rule and reason for every prior, Table 65k gives a low, central and high value for "
            "each likelihood ratio, and Tables 65h and 65m report the results across ten ways of dividing the worldviews and across "
            "the ranges. The label “firm” uses the thresholds in Table 65p for the tests reported; it does not imply that a result holds for every combination of inputs."),
        H.make_para(
            f"Judged that way, naturalism’s lead over perfect theism holds in {lead_pt:.0f}% of the joint draws and in {carv_pt} of the "
            f"{words[n_carv]} divisions. Naturalism’s lead over the purposive family holds in {lead_purp:.0f}% of draws and in {carv_purp} of the "
            f"{words[n_carv]} divisions, so it is a lean the method cannot certify. The order of the particular religions is not settled "
            "at all. John Earman showed that the theorems by which priors “wash out” need evidence that separates the rivals, often "
            "in large amounts (Earman 1992). Much of the evidence here separates them only weakly, which is why the ranges matter "
            "more than the central values.",
            lead_bold="What survives. "),
        H.make_heading3("10.5.5 What the numbers claim and what they do not"),
        H.make_para(
            "Given the stated judgments, the results follow by arithmetic that anyone can check. The numbers record the direction "
            "and rough size of each judgment on the scale of §9.12.1 (factors near 1.1, 1.25, 1.5, 2 and 4 for very slight to strong "
            "support), make the judgments comparable with one another, and show which of them a conclusion depends on.",
            lead_bold="What they claim. "),
        H.make_para(
            "They are not measured frequencies. The second decimal place is there so that readers can reproduce the arithmetic, "
            "and it carries no claim about the world. They do not record agreement among informed readers, and they do not bind "
            "a reader who holds different values. Such a reader can enter those values in the engine (§H.9) and see which "
            "conclusions change.",
            lead_bold="What they do not claim. "),
        H.make_para(
            "Assessment. The objection is right that the central values are not measurements. It does not show that the comparison "
            "is empty, because the conclusions this book calls firm meet the criteria in Table 65p for the tests reported, and the conclusions "
            "that fail across those ranges are reported as open."),
    ]


def _largest_pct(row):
    """Share of the largest particular religion in one division of Table 65h."""
    if "largest_religion_pct" in row[1]:
        return row[1]["largest_religion_pct"]
    return float(row[2].rsplit(" ", 1)[1].rstrip("%"))


def summary_rows():
    """Table 65p: each headline result checked against Stages A-D."""
    a, b, c, d = rm.stage_a(), rm.stage_b(), rm.stage_c(), rm.stage_d()
    dep = [v for k, v in a.items()]
    carv = carvings(b)
    nd, nc = len(dep), len(carv)
    computed = [r for r in carv if not r[2].startswith("not ")]
    rel_keys = ("buddhism", "judaism", "nicene", "islam", "vedanta")
    tests = [
        ("Naturalism ahead of perfect theism",
         lambda r: r["naturalism"] > r["perfect_theism"], c["Naturalism against perfect theism"]["points"],
         d["share_naturalism_leads_perfect_theism"], None),
        ("Naturalism ahead of the purposive family",
         lambda r: r["naturalism"] > r["purposive"], c["Naturalism against the purposive family"]["points"],
         d["share_naturalism_leads_purposive"], None),
        ("Naturalism below one half", lambda r: r["naturalism"] < 50, None,
         1 - d["share_above_half"]["naturalism"], None),
        ("Some deity (Q3) below one half", lambda r: r["any_deity_q3"] < 50,
         c["No deity against some deity (Q3)"]["points"], 1 - d["share_above_half"]["any_deity_q3"], None),
        ("Traditional Buddhism the largest particular religion",
         lambda r: max(rel_keys, key=lambda k: r[k]) == "buddhism", c["Buddhism against Judaism"]["points"],
         d["share_largest_religion"]["buddhism"],
         sum(1 for r in computed if "Buddhism" in r[2])),
        ("Each reported religion under 10%", None, None, 1.0 if d["max_religion"] < 10 else 0.0,
         sum(1 for r in computed if _largest_pct(r) < 10)),
    ]
    rows = []
    for label, fn, prior_pts, draws_share, div_override in tests:
        if fn is None:
            dep_ok = sum(1 for v in dep if max(v[k] for k in rel_keys) < 10)
        else:
            dep_ok = sum(1 for v in dep if fn(v))
        if div_override is not None:
            div_ok, div_n = div_override, len(computed)
        else:
            div_ok, div_n = sum(1 for r in carv if fn(r[1])), nc
        if dep_ok == nd and div_ok >= div_n - 1 and draws_share >= 0.95:
            status = "Firm"
        elif draws_share >= 0.75 and div_ok * 2 >= div_n:
            status = "Leans this way"
        else:
            status = "Open"
        rows.append([label, f"{dep_ok} of {nd}", f"{div_ok} of {div_n}",
                     "not tested" if prior_pts is None else f"{prior_pts:.2f} points",
                     f"{draws_share * 100:.1f}%", status])
    return rows


def section_g(H):
    rows = summary_rows()
    return [
        H.make_heading3("9.24.6 What the tests show together"),
        H.make_para(
            "Table 65p puts the four tests side by side. For each headline result it shows how many of the dependence settings "
            "of Table 65g and of the divisions of Table 65h keep it, the smallest prior change that reverses it (Table 65j), and "
            "the share of the joint likelihood draws of Table 65m in which it holds. The reference figures themselves are "
            "unchanged from Revision X."),
        H.make_caption_title("TABLE  65p     /     Which headline results survive the robustness tests"),
        H.make_table(["Result", "Dependence settings", "Divisions", "Prior change to reverse", "Likelihood draws",
                      "Status"], rows, [2603, 1250, 1100, 1550, 1300, 1500]),
        H.make_how_to_read(
            "Firm means the result holds in every dependence setting, in all but at most one division and in at least 95% of "
            "likelihood draws. Leans this way means it holds in at least three quarters of draws and at least half the divisions. "
            "Open means neither. For the two rows about particular religions, divisions count only those in which the "
            "religions are computed separately. Dependence settings include the reference. Computed by robustness_section.py from robustness_model.py."),
        H.make_callout(
            "Finding.",
            "Naturalism ahead of perfect theism meets the table’s criterion for a firm result. Every separately reported religion stays below 10% in the tests shown, but Nicene Christianity reaches 9.53% with equal priors per row. This is not an upper bound across combinations of partition choices and likelihood judgments. "
            "Naturalism’s lead over the purposive family, and the conclusion that neither naturalism nor some deity reaches "
            "one half, lean the same way under most tests but can be reversed by reasonable choices. Which particular religion "
            "comes first is open."),
    ]


# Chapter 11: a paragraph after the one that starts with this text.
CH11_AFTER = "Theism, deism and a limited creator together receive about 36%"


def ch11_paragraph(H):
    d = rm.stage_d()
    c = rm.stage_c()
    pts = c["Naturalism against the purposive family"]["points"]
    lo, hi = int(pts), int(pts) + 1
    return H.make_para(
        "Revision XII tested these results against four internal objections (§9.24, Table 65p). Naturalism’s lead over perfect "
        "theism held in every test except an equal prior for every named branch. Its lead over the purposive family held in "
        f"about {d['share_naturalism_leads_purposive'] * 100:.0f}% of joint likelihood draws and in six of ten ways of dividing "
        f"the worldviews, and moving between {lo} and {hi} points of prior reverses it. The order of the particular religions "
        "rests on prior differences of less than half a point and on historical judgments whose ranges overlap, so this study "
        "does not rank them against one another with any confidence. Sections 10.5.3 to 10.5.5 explain what numbers of this "
        "kind can and cannot claim.")


def build(H):
    els = [
        H.make_heading2("9.24 Robustness tests added in Revision XII", page_break=True),
        H.make_para(
            "Outside reviewers raised five internal objections to the model of this chapter: that the evidence columns may not be "
            "independent, that the way the worldviews are divided changes the answer, that the priors are unexplained judgment "
            "calls, that each likelihood ratio needs its own defense and range, and that some Revision IX figures cannot be rerun. "
            "This section answers each with a test that anyone can repeat by running python robustness_model.py and python rev9_reproduce.py. Every test "
            "starts from the unchanged Revision X reference inputs and varies one choice at a time."),
    ]
    els += section_a(H)
    els += section_b(H)
    els += section_c(H)
    els += section_d(H)
    els += section_e(H)
    els += section_g(H)
    return els
