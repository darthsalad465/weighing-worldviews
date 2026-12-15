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


def section_b(H):
    b = rm.stage_b()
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
            f"Every particular religion stays below 10%. The probability that some deity exists stays between {pct(min(q3))} and "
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
            "fails under some reasonable partitions. The claims that no complete worldview has a majority and that "
            "every particular religion is small hold under all ten."),
    ]
    return els


def build(H):
    els = [
        H.make_heading2("9.24 Robustness tests added in Revision XII", page_break=True),
        H.make_para(
            "Outside reviewers raised five internal objections to the model of this chapter: that the evidence columns may not be "
            "independent, that the way the worldviews are divided changes the answer, that the priors are unexplained judgment "
            "calls, that each likelihood ratio needs its own defense and range, and that some Revision IX figures cannot be rerun. "
            "This section answers each with a test that anyone can repeat by running python robustness_model.py. Every test "
            "starts from the unchanged Revision X reference inputs and varies one choice at a time."),
    ]
    els += section_a(H)
    els += section_b(H)
    return els
