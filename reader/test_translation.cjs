// Run with: node reader/test_translation.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, 'studio.js'), 'utf8');
const begin = source.indexOf('  function translationCacheKey(');
const end = source.indexOf('  /* ---------- 4. HIGHLIGHTS & COMMENTS', begin);
assert(begin !== -1 && end !== -1);

function harness(respond, blocks = []) {
  const cache = new Map(), messages = [], calls = [];
  const root = { setAttribute() {}, querySelectorAll: () => blocks };
  const document = {
    querySelector: () => root,
    createElement: () => ({
      set innerHTML(v) { this.textContent = v.replace(/<[^>]+>/g, ''); }
    })
  };
  const ctx = {
    TextEncoder, document, window: { innerHeight: 800 },
    localStorage: { setItem() {} },
    sessionStorage: { getItem: (k) => cache.get(k), setItem: (k, v) => cache.set(k, v) },
    cfg: { rootSelector: '#book' },
    translateAbort: 0, currentLang: 'en', LANGS: [['en', 'English'], ['fr', 'French']],
    toast: (m) => messages.push(m), reapplyHighlights() {},
    fetch: async (url) => { const u = new URL(url); calls.push(u); return respond(u, calls.length); }
  };
  vm.runInNewContext(source.slice(begin, end), ctx);
  return { ctx, calls, messages };
}
const failed = { ok: false };
const success = text => ({ ok: true, json: async () => ({ responseStatus: 200, responseData: { translatedText: text } }) });

(async () => {
  const sourceText = ('caf\u00e9 \u00e9clair \u{1F4D6} '.repeat(120)) + 'retain-book-ending';
  let h = harness(url => url.hostname === 'translate.googleapis.com' ? failed : success(url.searchParams.get('q')));
  assert.equal(await h.ctx.translateChunk(sourceText, 'fr'), sourceText);
  const chunks = h.calls.filter(u => u.hostname !== 'translate.googleapis.com').map(u => u.searchParams.get('q'));
  assert(chunks.length > 1);
  assert(chunks.every(p => Buffer.byteLength(p) <= 480));
  assert(chunks.at(-1).endsWith('retain-book-ending'));

  h = harness((url, index) => index === 1 ? failed : index === 2 ? success('the first chunk') : failed);
  assert.equal(await h.ctx.translateChunk(sourceText, 'fr'), null);

  const block = {
    dataset: {}, textContent: 'The full original paragraph with its link.',
    innerHTML: '<a href="#ref">The full original paragraph with its link.</a>',
    closest: () => null, getBoundingClientRect: () => ({ top: 0 })
  };
  h = harness(() => failed, [block]);
  await h.ctx.translateRoot('fr');
  assert.equal(block.innerHTML, '<a href="#ref">The full original paragraph with its link.</a>');
  assert.equal(block.dataset.wwTrLang, undefined);
  assert(h.messages.at(-1).startsWith('Translation incomplete'));
  console.log('Passed: provider outage, full Unicode fallback, partial failure, and original-text notice.');
})().catch(err => { console.error(err); process.exitCode = 1; });
