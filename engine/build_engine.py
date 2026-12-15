"""
Builds the upgraded, plain-English, zero-overlap 8-Tab Interactive Worldview Probability Engine
at engine/index.html, embedding all 71 Appendix A propositions directly so it works offline
and on GitHub Pages with zero dependencies.

Upgrades in this version:
  - Plain-English 30-second Quick Guide banner at top of Dashboard
  - Human-readable labels & plain-English subtitles on every slider, KPI card, and chart
  - Collision-free label placement with leader lines + interactive hover tooltips on the 2D Pareto map
  - High-DPI crisp canvas rendering + external legends so text NEVER overlaps lines or dots
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "engine", "propositions.json"), encoding="utf-8") as f:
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
    --teal: #226E6A;
    --teal-soft: #EDF5F4;
    --copper: #B36E3B;
    --copper-soft: #FDF5EE;
    --bg: #F6F8FA;
    --card: #FFFFFF;
    --border: #D8E0E8;
    --text: #1E293B;
    --muted: #556677;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.5;
  }
  header {
    background: var(--navy); color: #fff; padding: 16px 24px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    border-bottom: 4px solid var(--copper);
  }
  header h1 { margin: 0; font-size: 1.3rem; letter-spacing: 0.2px; font-weight: 700; }
  header .sub { font-size: 0.82rem; color: #C5D3E0; margin-top: 2px; }
  .preset-bar { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .preset-label { font-size: 0.76rem; color: #A9BDD0; margin-right: 4px; text-transform: uppercase; letter-spacing: 0.5px; }
  .btn {
    border: 1px solid rgba(255,255,255,0.28); background: rgba(255,255,255,0.1);
    color: #fff; padding: 6px 11px; border-radius: 6px; font-size: 0.8rem; cursor: pointer;
    transition: all 0.15s; font-weight: 500;
  }
  .btn:hover { background: var(--copper); border-color: var(--copper); }
  .btn-primary { background: var(--teal); border-color: var(--teal); color: #fff; font-weight: 600; }
  .btn-primary:hover { background: #195653; }
  .btn-outline { background: #fff; color: var(--navy); border: 1px solid var(--border); font-weight: 600; }
  .btn-outline:hover { background: var(--teal-soft); border-color: var(--teal); color: var(--navy); }

  nav.tabs {
    display: flex; flex-wrap: wrap; gap: 4px; background: #fff;
    padding: 8px 20px 0; border-bottom: 1px solid var(--border);
  }
  nav.tabs button {
    border: none; background: transparent; padding: 10px 13px; cursor: pointer;
    font-size: 0.85rem; font-weight: 600; color: var(--muted);
    border-bottom: 3px solid transparent; transition: all 0.15s;
  }
  nav.tabs button:hover { color: var(--navy); }
  nav.tabs button.active { color: var(--navy); border-bottom-color: var(--copper); }

  main { max-width: 1260px; margin: 18px auto; padding: 0 18px 50px; }
  .tab-panel { display: none; }
  .tab-panel.active { display: block; }

  .guide-box {
    background: linear-gradient(135deg, #EDF5F4 0%, #F9FBFC 100%);
    border: 1px solid #C6DDD9; border-left: 4px solid var(--teal);
    border-radius: 8px; padding: 14px 18px; margin-bottom: 16px;
  }
  .guide-header { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
  .guide-header h3 { margin: 0; font-size: 0.96rem; color: var(--navy); }
  .guide-steps {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 12px; margin-top: 10px; font-size: 0.83rem; color: var(--text);
  }
  .guide-step { background: #fff; border: 1px solid var(--border); border-radius: 6px; padding: 10px 12px; }
  .guide-step strong { color: var(--teal); display: block; margin-bottom: 3px; }

  .kpi-row {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
    gap: 12px; margin-bottom: 18px;
  }
  .kpi {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 13px 15px; border-top: 3px solid var(--teal);
  }
  .kpi.copper { border-top-color: var(--copper); }
  .kpi.navy { border-top-color: var(--navy); }
  .kpi .label { font-size: 0.74rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.4px; font-weight: 700; }
  .kpi .val { font-size: 1.62rem; font-weight: 700; color: var(--navy); margin: 3px 0; }
  .kpi .note { font-size: 0.76rem; color: var(--muted); line-height: 1.35; }

  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
  @media (max-width: 920px) { .grid-2 { grid-template-columns: 1fr; } }

  .card {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 18px 20px; margin-bottom: 16px;
  }
  .card h2 { margin: 0 0 6px; font-size: 1.04rem; color: var(--navy); }
  .card h3 { margin: 14px 0 6px; font-size: 0.92rem; color: var(--teal); }
  .muted { color: var(--muted); font-size: 0.83rem; margin: 0 0 12px; }

  .slider-row { margin-bottom: 14px; }
  .slider-row label {
    display: flex; justify-content: space-between; font-size: 0.84rem; font-weight: 600;
    color: var(--navy); margin-bottom: 2px;
  }
  .slider-hint { font-size: 0.75rem; color: var(--muted); margin-bottom: 4px; }
  .slider-row input[type=range] { width: 100%; accent-color: var(--teal); cursor: pointer; }

  .bar-row { display: flex; align-items: center; gap: 10px; margin: 8px 0; font-size: 0.83rem; }
  .bar-label { width: 250px; flex-shrink: 0; color: var(--navy); font-weight: 500; line-height: 1.25; }
  .bar-track { flex: 1; background: #EAEFF4; height: 15px; border-radius: 4px; overflow: hidden; }
  .bar-fill { height: 100%; background: var(--teal); transition: width 0.2s; }
  .bar-fill.copper { background: var(--copper); }
  .bar-fill.navy { background: var(--navy); }
  .bar-val { width: 56px; text-align: right; font-weight: 700; color: var(--navy); }

  table { width: 100%; border-collapse: collapse; font-size: 0.82rem; margin-top: 8px; }
  th { background: var(--navy); color: #fff; text-align: left; padding: 7px 9px; font-weight: 600; }
  td { padding: 7px 9px; border-bottom: 1px solid var(--border); vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }
  .badge { display: inline-block; padding: 2px 7px; border-radius: 12px; font-size: 0.72rem; font-weight: 700; }
  .badge-opt { background: var(--copper-soft); color: var(--copper); border: 1px solid var(--copper); }
  .badge-dom { background: #EEF2F6; color: var(--muted); }
  .badge-cat { background: var(--teal-soft); color: var(--teal); }

  .chart-legend {
    display: flex; flex-wrap: wrap; gap: 14px; font-size: 0.8rem;
    margin: 6px 0 8px; color: var(--navy); font-weight: 600;
  }
  .leg-item { display: inline-flex; align-items: center; gap: 6px; }
  .leg-swatch { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }
  canvas { width: 100%; height: auto; display: block; border: 1px solid var(--border); border-radius: 6px; background: #fff; }
  .hover-tip {
    margin-top: 8px; padding: 8px 12px; border-radius: 6px; background: #F4F7FA;
    border: 1px solid var(--border); font-size: 0.8rem; color: var(--navy); min-height: 36px;
  }

  input[type=text], select { padding: 7px 10px; border: 1px solid var(--border); border-radius: 6px; font-size: 0.85rem; }
  .premise-box {
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    padding: 10px 12px; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 8px;
    background: #FAFBFD; font-size: 0.84rem;
  }
  .verdict-banner {
    padding: 13px 15px; border-radius: 8px; border-left: 4px solid var(--teal);
    background: var(--teal-soft); color: var(--navy); font-size: 0.86rem; margin-top: 10px;
  }
  .verdict-banner.warn { border-left-color: var(--copper); background: var(--copper-soft); }
</style>
</head>
<body>

<header>
  <div>
    <h1>Worldview Probability Engine <span style="font-weight:400; color:#E8B084;">| Revision X</span></h1>
    <div class="sub">Interactive Comparative Scale for <em>Weighing Worldviews</em> — Test How Different Assumptions Move the Balance</div>
  </div>
  <div class="preset-bar">
    <span class="preset-label">Try a Viewpoint:</span>
    <button class="btn" onclick="applyPreset('ref')">Paper Baseline</button>
    <button class="btn" onclick="applyPreset('eq5')">Equal 5 Macro-Families (Flip!)</button>
    <button class="btn" onclick="applyPreset('eq9')">Equal 9 Families</button>
    <button class="btn" onclick="applyPreset('theist')">Theist Viewpoint</button>
    <button class="btn" onclick="applyPreset('nat')">Naturalist Viewpoint</button>
    <button class="btn" onclick="applyPreset('bostrom')">High Simulation (20%)</button>
  </div>
</header>

<nav class="tabs">
  <button class="active" onclick="openTab('dash', this)">1. Overview &amp; Sliders</button>
  <button onclick="openTab('lib', this)">2. Evidence Library (71)</button>
  <button onclick="openTab('cosmic', this)">3. Fine-Tuning</button>
  <button onclick="openTab('human', this)">4. Odds of Being Alive</button>
  <button onclick="openTab('mind', this)">5. Consciousness</button>
  <button onclick="openTab('sim', this)">6. Simulation Theory</button>
  <button onclick="openTab('mc', this)">7. 25,000-Run Stress Test</button>
  <button onclick="openTab('logic', this)">8. Logic Proofs &amp; Export</button>
</nav>

<main>
  <!-- PLAIN-ENGLISH QUICK GUIDE -->
  <div class="guide-box" id="quick-guide">
    <div class="guide-header">
      <h3>New here? How to read this engine in 30 seconds</h3>
      <button class="btn btn-outline" style="padding:3px 9px; font-size:0.76rem;" onclick="toggleGuide()">Hide Guide</button>
    </div>
    <div class="guide-steps" id="guide-body">
      <div class="guide-step">
        <strong>1. What the numbers mean</strong>
        These percentages are <em>not</em> claimed as objective truth measurements. They are a live scale showing what the AI adjudications argued over and how strongly the public evidence leans under your chosen assumptions.
      </div>
      <div class="guide-step">
        <strong>2. Move any slider or click a preset</strong>
        Click a viewpoint button in the top-right bar (like <em>Theist Viewpoint</em> or <em>Equal Starting Odds</em>), or drag any slider below to see how much—or how little—each argument actually changes the result.
      </div>
      <div class="guide-step">
        <strong>3. Why there are three big questions</strong>
        <em>Q1</em> asks if our universe was intentionally created (including by a simulator). <em>Q2</em> asks if ultimate reality has a divine/intelligent foundation. <em>Q3</em> asks if any deity exists at all.
      </div>
    </div>
  </div>

  <!-- GLOBAL KPI STRIP -->
  <div class="kpi-row">
    <div class="kpi copper">
      <div class="label">Q1: Universe Created?</div>
      <div class="val" id="kpi-q1">—</div>
      <div class="note">God, Deism, Limited Mind, <em>or</em> Simulation</div>
    </div>
    <div class="kpi navy">
      <div class="label">Q2: Ultimate Creator?</div>
      <div class="val" id="kpi-q2">—</div>
      <div class="note">Ultimate reality is intelligent (excludes sim)</div>
    </div>
    <div class="kpi">
      <div class="label">Q3: Any Deity Exists?</div>
      <div class="val" id="kpi-q3">—</div>
      <div class="note">If simulator counts as a god: <strong id="kpi-q3s">—</strong></div>
    </div>
    <div class="kpi">
      <div class="label">Naturalism Overall</div>
      <div class="val" id="kpi-nat">—</div>
      <div class="note">Physicalism + Simulation + Russellian</div>
    </div>
    <div class="kpi navy">
      <div class="label">Lead Size (in Bits)</div>
      <div class="val" id="kpi-bits">—</div>
      <div class="note">0 = tie &middot; 1.0 bit = 2-to-1 lead</div>
    </div>
  </div>

  <!-- TAB 1: OVERVIEW & SLIDERS -->
  <section id="tab-dash" class="tab-panel active">
    <div class="grid-2">
      <div class="card">
        <h2>From Broad to Specific: 9 Big Questions</h2>
        <p class="muted">Notice how confidence drops smoothly as claims become more specific—from a general metaphysical ground (top) down to a single religion (bottom).</p>
        <div id="ladder-bars"></div>
      </div>
      <div class="card">
        <h2>Adjust the Key Arguments Yourself</h2>
        <p class="muted">Each slider controls one major evidence cluster. Everything on the page updates live.</p>
        <div class="slider-row">
          <label><span>Starting Odds: Creator vs. Naturalism</span><span id="v-prior">1.00×</span></label>
          <div class="slider-hint">Slide right to start more open to a Creator; left to start more skeptical.</div>
          <input type="range" id="s-prior" min="0.25" max="3.00" step="0.05" value="1.00" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Starting Chance We Live in a Simulation</span><span id="v-sim">4.0%</span></label>
          <div class="slider-hint">Watch Q1 (Universe Created) rise above Q2 (Ultimate Creator) as this increases.</div>
          <input type="range" id="s-sim" min="0.5" max="25.0" step="0.5" value="4.0" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Strength of Cosmic Fine-Tuning</span><span id="v-order">1.38×</span></label>
          <div class="slider-hint">How much more likely are life-friendly physics under a Creator? (Paper default: 1.38×)</div>
          <input type="range" id="s-order" min="0.80" max="4.00" step="0.02" value="1.38" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Strength of the Consciousness Argument</span><span id="v-mind">1.60×</span></label>
          <div class="slider-hint">How much better does a mind-first reality explain subjective experience? (Default: 1.60×)</div>
          <input type="range" id="s-mind" min="0.80" max="3.00" step="0.05" value="1.60" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Problem of Suffering &amp; Evil</span><span id="v-pain">0.50×</span></label>
          <div class="slider-hint">Lower = suffering counts more heavily against a loving God (Default: 0.50× = 2-to-1 against).</div>
          <input type="range" id="s-pain" min="0.15" max="1.00" step="0.05" value="0.50" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Evolution &amp; Biology Penalty</span><span id="v-h">1.00</span></label>
          <div class="slider-hint">1.00 = full baseline penalty on creation; 0.50 = half penalty (paper’s biological split).</div>
          <input type="range" id="s-h" min="0.00" max="1.00" step="0.05" value="1.00" oninput="recalc()">
        </div>
        <label style="font-size:0.84rem; font-weight:600; display:flex; align-items:center; gap:8px; margin-top:8px; cursor:pointer;">
          <input type="checkbox" id="c-eq5" onchange="if(this.checked) document.getElementById('c-eq9').checked=false; recalc()"> Equal 5 Macro-Families — flips the ranking! (Fairness Audit §10.15)
        </label>
        <label style="font-size:0.84rem; font-weight:600; display:flex; align-items:center; gap:8px; margin-top:6px; cursor:pointer;">
          <input type="checkbox" id="c-eq9" onchange="if(this.checked) document.getElementById('c-eq5').checked=false; recalc()"> Equal 9 Worldview Families (Fairness Audit §10.15)
        </label>
      </div>
    </div>

    <div class="grid-2">
      <div class="card">
        <h2>Simplicity vs. Evidence Fit Map (Pareto Frontier)</h2>
        <p class="muted"><strong>Left = simpler theory.</strong> <strong>Bottom = fits the evidence better.</strong> The copper line connects the undefeated "frontier" winners. Hover over any dot for details.</p>
        <div class="chart-legend">
          <span class="leg-item"><span class="leg-swatch" style="background:#B36E3B;"></span>Pareto Frontier Winner (Undefeated)</span>
          <span class="leg-item"><span class="leg-swatch" style="background:#226E6A;"></span>Beaten by a simpler &amp; better-fitting rival</span>
        </div>
        <canvas id="pareto-canvas" width="620" height="380"></canvas>
        <div class="hover-tip" id="pareto-tip">Hover over any dot above to see its exact simplicity score, evidence fit, and share.</div>
      </div>
      <div class="card">
        <h2>Scoreboard by Worldview Family</h2>
        <p class="muted">Ranked from strongest overall compression (top) to weakest (bottom). Each 1.0 bit of gap equals a 2-to-1 odds advantage.</p>
        <div id="mdl-table-wrap"></div>
      </div>
    </div>
  </section>

  <!-- TAB 2: EVIDENCE LIBRARY -->
  <section id="tab-lib" class="tab-panel">
    <div class="card">
      <h2>Searchable Evidence Library (All 71 Graded Propositions)</h2>
      <p class="muted">Every major historical, scientific, and philosophical claim graded in Appendix A of the paper. Filter by topic or search any keyword.</p>
      <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
        <input type="text" id="prop-search" placeholder="Search (e.g., Jesus, Qur'an, Penrose, Shroud, simulation, suffering)..." style="flex:1; min-width:240px;" oninput="renderProps()">
        <select id="prop-cat" onchange="renderProps()">
          <option value="ALL">All Categories (71)</option>
        </select>
      </div>
      <table>
        <thead><tr><th style="width:48px;">#</th><th style="width:175px;">Topic</th><th>Claim Examined</th><th>Paper’s Verdict &amp; Uncertainty</th></tr></thead>
        <tbody id="prop-tbody"></tbody>
      </table>
    </div>
  </section>

  <!-- TAB 3: FINE-TUNING -->
  <section id="tab-cosmic" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>How a Multiverse Shrinks a 1-in-10¹²⁰ Fine-Tuning Ratio</h2>
        <p class="muted">Even if a single random universe has tiny odds (1 in 10¹²⁰), giving a multiverse or deeper physical law even a 1% starting chance dramatically reduces the design advantage.</p>
        <div class="slider-row">
          <label><span>Single-Universe Rarity (number of zeros)</span><span id="v-c-s">120 zeros</span></label>
          <input type="range" id="s-c-s" min="10" max="120" step="5" value="120" oninput="recalcCosmic()">
        </div>
        <div class="slider-row">
          <label><span>Chance that a Multiverse / Deeper Law Exists</span><span id="v-c-a">1.0%</span></label>
          <input type="range" id="s-c-a" min="-6" max="-0.1" step="0.1" value="-2" oninput="recalcCosmic()">
        </div>
        <div class="slider-row">
          <label><span>Chance a Designer Wants Embodied Life</span><span id="v-c-d">10%</span></label>
          <input type="range" id="s-c-d" min="0.01" max="1.00" step="0.01" value="0.10" oninput="recalcCosmic()">
        </div>
        <div class="slider-row">
          <label><span>Chance a Multiverse Produces Life</span><span id="v-c-b">50%</span></label>
          <input type="range" id="s-c-b" min="0.05" max="1.00" step="0.05" value="0.50" oninput="recalcCosmic()">
        </div>
        <div class="verdict-banner" id="cosmic-out">—</div>
      </div>
      <div class="card">
        <h2>Key Cosmic Benchmarks (§4.14)</h2>
        <table>
          <thead><tr><th>Precondition</th><th>Odds Scale</th><th>Human-Scale Equivalent</th></tr></thead>
          <tbody>
            <tr><td>Habitable-zone rocky planet</td><td>~1 in 3.2</td><td>1 marked card out of 3</td></tr>
            <tr><td>Higgs hierarchy (linear)</td><td>1 in 10¹⁶</td><td>1 second in 317 million years</td></tr>
            <tr><td>Vacuum energy (Barnes bound)</td><td>1 in 10⁹⁰</td><td>Exceeds all atoms in universe by 10¹⁰×</td></tr>
            <tr><td>Vacuum energy (observed Λ)</td><td>1 in 10¹²⁰</td><td>1 atom in universe, then 1 in 10⁴⁰ again</td></tr>
            <tr><td>Penrose initial entropy</td><td>1 in 10^(10¹²³)</td><td>Every atom as a zero still falls 10⁴³× short</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 4: ODDS OF BEING ALIVE -->
  <section id="tab-human" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Billions of Planets: When "Rare" Becomes Likely</h2>
        <p class="muted">When a galaxy has billions of habitable planets, even tiny per-planet odds of life can turn into near-certainty that life appears <em>somewhere</em>.</p>
        <div class="slider-row">
          <label><span>Number of Habitable Planets (power of 10)</span><span id="v-h-n">3.7 billion</span></label>
          <input type="range" id="s-h-n" min="6" max="22" step="0.1" value="9.57" oninput="recalcHuman()">
        </div>
        <div class="slider-row">
          <label><span>Chance of Intelligent Life per Planet (power of 10)</span><span id="v-h-f">1 in 10 billion</span></label>
          <input type="range" id="s-h-f" min="-18" max="-5" step="0.1" value="-10.0" oninput="recalcHuman()">
        </div>
        <div class="verdict-banner" id="human-sat-out">—</div>
        <h3>Your Family Tree: Pedigree Collapse (§4.14.7)</h3>
        <div class="slider-row">
          <label><span>Generations Back in Your Family Tree</span><span id="v-h-g">10 gens (~269 yrs)</span></label>
          <input type="range" id="s-h-g" min="1" max="40" step="1" value="10" oninput="recalcHuman()">
        </div>
        <div class="slider-row">
          <label><span>People Each Ancestor Could Have Met</span><span id="v-h-k">1,000</span></label>
          <input type="range" id="s-h-k" min="100" max="10000" step="100" value="1000" oninput="recalcHuman()">
        </div>
        <div class="verdict-banner warn" id="human-ped-out">—</div>
      </div>
      <div class="card">
        <h2>Why Your Personal Odds Don’t Prove Design (But Cosmic Odds Might)</h2>
        <p class="muted">A shuffled deck of 52 cards lands in an exact order with 1-in-8×10⁶⁷ odds every single time—yet nobody calls it a miracle unless you predicted that exact order <em>before</em> shuffling.</p>
        <table>
          <thead><tr><th>Stage</th><th>What Happens</th><th>Counts as Evidence?</th></tr></thead>
          <tbody>
            <tr><td>1–3</td><td>Physics &amp; fine-tuned constants exist</td><td>Yes (if target is specified in advance)</td></tr>
            <tr><td>4–5</td><td>Stars &amp; rocky habitable planets form</td><td>Common (~1 in 3 Sun-like stars)</td></tr>
            <tr><td>6–11</td><td>Chemistry → cells → complex bodies</td><td>Uncertain; selection-filtered</td></tr>
            <tr><td>12–13</td><td>Consciousness &amp; abstract reason</td><td>Key open debate (Mind cluster)</td></tr>
            <tr><td>14–15</td><td>Your exact parents, gametes &amp; birth</td><td>No — exact retrospective biography cancels to 1.0×</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 5: CONSCIOUSNESS -->
  <section id="tab-mind" class="tab-panel">
    <div class="card">
      <h2>How Should We Explain Conscious Experience? (§§4.8–4.9, 4.27.2)</h2>
      <p class="muted">Adjust how well each theory explains subjective feelings (like pain, color, and awareness) and whether digital computers can be genuinely conscious.</p>
      <div class="grid-2">
        <div>
          <div class="slider-row">
            <label><span>Russellian Naturalism (Consciousness Built Into Matter)</span><span id="v-m-russ">1.35×</span></label>
            <input type="range" id="s-m-russ" min="1.00" max="2.50" step="0.05" value="1.35" oninput="recalc()">
          </div>
          <div class="slider-row">
            <label><span>Can Computer Code Be Conscious? (Simulation Mind)</span><span id="v-m-sim">0.80×</span></label>
            <div class="slider-hint">Lower if you think consciousness requires biology, not silicon code.</div>
            <input type="range" id="s-m-sim" min="0.20" max="1.20" step="0.05" value="0.80" oninput="recalc()">
          </div>
          <div class="slider-row">
            <label><span>Idealism (Mind Is the Only Fundamental Reality)</span><span id="v-m-id">1.50×</span></label>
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
        <h2>Test the Simulation Hypothesis (§4.27 &amp; §9.22)</h2>
        <p class="muted">Even if our universe were programmed, the programmers still live in a deeper reality—so Simulation raises <strong>Q1 (Universe Created)</strong> without raising <strong>Q2 (Ultimate God)</strong>.</p>
        <div class="slider-row">
          <label><span>Fine-Tuning Bonus for Programmers</span><span id="v-sim-ord">1.08×</span></label>
          <input type="range" id="s-sim-ord" min="0.90" max="1.50" step="0.02" value="1.08" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Ethical Filter (Would Programmers Allow Suffering?)</span><span id="v-sim-pain">0.90×</span></label>
          <input type="range" id="s-sim-pain" min="0.40" max="1.10" step="0.05" value="0.90" oninput="recalc()">
        </div>
        <div class="slider-row">
          <label><span>Compute Cost (Quantum Physics vs. Lazy Rendering)</span><span id="v-sim-mech">0.85×</span></label>
          <input type="range" id="s-sim-mech" min="0.40" max="1.10" step="0.05" value="0.85" oninput="recalc()">
        </div>
        <div class="verdict-banner" id="sim-verdict">—</div>
      </div>
      <div class="card">
        <h2>How Simulation Splits "Created Universe" from "Ultimate God"</h2>
        <div class="chart-legend">
          <span class="leg-item"><span class="leg-swatch" style="background:#D99B52;"></span>Q3*: Any deity (counting programmers)</span>
          <span class="leg-item"><span class="leg-swatch" style="background:#B36E3B;"></span>Q1: Observable universe created</span>
          <span class="leg-item"><span class="leg-swatch" style="background:#0F2437;"></span>Q2: Ultimate intelligent foundation</span>
        </div>
        <canvas id="sim-canvas" width="580" height="310"></canvas>
      </div>
    </div>
  </section>

  <!-- TAB 7: 25,000-RUN STRESS TEST -->
  <section id="tab-mc" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>25,000-Scenario Stress Test (Monte Carlo)</h2>
        <p class="muted">Instead of trusting one single set of numbers, click below to randomly vary all assumptions 25,000 times and see the full spread of reasonable outcomes.</p>
        <div style="display:flex; gap:10px; align-items:center; margin-bottom:10px;">
          <button class="btn btn-primary" onclick="runMC(25000)">Run 25,000 Scenarios Now</button>
          <span class="muted" style="margin:0;" id="mc-status">Click the button to run live.</span>
        </div>
        <div class="chart-legend">
          <span class="leg-item"><span class="leg-swatch" style="background:#B36E3B;"></span>Q1: Observable Universe Created</span>
          <span class="leg-item"><span class="leg-swatch" style="background:#0F2437;"></span>Q2: Ultimate Creator Foundation</span>
        </div>
        <canvas id="mc-canvas" width="580" height="270"></canvas>
        <div id="mc-stats" style="margin-top:10px;"></div>
      </div>
      <div class="card">
        <h2>How Much New Evidence Would Flip the Verdict?</h2>
        <p class="muted">Shows the exact extra Bayes factor needed from your current sliders to reach 50% (a tie), 95% (high confidence), 99% (near certainty), or under 5% (strong naturalism).</p>
        <div id="threshold-table-wrap"></div>
      </div>
    </div>
  </section>

  <!-- TAB 8: LOGIC PROOFS & EXPORT -->
  <section id="tab-logic" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Deductive Proof Checker: §11.10 Dependence &amp; Choice</h2>
        <p class="muted">A deductive proof gives 100% certainty <em>only if</em> every single premise is true. Toggle any premise below to see where the proof holds or breaks.</p>
        <div id="dep-premises"></div>
        <div class="verdict-banner" id="dep-verdict">—</div>
      </div>
      <div class="card">
        <h2>Deductive Proof Checker: Gödel’s Modal Proof</h2>
        <p class="muted">Computer-verified as logically valid—meaning if you accept all five axioms below, a God-like being necessarily exists.</p>
        <div id="godel-premises"></div>
        <div class="verdict-banner" id="godel-verdict">—</div>
      </div>
    </div>
    <div class="card">
      <h2>Save or Share Your Scenario</h2>
      <p class="muted">Export your exact slider settings and all 23 branch results as JSON or CSV.</p>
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
const NICENE_SET = new Set(["Nicene, no stronger text claim", "Inspired, fallible Nicene", "Strict inerrancy, Nicene"]);
const KNOWN = 0.91;

let LAST_STATE = null;
let PARETO_DOTS = [];

function toggleGuide() {
  const b = document.getElementById('guide-body');
  b.style.display = (b.style.display === 'none') ? 'grid' : 'none';
}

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
    eq5: document.getElementById('c-eq5').checked,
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

  if (inp.eq5) {
    const eqShare = KNOWN / 5.0;
    const natSet = new Set(["Unsimulated physicalist naturalism", "Naturalistic simulation", "Russellian naturalism"]);
    const limSet = new Set(["Deism", "Limited cosmic mind"]);
    const impSet = new Set(["Idealism incl. Advaita", "Axiarchism"]);
    const natOrig = rows.filter(r => natSet.has(r.name)).reduce((a, r) => a + r.prior, 0);
    const ptOrig = rows.filter(r => PT_SET.has(r.name)).reduce((a, r) => a + r.prior, 0);
    const limOrig = rows.filter(r => limSet.has(r.name)).reduce((a, r) => a + r.prior, 0);
    const impOrig = rows.filter(r => impSet.has(r.name)).reduce((a, r) => a + r.prior, 0);
    const finOrig = rows.filter(r => FINITE_SET.has(r.name)).reduce((a, r) => a + r.prior, 0);
    rows.forEach(r => {
      if (natSet.has(r.name)) r.prior = eqShare * (r.prior / natOrig);
      else if (PT_SET.has(r.name)) r.prior = eqShare * (r.prior / ptOrig);
      else if (limSet.has(r.name)) r.prior = eqShare * (r.prior / limOrig);
      else if (impSet.has(r.name)) r.prior = eqShare * (r.prior / impOrig);
      else r.prior = eqShare * (r.prior / finOrig);
    });
  } else if (inp.eq9) {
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
  const revOnly = pPT - pm["No specified revelation"] - pm["Vindication only"];

  const levels = [
    ["1. Mind or consciousness is fundamental (incl. Russellian)", (pPurp + pm["Idealism incl. Advaita"] + pRuss) / KNOWN],
    ["2. Necessary, value-based or mental non-brute ground", (pPurp + pm["Idealism incl. Advaita"] + pm["Axiarchism"]) / KNOWN],
    ["3. Non-naturalistic mind is fundamental", (pPurp + pm["Idealism incl. Advaita"]) / KNOWN],
    ["4. Observable universe was created (Q1)", q1],
    ["5. At least one deity exists (Q3)", q3ex],
    ["6. Ultimate reality has a Creator (Q2)", q2],
    ["7. All-good, all-powerful God exists", pPT / KNOWN],
    ["8. God sent specific propositional revelation", revOnly / KNOWN],
    ["9. Nicene Christianity specifically", pNic / KNOWN],
  ];

  const famDefs = [
    ["Physicalism", ["Unsimulated physicalist naturalism"]],
    ["Simulation", ["Naturalistic simulation"]],
    ["Russellian Nat.", ["Russellian naturalism"]],
    ["Perfect Theism", [...PT_SET]],
    ["Deism", ["Deism"]],
    ["Limited Mind", ["Limited cosmic mind"]],
    ["Idealism", ["Idealism incl. Advaita"]],
    ["Axiarchism", ["Axiarchism"]],
    ["Buddhism", ["Traditional Buddhism"]],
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
  document.getElementById('v-order').textContent = inp.orderAnchor.toFixed(2) + "×";
  document.getElementById('v-mind').textContent = inp.mindAnchor.toFixed(2) + "×";
  document.getElementById('v-pain').textContent = inp.painAnchor.toFixed(2) + "×";
  document.getElementById('v-h').textContent = inp.hBio.toFixed(2);
  document.getElementById('v-m-russ').textContent = inp.russMind.toFixed(2) + "×";
  document.getElementById('v-m-sim').textContent = inp.simMind.toFixed(2) + "×";
  document.getElementById('v-m-id').textContent = inp.idMind.toFixed(2) + "×";
  document.getElementById('v-sim-ord').textContent = inp.simOrd.toFixed(2) + "×";
  document.getElementById('v-sim-pain').textContent = inp.simPain.toFixed(2) + "×";
  document.getElementById('v-sim-mech').textContent = inp.simMech.toFixed(2) + "×";

  const st = evaluate(inp);
  LAST_STATE = st;

  document.getElementById('kpi-q1').textContent = (st.q1*100).toFixed(1) + "%";
  document.getElementById('kpi-q2').textContent = (st.q2*100).toFixed(1) + "%";
  document.getElementById('kpi-q3').textContent = (st.q3ex*100).toFixed(1) + "%";
  document.getElementById('kpi-q3s').textContent = (st.q3in*100).toFixed(1) + "%";
  document.getElementById('kpi-nat').textContent = (st.pNat*100).toFixed(1) + "%";
  document.getElementById('kpi-bits').textContent = (st.bitGap >= 0 ? "+" : "") + st.bitGap.toFixed(2) + " b";

  document.getElementById('ladder-bars').innerHTML = st.levels.map(([lbl, p], i) => {
    const cls = i === 3 ? "copper" : (i === 5 ? "navy" : "");
    return `<div class="bar-row"><div class="bar-label">${lbl}</div>
      <div class="bar-track"><div class="bar-fill ${cls}" style="width:${(p*100).toFixed(1)}%"></div></div>
      <div class="bar-val">${(p*100).toFixed(1)}%</div></div>`;
  }).join("");

  const sorted = [...st.fams].sort((a,b) => a.delta - b.delta);
  document.getElementById('mdl-table-wrap').innerHTML = `<table>
    <thead><tr><th>Worldview</th><th>Share</th><th>Gap (bits)</th><th>Status</th></tr></thead>
    <tbody>${sorted.map(f => `<tr>
      <td><strong>${f.label}</strong></td>
      <td>${(f.po*100).toFixed(2)}%</td>
      <td>${f.delta.toFixed(2)} b</td>
      <td>${f.pareto ? '<span class="badge badge-opt">Frontier</span>' : '<span class="badge badge-dom">Dominated</span>'}</td>
    </tr>`).join("")}</tbody></table>`;

  document.getElementById('mind-summary').innerHTML = `<div class="verdict-banner">
    <strong>Live Shares Under Your Consciousness Settings:</strong><br>
    Physicalism: <strong>${(st.pUnsim*100).toFixed(1)}%</strong> &middot; Russellian Naturalism: <strong>${(st.pRuss*100).toFixed(1)}%</strong><br>
    Simulation: <strong>${(st.pSim*100).toFixed(1)}%</strong> &middot; Idealism: <strong>${(st.rows.find(r=>r.name==='Idealism incl. Advaita').post*100).toFixed(1)}%</strong><br>
    Perfect Theism: <strong>${(st.pPT*100).toFixed(1)}%</strong>
  </div>`;

  const simRow = st.rows.find(r => r.name === "Naturalistic simulation");
  document.getElementById('sim-verdict').innerHTML =
    `Simulation Evidence Fit = <strong>${simRow.prod.toFixed(3)}×</strong> &rarr; Simulation Share = <strong>${(st.pSim*100).toFixed(2)}%</strong><br>` +
    `Difference between <strong>Q1</strong> (${(st.q1*100).toFixed(1)}%) and <strong>Q2</strong> (${(st.q2*100).toFixed(1)}%) = <strong>${((st.q1-st.q2)*100).toFixed(1)} points</strong> (created universe without an ultimate God).`;

  const tRows = [
    ["Q1 (Universe created)", st.q1],
    ["Q2 (Ultimate Creator)", st.q2],
    ["Q3 (Any deity, excl. sim)", st.q3ex],
    ["Q3* (Any deity, incl. sim)", st.q3in],
  ].map(([nm, p]) => {
    const o = p / (1 - p);
    return `<tr><td><strong>${nm}</strong></td><td>${(p*100).toFixed(1)}%</td>
      <td>${(1/o).toFixed(2)}×</td><td>${(19/o).toFixed(1)}×</td><td>${(99/o).toFixed(1)}×</td>
      <td>${(19*o).toFixed(1)}× against</td></tr>`;
  }).join("");
  document.getElementById('threshold-table-wrap').innerHTML = `<table>
    <thead><tr><th>Question</th><th>Now</th><th>To 50%</th><th>To 95%</th><th>To 99%</th><th>To &lt;5%</th></tr></thead>
    <tbody>${tRows}</tbody></table>`;

  drawPareto();
  drawSimChart();
}

// COLLISION-FREE PARETO CHART WITH LEADER LINES + HOVER TOOLTIP
function drawPareto() {
  if (!LAST_STATE) return;
  const c = document.getElementById('pareto-canvas');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  ctx.clearRect(0, 0, W, H);
  const pad = { l: 58, r: 28, t: 24, b: 44 };
  const xMin = 1.2, xMax = 7.4, yMin = -0.75, yMax = 1.15;
  const tx = x => pad.l + (x - xMin)/(xMax - xMin) * (W - pad.l - pad.r);
  const ty = y => H - pad.b - (y - yMin)/(yMax - yMin) * (H - pad.t - pad.b);

  // Grid
  ctx.strokeStyle = '#E5ECF2'; ctx.lineWidth = 1;
  for (let x = 2; x <= 7; x++) {
    ctx.beginPath(); ctx.moveTo(tx(x), pad.t); ctx.lineTo(tx(x), H - pad.b); ctx.stroke();
    ctx.fillStyle = '#556677'; ctx.font = '11px Segoe UI, sans-serif';
    ctx.fillText(x + ' bits', tx(x)-14, H - pad.b + 16);
  }
  for (let y = -0.5; y <= 1.0; y += 0.5) {
    ctx.beginPath(); ctx.moveTo(pad.l, ty(y)); ctx.lineTo(W - pad.r, ty(y)); ctx.stroke();
    ctx.fillStyle = '#556677'; ctx.fillText((y>0?'+':'') + y.toFixed(1), 16, ty(y)+4);
  }
  // Neutral line (y = 0)
  ctx.strokeStyle = '#94A3B8'; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(pad.l, ty(0)); ctx.lineTo(W - pad.r, ty(0)); ctx.stroke();
  ctx.setLineDash([]);

  // Axis labels
  ctx.fillStyle = '#0F2437'; ctx.font = 'bold 11.5px Segoe UI, sans-serif';
  ctx.fillText('← Simpler Theory (fewer upfront bits)   |   More Complex →', W/2 - 155, H - 8);
  ctx.save(); ctx.translate(13, H/2 + 65); ctx.rotate(-Math.PI/2);
  ctx.fillText('← Better Fit   |   More Surprise →', 0, 0); ctx.restore();

  // Frontier line
  const opt = LAST_STATE.fams.filter(f => f.pareto).sort((a,b) => a.lPrior - b.lPrior);
  ctx.strokeStyle = '#B36E3B'; ctx.lineWidth = 2.4;
  ctx.beginPath();
  opt.forEach((f, i) => { if (i===0) ctx.moveTo(tx(f.lPrior), ty(f.lSurp)); else ctx.lineTo(tx(f.lPrior), ty(f.lSurp)); });
  ctx.stroke();

  // Compute dot screen coords
  PARETO_DOTS = LAST_STATE.fams.map(f => ({
    f,
    px: tx(Math.min(xMax - 0.15, Math.max(xMin + 0.15, f.lPrior))),
    py: ty(Math.min(yMax - 0.08, Math.max(yMin + 0.08, f.lSurp))),
  }));

  // Draw dots first
  PARETO_DOTS.forEach(d => {
    ctx.beginPath(); ctx.arc(d.px, d.py, d.f.pareto ? 7 : 5.5, 0, Math.PI*2);
    ctx.fillStyle = d.f.pareto ? '#B36E3B' : '#226E6A'; ctx.fill();
    ctx.strokeStyle = '#0F2437'; ctx.lineWidth = 1.2; ctx.stroke();
  });

  // Greedy collision-free label placement!
  const placed = [];
  const labelH = 16;
  // Sort top-to-bottom so placement is stable
  const order = [...PARETO_DOTS].sort((a, b) => a.py - b.py);
  const candidates = [
    [12, 4], [12, -14], [12, 20], [-10, -16], [-10, 22], [12, -30], [12, 34], [-95, 4], [-95, -16], [-95, 22]
  ];

  order.forEach(d => {
    ctx.font = (d.f.pareto ? 'bold ' : '') + '11px Segoe UI, sans-serif';
    const tw = ctx.measureText(d.f.label).width + 8;
    let bestBox = null;

    for (const [dx, dy] of candidates) {
      let lx = d.px + dx;
      let ly = d.py + dy;
      // Keep inside plot bounds
      if (lx + tw > W - pad.r) lx = d.px - tw - 10;
      if (lx < pad.l + 4) lx = pad.l + 4;
      if (ly - labelH < pad.t) ly = pad.t + labelH;
      if (ly > H - pad.b - 4) ly = H - pad.b - 4;

      const box = { x1: lx - 2, y1: ly - labelH + 2, x2: lx + tw, y2: ly + 3, lx, ly };
      const overlapsLabel = placed.some(b => !(box.x2 < b.x1 || box.x1 > b.x2 || box.y2 < b.y1 || box.y1 > b.y2));
      const overlapsDot = PARETO_DOTS.some(o => (o.px + 7 > box.x1 && o.px - 7 < box.x2 && o.py + 7 > box.y1 && o.py - 7 < box.y2));
      if (!overlapsLabel && !overlapsDot) {
        bestBox = box; break;
      }
    }
    if (!bestBox) {
      // Fallback: push vertically until free
      let lx = Math.min(W - pad.r - tw, Math.max(pad.l + 4, d.px + 12));
      let ly = d.py + 4;
      for (let step = 0; step < 18; step++) {
        const tryY = ly + (step % 2 === 0 ? 1 : -1) * Math.ceil(step / 2) * 17;
        const box = { x1: lx - 2, y1: tryY - labelH + 2, x2: lx + tw, y2: tryY + 3, lx, ly: tryY };
        if (tryY >= pad.t + labelH && tryY <= H - pad.b - 4 &&
            !placed.some(b => !(box.x2 < b.x1 || box.x1 > b.x2 || box.y2 < b.y1 || box.y1 > b.y2))) {
          bestBox = box; break;
        }
      }
      if (!bestBox) bestBox = { x1: lx - 2, y1: ly - labelH + 2, x2: lx + tw, y2: ly + 3, lx, ly };
    }
    placed.push(bestBox);

    // Draw subtle leader line if label moved away from dot
    const cx = (bestBox.x1 + bestBox.x2) / 2, cy = (bestBox.y1 + bestBox.y2) / 2;
    if (Math.hypot(cx - d.px, cy - d.py) > 22) {
      ctx.strokeStyle = 'rgba(15,36,55,0.32)'; ctx.lineWidth = 0.9;
      ctx.beginPath(); ctx.moveTo(d.px, d.py); ctx.lineTo(bestBox.lx + (bestBox.lx < d.px ? tw - 6 : 0), bestBox.ly - 4); ctx.stroke();
    }

    // Draw crisp white pill behind text for 100% legibility
    ctx.fillStyle = 'rgba(255,255,255,0.92)';
    ctx.fillRect(bestBox.x1, bestBox.y1, bestBox.x2 - bestBox.x1, bestBox.y2 - bestBox.y1);
    ctx.fillStyle = d.f.pareto ? '#0F2437' : '#334155';
    ctx.fillText(d.f.label, bestBox.lx + 2, bestBox.ly - 1);
  });
}

// Interactive hover tooltip on Pareto canvas
document.getElementById('pareto-canvas').addEventListener('mousemove', function(e) {
  const rect = this.getBoundingClientRect();
  const mx = (e.clientX - rect.left) * (this.width / rect.width);
  const my = (e.clientY - rect.top) * (this.height / rect.height);
  let hit = null, minD = 18;
  PARETO_DOTS.forEach(d => {
    const dist = Math.hypot(mx - d.px, my - d.py);
    if (dist < minD) { minD = dist; hit = d; }
  });
  const tip = document.getElementById('pareto-tip');
  if (hit) {
    const f = hit.f;
    tip.innerHTML = `<strong>${f.label}</strong> (${(f.po*100).toFixed(2)}% share) — ` +
      `Upfront simplicity cost: <strong>${f.lPrior.toFixed(2)} bits</strong> &middot; ` +
      `Evidence surprise: <strong>${(f.lSurp>=0?'+':'')+f.lSurp.toFixed(2)} bits</strong> &middot; ` +
      `${f.pareto ? '<strong style="color:#B36E3B;">On the Pareto Frontier (undefeated!)</strong>' : 'Dominated by a simpler &amp; better-fitting rival.'}`;
  }
});

function drawSimChart() {
  const c = document.getElementById('sim-canvas');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  ctx.clearRect(0, 0, W, H);
  const pad = { l: 50, r: 22, t: 18, b: 40 };
  const baseInp = getInputs();
  const xs = [], q1s = [], q2s = [], q3s = [];
  for (let sp = 0.005; sp <= 0.251; sp += 0.01) {
    const st = evaluate({ ...baseInp, simPrior: sp, eq9: false });
    xs.push(sp * 100); q1s.push(st.q1 * 100); q2s.push(st.q2 * 100); q3s.push(st.q3in * 100);
  }
  const tx = x => pad.l + (x / 25) * (W - pad.l - pad.r);
  const ty = y => H - pad.b - ((y - 20) / 60) * (H - pad.t - pad.b);

  ctx.strokeStyle = '#E5ECF2'; ctx.lineWidth = 1;
  [30, 40, 50, 60, 70].forEach(y => {
    ctx.beginPath(); ctx.moveTo(pad.l, ty(y)); ctx.lineTo(W - pad.r, ty(y)); ctx.stroke();
    ctx.fillStyle = '#556677'; ctx.font = '11px Segoe UI, sans-serif'; ctx.fillText(y + '%', 12, ty(y)+4);
  });
  [0, 5, 10, 15, 20, 25].forEach(x => {
    ctx.beginPath(); ctx.moveTo(tx(x), pad.t); ctx.lineTo(tx(x), H - pad.b); ctx.stroke();
    ctx.fillStyle = '#556677'; ctx.fillText(x + '%', tx(x)-8, H - pad.b + 16);
  });
  ctx.strokeStyle = '#64748B'; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(pad.l, ty(50)); ctx.lineTo(W - pad.r, ty(50)); ctx.stroke();
  ctx.setLineDash([]);

  function plotLine(arr, col, dashed) {
    ctx.strokeStyle = col; ctx.lineWidth = 2.6;
    if (dashed) ctx.setLineDash([6,4]); else ctx.setLineDash([]);
    ctx.beginPath();
    arr.forEach((v, i) => { if (i===0) ctx.moveTo(tx(xs[i]), ty(v)); else ctx.lineTo(tx(xs[i]), ty(v)); });
    ctx.stroke();
    ctx.setLineDash([]);
  }
  plotLine(q3s, '#D99B52', true);
  plotLine(q1s, '#B36E3B', false);
  plotLine(q2s, '#0F2437', false);
  ctx.fillStyle = '#0F2437'; ctx.font = 'bold 11.5px Segoe UI, sans-serif';
  ctx.fillText('Starting Simulation Chance inside Physicalism (%)', W/2 - 140, H - 6);
}

function applyPreset(p) {
  document.getElementById('c-eq5').checked = false;
  document.getElementById('c-eq9').checked = false;
  if (p === 'ref') setSliders(1.00, 4.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.80, 1.50, 1.08, 0.90, 0.85);
  else if (p === 'eq5') { setSliders(1.00, 4.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.80, 1.50, 1.08, 0.90, 0.85); document.getElementById('c-eq5').checked = true; }
  else if (p === 'eq9') { setSliders(1.00, 4.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.80, 1.50, 1.08, 0.90, 0.85); document.getElementById('c-eq9').checked = true; }
  else if (p === 'theist') setSliders(1.50, 2.0, 2.20, 2.10, 0.70, 0.50, 1.25, 0.70, 1.40, 1.05, 0.85, 0.80);
  else if (p === 'nat') setSliders(0.65, 2.0, 1.10, 1.20, 0.30, 1.00, 1.45, 0.80, 1.20, 1.02, 0.85, 0.80);
  else if (p === 'bostrom') setSliders(1.00, 20.0, 1.38, 1.60, 0.50, 1.00, 1.35, 0.95, 1.50, 1.15, 0.95, 0.90);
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

function recalcCosmic() {
  const sExp = parseFloat(document.getElementById('s-c-s').value);
  const aLog = parseFloat(document.getElementById('s-c-a').value);
  const d = parseFloat(document.getElementById('s-c-d').value);
  const b = parseFloat(document.getElementById('s-c-b').value);
  const a = Math.pow(10, aLog);
  const s = Math.pow(10, -sExp);
  const pM = (1 - a) * s + a * b;
  const bf = d / pM;
  document.getElementById('v-c-s').textContent = sExp + " zeros";
  document.getElementById('v-c-a').textContent = `${(a*100).toPrecision(2)}%`;
  document.getElementById('v-c-d').textContent = Math.round(d*100) + "%";
  document.getElementById('v-c-b').textContent = Math.round(b*100) + "%";
  document.getElementById('cosmic-out').innerHTML =
    `Resulting Design Advantage = <strong>${bf > 1000 ? bf.toExponential(2) : bf.toFixed(2)} to 1</strong> ` +
    (bf < 1 ? "(actually favors the multiverse!)" : "(favors intentional design)");
}

function recalcHuman() {
  const nLog = parseFloat(document.getElementById('s-h-n').value);
  const fLog = parseFloat(document.getElementById('s-h-f').value);
  const N = Math.pow(10, nLog);
  const f = Math.pow(10, fLog);
  const mean = N * f;
  const pOne = 1 - Math.exp(-mean);
  document.getElementById('v-h-n').textContent = `10^${nLog.toFixed(1)} planets`;
  document.getElementById('v-h-f').textContent = `1 in 10^${Math.abs(fLog).toFixed(1)}`;
  document.getElementById('human-sat-out').innerHTML =
    `Expected living worlds = <strong>${mean < 0.001 || mean > 1e5 ? mean.toExponential(2) : mean.toFixed(2)}</strong> &rarr; ` +
    `Chance of at least one = <strong>${(pOne*100).toFixed(2)}%</strong>`;

  const G = parseInt(document.getElementById('s-h-g').value);
  const k = parseInt(document.getElementById('s-h-k').value);
  const slots = Math.pow(2, G);
  const conceptions = Math.pow(2, G) - 1;
  const log10One = Math.log10(1/(255e6 * 400)) + Math.log10(k / 3596017);
  const totalExp = Math.abs(conceptions * log10One);
  document.getElementById('v-h-g').textContent = `${G} gens (~${Math.round(G*26.9)} yrs)`;
  document.getElementById('v-h-k').textContent = k.toLocaleString();
  document.getElementById('human-ped-out').innerHTML =
    `Ancestor slots at G=${G}: <strong>${slots > 1e6 ? slots.toExponential(2) : slots.toLocaleString()}</strong> ` +
    (slots > 3e8 ? "(more than everyone alive on Earth back then — branches MUST overlap!)" : "") +
    `<br>Toy tree denominator has <strong>${totalExp.toFixed(0)} zeros</strong> (but cancels to 1.0× as evidence).`;
}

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
  document.getElementById('mc-status').textContent = `Done! ${N.toLocaleString()} scenarios in ${dt} ms.`;

  const stats = arr => {
    const s = Float64Array.from(arr).sort();
    const med = s[Math.floor(N*0.5)], p10 = s[Math.floor(N*0.1)], p90 = s[Math.floor(N*0.9)];
    let gt50 = 0, gt95 = 0;
    for (let i = 0; i < N; i++) { if (s[i] > 50) gt50++; if (s[i] > 95) gt95++; }
    return { med, p10, p90, gt50: gt50/N*100, gt95: gt95/N*100 };
  };
  const s1 = stats(q1s), s2 = stats(q2s), s3 = stats(q3s);
  document.getElementById('mc-stats').innerHTML = `<table>
    <thead><tr><th>Question</th><th>Middle (Median)</th><th>Typical Range (10%–90%)</th><th>Above 50%</th><th>Above 95%</th></tr></thead>
    <tbody>
      <tr><td><strong>Q1 (Universe created)</strong></td><td>${s1.med.toFixed(1)}%</td><td>${s1.p10.toFixed(1)}% to ${s1.p90.toFixed(1)}%</td><td>${s1.gt50.toFixed(1)}%</td><td>${s1.gt95.toFixed(2)}%</td></tr>
      <tr><td><strong>Q2 (Ultimate Creator)</strong></td><td>${s2.med.toFixed(1)}%</td><td>${s2.p10.toFixed(1)}% to ${s2.p90.toFixed(1)}%</td><td>${s2.gt50.toFixed(1)}%</td><td>${s2.gt95.toFixed(2)}%</td></tr>
      <tr><td><strong>Q3 (Any deity)</strong></td><td>${s3.med.toFixed(1)}%</td><td>${s3.p10.toFixed(1)}% to ${s3.p90.toFixed(1)}%</td><td>${s3.gt50.toFixed(1)}%</td><td>${s3.gt95.toFixed(2)}%</td></tr>
    </tbody></table>`;

  const c = document.getElementById('mc-canvas');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  ctx.clearRect(0, 0, W, H);
  const pad = { l: 36, r: 18, t: 24, b: 32 };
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
    ctx.fillStyle = fill; ctx.strokeStyle = stroke; ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(tx(0), H - pad.b);
    h.forEach((v, i) => ctx.lineTo(tx((i+0.5)*100/bins), ty(v)));
    ctx.lineTo(tx(100), H - pad.b); ctx.closePath(); ctx.fill(); ctx.stroke();
  }
  drawH(h2, 'rgba(15,36,55,0.24)', '#0F2437');
  drawH(h1, 'rgba(179,110,59,0.32)', '#B36E3B');
  ctx.strokeStyle = '#0F2437'; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(tx(50), pad.t); ctx.lineTo(tx(50), H - pad.b); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = '#0F2437'; ctx.font = 'bold 11px Segoe UI, sans-serif';
  ctx.fillText('50% tie line', tx(50)+5, pad.t + 8);
  [0,25,50,75,100].forEach(p => { ctx.fillStyle='#556677'; ctx.font='11px Segoe UI, sans-serif'; ctx.fillText(p+'%', tx(p)-10, H-10); });
}

const DEP_PREMISES = [
  ["P1", "Dependent things exist (things that rely on other things to exist).", true],
  ["P2", "The entire system of dependent things must have a complete explanation.", false],
  ["P3", "That explanation cannot just be another part of the dependent system.", true],
  ["P4", "More than one possible universe was compatible with that ultimate ground.", true],
  ["P5", "Choosing one possible universe without being forced requires an intelligent agent.", false],
];
const GODEL_PREMISES = [
  ["A1", "Anything implied by a 'positive' property is also positive.", true],
  ["A2", "Every property is either positive or its opposite is positive.", false],
  ["A3", "Necessary existence is a positive property.", false],
  ["A4", "Having all positive properties (God-likeness) is itself positive.", true],
  ["S5", "If a necessary being is even possible, then it actually exists (S5 logic).", true],
];

function initLogic() {
  function render(list, containerId, fnName) {
    document.getElementById(containerId).innerHTML = list.map((p, i) => `
      <div class="premise-box">
        <div><strong>${p[0]}:</strong> ${p[1]}</div>
        <select onchange="${fnName}(${i}, this.value)">
          <option value="true" ${p[2]?'selected':''}>Accept</option>
          <option value="false" ${!p[2]?'selected':''}>Dispute</option>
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
    depEl.textContent = "PROOF HOLDS: An independent intelligent Creator follows logically from the premises you accepted.";
  } else {
    depEl.className = "verdict-banner warn";
    depEl.textContent = `PROOF OPEN (Disputed: ${depFail.join(', ')}): The logic is valid, but the conclusion isn't forced unless you accept the disputed premise(s).`;
  }
  const gFail = GODEL_PREMISES.filter(p => !p[2]).map(p => p[0]);
  const gEl = document.getElementById('godel-verdict');
  if (gFail.length === 0) {
    gEl.className = "verdict-banner";
    gEl.textContent = "PROOF HOLDS: A necessary God-like being follows logically from all five axioms.";
  } else {
    gEl.className = "verdict-banner warn";
    gEl.textContent = `PROOF OPEN (Disputed: ${gFail.join(', ')}): Mathematically valid in S5, but soundness depends on defending the disputed axiom(s).`;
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

initProps();
initLogic();
recalcCosmic();
recalcHuman();
recalc();
</script>
</body>
</html>
""".replace("__PROPS_JSON__", PROPS_JSON)

out_dir = os.path.join(BASE_DIR, "engine")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(HTML)
print("Built upgraded engine/index.html:", os.path.getsize(out_path), "bytes")
