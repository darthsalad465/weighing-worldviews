# Weighing Worldviews (Eleventh Revision)

**An Independent Comparative Monograph on Naturalism, Theism, Simulation, and the World’s Religions — with a Shannon Log-Odds Bit-Scale, Structural Fairness Audit, Round 3 Hostile Peer-Review Audit (Appendix H.10), and Interactive Worldview Probability Engine**

By **Jack Broda** (Eleventh Revision, December 2026)

> **Scope & Status Note:** This is an **independent comparative monograph** written using academic conventions and open replication standards—not a university-examined doctoral dissertation. Every calculation, source, sensitivity grid, and interactive model is published openly for public scrutiny, criticism, and independent replication.
>
> **Reader Note on Existential Themes:** This monograph examines deep questions about existence, consciousness, suffering, cosmic scale, the simulation hypothesis (§4.27), and speculative decision-theoretic wagers (§10.16). If you are sensitive to existential anxiety or intrusive philosophical thoughts, please read at your own pace and feel free to skip any section that feels heavy.

---

## Live Interactive Edition & Documents

- **Read the Live Interactive Book (Full 139,000+ word monograph + all 13 numbered figures + embedded live 8-tab engine):** [**darthsalad465.github.io/weighing-worldviews/**](https://darthsalad465.github.io/weighing-worldviews/) *(source: `docs/index.html`, offline copy: `Weighing_Worldviews_X_Interactive.html`)*
- **Explore the Interactive Visual Atlas (Artistic 5-theme mind-map, 8 languages + spoken audio tour, live add/edit/remove nodes):** [**darthsalad465.github.io/weighing-worldviews/atlas.html**](https://darthsalad465.github.io/weighing-worldviews/atlas.html) *(source: `atlas/nodes.json` + `atlas/build_atlas.py` → `docs/atlas.html`)*
- **Launch the Standalone 8-Tab Worldview Probability Engine (71 graded propositions):** [**darthsalad465.github.io/weighing-worldviews/engine.html**](https://darthsalad465.github.io/weighing-worldviews/engine.html) *(source: `engine/index.html`)*
- **Print / Typeset PDF Edition (distributed as a finished export; requires Windows/LibreOffice fonts to re-export):** `Weighing_Worldviews_X.pdf`
- **Microsoft Word Manuscript (rebuildable from `archive/Weighing Worldviews IX.docx` via `python build_rev10.py`):** `Weighing_Worldviews_X.docx`

---

## Core Questions & Revision X Headline Results

Rather than conflating local cosmic creation, ultimate metaphysics, and divine identity into a single percentage, **Revision X** evaluates a **23-branch mutually exclusive, exhaustive Bayesian partition** (including a 9% unconceived-alternatives catch-all), converts it into an additive **Shannon log-odds bit-ledger** (§9.23), subjects its own framing to a **Structural Fairness Audit** (§10.15), and runs a **100,000-draw Monte Carlo sensitivity analysis** (Appendix I).

### Three Separated Ultimate Questions (§9.22, Proportional Residual Allocation)

> **How to read these numbers:** These percentages do **not** claim to be accurate, objective probabilities of truth. They serve strictly as an explicit comparative scale recording what the adversarial AI adjudications and AI critiques argued over and decided under stated assumptions.

| Question | Reference ($h=1.0$) | With Bio Split ($h=0.5$) | 100k MC Median (independent) | 10%–90% Band (independent) |
|---|---:|---:|---:|---|
| **Q1:** Our observable universe was intentionally created | **42.96%** | **44.85%** | 44.81% | `[30.36%, 60.98%]` |
| **Q2:** Ultimate reality has an intelligent foundation | **39.76%** | **41.75%** | 41.48% | `[26.69%, 58.41%]` |
| **Q3:** At least one deity exists (simulator excluded) | **43.09%** | **44.98%** | 44.71% | `[30.74%, 60.71%]` |
| **Q3\*:** At least one deity (simulator as creator-god) | **46.30%** | **48.07%** | 48.06% | `[34.40%, 63.30%]` |

### Key Methodological Findings
- **How big is naturalism's lead? Slight.** Naturalism (43.13%) leads the purposive family (36.18%) by 7.0 points. By the book's own standard (§3.2.6) that is a slight lead, because reasonable changes reverse it: doubling the theistic prior (Table 45), a cell of the §9.8.3 grid, five equal macro-families (§10.15), or a suffering factor of 0.70 instead of 0.50 in the engine (purposive 41.31% to naturalism 39.09%). Other reasonable changes widen it, such as a suffering factor of 0.25 (50.12% to 27.29%).
- **Simulation separates Q1 from Q2 (§4.27, §9.22):** Under higher Bostromian demographic priors (10%–20%), **Q1** crosses 50% (reaching **59.71%** at 20% prior) while **Q2** remains near **40–43%**, demonstrating numerically that our observable universe could be intentionally created even if ultimate reality is naturalistic.
- **Shannon Log-Odds Bit-Ledger & Epistemic Pareto Frontier (§9.23):** Only **3 of the 10** mutually exclusive metaphysical families sit on the baseline Epistemic Pareto Frontier (**Perfect theism**, **Unsimulated physicalism**, and **Russellian naturalism**). Naturalism and purposive ultimate reality are separated by only **0.25 bits** (a quarter of a coin flip), whereas Perfect theism and Nicene Christianity are separated by **3.93 bits** (~15:1).
- **Structural Fairness Audit (§10.15):** The ranking depends on how the starting priors are grouped. With **five equal macro-families**, Naturalism falls from `43.13%` to **20.10%** and Purposive ultimate reality leads at **33.81%** (`Q1 = 38.64%`, `Q2 = 37.15%`). With **three equal macro-families**, Naturalism keeps the lead at **33.76%** to **25.62%** (`Q1 = 30.66%`, `Q2 = 28.16%`). Under an **Equal-9-Families** test, Naturalism stands at **32.00%** right beside Purposive ultimate reality at **30.26%** (`Q3* = 51.68%`).
- **100,000-Run Monte Carlo Bounds (Appendix I):** Across 100,000 tight independent parameter draws, Q1, Q2, and Q3 cross 50% in **26%–43%** of scenarios and reach dogmatic `>95%` or `<5%` certainty in **0.000%** of runs. Under the wider correlated analysis added in the Eleventh Revision (ρ = 0.55, 100,000 draws, plotted in Figure 8), the Q1 10%–90% band widens to roughly **15%–87%** and **2.89%** of Q1 draws (**2.66%–3.12%** across Q1–Q3\*) exceed 95%.
- **Bonus Quantum Simulation Demo — Strictly Extra (Appendix I.4, Table 88, Figure 9):** Added purely for fun and curiosity (not part of the Bayesian or log-odds ledger): a dense full-statevector benchmark on a home PC ($N = 4$ to $24$ qubits showing calculated array size $16 \times 2^N$ reaching 256 MB at $N = 24$, $10^{80}$ bytes at $N \approx 262$, and $10^{80}$ amplitudes at $N \approx 266$, noting this reflects dense full-vector storage rather than a universal limit since GHZ states have only two nonzero amplitudes) paired with a genuine 100,000-shot 2-qubit unitary tensor-product CHSH Bell test ($S = 2.825 > 2.000$ local hidden-variable ceiling).

---

## Reproducing Every Number, Table, and Figure

Requires **Python 3.9+** with `numpy`, `matplotlib`, `Pillow`, and `pymupdf` (for PDF verification):

```bash
# 1. Reproduce the Revision IX baseline figures (not the Rev. IX grids; see "Not included" below) and compute the Rev. X/XI 23-branch sensitivities
python simulation_model.py

# 2. Compute Shannon log-odds bit-ledger, 2D Epistemic Pareto Frontier, and Equal-Family Fairness Audit
python mdl_model.py

# 3. Extract all 71 Appendix A propositions, run 100,000-draw Monte Carlo, and build Figure 8
python engine_analysis.py

# 4. Generate all 300-DPI Revision X/XI figures (Figures 1b–1e, 5–7, and bonus Figure 9)
python rev10_figures.py
python fig1d_human_scale.py
python fig7_pareto_mdl.py
python quantum_benchmark.py   # Optional bonus quantum wall & Bell test (Appendix I.4 — strictly extra)

# 5. Build the standalone 8-tab interactive Worldview Probability Engine
python engine/build_engine.py

# 6. Rebuild the Word monograph and Unified Interactive HTML edition from scratch (100% relative paths)
python build_rev10.py
python build_interactive_paper.py

# 7. Run the forensic zero-mistake audit on Weighing_Worldviews_X.docx
python audit_manuscript.py
```

**Not included:** the earlier scripts `model.py`, `deity.py`, `joint.py` and `biology.py`, and the CSV files they wrote, which produced the Revision IX sensitivity grids in §§9.8–9.21 and Appendix H.7–H.8. The book says so where it cites them. `simulation_model.py` reproduces the Revision IX headline values (naturalism 43.90%, perfect theism 18.62%, purposive 35.59%, Nicene 1.23%, any deity 42.39%, biological split 44.27%), but not the deity, biology and joint grids, most rows of Table 45 or the §4.14 existence checks.

---

## Authorship, Attribution & Epistemic Disclosure

As stated in the monograph’s *Authorship and use of this work* section (p. 3) and Chapter 1 (§1.8), the author (**Jack Broda**) is not a professional academic expert—just a curious individual exploring consciousness, existence, and ultimate reality—and is a believing Catholic Christian, disclosed openly so readers can audit the work with full transparency while noting that personal faith is never used as an evidential premise and that the public-evidence model intentionally does not favor his own tradition. This independent comparative study has not been submitted for a university degree and is shared openly for public scrutiny, criticism, and independent replication. Every probability figure in Chapter 9 and Appendix I is an explicit illustration of structured philosophical judgment, not a laboratory measurement.

| Contributor / Model | Role & Contributions |
|---|---|
| **Jack Broda** | **Project Architect, Director & Editor** — Conceived the adversarial six-brief adjudication structure, directed all eleven revisions, initiated the hostile peer reviews, identified the simulation & three-question framework, and made final editorial decisions. |
| **ChatGPT 6.3 Astra (OpenAI Codex)** | **Core Adjudication & Revisions 6–9** — Produced the six-brief adjudication forming Chapters 3–6 and 8–10; added existence odds (§§4.14–4.15), biological design (§§4.16–4.26), joint sensitivity tests (§§9.13–9.21), conditional proof (§§11.10–11.11), the original Python replication suite, and book typesetting. |
| **Claude Opus 5.5 (Anthropic)** | **Source Verification & Comparative Expansion** — Verified all 214 initial references against primary and publisher records (Appendix B), researched and wrote Chapter 7 (Judaism, Hinduism, and Buddhism), and expanded the adjudication into full monograph form. |
| **Google Antigravity (Gemini 4 Neon)** | **Adversarial AI Critiques & Revision X/XI** — Conducted the adversarial AI critiques recorded in Appendix H; authored Revision X (Simulation Theory §§4.27 & 9.22, Q1/Q2/Q3 separation, Figures 1b–1e & 5–8, Global Metaphysical Mapping §7.9, Shannon Log-Odds Bit-Ledger & 2D Epistemic Pareto Frontier §9.23, Structural Fairness Audit §10.15, Pascal’s Wager §10.16, and Appendix I); built the 8-tab Interactive Worldview Probability Engine, Unified Interactive Monograph, and bonus quantum benchmark (§I.4, Figure 9). |

---

## License

- **Manuscript text, tables, and figures:** Creative Commons Attribution 4.0 International (**CC BY 4.0**).
- **Python replication scripts and HTML/JS Worldview Probability Engine:** **MIT License**.
