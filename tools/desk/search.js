// Run queries through the app itself (the Saturday desk's missed-search check). Serve the repo root on PORT first.
// node tools/desk/search.js queries.json out.json   (queries.json: ["storm", "tarot deck", ...])
// The meaning model loads from Hugging Face when the network allows it; without it the app answers on words alone.
const { chromium } = require('playwright'); const fs = require('fs');
const PORT = process.env.PORT || 8765, B = `http://localhost:${PORT}/`;
(async () => {
  const qs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), out = [];
  const b = await chromium.launch(), p = await b.newPage();
  await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith(B) || /huggingface|jsdelivr|hf\.co/.test(u)) return r.continue();
    return r.request().resourceType() === 'image' ? r.fulfill({ status: 204, body: '' }) : r.abort(); });
  for (const q of qs) {
    await p.goto(B + 'index.html?q=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.__pvRestReady, null, { timeout: 90000 }); await p.waitForTimeout(4000);
    out.push(Object.assign({ q }, await p.evaluate((TOP) => ({ n: (state.currentList || []).length,
      placard: !!document.querySelector('[class*=placard]:not([hidden])'),
      top: (state.currentList || []).slice(0, TOP).map(w => `${w.id} | ${w.title} | ${w.artist}`) }), +(process.env.TOP || 8))));
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1)); await b.close();
})();
