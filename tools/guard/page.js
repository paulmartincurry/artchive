// The guard's page check (19 Dec 2026). Serve the repo root on PORT, then: node tools/guard/page.js
// Loads the wall, a search and a work with outside pictures stubbed, and fails on any script error.
const { chromium } = require('playwright');
const PORT = process.env.PORT || 8765, B = `http://localhost:${PORT}/`;
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=', 'base64');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1280, height: 800 } });
  await ctx.route('**/*', r => {
    const u = r.request().url();
    if (u.startsWith(B)) return r.continue();
    if (r.request().resourceType() === 'image') return r.fulfill({ status: 200, contentType: 'image/png', body: PNG });
    return r.abort();                                   // no outside scripts or APIs in CI
  });
  const errs = [], p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  const step = async (name, url, test) => {
    await p.goto(B + url, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.__pvRestReady, null, { timeout: 60000 });
    await p.waitForTimeout(2500);
    const ok = await p.evaluate(test);
    console.log((ok ? 'ok   ' : 'FAIL ') + name); if (!ok) errs.push(name + ' did not show what it should');
  };
  await step('wall fills', 'index.html', () => document.querySelectorAll('img').length > 20);
  await step('search settles', 'index.html?q=guernica', () => document.body.innerText.length > 200);
  await step('a work opens', 'index.html#w/VAULT-554', () => /Nighthawks/.test(document.body.innerText));
  await b.close();
  if (errs.length) { console.log('\nPage errors:\n  ' + errs.join('\n  ')); process.exit(1); }
  console.log('\nPage: clean.');
})();
