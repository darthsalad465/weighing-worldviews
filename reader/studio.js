/**
 * Weighing Worldviews — Shared Reader Studio (v1)
 * Provides:
 *   1. Live 12-language translation (with RTL + local caching + audio language sync)
 *   2. Persistent text highlighting + comments + Notes drawer + Markdown export
 *   3. Full Custom Color Studio (Background, Text, Accent, Panel, Audio Spotlight, Focus Bold)
 *   4. Word-by-word Focus Mode audio highlighting helpers (for ADHD / neurodivergent readers)
 */
(function () {
  const LANGS = [
    ['en', 'English', 'en-US', false],
    ['es', 'Español', 'es-ES', false],
    ['fr', 'Français', 'fr-FR', false],
    ['de', 'Deutsch', 'de-DE', false],
    ['pt', 'Português', 'pt-BR', false],
    ['it', 'Italiano', 'it-IT', false],
    ['ar', 'العربية', 'ar-SA', true],
    ['zh-CN', '中文 (简体)', 'zh-CN', false],
    ['ja', '日本語', 'ja-JP', false],
    ['hi', 'हिन्दी', 'hi-IN', false],
    ['ru', 'Русский', 'ru-RU', false],
    ['ko', '한국어', 'ko-KR', false]
  ];
  const HL_COLORS = [
    { name: 'Gold', hex: '#ffe066' },
    { name: 'Mint', hex: '#b2f2bb' },
    { name: 'Sky', hex: '#a5d8ff' },
    { name: 'Rose', hex: '#ffc9c9' },
    { name: 'Lavender', hex: '#d0bfff' }
  ];
  const NOTES_KEY = 'ww-notes-v1';
  const COLOR_KEY = 'ww-colors-v1';
  const LANG_KEY = 'ww-lang-v1';

  let cfg = {};
  let currentLang = 'en';
  let notes = [];
  let customColors = {};
  let translateAbort = 0;

  function loadJSON(key, fallback) {
    try { return JSON.parse(localStorage.getItem(key) || 'null') || fallback; } catch (e) { return fallback; }
  }
  function saveJSON(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
  }
  function escH(s) {
    return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }
  function hexToRgba(hex, a) {
    const m = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex || '');
    if (!m) return `rgba(226,164,91,${a})`;
    return `rgba(${parseInt(m[1], 16)},${parseInt(m[2], 16)},${parseInt(m[3], 16)},${a})`;
  }

  /* ---------- 1. STYLES ---------- */
  function injectStyles() {
    if (document.getElementById('ww-studio-css')) return;
    const st = document.createElement('style');
    st.id = 'ww-studio-css';
    st.textContent = `
      .tts-w{border-radius:3px;transition:background .09s ease,box-shadow .09s ease}
      .tts-w.speaking{background:var(--tts-hl-bg,rgba(226,164,91,.42));box-shadow:0 0 0 2px var(--tts-hl-ring,rgba(226,164,91,.28));color:var(--ink,inherit)}
      .tts-s.speaking{background:var(--tts-hl-bg,rgba(226,164,91,.30))!important;box-shadow:0 0 0 3px var(--tts-hl-ring,rgba(226,164,91,.22))!important}
      .bf{color:var(--bf-col,inherit)}
      mark.ww-hl{padding:1px 2px;border-radius:3px;cursor:pointer;color:#111827;position:relative;transition:filter .15s}
      mark.ww-hl:hover{filter:brightness(.94)}
      mark.ww-hl[data-has-note="1"]::after{content:"💬";font-size:.72em;margin-left:2px;vertical-align:super;opacity:.85}
      #ww-hl-pop{position:fixed;z-index:900;background:#102235;color:#fff;border:1px solid rgba(255,255,255,.18);
        border-radius:12px;padding:7px 9px;box-shadow:0 10px 28px rgba(0,0,0,.35);display:none;align-items:center;gap:6px;
        font-family:Inter,"Segoe UI",system-ui,sans-serif;font-size:12.5px}
      #ww-hl-pop.open{display:flex;flex-wrap:wrap;max-width:310px}
      #ww-hl-pop .sw{width:22px;height:22px;border-radius:50%;border:2px solid rgba(255,255,255,.65);cursor:pointer;padding:0;flex:none}
      #ww-hl-pop .sw:hover{transform:scale(1.12)}
      #ww-hl-pop .pbtn{background:rgba(255,255,255,.14);color:#fff;border:1px solid rgba(255,255,255,.22);border-radius:7px;
        padding:4px 8px;font-size:12px;font-weight:600;cursor:pointer}
      #ww-hl-pop .pbtn:hover{background:rgba(255,255,255,.24)}
      #ww-hl-pop .pbtn.del{background:rgba(220,38,38,.35);border-color:rgba(248,113,113,.5)}
      #ww-hl-pop input[type="color"]{width:24px;height:24px;border:0;background:none;padding:0;cursor:pointer;border-radius:50%}
      .ww-drawer-bg{position:fixed;inset:0;z-index:850;background:rgba(8,14,22,.48);display:none}
      .ww-drawer-bg.open{display:block}
      .ww-drawer{position:fixed;top:0;right:0;bottom:0;z-index:860;width:min(380px,94vw);background:var(--bg,#fff);color:var(--ink,#1c2631);
        border-left:1px solid var(--line,#dce2e8);box-shadow:-12px 0 36px rgba(0,0,0,.22);display:flex;flex-direction:column;
        transform:translateX(102%);transition:transform .24s ease;font-family:Inter,"Segoe UI",system-ui,sans-serif}
      .ww-drawer.open{transform:none}
      .ww-dh{display:flex;align-items:center;justify-content:space-between;padding:14px 16px;border-bottom:1px solid var(--line,#dce2e8)}
      .ww-dh b{font-size:15px}
      .ww-db{flex:1;overflow-y:auto;padding:14px 16px}
      .ww-df{padding:10px 16px;border-top:1px solid var(--line,#dce2e8);display:flex;gap:8px;flex-wrap:wrap}
      .ww-btn{background:var(--panel,#f1f4f7);color:var(--ink,#1c2631);border:1px solid var(--line,#dce2e8);border-radius:9px;
        padding:7px 12px;font-size:12.5px;font-weight:600;cursor:pointer}
      .ww-btn.pri{background:var(--acc,#1f6f78);color:#fff;border-color:transparent}
      .ww-note-card{border:1px solid var(--line,#dce2e8);border-radius:10px;padding:10px 12px;margin-bottom:10px;background:var(--panel,#f8fafc)}
      .ww-note-q{font-size:13px;line-height:1.45;padding:4px 8px;border-radius:6px;color:#111827;margin-bottom:6px;cursor:pointer}
      .ww-note-t{font-size:12.5px;line-height:1.45;white-space:pre-wrap;margin:4px 0 6px}
      .ww-note-meta{display:flex;align-items:center;justify-content:space-between;font-size:11px;opacity:.72}
      .ww-color-row{display:flex;align-items:center;justify-content:space-between;padding:9px 0;border-bottom:1px solid var(--line,#dce2e8);font-size:13.5px}
      .ww-color-row input[type="color"]{width:40px;height:30px;border:1px solid var(--line,#ccc);border-radius:7px;cursor:pointer;background:none;padding:2px}
      .ww-lang-bar{display:inline-flex;align-items:center;gap:5px}
      .ww-tr-toast{position:fixed;left:50%;top:64px;transform:translateX(-50%);z-index:880;background:#0F2437;color:#fff;
        padding:7px 14px;border-radius:999px;font:600 12.5px/1.2 Inter,system-ui,sans-serif;box-shadow:0 6px 20px rgba(0,0,0,.28);display:none}
      .ww-tr-toast.open{display:block}
      #ww-note-modal{position:fixed;inset:0;z-index:920;background:rgba(8,14,22,.55);display:none;align-items:center;justify-content:center;padding:16px}
      #ww-note-modal.open{display:flex}
      .ww-nm-box{width:min(420px,96vw);background:var(--bg,#fff);color:var(--ink,#1c2631);border-radius:14px;padding:16px;
        box-shadow:0 16px 44px rgba(0,0,0,.32);font-family:Inter,system-ui,sans-serif}
      .ww-nm-box textarea{width:100%;min-height:92px;border:1px solid var(--line,#cbd5e1);border-radius:9px;padding:10px;
        font:14px/1.45 Inter,system-ui,sans-serif;background:var(--panel,#f8fafc);color:var(--ink,#1c2631);margin:8px 0 12px;resize:vertical}
    `;
    document.head.appendChild(st);
  }

  /* ---------- 2. CUSTOM COLOR STUDIO ---------- */
  function applyCustomColors() {
    const r = document.documentElement;
    const c = customColors || {};
    const set = (v, val) => val ? r.style.setProperty(v, val) : r.style.removeProperty(v);
    set('--bg', c.bg);
    set('--paper', c.bg);
    set('--page', c.bg);
    set('--ink', c.ink);
    set('--text', c.ink);
    set('--acc', c.acc);
    set('--accent', c.acc);
    set('--navy', c.acc);
    set('--panel', c.panel);
    set('--bf-col', c.bf);
    if (c.hl) {
      r.style.setProperty('--tts-hl-bg', hexToRgba(c.hl, 0.38));
      r.style.setProperty('--tts-hl-ring', hexToRgba(c.hl, 0.24));
    } else {
      r.style.removeProperty('--tts-hl-bg');
      r.style.removeProperty('--tts-hl-ring');
    }
    if (c.bg) document.body.style.background = c.bg;
    else document.body.style.background = '';
    if (c.ink) document.body.style.color = c.ink;
    else document.body.style.color = '';
  }

  /* ---------- 3. LIVE 12-LANGUAGE TRANSLATION ---------- */
  function toast(msg, ms) {
    const el = document.getElementById('ww-tr-toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('open');
    clearTimeout(el._t);
    if (ms) el._t = setTimeout(() => el.classList.remove('open'), ms);
  }
  function hideToast() {
    const el = document.getElementById('ww-tr-toast');
    if (el) el.classList.remove('open');
  }

  function translationCacheKey(text, lang) {
    return 'wwtr:v2:' + lang + ':' + text;
  }

  async function translatePrimary(text, targetLang) {
    try {
      const url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=' +
        encodeURIComponent(targetLang) + '&dt=t&q=' + encodeURIComponent(text);
      const r = await fetch(url);
      if (!r.ok) return null;
      const data = await r.json();
      const out = (data[0] || []).map(x => x[0] || '').join('').trim();
      return out || null;
    } catch (e) { return null; }
  }

  // MyMemory limits q to 500 UTF-8 bytes. Split losslessly at word boundaries
  // where possible; keep the original paragraph if any part cannot be translated.
  function splitForFallback(text) {
    const encoder = new TextEncoder();
    const parts = [];
    let part = '', bytes = 0;
    for (const word of text.match(/\S+\s*|\s+/gu) || []) {
      const size = encoder.encode(word).length;
      if (size > 480) {
        if (part) parts.push(part);
        part = ''; bytes = 0;
        for (const ch of word) {
          const n = encoder.encode(ch).length;
          if (bytes + n > 480) { parts.push(part); part = ''; bytes = 0; }
          part += ch; bytes += n;
        }
      } else {
        if (part && bytes + size > 480) { parts.push(part); part = ''; bytes = 0; }
        part += word; bytes += size;
      }
    }
    if (part) parts.push(part);
    return parts;
  }

  async function translateChunk(text, targetLang, tryPrimary = true) {
    const cacheKey = translationCacheKey(text, targetLang);
    try {
      const hit = sessionStorage.getItem(cacheKey);
      if (hit) return hit;
    } catch (e) {}
    let result = tryPrimary ? await translatePrimary(text, targetLang) : null;
    if (!result) {
      const translated = [];
      try {
        for (const part of splitForFallback(text)) {
          if (!part.trim()) continue;
          const r = await fetch('https://api.mymemory.translated.net/get?q=' +
            encodeURIComponent(part.trim()) + '&langpair=en|' + encodeURIComponent(targetLang));
          if (!r.ok) return null;
          const response = await r.json();
          const out = response.responseData?.translatedText?.trim();
          if (Number(response.responseStatus) !== 200 || !out) return null;
          translated.push(out);
        }
        result = translated.join(' ').trim() || null;
      } catch (e) { return null; }
    }
    if (result) {
      try { sessionStorage.setItem(cacheKey, result); } catch (e) {}
    }
    return result;
  }

  async function translateRoot(lang) {
    const root = document.querySelector(cfg.rootSelector);
    if (!root) return;
    translateAbort++;
    const myRun = translateAbort;
    currentLang = lang || 'en';
    try { localStorage.setItem(LANG_KEY, currentLang); } catch (e) {}

    const meta = LANGS.find(l => l[0] === currentLang) || LANGS[0];
    root.setAttribute('dir', meta[3] ? 'rtl' : 'ltr');
    root.setAttribute('lang', currentLang);
    if (cfg.onLangChange) cfg.onLangChange(currentLang, meta[2]);

    const blocks = [...root.querySelectorAll('h1,h2,h3,p,figcaption,.call,.warn,.callout,.eyebrow,.subtitle,.lead')].filter(el => {
      if (el.closest('script,style,math,.embedded-engine-box,table')) return false;
      return el.textContent.trim().length > 1;
    });

    if (currentLang === 'en') {
      for (const el of blocks) {
        if (el.dataset.wwOrig !== undefined) {
          el.innerHTML = el.dataset.wwOrig;
          delete el.dataset.wwTrLang;
        }
      }
      reapplyHighlights();
      toast('English restored', 1500);
      return;
    }

    toast('Translating to ' + meta[1] + '…');
    // Save originals first
    const toDo = [];
    for (const el of blocks) {
      if (el.dataset.wwOrig === undefined) el.dataset.wwOrig = el.innerHTML;
      if (el.dataset.wwTrLang !== currentLang) toDo.push(el);
    }

    // Prioritize blocks currently near the viewport so reading feels instant!
    const vh = window.innerHeight || 800;
    toDo.sort((a, b) => {
      const ra = a.getBoundingClientRect().top, rb = b.getBoundingClientRect().top;
      const da = Math.abs(ra - vh * 0.3), db = Math.abs(rb - vh * 0.3);
      return da - db;
    });

    const SEP = '\n[[[WWSEP]]]\n';
    let done = 0;
    let failed = 0;
    let i = 0;
    while (i < toDo.length) {
      if (myRun !== translateAbort) return;
      const batch = [];
      let chars = 0;
      while (i < toDo.length && (batch.length === 0 || chars + toDo[i].textContent.length < 1300) && batch.length < 12) {
        const tmp = document.createElement('div');
        tmp.innerHTML = toDo[i].dataset.wwOrig;
        const plain = tmp.textContent.replace(/\s+/g, ' ').trim();
        batch.push({ el: toDo[i], plain });
        chars += plain.length + SEP.length;
        i++;
      }
      const joined = batch.map(b => b.plain).join(SEP);
      const translated = batch.length > 1 ? await translatePrimary(joined, currentLang) : null;
      if (myRun !== translateAbort) return;
      const parts = translated?.split(/\s*\[\[\[WWSEP\]\]\]\s*/);
      if (parts?.length === batch.length && parts.every(part => part.trim())) {
        for (let k = 0; k < batch.length; k++) {
          batch[k].el.textContent = parts[k].trim();
          batch[k].el.dataset.wwTrLang = currentLang;
        }
      } else {
        for (const b of batch) {
          if (myRun !== translateAbort) return;
          const part = await translateChunk(b.plain, currentLang);
          if (myRun !== translateAbort) return;
          if (part === null) {
            b.el.innerHTML = b.el.dataset.wwOrig;
            delete b.el.dataset.wwTrLang;
            failed++;
          } else {
            b.el.textContent = part;
            b.el.dataset.wwTrLang = currentLang;
          }
        }
      }
      done += batch.length;
      if (done < toDo.length) toast(`Translating (${meta[1]})… ${Math.round(done / toDo.length * 100)}%`);
    }
    if (myRun === translateAbort) {
      reapplyHighlights();
      if (failed) toast('Translation incomplete: ' + failed + ' text blocks stayed in English.', 6500);
      else toast('Translated to ' + meta[1], 1800);
    }
  }

  /* ---------- 4. HIGHLIGHTS & COMMENTS ---------- */
  let pendingRange = null;
  let editingNoteId = null;

  function getScope() {
    return cfg.getScopeKey ? cfg.getScopeKey() : (cfg.scopeId || 'default');
  }

  function applyHighlightToDOM(note) {
    const root = document.querySelector(cfg.rootSelector);
    if (!root || !note.text) return;
    if (root.querySelector(`mark.ww-hl[data-nid="${note.id}"]`)) return;
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        const p = n.parentElement;
        if (!p || p.closest('script,style,mark.ww-hl,button,code,math')) return NodeFilter.FILTER_REJECT;
        return n.data.includes(note.text) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
      }
    });
    const tn = walker.nextNode();
    if (!tn) return;
    const idx = tn.data.indexOf(note.text);
    if (idx < 0) return;
    const mid = tn.splitText(idx);
    mid.splitText(note.text.length);
    const m = document.createElement('mark');
    m.className = 'ww-hl';
    m.dataset.nid = note.id;
    m.dataset.hasNote = note.comment ? '1' : '0';
    m.style.background = note.color || '#ffe066';
    m.title = note.comment ? note.comment : 'Click to edit highlight or add comment';
    m.textContent = mid.data;
    mid.replaceWith(m);
  }

  function reapplyHighlights() {
    const sc = getScope();
    for (const n of notes) {
      if (n.scope === sc) applyHighlightToDOM(n);
    }
  }

  function createHighlightFromSelection(color, openComment) {
    if (!pendingRange) return;
    const txt = pendingRange.toString().trim();
    if (txt.length < 2) return;
    const id = 'n' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
    const note = {
      id,
      scope: getScope(),
      scopeLabel: cfg.getScopeLabel ? cfg.getScopeLabel() : getScope(),
      text: txt.slice(0, 400),
      color: color || '#ffe066',
      comment: '',
      ts: Date.now()
    };
    try {
      const m = document.createElement('mark');
      m.className = 'ww-hl';
      m.dataset.nid = id;
      m.dataset.hasNote = '0';
      m.style.background = note.color;
      m.title = 'Click to edit highlight or add comment';
      pendingRange.surroundContents(m);
    } catch (e) {
      // Selection crossed element boundaries: fallback to text-node match
      applyHighlightToDOM(note);
    }
    notes.unshift(note);
    saveJSON(NOTES_KEY, notes);
    hidePopover();
    window.getSelection()?.removeAllRanges();
    renderNotesDrawer();
    if (openComment) openNoteModal(id);
  }

  function openNoteModal(id) {
    const note = notes.find(n => n.id === id);
    if (!note) return;
    editingNoteId = id;
    const mod = document.getElementById('ww-note-modal');
    document.getElementById('ww-nm-quote').textContent = '“' + note.text + '”';
    document.getElementById('ww-nm-quote').style.background = note.color;
    document.getElementById('ww-nm-input').value = note.comment || '';
    document.getElementById('ww-nm-color').value = note.color || '#ffe066';
    mod.classList.add('open');
    document.getElementById('ww-nm-input').focus();
  }

  function saveNoteModal() {
    const note = notes.find(n => n.id === editingNoteId);
    if (note) {
      note.comment = document.getElementById('ww-nm-input').value.trim();
      note.color = document.getElementById('ww-nm-color').value || note.color;
      saveJSON(NOTES_KEY, notes);
      document.querySelectorAll(`mark.ww-hl[data-nid="${note.id}"]`).forEach(m => {
        m.style.background = note.color;
        m.dataset.hasNote = note.comment ? '1' : '0';
        m.title = note.comment || 'Click to edit highlight or add comment';
      });
      renderNotesDrawer();
    }
    document.getElementById('ww-note-modal').classList.remove('open');
  }

  function deleteNote(id) {
    notes = notes.filter(n => n.id !== id);
    saveJSON(NOTES_KEY, notes);
    document.querySelectorAll(`mark.ww-hl[data-nid="${id}"]`).forEach(m => {
      m.replaceWith(document.createTextNode(m.textContent));
    });
    document.getElementById('ww-note-modal').classList.remove('open');
    renderNotesDrawer();
  }

  function hidePopover() {
    const p = document.getElementById('ww-hl-pop');
    if (p) p.classList.remove('open');
    pendingRange = null;
  }

  function showSelectionPopover() {
    const sel = window.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) { hidePopover(); return; }
    const root = document.querySelector(cfg.rootSelector);
    const range = sel.getRangeAt(0);
    if (!root || !root.contains(range.commonAncestorContainer)) { hidePopover(); return; }
    const txt = range.toString().trim();
    if (txt.length < 2) { hidePopover(); return; }
    pendingRange = range.cloneRange();
    const rect = range.getBoundingClientRect();
    const pop = document.getElementById('ww-hl-pop');
    pop.classList.add('open');
    const left = Math.max(10, Math.min(window.innerWidth - pop.offsetWidth - 10, rect.left + rect.width / 2 - pop.offsetWidth / 2));
    const top = rect.top > 64 ? rect.top - pop.offsetHeight - 10 : rect.bottom + 10;
    pop.style.left = left + 'px';
    pop.style.top = Math.max(8, top) + 'px';
  }

  function renderNotesDrawer() {
    const body = document.getElementById('ww-notes-body');
    if (!body) return;
    if (!notes.length) {
      body.innerHTML = '<p style="opacity:.7;font-size:13.5px;line-height:1.55">Select any text in the book to highlight it in any color or attach a personal comment. All notes stay saved privately in your browser.</p>';
      return;
    }
    body.innerHTML = notes.map(n => `
      <div class="ww-note-card">
        <div class="ww-note-q" style="background:${escH(n.color)}" data-jump="${escH(n.id)}">“${escH(n.text)}”</div>
        ${n.comment ? `<div class="ww-note-t">${escH(n.comment)}</div>` : ''}
        <div class="ww-note-meta">
          <span>${escH(n.scopeLabel || n.scope)}</span>
          <span>
            <button class="ww-btn" style="padding:3px 7px;font-size:11px" data-edit="${escH(n.id)}">Edit</button>
            <button class="ww-btn" style="padding:3px 7px;font-size:11px" data-del="${escH(n.id)}">✕</button>
          </span>
        </div>
      </div>`).join('');
  }

  function exportNotesMarkdown() {
    if (!notes.length) { toast('No notes to export yet', 1500); return; }
    const md = '# Weighing Worldviews — My Highlights & Notes\n\n' + notes.map(n =>
      `### ${n.scopeLabel || n.scope}\n> ${n.text}\n${n.comment ? '\n**Note:** ' + n.comment + '\n' : ''}`
    ).join('\n---\n\n');
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([md], { type: 'text/markdown' }));
    a.download = 'weighing_worldviews_notes.md';
    a.click();
  }

  /* ---------- 5. WORD-BY-WORD FOCUS AUDIO HIGHLIGHTING ---------- */
  function wrapWordsInSentence(sentEl) {
    if (!sentEl) return [];
    if (sentEl.dataset.wwWords) return [...sentEl.querySelectorAll('.tts-w')];
    const walker = document.createTreeWalker(sentEl, NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        if (!n.data || n.parentElement.closest('.tts-w')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    let wIdx = 0;
    for (const tn of nodes) {
      const parts = tn.data.split(/(\s+)/);
      const frag = document.createDocumentFragment();
      for (const p of parts) {
        if (!p) continue;
        if (/^\s+$/.test(p)) {
          frag.append(document.createTextNode(p));
        } else {
          // Keep existing .bf span intact if parent is .bf, else wrap word
          const sp = document.createElement('span');
          sp.className = 'tts-w';
          sp.dataset.wi = String(wIdx++);
          sp.textContent = p;
          frag.append(sp);
        }
      }
      tn.replaceWith(frag);
    }
    sentEl.dataset.wwWords = '1';
    return [...sentEl.querySelectorAll('.tts-w')];
  }

  function clearWordHighlights(root) {
    (root || document).querySelectorAll('.tts-w.speaking').forEach(w => w.classList.remove('speaking'));
  }

  function highlightWordAtFraction(sentEl, frac) {
    if (!sentEl) return;
    const words = wrapWordsInSentence(sentEl);
    if (!words.length) return;
    const lens = words.map(w => Math.max(2, w.textContent.trim().length + 1));
    const total = lens.reduce((a, b) => a + b, 0);
    const target = Math.max(0, Math.min(0.999, frac)) * total;
    let acc = 0, pick = words.length - 1;
    for (let i = 0; i < words.length; i++) {
      acc += lens[i];
      if (target < acc) { pick = i; break; }
    }
    words.forEach((w, i) => w.classList.toggle('speaking', i === pick));
  }

  function highlightWordByCharIndex(sentEl, charIdx) {
    if (!sentEl) return;
    const words = wrapWordsInSentence(sentEl);
    if (!words.length) return;
    let acc = 0, pick = 0;
    for (let i = 0; i < words.length; i++) {
      const len = words[i].textContent.length + 1;
      if (charIdx < acc + len) { pick = i; break; }
      acc += len;
      pick = i;
    }
    words.forEach((w, i) => w.classList.toggle('speaking', i === pick));
  }

  /* Recorded boundaries carry the time, not an assumed one-to-one DOM position. */
  function normW(s) {
    return String(s || '').normalize('NFKD').replace(/(\p{L})–(?=\p{Lu})/gu, '$1to').toLowerCase()
      .replace(/\p{M}/gu, '')
      .replace(/(\d%?)\s*[–—]\s*(?=(?:q)?\d)/g, '$1to')
      .replace(/§/g, 'section')
      .replace(/×/g, 'times').replace(/≈/g, 'approximately').replace(/√/g, 'squareroot')
      .replace(/ρ/g, 'rho').replace(/σ/g, 'sigma')
      .replace(/[^\p{L}\p{N}]/gu, '');
  }

  function alignWordTokens(audio, printed) {
    const n = audio.length, m = printed.length;
    if (!n || !m) return [];
    // A banded global edit alignment; skip unknown tokens rather than reusing the
    // next word. Equal concatenations handle e.g. “Section” + “9.2” vs “§9.2”.
    const band = Math.min(m, 96 + Math.ceil(Math.abs(n - m) / 8));
    const offsets = new Int32Array(n + 1);
    const rows = new Array(n + 1), path = new Array(n + 1);
    const GROUPS = [[1,2],[2,1],[1,3],[3,1],[1,4],[4,1],[5,1],[6,1],[7,1],[2,2],[2,3],[3,2],[3,3]];
    const joins = seq => seq.map((_, i) => {
      const out = [''];
      for (let c = 1, s = ''; c <= 7 && i + c <= seq.length; c++) {
        s += seq[i+c-1]; out.push(s);
      }
      return out;
    });
    const aj = joins(audio), dj = joins(printed);
    for (let i = 0; i <= n; i++) {
      const center = Math.round(i * m / n), lo = Math.max(0, center - band), hi = Math.min(m, center + band);
      offsets[i] = lo;
      const row = rows[i] = new Float32Array(hi-lo+1).fill(Infinity);
      const from = path[i] = new Uint8Array(row.length);
      for (let j = lo; j <= hi; j++) {
        if (!i && !j) { row[0] = 0; continue; }
        let best = Infinity, via = 0;
        if (j > lo && row[j-lo-1] + 1 < best) { best = row[j-lo-1] + 1; via = 1; }
        if (i) {
          const prev = rows[i-1], z = j - offsets[i-1];
          if (z >= 0 && z < prev.length && prev[z] + 1 < best) { best = prev[z] + 1; via = 8; }
          if (j && audio[i-1] === printed[j-1] && z > 0 && z-1 < prev.length && prev[z-1] <= best) {
            best = prev[z-1]; via = 9;
          } else {
            for (const [a,d] of GROUPS) {
              if (i < a || j < d || aj[i-a][a] !== dj[j-d][d]) continue;
              const r = rows[i-a], k = j-d-offsets[i-a], cost = 0.22 * (a + d - 2);
              if (k >= 0 && k < r.length && r[k] + cost < best) { best = r[k] + cost; via = a*8+d; }
            }
          }
        }
        row[j-lo] = best; from[j-lo] = via;
      }
      if (i >= 7) rows[i-7] = null;
    }
    const matches = [];
    let i = n, j = m;
    while (i || j) {
      const via = path[i][j-offsets[i]];
      if (!via) return [];
      const a = via >> 3, d = via & 7;
      i -= a; j -= d;
      if (a && d) matches.push([i,a,j,d]);
    }
    return matches.reverse();
  }

  function buildWordTimeline(sentEls, audioWords) {
    if (!sentEls?.length || !audioWords?.length) return null;
    const domWords = [];
    for (let si = 0; si < sentEls.length; si++) {
      const ws = wrapWordsInSentence(sentEls[si]);
      for (const el of ws) {
        const raw = el.textContent;
        let norm = normW(raw);
        if (/^\s*[–—](?:\d|q\d)/i.test(raw) && /\d$/.test(domWords.at(-1)?.norm || '')) norm = 'to' + norm;
        if (norm) domWords.push({ el, sentEl: sentEls[si], sentIdx: si, norm });
      }
    }
    const spoken = audioWords.map(([t0,t1,word]) => ({ t0,t1,word,norm:normW(word) }))
      .filter(w => w.norm && Number.isFinite(w.t0) && Number.isFinite(w.t1) && w.t1 >= w.t0);
    const matches = alignWordTokens(spoken.map(w=>w.norm), domWords.map(w=>w.norm));
    const timeline = [], sentTimes = new Array(sentEls.length).fill(null);
    for (const [ai, ac, di, dc] of matches) {
      let offset = 0;
      for (let a = 0; a < ac; a++) {
        const cue = spoken[ai+a], end = offset + cue.norm.length, affected = [];
        let p = 0;
        for (let d = 0; d < dc; d++) {
          const dom = domWords[di+d], stop = p + dom.norm.length;
          if (p < end && stop > offset) {
            affected.push(dom);
            if (dom.el._t0 === undefined) dom.el._t0 = cue.t0;
            if (sentTimes[dom.sentIdx] === null) sentTimes[dom.sentIdx] = cue.t0;
          }
          p = stop;
        }
        if (affected.length) timeline.push({ t0:cue.t0, t1:cue.t1, word:cue.word, dom:affected[0], affected });
        offset = end;
      }
    }
    return { timeline, sentTimes, spokenCount: spoken.length };
  }

  function findTimelineAt(obj, t) {
    if (!obj?.timeline.length) return null;
    const xs = obj.timeline;
    let lo = 0, hi = xs.length;
    while (lo < hi) {
      const mid = (lo + hi) >> 1;
      if (xs[mid].t0 <= t) lo = mid + 1;
      else hi = mid;
    }
    const hit = xs[lo-1];
    return hit && t < hit.t1 ? hit : null;
  }

  // Clear only the previous active span(s); an unmatched cue is unhighlighted.
  function updateTimelineHighlight(previous, hit, focus) {
    const next = hit ? (focus ? hit.affected.map(x=>x.el) : [hit.dom.sentEl]) : [];
    const old = previous || [];
    for (const el of old) if (!next.includes(el)) el.classList.remove('speaking');
    for (const el of next) el.classList.add('speaking');
    return next;
  }

  /* ---------- 6. BUILD FLOATING UI OVERLAYS ---------- */
  function buildOverlays() {
    if (document.getElementById('ww-hl-pop')) return;
    const wrap = document.createElement('div');
    wrap.innerHTML = `
      <div id="ww-tr-toast" class="ww-tr-toast"></div>
      <div id="ww-hl-pop">
        ${HL_COLORS.map(c => `<button class="sw" data-col="${c.hex}" title="Highlight ${c.name}" style="background:${c.hex}"></button>`).join('')}
        <input type="color" id="ww-hl-custom" value="#ffd43b" title="Pick any highlight color">
        <button class="pbtn" id="ww-hl-note">💬 Note</button>
      </div>
      <div class="ww-drawer-bg" id="ww-drawer-bg"></div>
      <aside class="ww-drawer" id="ww-notes-drawer" aria-label="Highlights and Notes">
        <div class="ww-dh"><b>📝 Highlights &amp; Notes</b><button class="ww-btn" id="ww-notes-close">✕</button></div>
        <div class="ww-db" id="ww-notes-body"></div>
        <div class="ww-df">
          <button class="ww-btn pri" id="ww-notes-exp">Export Markdown</button>
          <button class="ww-btn" id="ww-notes-clr">Clear All</button>
        </div>
      </aside>
      <aside class="ww-drawer" id="ww-colors-drawer" aria-label="Custom Color Studio">
        <div class="ww-dh"><b>🎨 Custom Colors &amp; Language</b><button class="ww-btn" id="ww-colors-close">✕</button></div>
        <div class="ww-db">
          <div style="margin-bottom:14px">
            <div style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;opacity:.7;margin-bottom:6px">🌐 Reading &amp; Audio Language</div>
            <select id="ww-lang-sel" style="width:100%;height:38px;border-radius:9px;border:1px solid var(--line,#cbd5e1);background:var(--panel,#f8fafc);color:var(--ink,#1c2631);padding:0 10px;font-size:14px">
              ${LANGS.map(([code, name]) => `<option value="${code}">${name}</option>`).join('')}
            </select>
            <div style="font-size:11.5px;opacity:.72;margin-top:5px">Machine-translates headings and prose when available; tables and formulas stay in the original language. Arabic uses right-to-left. Recorded audio is available in selected English sections only; elsewhere, read-aloud uses a device voice. Recorded word highlighting is approximate.</div>
          </div>
          <div style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;opacity:.7;margin:14px 0 6px">🎨 Customize Every Color</div>
          <div class="ww-color-row"><span>Page Background</span><input type="color" data-ck="bg" value="#ffffff"></div>
          <div class="ww-color-row"><span>Reading Text (Ink)</span><input type="color" data-ck="ink" value="#1c2631"></div>
          <div class="ww-color-row"><span>Headings &amp; Accent</span><input type="color" data-ck="acc" value="#1f6f78"></div>
          <div class="ww-color-row"><span>Panels &amp; Cards</span><input type="color" data-ck="panel" value="#f3f5f7"></div>
          <div class="ww-color-row"><span>Audio Spotlight Color</span><input type="color" data-ck="hl" value="#e2a45b"></div>
          <div class="ww-color-row"><span>Focus Bold-Start Color</span><input type="color" data-ck="bf" value="#0f2437"></div>
        </div>
        <div class="ww-df">
          <button class="ww-btn" id="ww-colors-reset">Reset All Colors</button>
          <button class="ww-btn pri" id="ww-colors-done">Done</button>
        </div>
      </aside>
      <div id="ww-note-modal">
        <div class="ww-nm-box">
          <div style="font-weight:700;font-size:15px;margin-bottom:8px">💬 Highlight &amp; Comment</div>
          <div id="ww-nm-quote" style="font-size:13px;padding:7px 9px;border-radius:7px;color:#111827;max-height:80px;overflow:auto"></div>
          <div style="display:flex;align-items:center;gap:8px;margin-top:10px;font-size:12.5px">
            <span>Highlight color:</span><input type="color" id="ww-nm-color" value="#ffe066">
          </div>
          <textarea id="ww-nm-input" placeholder="Write your comment, question, or reflection here…"></textarea>
          <div style="display:flex;gap:8px;justify-content:flex-end">
            <button class="ww-btn" id="ww-nm-del" style="margin-right:auto;color:#b91c1c">Delete</button>
            <button class="ww-btn" id="ww-nm-cancel">Cancel</button>
            <button class="ww-btn pri" id="ww-nm-save">Save Note</button>
          </div>
        </div>
      </div>
    `;
    document.body.appendChild(wrap);

    // Popover handlers
    document.querySelectorAll('#ww-hl-pop .sw').forEach(b => {
      b.addEventListener('mousedown', e => e.preventDefault());
      b.addEventListener('click', () => createHighlightFromSelection(b.dataset.col, false));
    });
    document.getElementById('ww-hl-custom').addEventListener('change', e => createHighlightFromSelection(e.target.value, false));
    document.getElementById('ww-hl-note').addEventListener('mousedown', e => e.preventDefault());
    document.getElementById('ww-hl-note').addEventListener('click', () => createHighlightFromSelection(document.getElementById('ww-hl-custom').value || '#ffe066', true));

    // Selection listeners
    document.addEventListener('mouseup', () => setTimeout(showSelectionPopover, 20));
    document.addEventListener('touchend', () => setTimeout(showSelectionPopover, 120));
    document.addEventListener('mousedown', e => {
      if (!e.target.closest('#ww-hl-pop')) hidePopover();
    });

    // Click existing highlight to edit comment/color
    document.addEventListener('click', e => {
      const m = e.target.closest('mark.ww-hl');
      if (m && m.dataset.nid) { e.stopPropagation(); openNoteModal(m.dataset.nid); }
    });

    // Note modal handlers
    document.getElementById('ww-nm-save').addEventListener('click', saveNoteModal);
    document.getElementById('ww-nm-cancel').addEventListener('click', () => document.getElementById('ww-note-modal').classList.remove('open'));
    document.getElementById('ww-nm-del').addEventListener('click', () => deleteNote(editingNoteId));

    // Drawers
    const closeDrawers = () => {
      document.getElementById('ww-drawer-bg').classList.remove('open');
      document.getElementById('ww-notes-drawer').classList.remove('open');
      document.getElementById('ww-colors-drawer').classList.remove('open');
    };
    document.getElementById('ww-drawer-bg').addEventListener('click', closeDrawers);
    document.getElementById('ww-notes-close').addEventListener('click', closeDrawers);
    document.getElementById('ww-colors-close').addEventListener('click', closeDrawers);
    document.getElementById('ww-colors-done').addEventListener('click', closeDrawers);

    document.getElementById('ww-notes-exp').addEventListener('click', exportNotesMarkdown);
    document.getElementById('ww-notes-clr').addEventListener('click', () => {
      if (!notes.length) return;
      if (confirm('Clear all saved highlights and comments?')) {
        notes = []; saveJSON(NOTES_KEY, notes);
        document.querySelectorAll('mark.ww-hl').forEach(m => m.replaceWith(document.createTextNode(m.textContent)));
        renderNotesDrawer();
      }
    });
    document.getElementById('ww-notes-body').addEventListener('click', e => {
      const ed = e.target.closest('[data-edit]');
      if (ed) { openNoteModal(ed.dataset.edit); return; }
      const dl = e.target.closest('[data-del]');
      if (dl) { deleteNote(dl.dataset.del); return; }
      const jp = e.target.closest('[data-jump]');
      if (jp) {
        const m = document.querySelector(`mark.ww-hl[data-nid="${jp.dataset.jump}"]`);
        if (m) { closeDrawers(); m.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
        else toast('Open that chapter to view this highlight', 1800);
      }
    });

    // Color inputs
    document.querySelectorAll('#ww-colors-drawer input[data-ck]').forEach(inp => {
      const k = inp.dataset.ck;
      if (customColors[k]) inp.value = customColors[k];
      inp.addEventListener('input', () => {
        customColors[k] = inp.value;
        saveJSON(COLOR_KEY, customColors);
        applyCustomColors();
      });
    });
    document.getElementById('ww-colors-reset').addEventListener('click', () => {
      customColors = {};
      saveJSON(COLOR_KEY, customColors);
      applyCustomColors();
      toast('Colors reset to theme defaults', 1500);
    });

    // Language select
    const lsel = document.getElementById('ww-lang-sel');
    lsel.value = currentLang;
    lsel.addEventListener('change', () => translateRoot(lsel.value));
  }

  window.WWStudio = {
    LANGS,
    init(options) {
      cfg = options || {};
      notes = loadJSON(NOTES_KEY, []);
      customColors = loadJSON(COLOR_KEY, {});
      try { currentLang = localStorage.getItem(LANG_KEY) || 'en'; } catch (e) { currentLang = 'en'; }
      injectStyles();
      buildOverlays();
      applyCustomColors();
      renderNotesDrawer();
      reapplyHighlights();
      if (currentLang !== 'en') {
        const lsel = document.getElementById('ww-lang-sel');
        if (lsel) lsel.value = currentLang;
        setTimeout(() => translateRoot(currentLang), 250);
      }
    },
    openNotes() {
      renderNotesDrawer();
      document.getElementById('ww-drawer-bg').classList.add('open');
      document.getElementById('ww-notes-drawer').classList.add('open');
    },
    openStudio() {
      document.getElementById('ww-drawer-bg').classList.add('open');
      document.getElementById('ww-colors-drawer').classList.add('open');
    },
    setLang(code) {
      const lsel = document.getElementById('ww-lang-sel');
      if (lsel) lsel.value = code;
      return translateRoot(code);
    },
    getLang() {
      const meta = LANGS.find(l => l[0] === currentLang) || LANGS[0];
      return { code: meta[0], name: meta[1], bcp47: meta[2], rtl: meta[3] };
    },
    onChapterLoaded() {
      reapplyHighlights();
      if (currentLang !== 'en') translateRoot(currentLang);
    },
    wrapWordsInSentence,
    clearWordHighlights,
    highlightWordAtFraction,
    highlightWordByCharIndex,
    buildWordTimeline,
    findTimelineAt,
    updateTimelineHighlight
  };
})();
