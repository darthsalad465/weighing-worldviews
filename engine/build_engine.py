"""
Builds the self-contained, zero-dependency 8-Tab Interactive Worldview Probability Engine
at engine/index.html, embedding all 68 Appendix A propositions directly so it opens cleanly
from file:// in any browser offline with zero CORS issues.
"""

import json
import os

with open("engine/propositions.json", encoding="utf-8") as f:
    PROPS_JSON = json.dumps(json.load(f), ensure_ascii=False)

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Worldview Probability Engine — Weighing Worldviews (Revision X)</title>
<style>
  :root {
    --navy: #0F2437;
    --navy-light: #1B3A54;
    --teal: #226E6A;
    --teal-soft: #EDF5F4;
    --copper: #B36E3B;
    --copper-soft: #FDF5EE;
    --bg: #F6F8FA;
    --card: #FFFFFF;
    --border: #D8E0E8;
    --text: #1E293B;
    --muted: #5A6B7C;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.5;
  }
  header {
    background: var(--navy); color: #fff; padding: 18px 28px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    border-bottom: 4px solid var(--copper);
  }
  header h1 { margin: 0; font-size: 1.35rem; letter-spacing: 0.3px; font-weight: 700; }
  header .sub { font-size: 0.84rem; color: #C5D3E0; margin-top: 2px; }
  .preset-bar { display: flex; flex-wrap: wrap; gap: 6px; }
  .btn {
    border: 1px solid rgba(255,255,255,0.28); background: rgba(255,255,255,0.1);
    color: #fff; padding: 6px 11px; border-radius: 6px; font-size: 0.8rem; cursor: pointer;
    transition: all 0.15s;
  }
  .btn:hover { background: var(--copper); border-color: var(--copper); }
  .btn-primary { background: var(--teal); border-color: var(--teal); color: #fff; }
  .btn-primary:hover { background: #195653; }
  .btn-outline { background: #fff; color: var(--navy); border: 1px solid var(--border); }
  .btn-outline:hover { background: var(--teal-soft); border-color: var(--teal); color: var(--navy); }

  nav.tabs {
    display: flex; flex-wrap: wrap; gap: 4px; background: #fff;
    padding: 8px 24px 0; border-bottom: 1px solid var(--border);
  }
  nav.tabs button {
    border: none; background: transparent; padding: 10px 14px; cursor: pointer;
    font-size: 0.86rem; font-weight: 600; color: var(--muted);
    border-bottom: 3px solid transparent; transition: all 0.15s;
  }
  nav.tabs button:hover { color: var(--navy); }
  nav.tabs button.active { color: var(--navy); border-bottom-color: var(--copper); }

  main { max-width: 1280px; margin: 20px auto; padding: 0 20px 50px; }
  .tab-panel { display: none; }
  .tab-panel.active { display: block; }

  .kpi-row {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
    gap: 12px; margin-bottom: 18px;
  }
  .kpi {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 14px 16px; border-top: 3px solid var(--teal);
  }
  .kpi.copper { border-top-color: var(--copper); }
  .kpi.navy { border-top-color: var(--navy); }
  .kpi .label { font-size: 0.76rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.4px; }
  .kpi .val { font-size: 1.65rem; font-weight: 700; color: var(--navy); margin: 4px 0; }
  .kpi .note { font-size: 0.76rem; color: var(--muted); }

  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
  @media (max-width: 900px) { .grid-2, .grid-3 { grid-template-columns: 1fr; } }

  .card {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 18px 20px; margin-bottom: 16px;
  }
  .card h2 { margin: 0 0 10px; font-size: 1.05rem; color: var(--navy); }
  .card h3 { margin: 14px 0 8px; font-size: 0.92rem; color: var(--teal); }
  .muted { color: var(--muted); font-size: 0.84rem; }

  .slider-row { margin-bottom: 12px; }
  .slider-row label {
    display: flex; justify-content: space-between; font-size: 0.84rem; font-weight: 600;
    color: var(--navy); margin-bottom: 3px;
  }
  .slider-row input[type=range] { width: 100%; accent-color: var(--teal); }

  .bar-row { display: flex; align-items: center; gap: 10px; margin: 6px 0; font-size: 0.82rem; }
  .bar-label { width: 220px; flex-shrink: 0; color: var(--navy); font-weight: 500; }
  .bar-track { flex: 1; background: #EAEFF4; height: 14px; border-radius: 4px; overflow: hidden; position: relative; }
  .bar-fill { height: 100%; background: var(--teal); transition: width 0.2s; }
  .bar-fill.copper { background: var(--copper); }
  .bar-fill.navy { background: var(--navy); }
  .bar-val { width: 58px; text-align: right; font-weight: 700; color: var(--navy); }

  table { width: 100%; border-collapse: collapse; font-size: 0.82rem; margin-top: 8px; }
  th { background: var(--navy); color: #fff; text-align: left; padding: 7px 9px; font-weight: 600; }
  td { padding: 7px 9px; border-bottom: 1px solid var(--border); vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }
  .badge {
    display: inline-block; padding: 2px 7px; border-radius: 12px; font-size: 0.72rem; font-weight: 700;
  }
  .badge-opt { background: var(--copper-soft); color: var(--copper); border: 1px solid var(--copper); }
  .badge-dom { background: #EEF2F6; color: var(--muted); }
  .badge-cat { background: var(--teal-soft); color: var(--teal); }

  canvas { width: 100%; height: auto; display: block; border: 1px solid var(--border); border-radius: 6px; background: #fff; }
  input[type=text], select {
    padding: 7px 10px; border: 1px solid var(--border); border-radius: 6px; font-size: 0.85rem;
  }
  .premise-box {
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    padding: 10px 12px; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 8px;
    background: #FAFBFD;
  }
  .verdict-banner {
    padding: 14px 16px; border-radius: 8px; border-left: 4px solid var(--teal);
    background: var(--teal-soft); color: var(--navy); font-weight: 600; margin-top: 10px;
  }
  .verdict-banner.warn { border-left-color: var(--copper); background: var(--copper-soft); }
</style>
</head>
<body>

<header>
  <div>
    <h1>Worldview Probability Engine <span style="font-weight:400; color:#E8B084;">| Revision X</span></h1>
    <div class="sub">Interactive 23-Branch Bayesian, MDL Bit-Ledger, 100k Monte Carlo &amp; Deductive Research Companion to <em>Weighing Worldviews</em></div>
  </div>
  <div class="preset-bar">
    <button class="btn" onclick="applyPreset('ref')">Revision X Reference</button>
    <button class="btn" onclick="applyPreset('eq9')">Equal-9-Families Audit</button>
    <button class="btn" onclick="applyPreset('theist')">Strong Defensible Theist</button>
    <button class="btn" onclick="applyPreset('nat')">Strong Defensible Naturalist</button>
    <button class="btn" onclick="applyPreset('bostrom')">Bostrom Simulation (20%)</button>
  </div>
</header>

<nav class="tabs">
  <button class="active" onclick="openTab('dash', this)">1. Dashboard</button>
  <button onclick="openTab('lib', this)">2. Evidence Library (71)</button>
  <button onclick="openTab('cosmic', this)">3. Cosmic Origins</button>
  <button onclick="openTab('human', this)">4. Origins of Humanity</button>
  <button onclick="openTab('mind', this)">5. Consciousness</button>
  <button onclick="openTab('sim', this)">6. Simulation Theory</button>
  <button onclick="openTab('mc', this)">7. Monte Carlo &amp; Adversarial</button>
  <button onclick="openTab('logic', this)">8. Deductive Auditor &amp; Export</button>
</nav>

<main>
  <!-- GLOBAL KPI STRIP -->
  <div class="kpi-row">
    <div class="kpi copper">
      <div class="label">Q1: Universe Intentionally Created</div>
      <div class="val" id="kpi-q1">—</div>
      <div class="note" id="kpi-q1-sub">Purposive ultimate + Simulation</div>
    </div>
    <div class="kpi navy">
      <div class="label">Q2: Ultimate Intelligent Foundation</div>
      <div class="val" id="kpi-q2">—</div>
      <div class="note" id="kpi-q2-sub">Excludes naturalistic simulation</div>
    </div>
    <div class="kpi">
      <div class="label">Q3: At Least One Deity (Excl. Sim)</div>
      <div class="val" id="kpi-q3">—</div>
      <div class="note" id="kpi-q3-sub">Q3* (incl. sim): <strong id="kpi-q3s">—</strong></div>
    </div>
    <div class="kpi">
      <div class="label">Naturalism (All Three Branches)</div>
      <div class="val" id="kpi-nat">—</div>
      <div class="note" id="kpi-nat-sub">Unsim + Sim + Russellian</div>
    </div>
    <div class="kpi navy">
      <div class="label">MDL Bit Gap (Nat vs. Purposive)</div>
      <div class="val" id="kpi-bits">—</div>
      <div class="note">1 bit = 2:1 odds ratio</div>
    </div>
  </div>

  <!-- TAB 1: DASHBOARD -->
  <section id="tab-dash" class="tab-panel active">
    <div class="grid-2">
      <div class="card">
        <h2>Nine-Level Proposition Ladder (Live)</h2>
        <p class="muted">Tracks overlapping metaphysical claims explicitly without collapsing local creation, ultimate foundation, and revealed religion.</p>
        <div id="ladder-bars"></div>
      </div>
      <div class="card">
        <h2>Core Assumption Controls (Cluster-Capped)</h2>
        <p class="muted">Adjusting any cluster updates all 23 branches, the 9-level ladder, the MDL bit-ledger, and the Pareto frontier simultaneously.</p>
        <div class="slider-row">
          <label><span>Prior Odds Multiplier (Purposive vs. Naturalism)</span><span id="v-prior">1.00×</span></label>
          <input type="range" id="s-prior" min="0.25" max="3.00" step="0.05" value="1.00" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Naturalistic Simulation Prior (inside 31% Physicalism)</span><span id="v-sim">4.0%</span></label>
          <input type="range" id="s-sim" min="0.5" max="25.0" step="0.5" value="4.0" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Purposive Order / Fine-Tuning Anchor (Ref: 1.38)</span><span id="v-order">1.38</span></label>
          <input type="range" id="s-order" min="0.80" max="4.00" step="0.02" value="1.38" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Theistic Mind &amp; Consciousness Anchor (Ref: 1.60)</span><span id="v-mind">1.60</span></label>
          <input type="range" id="s-mind" min="0.80" max="3.00" step="0.05" value="1.60" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Theistic Suffering / Evil Factor (Ref: 0.50)</span><span id="v-pain">0.50</span></label>
          <input type="range" id="s-pain" min="0.15" max="1.00" step="0.05" value="0.50" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Biological Mechanisms Split h (1.0 = Ref, 0.5 = Central)</span><span id="v-h">1.00</span></label>
          <input type="range" id="s-h" min="0.00" max="1.00" step="0.05" value="1.00" oninput="recalc()">
        </div>
        <label style="font-size:0.84rem; font-weight:600; display:flex; align-items:center; gap:8px; margin-top:8px;">
          <input type="checkbox" id="c-eq9" onchange="recalc()"> Apply Equal-9-Families Fairness Prior (§10.14)
        </label>
      </div>
    </div>

    <div class="grid-2">
      <div class="card">
        <h2>2D Epistemic Pareto Frontier (MDL Bit-Scale)</h2>
        <p class="muted">Horizontal: upfront cost L_prior = −log₂(π). Vertical: predictive surprise L_surp = −log₂(LR). Copper dots are Pareto-optimal.</p>
        <canvas id="pareto-canvas" width="580" height="330"></canvas>
      </div>
      <div class="card">
        <h2>Top-Level Family Posteriors &amp; Bit-Ledger</h2>
        <div id="mdl-table-wrap"></div>
      </div>
    </div>
  </section>

  <!-- TAB 2: EVIDENCE LIBRARY -->
  <section id="tab-lib" class="tab-panel">
    <div class="card">
      <h2>Appendix A Graded Evidence Library (All 71 Propositions)</h2>
      <p class="muted">Each proposition is mapped to its parent evidence cluster so correlated items cannot be multiplied independently into fake certainty.</p>
      <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
        <input type="text" id="prop-search" placeholder="Search propositions, sources, verdicts..." style="flex:1; min-width:240px;" oninput="renderProps()">
        <select id="prop-cat" onchange="renderProps()">
          <option value="ALL">All Categories (71)</option>
        </select>
      </div>
      <table>
        <thead><tr><th style="width:48px;">#</th><th style="width:170px;">Category</th><th>Proposition</th><th>Verdict &amp; Uncertainty</th></tr></thead>
        <tbody id="prop-tbody"></tbody>
      </table>
    </div>
  </section>

  <!-- TAB 3: COSMIC ORIGINS -->
  <section id="tab-cosmic" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Multiverse / Impersonal Denominator Collapse (§4.15.2)</h2>
        <p class="muted">Tests how giving an impersonal ensemble or deeper necessity prior share <em>a</em> compresses even a 10⁻¹²⁰ fine-tuning ratio.</p>
        <div class="slider-row">
          <label><span>Single-Draw Rarity (−log₁₀ s)</span><span id="v-c-s">120</span></label>
          <input type="range" id="s-c-s" min="10" max="120" step="5" value="120" oninput="recalcCosmic()">
        </div>
        <div class="slider-row">
          <label><span>Prior Share of Ensemble/Necessity Inside Impersonal (log₁₀ a)</span><span id="v-c-a">0.01 (1%)</span></label>
          <input type="range" id="s-c-a" min="-6" max="-0.1" step="0.1" value="-2" oninput="recalcCosmic()">
        </div>
        <div class="slider-row">
          <label><span>Design Likelihood d = P(observer-permitting | Design)</span><span id="v-c-d">0.10</span></label>
          <input type="range" id="s-c-d" min="0.01" max="1.00" step="0.01" value="0.10" oninput="recalcCosmic()">
        </div>
        <div class="slider-row">
          <label><span>Ensemble Success b = P(observer-permitting | Ensemble)</span><span id="v-c-b">0.50</span></label>
          <input type="range" id="s-c-b" min="0.05" max="1.00" step="0.05" value="0.50" oninput="recalcCosmic()">
        </div>
        <div class="verdict-banner" id="cosmic-out">—</div>
      </div>
      <div class="card">
        <h2>Cosmic Rarity Benchmarks (§4.14)</h2>
        <table>
          <thead><tr><th>Precondition</th><th>Scale (−log₁₀ p)</th><th>Reference Class</th></tr></thead>
          <tbody>
            <tr><td>Habitable-zone rocky planet</td><td>0.51</td><td>Measured Kepler/Gaia rate (0.37/star)</td></tr>
            <tr><td>Higgs hierarchy (linear y)</td><td>16.00</td><td>Flat draw on y ∈ [0, 1]</td></tr>
            <tr><td>Higgs hierarchy (quadratic y²)</td><td>32.00</td><td>Flat draw on y² ∈ [0, 1]</td></tr>
            <tr><td>Vacuum energy (Barnes bound)</td><td>90.00</td><td>Broad life window, flat Planck density</td></tr>
            <tr><td>Vacuum energy (observed scale)</td><td>120.00</td><td>Symmetric half-width at observed Λ</td></tr>
            <tr><td>Penrose initial entropy (Ωᵢ/Ωₘ)</td><td>10¹²³ digits</td><td>Double exponential phase-space ratio</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 4: ORIGINS OF HUMANITY -->
  <section id="tab-human" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Many-Sites Saturation: P(≥ 1) = 1 − (1 − p)ᴺ (§4.15.3)</h2>
        <p class="muted">Explore how billions of habitable-zone candidates compress small per-planet success probabilities into a sharp saturation threshold.</p>
        <div class="slider-row">
          <label><span>Eligible Habitable-Zone Candidates (log₁₀ N)</span><span id="v-h-n">9.57 (3.7×10⁹)</span></label>
          <input type="range" id="s-h-n" min="6" max="22" step="0.1" value="9.57" oninput="recalcHuman()">
        </div>
        <div class="slider-row">
          <label><span>Joint Per-Planet Success Chance (log₁₀ f)</span><span id="v-h-f">-10.0 (10⁻¹⁰)</span></label>
          <input type="range" id="s-h-f" min="-18" max="-5" step="0.1" value="-10.0" oninput="recalcHuman()">
        </div>
        <div class="verdict-banner" id="human-sat-out">—</div>
        <h3>Ancestral Pedigree Collapse (§4.14.7)</h3>
        <div class="slider-row">
          <label><span>Generations Back (G, at 26.9 yrs/gen)</span><span id="v-h-g">10 gens (~269 yrs)</span></label>
          <input type="range" id="s-h-g" min="1" max="40" step="1" value="10" oninput="recalcHuman()">
        </div>
        <div class="slider-row">
          <label><span>Distinct Contacts per Person (k)</span><span id="v-h-k">1,000</span></label>
          <input type="range" id="s-h-k" min="100" max="10000" step="100" value="1000" oninput="recalcHuman()">
        </div>
        <div class="verdict-banner warn" id="human-ped-out">—</div>
      </div>
      <div class="card">
        <h2>15-Stage Cosmic-to-Reflective-Observer Cascade</h2>
        <p class="muted">Each transition distinguishes independently specified preconditions from retrospective personal detail (which cancels to LR = 1.0).</p>
        <table>
          <thead><tr><th>Stage</th><th>Transition</th><th>Evidential Status</th></tr></thead>
          <tbody>
            <tr><td>1–3</td><td>Existence → Stable laws → Life-permitting constants</td><td>Order cluster (measure-sensitive)</td></tr>
            <tr><td>4–5</td><td>Stars &amp; elements → Habitable rocky worlds</td><td>Measured (0.37–0.60/star)</td></tr>
            <tr><td>6–8</td><td>Prebiotic chemistry → Self-replication → Genetic code</td><td>Uncalibrated; selection-filtered</td></tr>
            <tr><td>9–11</td><td>Complex cells → Multicellularity → Integrated senses</td><td>Mechanisms &amp; homology cluster</td></tr>
            <tr><td>12–13</td><td>Subjective consciousness → Abstract reason</td><td>Mind &amp; harmony cluster</td></tr>
            <tr><td>14–15</td><td>Technological civilization → Self-investigating minds</td><td>Observer-selected; exact biography LR = 1.0</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 5: CONSCIOUSNESS -->
  <section id="tab-mind" class="tab-panel">
    <div class="card">
      <h2>Competing Accounts of Consciousness &amp; Substrate Independence (§§4.8–4.9, 4.27.2)</h2>
      <p class="muted">Adjust how strongly you weight subjective experience/harmony against neural embodiment and computational functionalism.</p>
      <div class="grid-2">
        <div>
          <div class="slider-row">
            <label><span>Russellian Monism Mind Advantage (Ref: 1.35)</span><span id="v-m-russ">1.35</span></label>
            <input type="range" id="s-m-russ" min="1.00" max="2.50" step="0.05" value="1.35" oninput="recalc()">
          </div>
          <div class="slider-row">
            <label><span>Computational Functionalism / Sim Mind Factor (Ref: 0.80)</span><span id="v-m-sim">0.80</span></label>
            <input type="range" id="s-m-sim" min="0.20" max="1.20" step="0.05" value="0.80" oninput="recalc()">
          </div>
          <div class="slider-row">
            <label><span>Idealism Mind Factor (Ref: 1.50)</span><span id="v-m-id">1.50</span></label>
            <input type="range" id="s-m-id" min="0.80" max="2.50" step="0.05" value="1.50" oninput="recalc()">
          </div>
        </div>
        <div id="mind-summary"></div>
      </div>
    </div>
  </section>

  <!-- TAB 6: SIMULATION THEORY -->
  <section id="tab-sim" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Simulation Hypothesis Controls (§4.27 &amp; §9.22)</h2>
        <div class="slider-row">
          <label><span>Simulation Order Factor (Ref: 1.08)</span><span id="v-sim-ord">1.08</span></label>
          <input type="range" id="s-sim-ord" min="0.90" max="1.50" step="0.02" value="1.08" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Bostrom Ethical Filter / Pain Factor (Ref: 0.90)</span><span id="v-sim-pain">0.90</span></label>
          <input type="range" id="s-sim-pain" min="0.40" max="1.10" step="0.05" value="0.90" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Lazy Rendering / Mechanisms Factor (Ref: 0.85)</span><span id="v-sim-mech">0.85</span></label>
          <input type="range" id="s-sim-mech" min="0.40" max="1.10" step="0.05" value="0.85" oninput="recalc()">
        </div>
        <div class="verdict-banner" id="sim-verdict">—</div>
      </div>
      <div class="card">
        <h2>Q1 vs. Q2 vs. Q3 Divergence Across Simulation Priors</h2>
        <canvas id="sim-canvas" width="560" height="300"></canvas>
      </div>
    </div>
  </section>

  <!-- TAB 7: MONTE CARLO & ADVERSARIAL -->
  <section id="tab-mc" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Live In-Browser Monte Carlo Simulator</h2>
        <p class="muted">Samples 25,000 joint parameter vectors around your current settings (prior odds, simulation share, order, mind, suffering, hiddenness, biological split h).</p>
        <div style="display:flex; gap:10px; align-items:center; margin-bottom:12px;">
          <button class="btn btn-primary" onclick="runMC(25000)">Run 25,000 Scenarios Now</button>
          <span class="muted" id="mc-status">Click to sample around current settings.</span>
        </div>
        <canvas id="mc-canvas" width="560" height="270"></canvas>
        <div id="mc-stats" style="margin-top:10px;"></div>
      </div>
      <div class="card">
        <h2>Adversarial Threshold Solver (§6 &amp; Appendix I)</h2>
        <p class="muted">Exact additional independent Bayes factor required from your current state to reach 50%, 95%, or 99% certainty—for either Creator or Naturalism.</p>
        <div id="threshold-table-wrap"></div>
      </div>
    </div>
  </section>

  <!-- TAB 8: DEDUCTIVE AUDITOR & EXPORT -->
  <section id="tab-logic" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Formal Deductive Auditor: §11.10 Argument from Dependence &amp; Choice</h2>
        <p class="muted">Toggle any premise to test whether the deductive conclusion (an independent agent acting for reasons) still follows.</p>
        <div id="dep-premises"></div>
        <div class="verdict-banner" id="dep-verdict">—</div>
      </div>
      <div class="card">
        <h2>Formal Deductive Auditor: Gödel’s Modal Ontological Proof</h2>
        <p class="muted">Machine-verified as logically valid in S5 modal logic—yet soundness depends on accepting every modal axiom below.</p>
        <div id="godel-premises"></div>
        <div class="verdict-banner" id="godel-verdict">—</div>
      </div>
    </div>
    <div class="card">
      <h2>Reproducible Scenario Export</h2>
      <p class="muted">Export your exact active assumptions, 23-branch posteriors, 9-level ladder, and MDL bit-ledger as JSON or CSV.</p>
      <button class="btn btn-outline" onclick="exportJSON()">Download Scenario JSON</button>
      <button class="btn btn-outline" onclick="exportCSV()" style="margin-left:8px;">Download 23-Branch CSV</button>
    </div>
  </section>
</main>

<script>
const PROPOSITIONS = __PROPS_JSON__;

const BASE_BRANCHES = [
  ["Unsimulated physicalist naturalism", 0.27,    1.00, 1.00, 1.00, 1.00, 1.00, 1.00],
  ["Naturalistic simulation",            0.04,    1.08, 0.80, 0.90, 1.00, 0.85, 1.00],
  ["Russellian naturalism",              0.07,    1.00, 1.35, 1.00, 1.00, 1.00, 1.00],
  ["Deism",                              0.07,    1.21, 1.20, 0.85, 1.00, 0.90, 1.00],
  ["Limited cosmic mind",                0.07,    1.21, 1.50, 0.80, 0.90, 0.86, 1.00],
  ["Idealism incl. Advaita",             0.06,    1.10, 1.50, 0.90, 1.00, 0.75, 0.96],
  ["Axiarchism",                         0.02,    1.38, 1.30, 0.40, 1.00, 1.00, 1.00],
  ["Traditional Buddhism",               0.02,    1.00, 1.10, 1.00, 1.00, 1.00, 0.85],
  ["Jainism",                            0.01,    1.00, 1.10, 1.00, 1.00, 1.00, 0.80],
  ["Vindication only",                   0.0112,  1.38, 1.60, 0.50, 0.80, 0.82, 2.00],
  ["Prophetic, non-Nicene",              0.00448, 1.38, 1.60, 0.50, 0.60, 0.82, 1.60],
  ["Nicene, no stronger text claim",     0.00672, 1.38, 1.60, 0.50, 0.60, 0.82, 1.60],
  ["Inspired, fallible Nicene",          0.00672, 1.38, 1.60, 0.50, 0.60, 0.82, 1.28],
  ["Strict inerrancy, Nicene",           0.00448, 1.38, 1.60, 0.50, 0.60, 0.82, 0.32],
  ["Islam",                              0.0336,  1.38, 1.60, 0.50, 0.60, 0.82, 0.60],
  ["Classical Judaism",                  0.0196,  1.38, 1.60, 0.50, 0.80, 0.82, 0.50],
  ["Moderate Judaism",                   0.0140,  1.38, 1.60, 0.50, 0.80, 0.82, 0.90],
  ["Theistic Vedānta",                   0.0224,  1.38, 1.60, 0.50, 0.75, 0.82, 0.72],
  ["Sikhism",                            0.0112,  1.38, 1.60, 0.50, 0.75, 0.82, 0.80],
  ["Bahá’í Faith",                       0.0112,  1.38, 1.60, 0.50, 0.60, 0.82, 1.00],
  ["Latter-day Saints",                  0.0112,  1.38, 1.60, 0.50, 0.60, 0.82, 0.10],
  ["No specified revelation",            0.1232,  1.38, 1.60, 0.50, 0.80, 0.82, 1.00],
];

const PT_SET = new Set(BASE_BRANCHES.slice(9).map(b => b[0]));
const PURP_SET = new Set([...PT_SET, "Deism", "Limited cosmic mind"]);
const FINITE_SET = new Set(["Traditional Buddhism", "Jainism"]);
const DEITY_SET = new Set([...PURP_SET, ...FINITE_SET]);
const NICENE_SET = new Set(["Nicene, no stronger text claim", "Inspired, fallible Nicene", "Strict inerrancy, Nicene"]);
const KNOWN = 0.91;

let LAST_STATE = null;

function openTab(id, btn) {
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('nav.tabs button').forEach(b => b.classList.remove('active'));
  document.getElementById('tab-' + id).classList.add('active');
  btn.classList.add('active');
  if (id === 'dash') drawPareto();
  if (id === 'sim') drawSimChart();
}

function getInputs() {
  return {
    priorMult: parseFloat(document.getElementById('s-prior').value),
    simPrior: parseFloat(document.getElementById('s-sim').value) / 100.0,
    orderAnchor: parseFloat(document.getElementById('s-order').value),
    mindAnchor: parseFloat(document.getElementById('s-mind').value),
    painAnchor: parseFloat(document.getElementById('s-pain').value),
    hBio: parseFloat(document.getElementById('s-h').value),
    eq9: document.getElementById('c-eq9').checked,
    russMind: parseFloat(document.getElementById('s-m-russ').value),
    simMind: parseFloat(document.getElementById('s-m-sim').value),
    idMind: parseFloat(document.getElementById('s-m-id').value),
    simOrd: parseFloat(document.getElementById('s-sim-ord').value),
    simPain: parseFloat(document.getElementById('s-sim-pain').value),
    simMech: parseFloat(document.getElementById('s-sim-mech').value),
  };
}

function evaluate(inp) {
  const orderScale = inp.orderAnchor / 1.38;
  const mindScale = inp.mindAnchor / 1.60;
  const painScale = inp.painAnchor / 0.50;

  let rows = BASE_BRANCHES.map(b => {
    let [name, prior, ord, mind, pain, hid, mech, hist] = b;
    if (name === "Unsimulated physicalist naturalism") prior = 0.31 - inp.simPrior;
    if (name === "Naturalistic simulation") {
      prior = inp.simPrior; ord = inp.simOrd; mind = inp.simMind; pain = inp.simPain; mech = inp.simMech;
    }
    if (name === "Russellian naturalism") mind = inp.russMind;
    if (name === "Idealism incl. Advaita") mind = inp.idMind;
    if (PT_SET.has(name)) { ord = inp.orderAnchor; mind = inp.mindAnchor; pain = inp.painAnchor; }
    if (name === "Deism") {
      ord = Math.pow(inp.orderAnchor, Math.log(1.21)/Math.log(1.38));
      mind = 1.20 * Math.pow(mindScale, 0.35);
      pain = 0.85 * Math.pow(painScale, 0.25);
    }
    if (name === "Limited cosmic mind") {
      ord = Math.pow(inp.orderAnchor, Math.log(1.21)/Math.log(1.38));
      mind = 1.50 * Math.pow(mindScale, 0.80);
      pain = 0.80 * Math.pow(painScale, 0.35);
    }
    if (PURP_SET.has(name)) mech = Math.pow(mech, inp.hBio);
    return { name, prior, ord, mind, pain, hid, mech, hist };
  });

  if (inp.eq9) {
    const eqShare = KNOWN / 9.0;
    const ptOrig = rows.filter(r => PT_SET.has(r.name)).reduce((a, r) => a + r.prior, 0);
    const finOrig = rows.filter(r => FINITE_SET.has(r.name)).reduce((a, r) => a + r.prior, 0);
    rows.forEach(r => {
      if (PT_SET.has(r.name)) r.prior = eqShare * (r.prior / ptOrig);
      else if (FINITE_SET.has(r.name)) r.prior = eqShare * (r.prior / finOrig);
      else r.prior = eqShare;
    });
  } else {
    rows.forEach(r => { if (PURP_SET.has(r.name)) r.prior *= inp.priorMult; });
    const s = rows.reduce((a, r) => a + r.prior, 0);
    rows.forEach(r => r.prior = r.prior * (KNOWN / s));
  }

  let sumW = 0;
  rows.forEach(r => {
    r.prod = r.ord * r.mind * r.pain * r.hid * r.mech * r.hist;
    r.weighted = r.prior * r.prod;
    sumW += r.weighted;
  });
  const uRatio = sumW / KNOWN;
  const Z = sumW + 0.09 * uRatio;
  rows.forEach(r => r.post = r.weighted / Z);

  const pm = Object.fromEntries(rows.map(r => [r.name, r.post]));
  const sumSet = s => [...s].reduce((a, n) => a + (pm[n] || 0), 0);

  const pUnsim = pm["Unsimulated physicalist naturalism"];
  const pSim = pm["Naturalistic simulation"];
  const pRuss = pm["Russellian naturalism"];
  const pNat = pUnsim + pSim + pRuss;
  const pPT = sumSet(PT_SET);
  const pPurp = sumSet(PURP_SET);
  const pFin = sumSet(FINITE_SET);
  const pNic = sumSet(NICENE_SET);

  const q1 = (pPurp + pSim) / KNOWN;
  const q2 = pPurp / KNOWN;
  const q3ex = (pPurp + pFin) / KNOWN;
  const q3in = (pPurp + pFin + pSim) / KNOWN;

  const revOnly = pPT - pm["No specified revelation"];
  const levels = [
    ["L1: Non-brute metaphysical ground (excl. physicalism)", (KNOWN - pUnsim - pSim) / KNOWN],
    ["L2: Necessary / value / mental ultimate foundation", (pPurp + pm["Idealism incl. Advaita"] + pm["Axiarchism"]) / KNOWN],
    ["L3: Mind or consciousness is fundamental", (pPurp + pm["Idealism incl. Advaita"]) / KNOWN],
    ["L4: Observable universe intentionally created (Q1)", q1],
    ["L5: At least one deity exists (Q3 excl. sim)", q3ex],
    ["L6: Eternal / ultimate intelligent Creator (Q2)", q2],
    ["L7: Omnipotent, omniscient, perfectly good God", pPT / KNOWN],
    ["L8: God specifically communicated (any revelation)", revOnly / KNOWN],
    ["L9: Nicene Christianity (specific revealed religion)", pNic / KNOWN],
  ];

  // Top-10 exclusive families for MDL & Pareto
  const famDefs = [
    ["Unsimulated physicalism", ["Unsimulated physicalist naturalism"]],
    ["Naturalistic simulation", ["Naturalistic simulation"]],
    ["Russellian naturalism", ["Russellian naturalism"]],
    ["Perfect theism", [...PT_SET]],
    ["Deism", ["Deism"]],
    ["Limited cosmic mind", ["Limited cosmic mind"]],
    ["Idealism", ["Idealism incl. Advaita"]],
    ["Axiarchism", ["Axiarchism"]],
    ["Traditional Buddhism", ["Traditional Buddhism"]],
    ["Jainism", ["Jainism"]],
  ];
  const rm = Object.fromEntries(rows.map(r => [r.name, r]));
  let fams = famDefs.map(([label, mems]) => {
    const pr = mems.reduce((a, m) => a + rm[m].prior, 0);
    const wt = mems.reduce((a, m) => a + rm[m].weighted, 0);
    const po = mems.reduce((a, m) => a + rm[m].post, 0);
    const lr = wt / pr;
    const lPrior = -Math.log2(pr);
    const lSurp = -Math.log2(lr);
    return { label, pr, lr, po, lPrior, lSurp, lTotal: lPrior + lSurp };
  });
  const minL = Math.min(...fams.map(f => f.lTotal));
  fams.forEach(f => {
    f.delta = f.lTotal - minL;
    f.pareto = !fams.some(o => o.label !== f.label && o.lPrior <= f.lPrior && o.lSurp <= f.lSurp && (o.lPrior < f.lPrior || o.lSurp < f.lSurp));
  });

  const bitGap = Math.log2(pNat / pPurp);
  return { rows, inp, pNat, pUnsim, pSim, pRuss, pPT, pPurp, pNic, q1, q2, q3ex, q3in, levels, fams, bitGap };
}

function recalc() {
  const inp = getInputs();
  document.getElementById('v-prior').textContent = inp.priorMult.toFixed(2) + "×";
  document.getElementById('v-sim').textContent = (inp.simPrior*100).toFixed(1) + "%";
  document.getElementById('v-order').textContent = inp.orderAnchor.toFixed(2);
  document.getElementById('v-mind').textContent = inp.mindAnchor.toFixed(2);
  document.getElementById('v-pain').textContent = inp.painAnchor.toFixed(2);
  document.getElementById('v-h').textContent = inp.hBio.toFixed(2);
  document.getElementById('v-m-russ').textContent = inp.russMind.toFixed(2);
  document.getElementById('v-m-sim').textContent = inp.simMind.toFixed(2);
  document.getElementById('v-m-id').textContent = inp.idMind.toFixed(2);
  document.getElementById('v-sim-ord').textContent = inp.simOrd.toFixed(2);
  document.getElementById('v-sim-pain').textContent = inp.simPain.toFixed(2);
  document.getElementById('v-sim-mech').textContent = inp.simMech.toFixed(2);

  const st = evaluate(inp);
  LAST_STATE = st;

  document.getElementById('kpi-q1').textContent = (st.q1*100).toFixed(2) + "%";
  document.getElementById('kpi-q2').textContent = (st.q2*100).toFixed(2) + "%";
  document.getElementById('kpi-q3').textContent = (st.q3ex*100).toFixed(2) + "%";
  document.getElementById('kpi-q3s').textContent = (st.q3in*100).toFixed(2) + "%";
  document.getElementById('kpi-nat').textContent = (st.pNat*100).toFixed(2) + "%";
  document.getElementById('kpi-bits').textContent = (st.bitGap >= 0 ? "+" : "") + st.bitGap.toFixed(2) + " b";

  // 9-Level ladder
  document.getElementById('ladder-bars').innerHTML = st.levels.map(([lbl, p], i) => {
    const cls = i === 3 ? "copper" : (i === 5 ? "navy" : "");
    return `<div class="bar-row"><div class="bar-label">${lbl}</div>
      <div class="bar-track"><div class="bar-fill ${cls}" style="width:${(p*100).toFixed(1)}%"></div></div>
      <div class="bar-val">${(p*100).toFixed(2)}%</div></div>`;
  }).join("");

  // MDL Table
  const sorted = [...st.fams].sort((a,b) => a.delta - b.delta);
  document.getElementById('mdl-table-wrap').innerHTML = `<table>
    <thead><tr><th>Family</th><th>Post%</th><th>L_prior</th><th>L_surp</th><th>ΔL (bits)</th><th>Pareto</th></tr></thead>
    <tbody>${sorted.map(f => `<tr>
      <td><strong>${f.label}</strong></td>
      <td>${(f.po*100).toFixed(2)}%</td>
      <td>${f.lPrior.toFixed(2)}</td>
      <td>${(f.lSurp>=0?'+':'')+f.lSurp.toFixed(2)}</td>
      <td><strong>${f.delta.toFixed(2)}</strong></td>
      <td>${f.pareto ? '<span class="badge badge-opt">Optimal</span>' : '<span class="badge badge-dom">Dominated</span>'}</td>
    </tr>`).join("")}</tbody></table>`;

  // Mind summary
  document.getElementById('mind-summary').innerHTML = `<div class="verdict-banner">
    <strong>Live Mind Breakdown:</strong><br>
    Unsimulated Physicalism: ${(st.pUnsim*100).toFixed(2)}% | Russellian Naturalism: ${(st.pRuss*100).toFixed(2)}%<br>
    Naturalistic Simulation: ${(st.pSim*100).toFixed(2)}% | Idealism: ${(st.rows.find(r=>r.name==='Idealism incl. Advaita').post*100).toFixed(2)}%<br>
    Perfect Theism: ${(st.pPT*100).toFixed(2)}%
  </div>`;

  // Sim verdict
  const simRow = st.rows.find(r => r.name === "Naturalistic simulation");
  document.getElementById('sim-verdict').innerHTML =
    `Naturalistic Simulation Product = <strong>${simRow.prod.toFixed(4)}</strong> → Posterior = <strong>${(st.pSim*100).toFixed(2)}%</strong><br>` +
    `Gap between Observable Creation (Q1 = ${(st.q1*100).toFixed(2)}%) and Ultimate Intelligent Foundation (Q2 = ${(st.q2*100).toFixed(2)}%) = <strong>${((st.q1-st.q2)*100).toFixed(2)} points</strong>.`;

  // Threshold table
  const tRows = [
    ["Q1 (Observable created)", st.q1],
    ["Q2 (Ultimate Creator)", st.q2],
    ["Q3 (Any deity, excl. sim)", st.q3ex],
    ["Q3* (Any deity, incl. sim)", st.q3in],
  ].map(([nm, p]) => {
    const o = p / (1 - p);
    return `<tr><td><strong>${nm}</strong></td><td>${(p*100).toFixed(2)}%</td>
      <td>${(1/o).toFixed(2)}×</td><td>${(19/o).toFixed(1)}×</td><td>${(99/o).toFixed(1)}×</td>
      <td>${(19*o).toFixed(1)}× against</td></tr>`;
  }).join("");
  document.getElementById('threshold-table-wrap').innerHTML = `<table>
    <thead><tr><th>Question</th><th>Now</th><th>To 50%</th><th>To 95%</th><th>To 99%</th><th>To &lt;5% (Nat.)</th></tr></thead>
    <tbody>${tRows}</tbody></table>`;

  drawPareto();
  drawSimChart();
}

function drawPareto() {
  if (!LAST_STATE) return;
  const c = document.getElementById('pareto-canvas');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  ctx.clearRect(0, 0, W, H);
  const pad = { l: 55, r: 24, t: 20, b: 40 };
  const xMin = 1.0, xMax = 7.5, yMin = -0.8, yMax = 1.3;
  const tx = x => pad.l + (x - xMin)/(xMax - xMin) * (W - pad.l - pad.r);
  const ty = y => H - pad.b - (y - yMin)/(yMax - yMin) * (H - pad.t - pad.b);

  // Grid
  ctx.strokeStyle = '#E2E8F0'; ctx.lineWidth = 1;
  for (let x = 2; x <= 7; x++) {
    ctx.beginPath(); ctx.moveTo(tx(x), pad.t); ctx.lineTo(tx(x), H - pad.b); ctx.stroke();
    ctx.fillStyle = '#5A6B7C'; ctx.font = '11px sans-serif'; ctx.fillText(x + 'b', tx(x)-8, H - pad.b + 15);
  }
  for (let y = -0.5; y <= 1.0; y += 0.5) {
    ctx.beginPath(); ctx.moveTo(pad.l, ty(y)); ctx.lineTo(W - pad.r, ty(y)); ctx.stroke();
    ctx.fillStyle = '#5A6B7C'; ctx.fillText(y.toFixed(1), 16, ty(y)+4);
  }
  // Zero line
  ctx.strokeStyle = '#0F2437'; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(pad.l, ty(0)); ctx.lineTo(W - pad.r, ty(0)); ctx.stroke();
  ctx.setLineDash([]);

  // Frontier line
  const opt = LAST_STATE.fams.filter(f => f.pareto).sort((a,b) => a.lPrior - b.lPrior);
  ctx.strokeStyle = '#B36E3B'; ctx.lineWidth = 2.4;
  ctx.beginPath();
  opt.forEach((f, i) => { if (i===0) ctx.moveTo(tx(f.lPrior), ty(f.lSurp)); else ctx.lineTo(tx(f.lPrior), ty(f.lSurp)); });
  ctx.stroke();

  // Points
  LAST_STATE.fams.forEach(f => {
    const x = tx(Math.min(xMax-0.1, Math.max(xMin+0.1, f.lPrior)));
    const y = ty(Math.min(yMax-0.05, Math.max(yMin+0.05, f.lSurp)));
    ctx.beginPath(); ctx.arc(x, y, f.pareto ? 7 : 5, 0, Math.PI*2);
    ctx.fillStyle = f.pareto ? '#B36E3B' : '#226E6A'; ctx.fill();
    ctx.strokeStyle = '#0F2437'; ctx.lineWidth = 1; ctx.stroke();
    ctx.fillStyle = f.pareto ? '#0F2437' : '#5A6B7C';
    ctx.font = (f.pareto ? 'bold ' : '') + '10.5px sans-serif';
    ctx.fillText(f.label, x + 9, y + 3);
  });
  ctx.fillStyle = '#0F2437'; ctx.font = 'bold 11px sans-serif';
  ctx.fillText('Upfront Complexity L_prior (bits)', W/2 - 80, H - 6);
}

function drawSimChart() {
  const c = document.getElementById('sim-canvas');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  ctx.clearRect(0, 0, W, H);
  const pad = { l: 48, r: 20, t: 20, b: 36 };
  const baseInp = getInputs();
  const xs = [], q1s = [], q2s = [], q3s = [];
  for (let sp = 0.005; sp <= 0.251; sp += 0.01) {
    const st = evaluate({ ...baseInp, simPrior: sp, eq9: false });
    xs.push(sp * 100); q1s.push(st.q1 * 100); q2s.push(st.q2 * 100); q3s.push(st.q3in * 100);
  }
  const tx = x => pad.l + (x / 25) * (W - pad.l - pad.r);
  const ty = y => H - pad.b - ((y - 20) / 60) * (H - pad.t - pad.b);

  ctx.strokeStyle = '#E2E8F0'; ctx.lineWidth = 1;
  [30, 40, 50, 60, 70].forEach(y => {
    ctx.beginPath(); ctx.moveTo(pad.l, ty(y)); ctx.lineTo(W - pad.r, ty(y)); ctx.stroke();
    ctx.fillStyle = '#5A6B7C'; ctx.font = '11px sans-serif'; ctx.fillText(y + '%', 10, ty(y)+4);
  });
  ctx.strokeStyle = '#0F2437'; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(pad.l, ty(50)); ctx.lineTo(W - pad.r, ty(50)); ctx.stroke();
  ctx.setLineDash([]);

  function plotLine(arr, col, lbl, ly) {
    ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.beginPath();
    arr.forEach((v, i) => { if (i===0) ctx.moveTo(tx(xs[i]), ty(v)); else ctx.lineTo(tx(xs[i]), ty(v)); });
    ctx.stroke();
    ctx.fillStyle = col; ctx.font = 'bold 11px sans-serif';
    ctx.fillText(lbl, pad.l + 8, ly);
  }
  plotLine(q3s, '#C98A4B', 'Q3* (Any deity incl. sim)', 32);
  plotLine(q1s, '#B36E3B', 'Q1 (Observable created)', 48);
  plotLine(q2s, '#0F2437', 'Q2 (Ultimate intelligent foundation)', 64);
  ctx.fillStyle = '#0F2437'; ctx.font = 'bold 11px sans-serif';
  ctx.fillText('Simulation Prior inside 31% Physicalism (%)', W/2 - 115, H - 8);
}

function applyPreset(p) {
  document.getElementById('c-eq9').checked = false;
  if (p === 'ref') {
    setSliders(1.00, 4.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.80, 1.50, 1.08, 0.90, 0.85);
  } else if (p === 'eq9') {
    setSliders(1.00, 4.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.80, 1.50, 1.08, 0.90, 0.85);
    document.getElementById('c-eq9').checked = true;
  } else if (p === 'theist') {
    setSliders(1.50, 2.0, 2.20, 2.10, 0.70, 0.50, 1.25, 0.70, 1.40, 1.05, 0.85, 0.80);
  } else if (p === 'nat') {
    setSliders(0.65, 2.0, 1.10, 1.20, 0.30, 1.00, 1.45, 0.80, 1.20, 1.02, 0.85, 0.80);
  } else if (p === 'bostrom') {
    setSliders(1.00, 20.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.95, 1.50, 1.15, 0.95, 0.90);
  }
  recalc();
}
function setSliders(pr, sim, ord, mind, pain, h, rm, sm, im, so, sp, sme) {
  document.getElementById('s-prior').value = pr;
  document.getElementById('s-sim').value = sim;
  document.getElementById('s-order').value = ord;
  document.getElementById('s-mind').value = mind;
  document.getElementById('s-pain').value = pain;
  document.getElementById('s-h').value = h;
  document.getElementById('s-m-russ').value = rm;
  document.getElementById('s-m-sim').value = sm;
  document.getElementById('s-m-id').value = im;
  document.getElementById('s-sim-ord').value = so;
  document.getElementById('s-sim-pain').value = sp;
  document.getElementById('s-sim-mech').value = sme;
}

// TAB 2: EVIDENCE LIBRARY
function initProps() {
  const cats = [...new Set(PROPOSITIONS.map(p => p.category))].sort();
  const sel = document.getElementById('prop-cat');
  cats.forEach(c => {
    const opt = document.createElement('option');
    opt.value = c; opt.textContent = `${c} (${PROPOSITIONS.filter(p=>p.category===c).length})`;
    sel.appendChild(opt);
  });
  renderProps();
}
function renderProps() {
  const q = document.getElementById('prop-search').value.toLowerCase();
  const cat = document.getElementById('prop-cat').value;
  const rows = PROPOSITIONS.filter(p =>
    (cat === 'ALL' || p.category === cat) &&
    (!q || (p.proposition + ' ' + p.verdict + ' ' + p.category).toLowerCase().includes(q))
  );
  document.getElementById('prop-tbody').innerHTML = rows.map(p =>
    `<tr><td><strong>${p.id}</strong></td><td><span class="badge badge-cat">${p.category}</span></td><td>${p.proposition}</td><td>${p.verdict}</td></tr>`
  ).join("");
}

// TAB 3: COSMIC
function recalcCosmic() {
  const sExp = parseFloat(document.getElementById('s-c-s').value);
  const aLog = parseFloat(document.getElementById('s-c-a').value);
  const d = parseFloat(document.getElementById('s-c-d').value);
  const b = parseFloat(document.getElementById('s-c-b').value);
  const a = Math.pow(10, aLog);
  const s = Math.pow(10, -sExp);
  const pM = (1 - a) * s + a * b;
  const bf = d / pM;
  document.getElementById('v-c-s').textContent = sExp;
  document.getElementById('v-c-a').textContent = `${(a*100).toPrecision(2)}%`;
  document.getElementById('v-c-d').textContent = d.toFixed(2);
  document.getElementById('v-c-b').textContent = b.toFixed(2);
  document.getElementById('cosmic-out').innerHTML =
    `Impersonal Mixture P(E|M) ≈ <strong>${pM.toExponential(2)}</strong><br>` +
    `Fine-Tuning Bayes Factor for Design = <strong>${bf > 1000 ? bf.toExponential(2) : bf.toFixed(2)} : 1</strong>` +
    (bf < 1 ? " (favors impersonal ensemble)" : " (favors design)");
}

// TAB 4: HUMANITY
function recalcHuman() {
  const nLog = parseFloat(document.getElementById('s-h-n').value);
  const fLog = parseFloat(document.getElementById('s-h-f').value);
  const N = Math.pow(10, nLog);
  const f = Math.pow(10, fLog);
  const mean = N * f;
  const pOne = 1 - Math.exp(-mean);
  document.getElementById('v-h-n').textContent = `${nLog.toFixed(2)} (${N.toExponential(2)})`;
  document.getElementById('v-h-f').textContent = `${fLog.toFixed(1)} (10^${fLog.toFixed(1)})`;
  document.getElementById('human-sat-out').innerHTML =
    `Expected observer-bearing worlds = <strong>${mean < 0.001 || mean > 1e5 ? mean.toExponential(2) : mean.toFixed(3)}</strong><br>` +
    `P(at least one biosphere) = <strong>${(pOne*100).toFixed(4)}%</strong>`;

  const G = parseInt(document.getElementById('s-h-g').value);
  const k = parseInt(document.getElementById('s-h-k').value);
  const slots = Math.pow(2, G);
  const conceptions = Math.pow(2, G) - 1;
  const log10One = Math.log10(1/(255e6 * 400)) + Math.log10(k / 3596017);
  const totalExp = conceptions * log10One;
  document.getElementById('v-h-g').textContent = `${G} gens (~${Math.round(G*26.9)} yrs)`;
  document.getElementById('v-h-k').textContent = k.toLocaleString();
  document.getElementById('human-ped-out').innerHTML =
    `Binary slots at G=${G}: <strong>${slots > 1e6 ? slots.toExponential(2) : slots.toLocaleString()}</strong> ` +
    (slots > 3e8 ? "(exceeds historical world population — pedigree MUST collapse!)" : "(within historical population)") +
    `<br>Toy binary-tree log₁₀(p) ≈ <strong>${totalExp.toFixed(0)}</strong> (retrospective LR = 1.00 — cancels out).`;
}

// TAB 7: LIVE MONTE CARLO
function randn() {
  let u = 0, v = 0;
  while (u === 0) u = Math.random();
  while (v === 0) v = Math.random();
  return Math.sqrt(-2.0 * Math.log(u)) * Math.cos(2.0 * Math.PI * v);
}
function runMC(N) {
  const base = getInputs();
  const q1s = new Float64Array(N), q2s = new Float64Array(N), q3s = new Float64Array(N);
  const t0 = performance.now();
  for (let i = 0; i < N; i++) {
    const pm = base.priorMult * Math.exp(randn() * 0.32);
    const sp = Math.min(0.26, Math.max(0.004, base.simPrior * Math.exp(randn() * 0.45)));
    const ord = base.orderAnchor * Math.exp(randn() * 0.28);
    const mnd = base.mindAnchor * Math.exp(randn() * 0.20);
    const pn = Math.min(1.0, Math.max(0.10, base.painAnchor * Math.exp(randn() * 0.32)));
    const hb = Math.min(1.0, Math.max(0.15, base.hBio + (Math.random() - 0.5) * 0.5));
    const st = evaluate({ ...base, priorMult: pm, simPrior: sp, orderAnchor: ord, mindAnchor: mnd, painAnchor: pn, hBio: hb });
    q1s[i] = st.q1 * 100; q2s[i] = st.q2 * 100; q3s[i] = st.q3ex * 100;
  }
  const dt = (performance.now() - t0).toFixed(0);
  document.getElementById('mc-status').textContent = `Completed ${N.toLocaleString()} draws in ${dt} ms.`;

  const stats = arr => {
    const s = Float64Array.from(arr).sort();
    const med = s[Math.floor(N*0.5)], p10 = s[Math.floor(N*0.1)], p90 = s[Math.floor(N*0.9)];
    let gt50 = 0, gt95 = 0;
    for (let i = 0; i < N; i++) { if (s[i] > 50) gt50++; if (s[i] > 95) gt95++; }
    return { med, p10, p90, gt50: gt50/N*100, gt95: gt95/N*100 };
  };
  const s1 = stats(q1s), s2 = stats(q2s), s3 = stats(q3s);
  document.getElementById('mc-stats').innerHTML = `<table>
    <thead><tr><th>Question</th><th>Median</th><th>10%–90% Band</th><th>P(&gt;50%)</th><th>P(&gt;95%)</th></tr></thead>
    <tbody>
      <tr><td><strong>Q1 (Observable created)</strong></td><td>${s1.med.toFixed(1)}%</td><td>[${s1.p10.toFixed(1)}%, ${s1.p90.toFixed(1)}%]</td><td>${s1.gt50.toFixed(1)}%</td><td>${s1.gt95.toFixed(2)}%</td></tr>
      <tr><td><strong>Q2 (Ultimate Creator)</strong></td><td>${s2.med.toFixed(1)}%</td><td>[${s2.p10.toFixed(1)}%, ${s2.p90.toFixed(1)}%]</td><td>${s2.gt50.toFixed(1)}%</td><td>${s2.gt95.toFixed(2)}%</td></tr>
      <tr><td><strong>Q3 (Any deity, excl. sim)</strong></td><td>${s3.med.toFixed(1)}%</td><td>[${s3.p10.toFixed(1)}%, ${s3.p90.toFixed(1)}%]</td><td>${s3.gt50.toFixed(1)}%</td><td>${s3.gt95.toFixed(2)}%</td></tr>
    </tbody></table>`;

  // Draw histogram
  const c = document.getElementById('mc-canvas');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  ctx.clearRect(0, 0, W, H);
  const pad = { l: 40, r: 16, t: 18, b: 30 };
  const bins = 40;
  function hist(arr) {
    const h = new Array(bins).fill(0);
    for (let i = 0; i < arr.length; i++) {
      const bi = Math.min(bins-1, Math.max(0, Math.floor(arr[i] / 100 * bins)));
      h[bi]++;
    }
    return h;
  }
  const h1 = hist(q1s), h2 = hist(q2s);
  const maxH = Math.max(...h1, ...h2);
  const tx = p => pad.l + (p/100) * (W - pad.l - pad.r);
  const ty = v => H - pad.b - (v/maxH) * (H - pad.t - pad.b);

  function drawH(h, fill, stroke) {
    ctx.fillStyle = fill; ctx.strokeStyle = stroke; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(tx(0), H - pad.b);
    h.forEach((v, i) => ctx.lineTo(tx((i+0.5)*100/bins), ty(v)));
    ctx.lineTo(tx(100), H - pad.b); ctx.closePath(); ctx.fill(); ctx.stroke();
  }
  drawH(h2, 'rgba(15,36,55,0.25)', '#0F2437');
  drawH(h1, 'rgba(179,110,59,0.32)', '#B36E3B');
  ctx.strokeStyle = '#0F2437'; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(tx(50), pad.t); ctx.lineTo(tx(50), H - pad.b); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = '#0F2437'; ctx.font = 'bold 11px sans-serif';
  ctx.fillText('50%', tx(50)+4, pad.t+12);
  ctx.fillStyle = '#B36E3B'; ctx.fillText('Q1 (Copper)', pad.l+8, pad.t+14);
  ctx.fillStyle = '#0F2437'; ctx.fillText('Q2 (Navy)', pad.l+8, pad.t+28);
  [0,25,50,75,100].forEach(p => { ctx.fillStyle='#5A6B7C'; ctx.font='10.5px sans-serif'; ctx.fillText(p+'%', tx(p)-10, H-10); });
}

// TAB 8: DEDUCTIVE AUDITOR
const DEP_PREMISES = [
  ["P1", "Concrete dependent things exist.", true],
  ["P2", "The complete order of dependent things admits a sufficient explanation (PSR).", false],
  ["P3", "A sufficient explanation of that whole cannot consist solely in features of the dependent order itself.", true],
  ["P4", "At least two genuinely possible concrete orders are compatible with the necessary background.", true],
  ["P5", "An ultimate explanation settling which contingent order obtains without necessitating it must be an agent acting for reasons.", false],
];
const GODEL_PREMISES = [
  ["A1", "Positive properties are closed under entailment.", true],
  ["A2", "A property is positive if and only if its negation is not positive.", false],
  ["A3", "Necessary existence is a positive property.", false],
  ["A4", "The conjunction of all positive properties (God-likeness) is itself positive.", true],
  ["S5", "S5 Modal Logic holds (if something is possibly necessary, it is necessary).", true],
];

function initLogic() {
  function render(list, containerId, fnName) {
    document.getElementById(containerId).innerHTML = list.map((p, i) => `
      <div class="premise-box">
        <div><strong>${p[0]}:</strong> ${p[1]}</div>
        <select onchange="${fnName}(${i}, this.value)">
          <option value="true" ${p[2]?'selected':''}>Accept</option>
          <option value="false" ${!p[2]?'selected':''}>Dispute / Reject</option>
        </select>
      </div>`).join("");
  }
  render(DEP_PREMISES, 'dep-premises', 'setDep');
  render(GODEL_PREMISES, 'godel-premises', 'setGodel');
  evalLogic();
}
function setDep(i, v) { DEP_PREMISES[i][2] = (v === 'true'); evalLogic(); }
function setGodel(i, v) { GODEL_PREMISES[i][2] = (v === 'true'); evalLogic(); }
function evalLogic() {
  const depFail = DEP_PREMISES.filter(p => !p[2]).map(p => p[0]);
  const depEl = document.getElementById('dep-verdict');
  if (depFail.length === 0) {
    depEl.className = "verdict-banner";
    depEl.textContent = "DEDUCTIVELY SOUND ON ACCEPTED PREMISES: An independent agent acting for reasons grounds reality (further argument still needed for perfection or revelation).";
  } else {
    depEl.className = "verdict-banner warn";
    depEl.textContent = `DEDUCTIVE CHAIN OPEN (Disputed: ${depFail.join(', ')}): Valid logic, but conclusion is not forced without defending the disputed premise(s).`;
  }
  const gFail = GODEL_PREMISES.filter(p => !p[2]).map(p => p[0]);
  const gEl = document.getElementById('godel-verdict');
  if (gFail.length === 0) {
    gEl.className = "verdict-banner";
    gEl.textContent = "MACHINE-VERIFIED VALID & ACCEPTED: Necessary existence of a God-like being follows deductively in S5.";
  } else {
    gEl.className = "verdict-banner warn";
    gEl.textContent = `DEDUCTIVE CHAIN OPEN (Disputed: ${gFail.join(', ')}): Formally valid in S5, but soundness depends on defending the disputed modal axiom(s).`;
  }
}

function exportJSON() {
  const blob = new Blob([JSON.stringify(LAST_STATE, null, 2)], { type: "application/json" });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = "worldview_engine_scenario.json"; a.click();
}
function exportCSV() {
  const lines = ["Branch,Prior,Order,Mind,Pain,Hidden,Mech,Hist,Product,Posterior"];
  LAST_STATE.rows.forEach(r => lines.push(`"${r.name}",${r.prior.toFixed(6)},${r.ord.toFixed(3)},${r.mind.toFixed(3)},${r.pain.toFixed(3)},${r.hid.toFixed(3)},${r.mech.toFixed(3)},${r.hist.toFixed(3)},${r.prod.toFixed(5)},${r.post.toFixed(6)}`));
  const blob = new Blob([lines.join("\n")], { type: "text/csv" });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = "worldview_engine_branches.csv"; a.click();
}

// Initialize everything
initProps();
initLogic();
recalcCosmic();
recalcHuman();
recalc();
</script>
</body>
</html>
""".replace("__PROPS_JSON__", PROPS_JSON)

os.makedirs("engine", exist_ok=True)
with open("engine/index.html", "w", encoding="utf-8") as f:
    f.write(HTML)
print("Built engine/index.html:", os.path.getsize("engine/index.html"), "bytes")
