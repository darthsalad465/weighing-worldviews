"""
Builds the self-contained, zero-dependency Interactive Visual Atlas of Weighing Worldviews
at atlas/index.html (and copies to docs/atlas.html) directly from atlas/nodes.json.

Features:
  - Complete visual constellation map of all 23 worldviews, 7 evidence clusters,
    rarity/simulation, mathematical stress-tests, bonus quantum demo, and AI audit.
  - 5 handcrafted artistic themes (Celestial, Illuminated Manuscript, Botanical, Swiss, Aurora).
  - 8 translated languages (EN, ES, FR, DE, PT, IT, ZH, AR with RTL) + Web Speech API
    read-aloud narration & Guided Audio Tour.
  - Live Add / Edit / Remove nodes, Export / Import JSON, auto-save, and Reset.
  - Subtle toggleable Web Audio pentatonic chimes.
  - 100% relative paths & offline-ready single HTML file.
"""

import json
import os
import shutil

ATLAS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.path.dirname(ATLAS_DIR)
NODES_PATH = os.path.join(ATLAS_DIR, "nodes.json")
OUT_ATLAS = os.path.join(ATLAS_DIR, "index.html")
OUT_DOCS = os.path.join(REPO_DIR, "docs", "atlas.html")

with open(NODES_PATH, encoding="utf-8") as f:
    DATA_JSON = json.dumps(json.load(f), ensure_ascii=False).replace("</script>", "<\\/script>")

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="celestial">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Weighing Worldviews — Interactive Visual Atlas</title>
<style>
  :root, [data-theme="celestial"] {
    --bg: #070D1A;
    --bg-grad: radial-gradient(circle at 50% 45%, #12213D 0%, #070D1A 72%);
    --panel: rgba(13, 23, 42, 0.90);
    --panel-solid: #0D172A;
    --border: rgba(148, 178, 218, 0.22);
    --text: #EEF4FF;
    --muted: #98ACC9;
    --accent: #E2A45B;
    --accent2: #48CAE4;
    --edge: rgba(164, 198, 240, 0.24);
    --edge-hi: #E2A45B;
    --node-fill: #111F38;
    --font-head: Georgia, 'Times New Roman', serif;
    --font-ui: 'Segoe UI', system-ui, -apple-system, sans-serif;
    --star-op: 0.72;
    --halo-op: 0.08;
    --shadow: 0 12px 32px rgba(0,0,0,0.45);
  }
  [data-theme="manuscript"] {
    --bg: #F6EFE0;
    --bg-grad: radial-gradient(circle at 50% 45%, #FCF8EE 0%, #EFE4CC 80%);
    --panel: rgba(252, 248, 238, 0.94);
    --panel-solid: #FCF8EE;
    --border: rgba(132, 98, 52, 0.28);
    --text: #221A10;
    --muted: #6C5840;
    --accent: #9E3325;
    --accent2: #B07D2B;
    --edge: rgba(120, 88, 48, 0.25);
    --edge-hi: #9E3325;
    --node-fill: #FFFBF2;
    --font-head: Georgia, 'Palatino Linotype', serif;
    --font-ui: Georgia, 'Times New Roman', serif;
    --star-op: 0.0;
    --halo-op: 0.10;
    --shadow: 0 10px 28px rgba(64,44,18,0.14);
  }
  [data-theme="botanical"] {
    --bg: #EFF6F2;
    --bg-grad: radial-gradient(circle at 45% 40%, #F9FCFA 0%, #E1EFE7 80%);
    --panel: rgba(252, 255, 253, 0.93);
    --panel-solid: #FCFFFD;
    --border: rgba(34, 110, 106, 0.22);
    --text: #102B27;
    --muted: #496D67;
    --accent: #1E7A6E;
    --accent2: #C06C39;
    --edge: rgba(30, 122, 110, 0.24);
    --edge-hi: #C06C39;
    --node-fill: #FFFFFF;
    --font-head: 'Segoe UI', system-ui, sans-serif;
    --font-ui: 'Segoe UI', system-ui, sans-serif;
    --star-op: 0.0;
    --halo-op: 0.10;
    --shadow: 0 10px 26px rgba(16,43,39,0.10);
  }
  [data-theme="swiss"] {
    --bg: #FFFFFF;
    --bg-grad: linear-gradient(180deg, #FFFFFF 0%, #F4F6F9 100%);
    --panel: rgba(255, 255, 255, 0.96);
    --panel-solid: #FFFFFF;
    --border: #D5DCE4;
    --text: #0F172A;
    --muted: #526071;
    --accent: #1D4ED8;
    --accent2: #DC2626;
    --edge: rgba(15, 23, 42, 0.18);
    --edge-hi: #DC2626;
    --node-fill: #FFFFFF;
    --font-head: 'Helvetica Neue', 'Segoe UI', Arial, sans-serif;
    --font-ui: 'Helvetica Neue', 'Segoe UI', Arial, sans-serif;
    --star-op: 0.0;
    --halo-op: 0.07;
    --shadow: 0 8px 24px rgba(15,23,42,0.08);
  }
  [data-theme="aurora"] {
    --bg: #0B0917;
    --bg-grad: radial-gradient(circle at 25% 25%, #1E1342 0%, #0D162E 45%, #080711 85%);
    --panel: rgba(17, 15, 34, 0.90);
    --panel-solid: #121026;
    --border: rgba(192, 132, 252, 0.26);
    --text: #F5F3FF;
    --muted: #A7A2C8;
    --accent: #C084FC;
    --accent2: #38BDF8;
    --edge: rgba(167, 139, 250, 0.25);
    --edge-hi: #38BDF8;
    --node-fill: #181434;
    --font-head: 'Segoe UI', system-ui, sans-serif;
    --font-ui: 'Segoe UI', system-ui, sans-serif;
    --star-op: 0.60;
    --halo-op: 0.11;
    --shadow: 0 14px 36px rgba(0,0,0,0.55);
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%; height: 100%; overflow: hidden;
    background: var(--bg); background-image: var(--bg-grad);
    color: var(--text); font-family: var(--font-ui);
    transition: background 0.35s ease, color 0.25s ease;
  }

  /* TOP BAR */
  header {
    position: fixed; top: 0; left: 0; right: 0; z-index: 30;
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px;
    padding: 10px 18px;
    background: var(--panel); backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border); box-shadow: var(--shadow);
  }
  .brand h1 { font-family: var(--font-head); font-size: 1.08rem; letter-spacing: 0.02em; color: var(--text); }
  .brand .sub { font-size: 0.74rem; color: var(--muted); margin-top: 2px; }
  .controls { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; }
  .ctrl-group { display: flex; align-items: center; gap: 5px; }
  .ctrl-label { font-size: 0.72rem; color: var(--muted); font-weight: 600; }
  select, input[type="text"], textarea {
    background: var(--panel-solid); color: var(--text);
    border: 1px solid var(--border); border-radius: 7px;
    padding: 5px 9px; font-size: 0.78rem; font-family: var(--font-ui);
    outline: none;
  }
  select:focus, input:focus, textarea:focus { border-color: var(--accent); }
  .btn {
    background: transparent; color: var(--text);
    border: 1px solid var(--border); border-radius: 7px;
    padding: 5px 10px; font-size: 0.78rem; font-weight: 600;
    cursor: pointer; transition: all 0.16s ease; text-decoration: none;
    display: inline-flex; align-items: center; gap: 5px;
  }
  .btn:hover { border-color: var(--accent); color: var(--accent); transform: translateY(-1px); }
  .btn-primary { background: var(--accent); color: #0B1220; border-color: var(--accent); }
  .btn-primary:hover { filter: brightness(1.08); color: #0B1220; }
  .btn-active { background: var(--accent2); color: #07131E; border-color: var(--accent2); }
  .btn-danger:hover { border-color: #EF4444; color: #EF4444; }

  /* TERRITORY FILTER BAR */
  .filter-bar {
    position: fixed; top: 64px; left: 16px; z-index: 25;
    display: flex; flex-wrap: wrap; gap: 6px; max-width: calc(100vw - 420px);
    pointer-events: auto;
  }
  .pill {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 4px 10px; border-radius: 999px; font-size: 0.74rem; font-weight: 600;
    background: var(--panel); border: 1px solid var(--border); color: var(--text);
    cursor: pointer; backdrop-filter: blur(8px); transition: all 0.15s;
  }
  .pill:hover, .pill.active { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent); }
  .dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }

  /* CANVAS / SVG */
  #stage-wrap {
    position: fixed; inset: 0; top: 56px; overflow: hidden; cursor: grab;
  }
  #stage-wrap:active { cursor: grabbing; }
  #starfield {
    position: absolute; inset: 0; width: 100%; height: 100%;
    pointer-events: none; opacity: var(--star-op); transition: opacity 0.4s ease;
  }
  svg#atlas-svg { width: 100%; height: 100%; display: block; }
  .edge-line {
    fill: none; stroke: var(--edge); stroke-width: 1.6;
    transition: stroke 0.2s, stroke-width 0.2s, opacity 0.2s;
  }
  .edge-line.highlighted { stroke: var(--edge-hi); stroke-width: 2.8; opacity: 1; }
  .edge-line.dimmed { opacity: 0.14; }
  .node-g { cursor: pointer; transition: opacity 0.25s ease; }
  .node-g.dimmed { opacity: 0.20; }
  .node-circle {
    fill: var(--node-fill); stroke-width: 2.6;
    transition: transform 0.2s ease, stroke-width 0.2s ease, filter 0.2s ease;
  }
  .node-g:hover .node-circle { stroke-width: 4; filter: drop-shadow(0 0 10px currentColor); }
  .node-g.selected .node-circle { stroke-width: 4.5; filter: drop-shadow(0 0 14px currentColor); }
  .node-title {
    fill: var(--text); font-size: 12px; font-weight: 700; text-anchor: middle;
    pointer-events: none; paint-order: stroke; stroke: var(--bg); stroke-width: 3.5px; stroke-linejoin: round;
  }
  .node-metric {
    fill: var(--muted); font-size: 10.2px; font-weight: 600; text-anchor: middle;
    pointer-events: none; paint-order: stroke; stroke: var(--bg); stroke-width: 3px; stroke-linejoin: round;
  }
  .group-label {
    font-family: var(--font-head); font-size: 14px; font-weight: 700;
    letter-spacing: 0.08em; text-transform: uppercase; opacity: 0.72;
    pointer-events: none; text-anchor: middle;
  }

  /* RIGHT INSPECTOR DRAWER */
  #inspector {
    position: fixed; top: 68px; right: 16px; bottom: 52px; width: 375px; max-width: calc(100vw - 32px);
    background: var(--panel); backdrop-filter: blur(14px);
    border: 1px solid var(--border); border-radius: 14px; box-shadow: var(--shadow);
    z-index: 28; display: flex; flex-direction: column; overflow: hidden;
    transition: transform 0.28s ease;
  }
  [dir="rtl"] #inspector { right: auto; left: 16px; }
  [dir="rtl"] .filter-bar { left: auto; right: 16px; }
  .insp-head {
    padding: 15px 17px 12px; border-bottom: 1px solid var(--border);
    display: flex; flex-direction: column; gap: 6px;
  }
  .insp-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .insp-badge {
    display: inline-block; padding: 3px 9px; border-radius: 999px;
    font-size: 0.72rem; font-weight: 700; letter-spacing: 0.03em;
  }
  .insp-title { font-family: var(--font-head); font-size: 1.24rem; line-height: 1.25; color: var(--text); }
  .insp-meta { display: flex; gap: 10px; flex-wrap: wrap; font-size: 0.76rem; color: var(--muted); }
  .insp-body { padding: 14px 17px; overflow-y: auto; flex: 1; display: flex; flex-direction: column; gap: 13px; }
  .summary-box {
    padding: 11px 13px; border-radius: 10px;
    border-left: 3.5px solid var(--accent); background: rgba(128,128,128,0.08);
    font-size: 0.89rem; line-height: 1.55; color: var(--text);
  }
  [dir="rtl"] .summary-box { border-left: none; border-right: 3.5px solid var(--accent); }
  .detail-text { font-size: 0.82rem; line-height: 1.58; color: var(--muted); }
  .speech-bar {
    display: flex; flex-wrap: wrap; align-items: center; gap: 7px;
    padding: 10px 12px; border-radius: 10px; border: 1px solid var(--border);
    background: rgba(128,128,128,0.06);
  }
  .conn-title { font-size: 0.74rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); margin-bottom: 6px; }
  .conn-chips { display: flex; flex-wrap: wrap; gap: 6px; }
  .chip {
    padding: 4px 10px; border-radius: 999px; font-size: 0.76rem; font-weight: 600;
    border: 1px solid var(--border); background: var(--panel-solid); color: var(--text);
    cursor: pointer; transition: all 0.15s;
  }
  .chip:hover { border-color: var(--accent); color: var(--accent); }
  .insp-foot {
    padding: 10px 15px; border-top: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center; gap: 6px; flex-wrap: wrap;
  }

  /* BOTTOM STATUS & ZOOM */
  footer {
    position: fixed; bottom: 0; left: 0; right: 0; z-index: 26;
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    padding: 7px 18px; font-size: 0.74rem; color: var(--muted);
    background: var(--panel); backdrop-filter: blur(10px);
    border-top: 1px solid var(--border);
  }
  .zoom-controls { display: flex; align-items: center; gap: 6px; }

  /* MODAL FOR ADD / EDIT NODE */
  .modal-bg {
    position: fixed; inset: 0; z-index: 50; background: rgba(0,0,0,0.62);
    display: none; align-items: center; justify-content: center; padding: 16px;
  }
  .modal-bg.open { display: flex; }
  .modal {
    width: 470px; max-width: 100%; background: var(--panel-solid);
    border: 1px solid var(--border); border-radius: 14px; box-shadow: var(--shadow);
    padding: 20px; display: flex; flex-direction: column; gap: 11px;
  }
  .modal h3 { font-family: var(--font-head); font-size: 1.15rem; }
  .form-row { display: flex; flex-direction: column; gap: 4px; }
  .form-row label { font-size: 0.76rem; font-weight: 600; color: var(--muted); }
  .form-row textarea { min-height: 70px; resize: vertical; }
  .modal-actions { display: flex; justify-content: flex-end; gap: 8px; margin-top: 6px; }

  @media (max-width: 860px) {
    #inspector { top: auto; left: 10px; right: 10px; bottom: 44px; width: auto; height: 42vh; }
    .filter-bar { max-width: calc(100vw - 24px); top: 102px; }
  }
</style>
</head>
<body>

<header>
  <div class="brand">
    <h1 id="ui-title">Weighing Worldviews — Visual Atlas</h1>
    <div class="sub" id="ui-subtitle">Interactive Map of All 23 Worldviews, Evidence Clusters, Stress-Tests &amp; Math</div>
  </div>
  <div class="controls">
    <input type="text" id="search-box" placeholder="Search nodes, religions, math..." oninput="renderAtlas()" style="width:175px;">
    <div class="ctrl-group">
      <span class="ctrl-label" id="lbl-theme">Theme</span>
      <select id="sel-theme" onchange="setTheme(this.value)">
        <option value="celestial">Celestial Observatory</option>
        <option value="manuscript">Illuminated Manuscript</option>
        <option value="botanical">Botanical Glass</option>
        <option value="swiss">Swiss Editorial</option>
        <option value="aurora">Nocturne Aurora</option>
      </select>
    </div>
    <div class="ctrl-group">
      <span class="ctrl-label" id="lbl-lang">Language</span>
      <select id="sel-lang" onchange="setLanguage(this.value)"></select>
    </div>
    <button class="btn btn-primary" id="btn-tour" onclick="toggleTour()">▶ Guided Tour</button>
    <button class="btn" id="btn-add" onclick="openModal(null)">+ Add Node</button>
    <button class="btn" id="btn-chime" onclick="toggleChimes()">♪ Chimes: On</button>
    <a class="btn" id="btn-book" href="index.html">Read Book</a>
    <a class="btn" id="btn-eng" href="engine.html">Open Calculator</a>
  </div>
</header>

<div class="filter-bar" id="filter-bar"></div>

<div id="stage-wrap">
  <canvas id="starfield"></canvas>
  <svg id="atlas-svg" viewBox="-820 -560 1640 1120">
    <g id="viewport">
      <g id="layer-theme-art"></g>
      <g id="layer-halos"></g>
      <g id="layer-edges"></g>
      <g id="layer-nodes"></g>
    </g>
  </svg>
</div>

<aside id="inspector">
  <div class="insp-head">
    <div class="insp-top">
      <span class="insp-badge" id="insp-group-badge">Core</span>
      <span style="font-size:0.74rem; color:var(--muted);" id="insp-section">§9.22</span>
    </div>
    <div class="insp-title" id="insp-title">Weighing Worldviews</div>
    <div class="insp-meta">
      <span><strong id="lbl-metric">Key Figure</strong>: <span id="insp-metric">—</span></span>
    </div>
  </div>
  <div class="insp-body">
    <div class="speech-bar">
      <button class="btn btn-primary" id="btn-speak" onclick="speakSelected()">🔊 Speak Node</button>
      <button class="btn" id="btn-stop" onclick="stopSpeech()">■ Stop</button>
      <label style="font-size:0.74rem; color:var(--muted); margin-left:auto; display:flex; align-items:center; gap:5px;">
        <span id="lbl-speed">Speed</span>
        <input type="range" id="speech-rate" min="0.8" max="1.35" step="0.05" value="1.0" style="width:68px;">
      </label>
    </div>
    <div class="summary-box" id="insp-summary"></div>
    <div class="detail-text" id="insp-detail"></div>
    <div>
      <div class="conn-title" id="lbl-conn">Connected To</div>
      <div class="conn-chips" id="insp-conns"></div>
    </div>
  </div>
  <div class="insp-foot">
    <div style="display:flex; gap:6px;">
      <button class="btn" id="btn-edit" onclick="openModal(SELECTED_ID)">Edit</button>
      <button class="btn btn-danger" id="btn-del" onclick="deleteSelected()">Remove</button>
    </div>
    <div style="display:flex; gap:6px;">
      <button class="btn" id="btn-export" onclick="exportMap()">Export</button>
      <button class="btn" id="btn-import" onclick="document.getElementById('import-file').click()">Import</button>
      <button class="btn" id="btn-reset" onclick="resetMap()">Reset</button>
      <input type="file" id="import-file" accept=".json" style="display:none;" onchange="importMap(event)">
    </div>
  </div>
</aside>

<footer>
  <span id="ui-disclaimer">Comparative scale only — not objective truth measurements. Click any glowing node to explore &amp; listen. Summaries are rounded; the detail panel gives exact figures.</span>
  <div class="zoom-controls">
    <button class="btn" onclick="zoomBy(1.22)">+</button>
    <button class="btn" onclick="zoomBy(0.82)">−</button>
    <button class="btn" id="btn-fit" onclick="resetView()">Fit Map</button>
  </div>
</footer>

<div class="modal-bg" id="node-modal">
  <div class="modal">
    <h3 id="modal-heading">Add Custom Node</h3>
    <div class="form-row">
      <label id="ml-title">Title</label>
      <input type="text" id="f-title" placeholder="e.g., Stoic Pantheism">
    </div>
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
      <div class="form-row">
        <label id="ml-group">Territory</label>
        <select id="f-group"></select>
      </div>
      <div class="form-row">
        <label id="ml-metric">Badge / Metric</label>
        <input type="text" id="f-metric" placeholder="e.g., Custom Idea">
      </div>
    </div>
    <div class="form-row">
      <label id="ml-section">Section / Source</label>
      <input type="text" id="f-section" placeholder="e.g., Reader Note">
    </div>
    <div class="form-row">
      <label id="ml-summary">Short Summary (spoken aloud)</label>
      <textarea id="f-summary" placeholder="Plain-English explanation read aloud when clicked..."></textarea>
    </div>
    <div class="form-row">
      <label id="ml-detail">Deep Explanation</label>
      <textarea id="f-detail" placeholder="Additional context, sources, or thoughts..."></textarea>
    </div>
    <div class="modal-actions">
      <button class="btn" id="btn-cancel" onclick="closeModal()">Cancel</button>
      <button class="btn btn-primary" id="btn-save" onclick="saveModal()">Save Node</button>
    </div>
  </div>
</div>

<script>
const DEFAULT_DATA = __DATA_JSON__;
const STORAGE_KEY = "weighing_worldviews_atlas_v1";

let DATA = loadSavedData();
let LANG = "en";
let ACTIVE_GROUP = "all";
let SELECTED_ID = "hub";
let CHIMES_ON = true;
let TOUR_ACTIVE = false;
let TOUR_IDX = 0;
let EDITING_ID = null;

// Pan/Zoom state
let view = { x: 0, y: 0, scale: 1.0 };
let isPanning = false;
let panStart = { x: 0, y: 0 };

// Audio chime (Web Audio API — zero external files)
let audioCtx = null;
function playChime(freq = 440) {
  if (!CHIMES_ON) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(0.055, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + 0.55);
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(); osc.stop(audioCtx.currentTime + 0.56);
  } catch (e) {}
}

function loadSavedData() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (parsed && Array.isArray(parsed.nodes) && parsed.nodes.length > 0) {
        return { ...DEFAULT_DATA, nodes: parsed.nodes };
      }
    }
  } catch (e) {}
  return JSON.parse(JSON.stringify(DEFAULT_DATA));
}
function persistData() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify({ nodes: DATA.nodes })); } catch (e) {}
}

function tField(obj) {
  if (!obj) return "";
  if (typeof obj === "string") return obj;
  return obj[LANG] || obj["en"] || Object.values(obj)[0] || "";
}
function ui(key) {
  return (DATA.languages[LANG] && DATA.languages[LANG].ui[key]) || DATA.languages.en.ui[key] || key;
}
function groupById(gid) {
  return DATA.groups.find(g => g.id === gid) || DATA.groups[0];
}

// Starfield background for Celestial & Aurora themes
function initStars() {
  const c = document.getElementById('starfield');
  const ctx = c.getContext('2d');
  let w, h, stars = [];
  function resize() {
    w = c.width = window.innerWidth;
    h = c.height = window.innerHeight;
    stars = Array.from({ length: 140 }, () => ({
      x: Math.random() * w, y: Math.random() * h,
      r: Math.random() * 1.4 + 0.3,
      a: Math.random() * Math.PI * 2,
      s: Math.random() * 0.015 + 0.004
    }));
  }
  resize();
  window.addEventListener('resize', resize);
  function draw() {
    ctx.clearRect(0, 0, w, h);
    stars.forEach(st => {
      st.a += st.s;
      const alpha = 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(st.a));
      ctx.fillStyle = `rgba(226, 238, 255, ${alpha.toFixed(2)})`;
      ctx.beginPath(); ctx.arc(st.x, st.y, st.r, 0, Math.PI * 2); ctx.fill();
    });
    requestAnimationFrame(draw);
  }
  draw();
}

function initLanguageDropdown() {
  const sel = document.getElementById('sel-lang');
  sel.innerHTML = Object.entries(DATA.languages).map(([code, l]) =>
    `<option value="${code}">${l.name}</option>`
  ).join("");
  sel.value = LANG;
}

function renderThemeArt(theme) {
  const g = document.getElementById('layer-theme-art');
  if (!g) return;
  let s = '';
  if (theme === 'celestial') {
    // Astronomical astrolabe & meridian rings
    [220, 390, 560, 730].forEach(r => {
      s += `<circle cx="0" cy="0" r="${r}" fill="none" stroke="#94B2DA" stroke-opacity="0.11" stroke-width="1" stroke-dasharray="4 8"/>`;
    });
    for (let a = 0; a < 180; a += 30) {
      const rad = a * Math.PI / 180, x = 760 * Math.cos(rad), y = 760 * Math.sin(rad);
      s += `<line x1="${-x}" y1="${-y}" x2="${x}" y2="${y}" stroke="#E2A45B" stroke-opacity="0.08" stroke-width="1"/>`;
    }
  } else if (theme === 'manuscript') {
    // Illuminated parchment double border + antique compass rose & balance beam
    s += `<rect x="-780" y="-520" width="1560" height="1040" fill="none" stroke="#B07D2B" stroke-opacity="0.28" stroke-width="2"/>`;
    s += `<rect x="-768" y="-508" width="1536" height="1016" fill="none" stroke="#9E3325" stroke-opacity="0.18" stroke-width="1"/>`;
    s += `<circle cx="0" cy="0" r="340" fill="none" stroke="#B07D2B" stroke-opacity="0.18" stroke-width="1.5"/>`;
    s += `<line x1="-680" y1="0" x2="680" y2="0" stroke="#9E3325" stroke-opacity="0.12" stroke-width="1.4"/>`;
  } else if (theme === 'botanical') {
    // Organic Fibonacci petal / botanical leaf-vein arcs
    for (let i = 0; i < 12; i++) {
      const ang = i * 30;
      s += `<ellipse cx="0" cy="0" rx="540" ry="185" transform="rotate(${ang})" fill="none" stroke="#1E7A6E" stroke-opacity="0.09" stroke-width="1.2"/>`;
    }
  } else if (theme === 'swiss') {
    // Crisp Bauhaus architectural grid & golden-ratio circles
    for (let x = -720; x <= 720; x += 120) s += `<line x1="${x}" y1="-520" x2="${x}" y2="520" stroke="#0F172A" stroke-opacity="0.05" stroke-width="1"/>`;
    for (let y = -480; y <= 480; y += 120) s += `<line x1="-760" y1="${y}" x2="760" y2="${y}" stroke="#0F172A" stroke-opacity="0.05" stroke-width="1"/>`;
    s += `<circle cx="0" cy="0" r="460" fill="none" stroke="#1D4ED8" stroke-opacity="0.09" stroke-width="1.6"/>`;
    s += `<circle cx="0" cy="0" r="284" fill="none" stroke="#DC2626" stroke-opacity="0.08" stroke-width="1.2"/>`;
  } else if (theme === 'aurora') {
    // Flowing luminous aurora wave ribbons
    for (let k = -3; k <= 3; k++) {
      const y0 = k * 95;
      s += `<path d="M -820 ${y0} Q -410 ${y0 - 110} 0 ${y0} T 820 ${y0}" fill="none" stroke="${k % 2 === 0 ? '#C084FC' : '#38BDF8'}" stroke-opacity="0.13" stroke-width="2.2"/>`;
    }
  }
  g.innerHTML = s;
}

function setTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  renderThemeArt(theme);
  playChime(523.25);
}

function setLanguage(code) {
  LANG = code;
  stopSpeech();
  const isRtl = DATA.languages[LANG].rtl;
  document.documentElement.setAttribute('dir', isRtl ? 'rtl' : 'ltr');
  document.documentElement.setAttribute('lang', LANG);
  applyUIText();
  renderFilterBar();
  renderAtlas();
  selectNode(SELECTED_ID, false);
}

function applyUIText() {
  document.getElementById('ui-title').textContent = ui('title');
  document.getElementById('ui-subtitle').textContent = ui('subtitle');
  document.getElementById('lbl-theme').textContent = ui('theme');
  document.getElementById('lbl-lang').textContent = ui('language');
  document.getElementById('search-box').placeholder = ui('search');
  document.getElementById('btn-tour').textContent = TOUR_ACTIVE ? ("■ " + ui('tour_stop')) : ("▶ " + ui('tour'));
  document.getElementById('btn-add').textContent = ui('add_node');
  document.getElementById('btn-chime').textContent = `♪ ${ui('sound_fx')}: ${CHIMES_ON ? 'On' : 'Off'}`;
  document.getElementById('btn-book').textContent = ui('back_book');
  document.getElementById('btn-eng').textContent = ui('open_engine');
  document.getElementById('lbl-metric').textContent = ui('metric');
  document.getElementById('btn-speak').textContent = "🔊 " + ui('speak');
  document.getElementById('btn-stop').textContent = "■ " + ui('stop');
  document.getElementById('lbl-speed').textContent = ui('speed');
  document.getElementById('lbl-conn').textContent = ui('connections');
  document.getElementById('btn-edit').textContent = ui('edit_node');
  document.getElementById('btn-del').textContent = ui('delete_node');
  document.getElementById('btn-export').textContent = ui('export_json');
  document.getElementById('btn-import').textContent = ui('import_json');
  document.getElementById('btn-reset').textContent = ui('reset_map');
  document.getElementById('ui-disclaimer').textContent = ui('disclaimer');
  document.getElementById('btn-fit').textContent = ui('zoom_fit');
  document.getElementById('ml-title').textContent = ui('field_title');
  document.getElementById('ml-group').textContent = ui('field_group');
  document.getElementById('ml-metric').textContent = ui('field_metric');
  document.getElementById('ml-section').textContent = ui('field_section');
  document.getElementById('ml-summary').textContent = ui('field_summary');
  document.getElementById('ml-detail').textContent = ui('field_detail');
  document.getElementById('btn-save').textContent = ui('save');
  document.getElementById('btn-cancel').textContent = ui('cancel');
}

function renderFilterBar() {
  const bar = document.getElementById('filter-bar');
  let html = `<button class="pill ${ACTIVE_GROUP === 'all' ? 'active' : ''}" onclick="filterGroup('all')">${ui('all_groups')}</button>`;
  DATA.groups.forEach(g => {
    html += `<button class="pill ${ACTIVE_GROUP === g.id ? 'active' : ''}" onclick="filterGroup('${g.id}')"><span class="dot" style="background:${g.color}"></span>${tField(g.label)}</button>`;
  });
  bar.innerHTML = html;
}

function filterGroup(gid) {
  ACTIVE_GROUP = gid;
  renderFilterBar();
  renderAtlas();
  playChime(392.0);
}

function renderAtlas() {
  const q = document.getElementById('search-box').value.trim().toLowerCase();
  const halosG = document.getElementById('layer-halos');
  const edgesG = document.getElementById('layer-edges');
  const nodesG = document.getElementById('layer-nodes');
  halosG.innerHTML = ""; edgesG.innerHTML = ""; nodesG.innerHTML = "";

  const NS = "http://www.w3.org/2000/svg";
  const nodeMap = Object.fromEntries(DATA.nodes.map(n => [n.id, n]));

  // 1. Soft territory halos & labels
  DATA.groups.forEach(g => {
    const members = DATA.nodes.filter(n => n.group === g.id);
    if (!members.length) return;
    const cx = members.reduce((a, n) => a + n.x, 0) / members.length;
    const cy = members.reduce((a, n) => a + n.y, 0) / members.length;
    const maxD = Math.max(115, ...members.map(n => Math.hypot(n.x - cx, n.y - cy) + 65));

    const c = document.createElementNS(NS, "circle");
    c.setAttribute("cx", cx); c.setAttribute("cy", cy); c.setAttribute("r", maxD);
    c.setAttribute("fill", g.color); c.setAttribute("fill-opacity", "var(--halo-op)");
    c.setAttribute("stroke", g.color); c.setAttribute("stroke-opacity", "0.22");
    c.setAttribute("stroke-dasharray", "5 6"); c.setAttribute("stroke-width", "1.1");
    halosG.appendChild(c);

    const lbl = document.createElementNS(NS, "text");
    lbl.setAttribute("x", cx); lbl.setAttribute("y", cy - maxD + 18);
    lbl.setAttribute("fill", g.color); lbl.setAttribute("class", "group-label");
    lbl.textContent = tField(g.label);
    halosG.appendChild(lbl);
  });

  // Visibility filter
  const matches = new Set(DATA.nodes.filter(n => {
    const gOk = (ACTIVE_GROUP === 'all' || n.group === ACTIVE_GROUP);
    const text = (tField(n.title) + " " + tField(n.summary) + " " + (n.detail || "") + " " + (n.metric || "")).toLowerCase();
    const qOk = (!q || text.includes(q));
    return gOk && qOk;
  }).map(n => n.id));

  // 2. Curved constellation edges (deduplicated)
  const seenEdges = new Set();
  DATA.nodes.forEach(n => {
    (n.connections || []).forEach(tid => {
      const t = nodeMap[tid];
      if (!t) return;
      const key = [n.id, t.id].sort().join("--");
      if (seenEdges.has(key)) return;
      seenEdges.add(key);

      const mx = (n.x + t.x) / 2 + (t.y - n.y) * 0.08;
      const my = (n.y + t.y) / 2 - (t.x - n.x) * 0.08;
      const path = document.createElementNS(NS, "path");
      path.setAttribute("d", `M ${n.x} ${n.y} Q ${mx} ${my} ${t.x} ${t.y}`);
      let cls = "edge-line";
      if (n.id === SELECTED_ID || t.id === SELECTED_ID) cls += " highlighted";
      else if (!matches.has(n.id) && !matches.has(t.id)) cls += " dimmed";
      path.setAttribute("class", cls);
      edgesG.appendChild(path);
    });
  });

  // 3. Glowing interactive nodes
  DATA.nodes.forEach((n, idx) => {
    const grp = groupById(n.group);
    const g = document.createElementNS(NS, "g");
    let cls = "node-g";
    if (n.id === SELECTED_ID) cls += " selected";
    if (!matches.has(n.id)) cls += " dimmed";
    g.setAttribute("class", cls);
    g.setAttribute("style", `color:${grp.color};`);
    g.onclick = (e) => { e.stopPropagation(); selectNode(n.id, true); };

    // Outer pulse ring on selected node
    if (n.id === SELECTED_ID) {
      const ring = document.createElementNS(NS, "circle");
      ring.setAttribute("cx", n.x); ring.setAttribute("cy", n.y); ring.setAttribute("r", n.r + 8);
      ring.setAttribute("fill", "none"); ring.setAttribute("stroke", grp.color);
      ring.setAttribute("stroke-width", "1.6"); ring.setAttribute("stroke-opacity", "0.55");
      g.appendChild(ring);
    }

    const circle = document.createElementNS(NS, "circle");
    circle.setAttribute("cx", n.x); circle.setAttribute("cy", n.y); circle.setAttribute("r", n.r);
    circle.setAttribute("stroke", grp.color);
    circle.setAttribute("class", "node-circle");
    g.appendChild(circle);

    // Center dot
    const coreDot = document.createElementNS(NS, "circle");
    coreDot.setAttribute("cx", n.x); coreDot.setAttribute("cy", n.y); coreDot.setAttribute("r", Math.max(4, n.r * 0.22));
    coreDot.setAttribute("fill", grp.color); coreDot.setAttribute("fill-opacity", "0.88");
    g.appendChild(coreDot);

    // Title below node
    const title = document.createElementNS(NS, "text");
    title.setAttribute("x", n.x); title.setAttribute("y", n.y + n.r + 16);
    title.setAttribute("class", "node-title");
    title.textContent = tField(n.title);
    g.appendChild(title);

    // Metric below title
    if (n.metric) {
      const met = document.createElementNS(NS, "text");
      met.setAttribute("x", n.x); met.setAttribute("y", n.y + n.r + 30);
      met.setAttribute("class", "node-metric");
      met.textContent = n.metric;
      g.appendChild(met);
    }

    nodesG.appendChild(g);
  });

  updateTransform();
}

function selectNode(id, withSound = true) {
  const n = DATA.nodes.find(x => x.id === id) || DATA.nodes[0];
  if (!n) return;
  SELECTED_ID = n.id;
  const grp = groupById(n.group);

  // Pentatonic chime mapped by group index
  if (withSound) {
    const notes = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33];
    const gi = DATA.groups.findIndex(g => g.id === n.group);
    playChime(notes[Math.max(0, gi) % notes.length]);
  }

  const badge = document.getElementById('insp-group-badge');
  badge.textContent = tField(grp.label);
  badge.style.background = grp.color + "26";
  badge.style.color = grp.color;
  badge.style.border = `1px solid ${grp.color}66`;

  document.getElementById('insp-section').textContent = n.section || "";
  document.getElementById('insp-title').textContent = tField(n.title);
  document.getElementById('insp-metric').textContent = n.metric || "—";
  document.getElementById('insp-summary').textContent = tField(n.summary);
  document.getElementById('insp-detail').textContent = n.detail || "";

  const conns = document.getElementById('insp-conns');
  const nodeMap = Object.fromEntries(DATA.nodes.map(x => [x.id, x]));
  conns.innerHTML = (n.connections || [])
    .filter(cid => nodeMap[cid])
    .map(cid => `<button class="chip" onclick="focusNode('${cid}')">${tField(nodeMap[cid].title)}</button>`)
    .join("");

  renderAtlas();
}

function focusNode(id) {
  const n = DATA.nodes.find(x => x.id === id);
  if (!n) return;
  // Center camera smoothly on node (shifted slightly left to leave room for right drawer)
  view.x = -n.x * view.scale - 140;
  view.y = -n.y * view.scale;
  selectNode(id, true);
}

// --- MULTILINGUAL SPEECH & GUIDED TOUR ---
function pickVoice(bcp47) {
  const voices = window.speechSynthesis ? window.speechSynthesis.getVoices() : [];
  if (!voices.length) return null;
  const base = bcp47.split('-')[0].toLowerCase();
  return voices.find(v => v.lang.toLowerCase() === bcp47.toLowerCase()) ||
         voices.find(v => v.lang.toLowerCase().startsWith(base)) ||
         null;
}

function speakText(text, onEnd) {
  if (!('speechSynthesis' in window)) {
    alert(ui('no_speech'));
    return;
  }
  window.speechSynthesis.cancel();
  // Rounded figures show as ~43%; speak them without the tilde.
  const u = new SpeechSynthesisUtterance(text.replace(/~/g, ''));
  const bcp = DATA.languages[LANG].speech;
  u.lang = bcp;
  const v = pickVoice(bcp);
  if (v) u.voice = v;
  u.rate = parseFloat(document.getElementById('speech-rate').value) || 1.0;
  if (onEnd) u.onend = onEnd;
  window.speechSynthesis.speak(u);
}

function speakSelected() {
  const n = DATA.nodes.find(x => x.id === SELECTED_ID);
  if (!n) return;
  const script = `${tField(n.title)}. ${tField(n.summary)}`;
  speakText(script);
}

function stopSpeech() {
  TOUR_ACTIVE = false;
  document.getElementById('btn-tour').textContent = "▶ " + ui('tour');
  document.getElementById('btn-tour').classList.remove('btn-active');
  if ('speechSynthesis' in window) window.speechSynthesis.cancel();
}

const TOUR_ORDER = ["hub", "q1", "q2", "q3", "ladder", "nat_unsim", "perfect_theism", "religions", "order_ev", "mind_ev", "suffering_ev", "rarity_cascade", "bostrom", "equal5", "pareto", "montecarlo", "quantum_wall", "bell_test", "permissiveness"];

function toggleTour() {
  if (TOUR_ACTIVE) { stopSpeech(); return; }
  TOUR_ACTIVE = true;
  TOUR_IDX = 0;
  const btn = document.getElementById('btn-tour');
  btn.textContent = "■ " + ui('tour_stop');
  btn.classList.add('btn-active');
  stepTour();
}

function stepTour() {
  if (!TOUR_ACTIVE) return;
  const existing = TOUR_ORDER.filter(id => DATA.nodes.some(n => n.id === id));
  if (TOUR_IDX >= existing.length) { stopSpeech(); return; }
  const nid = existing[TOUR_IDX++];
  view.scale = 1.15;
  focusNode(nid);
  const n = DATA.nodes.find(x => x.id === nid);
  speakText(`${tField(n.title)}. ${tField(n.summary)}`, () => {
    if (TOUR_ACTIVE) setTimeout(stepTour, 650);
  });
}

function toggleChimes() {
  CHIMES_ON = !CHIMES_ON;
  document.getElementById('btn-chime').textContent = `♪ ${ui('sound_fx')}: ${CHIMES_ON ? 'On' : 'Off'}`;
  if (CHIMES_ON) playChime(523.25);
}

// --- PAN & ZOOM ---
function updateTransform() {
  document.getElementById('viewport').setAttribute('transform', `translate(${view.x}, ${view.y}) scale(${view.scale})`);
}
function zoomBy(factor) {
  view.scale = Math.max(0.45, Math.min(2.6, view.scale * factor));
  updateTransform();
}
function resetView() {
  view = { x: -110, y: 0, scale: 0.92 };
  updateTransform();
}
const wrap = document.getElementById('stage-wrap');
wrap.addEventListener('mousedown', e => {
  isPanning = true;
  panStart = { x: e.clientX - view.x, y: e.clientY - view.y };
});
window.addEventListener('mousemove', e => {
  if (!isPanning) return;
  view.x = e.clientX - panStart.x;
  view.y = e.clientY - panStart.y;
  updateTransform();
});
window.addEventListener('mouseup', () => { isPanning = false; });
wrap.addEventListener('wheel', e => {
  e.preventDefault();
  zoomBy(e.deltaY < 0 ? 1.1 : 0.91);
}, { passive: false });

// --- EASY ADD / EDIT / REMOVE / EXPORT / IMPORT ---
function openModal(id) {
  EDITING_ID = id;
  const gSel = document.getElementById('f-group');
  gSel.innerHTML = DATA.groups.map(g => `<option value="${g.id}">${tField(g.label)}</option>`).join("");
  if (id) {
    const n = DATA.nodes.find(x => x.id === id);
    document.getElementById('modal-heading').textContent = ui('edit_node_title');
    document.getElementById('f-title').value = tField(n.title);
    gSel.value = n.group;
    document.getElementById('f-metric').value = n.metric || "";
    document.getElementById('f-section').value = n.section || "";
    document.getElementById('f-summary').value = tField(n.summary);
    document.getElementById('f-detail').value = n.detail || "";
  } else {
    document.getElementById('modal-heading').textContent = ui('new_node_title');
    document.getElementById('f-title').value = "";
    gSel.value = ACTIVE_GROUP === 'all' ? 'worldviews' : ACTIVE_GROUP;
    document.getElementById('f-metric').value = "";
    document.getElementById('f-section').value = "Custom Note";
    document.getElementById('f-summary').value = "";
    document.getElementById('f-detail').value = "";
  }
  document.getElementById('node-modal').classList.add('open');
}
function closeModal() { document.getElementById('node-modal').classList.remove('open'); }
function saveModal() {
  const titleVal = document.getElementById('f-title').value.trim();
  if (!titleVal) return;
  const grpId = document.getElementById('f-group').value;
  const metricVal = document.getElementById('f-metric').value.trim();
  const secVal = document.getElementById('f-section').value.trim();
  const sumVal = document.getElementById('f-summary').value.trim();
  const detVal = document.getElementById('f-detail').value.trim();

  if (EDITING_ID) {
    const n = DATA.nodes.find(x => x.id === EDITING_ID);
    if (typeof n.title === 'object') n.title[LANG] = titleVal; else n.title = titleVal;
    if (typeof n.summary === 'object') n.summary[LANG] = sumVal; else n.summary = sumVal;
    n.group = grpId; n.metric = metricVal; n.section = secVal; n.detail = detVal;
    persistData(); closeModal(); selectNode(n.id, true);
  } else {
    const grp = groupById(grpId);
    const angle = Math.random() * Math.PI * 2;
    const dist = 110 + Math.random() * 80;
    const newId = "custom_" + Date.now();
    const newNode = {
      id: newId, group: grpId,
      x: Math.round(grp.cx + Math.cos(angle) * dist),
      y: Math.round(grp.cy + Math.sin(angle) * dist),
      r: 22, metric: metricVal || "Custom", section: secVal || "Custom",
      title: { [LANG]: titleVal, en: titleVal },
      summary: { [LANG]: sumVal || titleVal, en: sumVal || titleVal },
      detail: detVal,
      connections: [SELECTED_ID || "hub"]
    };
    DATA.nodes.push(newNode);
    persistData(); closeModal(); focusNode(newId);
  }
}

function deleteSelected() {
  if (DATA.nodes.length <= 1) return;
  DATA.nodes = DATA.nodes.filter(n => n.id !== SELECTED_ID);
  DATA.nodes.forEach(n => { n.connections = (n.connections || []).filter(c => c !== SELECTED_ID); });
  persistData();
  selectNode(DATA.nodes[0].id, true);
}

function exportMap() {
  const blob = new Blob([JSON.stringify(DATA, null, 2)], { type: "application/json" });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob);
  a.download = "weighing_worldviews_atlas.json"; a.click();
}
function importMap(ev) {
  const file = ev.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const parsed = JSON.parse(reader.result);
      if (parsed && Array.isArray(parsed.nodes)) {
        DATA.nodes = parsed.nodes;
        persistData();
        selectNode(DATA.nodes[0].id, true);
      }
    } catch (e) { alert("Invalid JSON file."); }
  };
  reader.readAsText(file);
}
function resetMap() {
  localStorage.removeItem(STORAGE_KEY);
  DATA = JSON.parse(JSON.stringify(DEFAULT_DATA));
  ACTIVE_GROUP = "all";
  renderFilterBar();
  resetView();
  selectNode("hub", true);
}

// Init
if ('speechSynthesis' in window) {
  window.speechSynthesis.onvoiceschanged = () => {};
}
initStars();
initLanguageDropdown();
renderThemeArt('celestial');
applyUIText();
renderFilterBar();
resetView();
selectNode("hub", false);
</script>
</body>
</html>
"""

html_out = HTML_TEMPLATE.replace("__DATA_JSON__", DATA_JSON)
with open(OUT_ATLAS, "w", encoding="utf-8") as f:
    f.write(html_out)
os.makedirs(os.path.dirname(OUT_DOCS), exist_ok=True)
shutil.copy2(OUT_ATLAS, OUT_DOCS)
print(f"Built {OUT_ATLAS} ({os.path.getsize(OUT_ATLAS):,} bytes) and copied to {OUT_DOCS}")
