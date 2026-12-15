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
            "Full output for all 23 branches is written by robustness_model.py to outputs/robustness.json."),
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
    return els
