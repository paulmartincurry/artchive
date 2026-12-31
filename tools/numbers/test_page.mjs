// The whole loop in a browser: the real pages (served from this checkout as openartchive.com), the real Worker on a
// throwaway database, then the back office reading it back. node tools/numbers/test_page.mjs [screenshot folder]
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import assert from 'node:assert';
import { DB, db } from './test_worker.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const { default: W } = await import('/tmp/numbers-worker.mjs');
db.exec('DELETE FROM v'); db.exec('DELETE FROM extra');
const ROOT = path.resolve(new URL('../..', import.meta.url).pathname), OUT = process.argv[2] || '/tmp/numbers-shots'; fs.mkdirSync(OUT, { recursive: true });
const sha = t => createHash('sha256').update(t).digest('hex'), TOK = 'testtoken', KEY = sha('artchive-numbers:' + TOK), env = { DB, KEY_HASH: sha(KEY) };
const TYPES = { html: 'text/html', js: 'text/javascript', json: 'application/json', css: 'text/css', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', webp: 'image/webp', bin: 'application/octet-stream', webmanifest: 'application/json' };
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=', 'base64');
let ORG = 'Comcast', IP = '1.1.1.1', COUNTRY = 'US';
const b = await chromium.launch();
async function ctx(o = {}) {
  const { human = true, ...rest } = o, c = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36', ...rest });
  if (human) await c.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));
  await c.route('**/*', async r => { const q = r.request(), u = new URL(q.url());
    if (u.hostname === 'openartchive.com' && u.pathname.startsWith('/_n/')) {
      const h = await q.allHeaders(); const rq = new Request(u, { method: q.method(), headers: { 'user-agent': h['user-agent'], 'cf-connecting-ip': IP, authorization: h.authorization || '' }, body: q.method() === 'POST' ? q.postData() : undefined });
      Object.defineProperty(rq, 'cf', { value: { country: COUNTRY, asOrganization: ORG } }); const a = await W.fetch(rq, env); return r.fulfill({ status: a.status, body: await a.text(), contentType: 'application/json' }); }
    const p = u.hostname === 'openartchive.com' ? u.pathname : u.hostname === 'paulmartincurry.github.io' ? u.pathname.replace('/artchive', '') : null;
    if (p != null) { const f = path.join(ROOT, p.endsWith('/') ? p + 'index.html' : p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); return r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: TYPES[f.split('.').pop()] || 'text/plain', headers: { 'access-control-allow-origin': '*' } }); }
    return q.resourceType() === 'image' ? r.fulfill({ status: 200, contentType: 'image/png', body: PNG, headers: { 'access-control-allow-origin': '*' } }) : r.abort(); });
  return c;
}
const errs = [], open = async (c, url, ref) => { const p = await c.newPage(); p.on('pageerror', e => errs.push(url + ': ' + (e.stack || e.message).slice(0, 400))); await p.goto('https://openartchive.com' + url, { waitUntil: 'domcontentloaded', referer: ref }); return p; };
const peek = p => p.evaluate(() => window.pvNum && window.pvNum.peek ? window.pvNum.peek() : null), last = () => db.prepare('SELECT * FROM v ORDER BY rowid_ DESC LIMIT 1');
const bye = async p => { await p.evaluate(() => window.pvNum.send(1)); await p.waitForTimeout(300); await p.close(); };
const all = () => db.prepare('SELECT * FROM v').all();

// 1. someone from Google lands on a work page, then goes into the wall, searches, opens, saves, uses the Studio
let c = await ctx(), p = await open(c, '/w/the-troop-ship.html', 'https://www.google.com/'); await p.mouse.move(300, 300); await p.mouse.move(320, 340); await p.waitForTimeout(2500); await bye(p);
p = await open(c, '/#from=letter-3'); await p.waitForFunction(() => window.__pvRestReady, null, { timeout: 60000 }); await p.mouse.move(600, 400); await p.mouse.move(610, 420); await p.waitForTimeout(1500);
await p.evaluate(() => { const w = document.querySelector('.pv-welcome'); if (w) w.remove(); const i = document.getElementById('searchInput'); i.value = 'ice skating'; i.dispatchEvent(new Event('input', { bubbles: true })); });
await p.waitForTimeout(3000); await p.evaluate(() => openLightbox(0)); await p.waitForTimeout(2600); await p.evaluate(() => document.getElementById('lbSaveBtn').click()); await p.waitForTimeout(1300);
await p.mouse.move(500, 300); await p.evaluate(() => openLightbox(3)); await p.waitForTimeout(1500); await p.evaluate(() => document.getElementById('lbStudioBtn').click()); await p.waitForTimeout(3500);
const k = await peek(p); console.log(JSON.stringify(k)); const kinds = k.ev.map(e => e[1]);
for (const x of ['s', 'o', 'v', 't']) assert(kinds.includes(x), 'missing ' + x); assert(kinds.indexOf('s') < kinds.indexOf('o'), 'the search comes before what it led to'); assert.equal(k.tag, 'letter-3'); await bye(p); await c.close();
// 2. a phone from Instagram; a robot; an untouched page; a browser that asks not to be tracked; one of ours; the counting switched off
IP = '2.2.2.2'; COUNTRY = 'BR'; c = await ctx({ viewport: { width: 390, height: 844 }, screen: { width: 390, height: 844 }, isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 400.0' });
p = await open(c, '/?q=guernica'); await p.waitForFunction(() => window.__pvRestReady, null, { timeout: 60000 }); await p.touchscreen.tap(200, 700); await p.waitForFunction(() => window.pvNum.peek().ev.some(e => e[1] === 's'), null, { timeout: 25000 }); console.log(JSON.stringify(await peek(p))); assert((await peek(p)).ev.some(e => e[1] === 's' && e[4] === 1), 'placard'); await bye(p); await c.close();
IP = '3.3.3.3'; c = await ctx({ human: false }); p = await open(c, '/w/the-troop-ship.html'); await p.mouse.move(9, 9); await p.waitForTimeout(1200); await bye(p); await c.close();
IP = '4.4.4.4'; c = await ctx(); p = await open(c, '/w/the-troop-ship.html'); await p.waitForTimeout(5600); await p.close(); await c.close();
const n0 = all().length; assert.equal(n0, 5);
c = await ctx(); await c.addInitScript(() => Object.defineProperty(Navigator.prototype, 'globalPrivacyControl', { get: () => true })); p = await open(c, '/w/the-troop-ship.html'); await p.mouse.move(9, 9); await p.waitForTimeout(6000); await c.close(); assert.equal(all().length, n0);
c = await ctx(); await c.addInitScript(() => localStorage.setItem('artchiveNoCount', '1')); p = await open(c, '/w/the-troop-ship.html'); await p.mouse.move(9, 9); await p.waitForTimeout(6000); await c.close(); assert.equal(all().length, n0);
c = await ctx(); await c.addInitScript(() => localStorage.setItem('artchiveMine', '1')); p = await open(c, '/w/the-troop-ship.html'); await p.mouse.move(9, 9); await p.waitForTimeout(2000); await bye(p); await c.close();
assert.deepEqual(all().map(r => r.k).sort(), [0, 0, 0, 1, 2, 3]); console.log('Counting: all good.'); assert.deepEqual(errs, []);

// 3. the office: first with these few, then with two months of made-up visits
const D = JSON.parse(fs.readFileSync(ROOT + '/data/detail.json', 'utf8')), ids = Object.keys(D).filter(i => D[i].slug);
async function office(name, o = {}) {
  const c = await ctx({ viewport: { width: 1280, height: 900 }, ...o }); await c.addInitScript(t => { localStorage.setItem('officeOpen', 'j5ziLb0S'); localStorage.setItem('officeGcKey', JSON.stringify(t)); }, TOK);
  const p = await open(c, '/office.html#numbers'); await p.waitForFunction(() => window.OFF && OFF.W.length && OFF.D && document.querySelector('#numbers .fu'), null, { timeout: 60000 }); await p.waitForTimeout(800);
  await p.screenshot({ path: `${OUT}/${name}.png`, fullPage: true }); return [c, p]; }
let [oc, op] = await office('few'); console.log((await op.innerText('#numbers')).slice(0, 900)); await oc.close();
let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647, pick = a => a[Math.floor(rnd() * rnd() * a.length)];
const day = t => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' }).format(t), hot = ids.slice(200, 420), ins = db.prepare('INSERT INTO v(d,id,t,who,k,c,dev,br,os,lang,ref,tag,path,act,dep,ev,pf) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)');
for (let i = 0; i < 900; i++) { const t = Date.now() - rnd() * 58 * 864e5 * (rnd() < .5 ? .5 : 1), land = pick(hot), ev = []; let s = 3; const deep = rnd();
  if (deep > .5) { for (let j = 0; j < deep * 8; j++) ev.push([s += 6, 'o', pick(hot), 'wall', Math.round(rnd() * 40)]); } if (deep > .7) ev.push([s += 5, 's', pick(['cats', 'guernica', 'ornament', 'basquiat', 'moon', 'wine label']), pick([240, 0, 12, 90]), 0], [s += 5, 'f', 'era', '1800–1920']); if (deep > .85) ev.push([s += 2, 'v', pick(hot)], [s += 2, 'd', pick(hot)], [s += 2, 't', pick(['looks', 'canvas', 'vector'])], [s, 'b', 'share', land]); if (deep > .97) ev.push([s, 'e', 'x is not a function', 'cut.js:12'], [s, 'i', 'images.metmuseum.org', 3]);
  ins.run(day(t), 'f' + i, Math.floor(t / 1000), 'w' + i, rnd() < .75 ? 0 : 1, pick(['US', 'GB', 'BR', 'DE', 'JP', 'FR']), pick(['p', 'd', 't']), pick(['Safari', 'Chrome', 'Firefox', 'Instagram app']), 'iOS', pick(['en', 'pt', 'de', 'ja']), pick(['google.com', '', 'pinterest.com', 'chatgpt.com', 'bing.com', 'news.ycombinator.com']), rnd() > .95 ? 'letter-2' : '', rnd() < .7 ? '/w/' + D[land].slug : '/', s, 2, JSON.stringify(ev), JSON.stringify({ lcp: 1500 + rnd() * 5000, inp: rnd() * 300, cls: rnd() * 150 })); }
db.prepare('INSERT INTO extra VALUES(?,?)').run('robots', JSON.stringify({ at: new Date().toISOString(), from: '2026-12-24', to: '2026-12-30', total: 9, google: 487, names: [['ChatGPT, for a person', 'AI Assistant', 19], ['Meta', 'AI Crawler', 11880], ['Google', 'Search Engine Crawler', 806]], ai: [['mujina', 7], ['ten-of-cups', 5]], lost: [] }));
[oc, op] = await office('many'); console.log((await op.innerText('#numbers')).slice(0, 2200));
await op.click('#numbers li[data-f="ch"]'); await op.waitForTimeout(300); assert(/Only:/.test(await op.innerText('#numbers .nh'))); await op.screenshot({ path: OUT + '/filtered.png' }); await op.click('[data-clear]');
await op.click('[data-days="365"]'); await op.waitForTimeout(900); assert(/last year/.test(await op.innerText('#numbers .nl'))); const [dl] = await Promise.all([op.waitForEvent('download'), op.click('[data-csv]')]); assert((await fs.promises.readFile(await dl.path(), 'utf8')).split('\n').length > 300);
await op.locator('#numbers button', { hasText: 'Start a letter' }).last().click(); await op.waitForTimeout(1200); assert.equal(await op.evaluate(() => location.hash), '#letters'); assert(await op.evaluate(() => document.querySelectorAll('#results .res').length) > 5, 'letter candidates');
await op.evaluate(() => { OFF.add('VAULT-1460'); }); await op.waitForTimeout(400); assert(await op.evaluate(() => [...document.querySelectorAll('iframe')].some(f => /#from=letter-\d+/.test(f.srcdoc || (f.contentDocument && f.contentDocument.documentElement.innerHTML) || ''))), 'letter links say where from'); await oc.close();
[oc, op] = await office('phone', { viewport: { width: 390, height: 844 } }); assert(await op.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'no sideways scroll'); await oc.close();
assert.deepEqual(errs, []); await b.close(); console.log('Numbers: all good.');
