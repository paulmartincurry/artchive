// Run queries through the app itself (the Saturday desk's missed-search check). Serve the repo root on PORT first.
// node tools/desk/search.js queries.json out.json   (queries.json: ["storm", "tarot deck", ...])
// The meaning model loads from Hugging Face when the network allows it; without it the app answers on words alone.
const { chromium } = require('playwright'); const fs = require('fs');
const PORT = process.env.PORT || 8765, B = `http://localhost:${PORT}/`;
// A real one-pixel picture: an empty answer makes the app hide the work as broken, so it never shows in the results (26 Dec 2026).
const PIX = Buffer.from('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7', 'base64');
// The first list is words only; the meaning order lands seconds later. Wait until the list has held still for 4 seconds.
const settle = async p => { let last = '', still = 0; for (let i = 0; i < 30 && still < 4; i++) { await p.waitForTimeout(1000);
  const k = await p.evaluate(() => (state.currentList || []).length + '|' + (state.currentList || []).slice(0, 8).map(w => w.id)); still = k === last && i > 5 ? still + 1 : 0; last = k; } };
(async () => {
  const qs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), out = [];
  const b = await chromium.launch(), next = qs.map((q, i) => i);
  await Promise.all([0, 1, 2].map(async () => { const p = await b.newPage();
  await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith(B) || /huggingface|jsdelivr|hf\.co/.test(u)) return r.continue();
    return r.request().resourceType() === 'image' ? r.fulfill({ status: 200, contentType: 'image/gif', body: PIX }) : r.abort(); });
  while (next.length) { const at = next.shift(), q = qs[at];
    await p.goto(B + 'index.html?q=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.__pvRestReady, null, { timeout: 90000 }); await settle(p);
    out[at] = Object.assign({ q }, await p.evaluate((TOP) => ({ n: (state.currentList || []).length,
      placard: !!document.querySelector('[class*=placard]:not([hidden])'),
      top: (state.currentList || []).slice(0, TOP).map(w => `${w.id} | ${w.title} | ${w.artist}`) }), +(process.env.TOP || 8)));
  } }));
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1)); await b.close();
})();
