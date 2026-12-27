const fs = require('fs'), path = require('path'), os = require('os'), { execSync } = require('child_process');
const SITE = process.env.SITE || 'https://openartchive.com/';
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const src = (f, a) => `(${f}).apply(null, ${JSON.stringify(a)})`;
const arcPt = (a, z, o, t) => { if (!o.arc) return [a[0] + (z[0] - a[0]) * t, a[1] + (z[1] - a[1]) * t]; const [cx, cy] = o.arc, r = Math.hypot(a[0] - cx, a[1] - cy), a0 = Math.atan2(a[1] - cy, a[0] - cx), a1 = Math.atan2(z[1] - cy, z[0] - cx), g = a0 + (a1 - a0) * t; return [cx + r * Math.cos(g), cy + r * Math.sin(g)]; };
const two = (c, r, a) => [[c[0] - r * Math.cos(a), c[1] - r * Math.sin(a)], [c[0] + r * Math.cos(a), c[1] + r * Math.sin(a)]];

// Playwright: Chromium with trusted touches (CDP), WebKit with an iPhone profile (tap trusted, moves synthetic), WebKit desktop (mouse)
async function playwright(kind, out) {
  const pw = require('playwright'), cr = kind.startsWith('chromium'), phone = !kind.endsWith('desktop');
  const b = await pw[cr ? 'chromium' : 'webkit'].launch({ proxy: process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined });
  const dev = phone ? { ...pw.devices[process.env.DEVICE || 'iPhone 15'] } : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 }; delete dev.defaultBrowserType;
  const ctx = await b.newContext({ ...dev, acceptDownloads: true }); await ctx.route(/goatcounter|gc\.zgo\.at/, r => r.abort());
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); let F = [], n = 0;
  p.on('download', async d => { const f = path.join(out, 'files', `${++n}-` + d.suggestedFilename().slice(-80)); try { await d.saveAs(f); F.push(f); } catch (e) { errs.push('download failed: ' + e.message); } });
  const c = cr && phone ? await ctx.newCDPSession(p) : null;
  // synthetic path for WebKit: pointer and touch events on the element under the first finger
  const syn = (type, pts, ch) => p.evaluate(([type, pts, ch]) => { const S = window.__syn || (window.__syn = {}); const list = ch == null ? pts.map((_, i) => i) : ch; const pt = { touchStart: 'pointerdown', touchMove: 'pointermove', touchEnd: 'pointerup' }[type];
    list.forEach(i => { const q = pts[i] || S['q' + i]; if (type === 'touchStart') S[i] = document.elementFromPoint(q[0], q[1]); S['q' + i] = q; const el = S[i] || document.body; const sp = el.setPointerCapture; el.setPointerCapture = () => {}; el.dispatchEvent(new PointerEvent(pt, { bubbles: true, cancelable: true, composed: true, pointerId: 10 + i, pointerType: 'touch', isPrimary: i === 0, clientX: q[0], clientY: q[1], button: type === 'touchMove' ? -1 : 0, buttons: type === 'touchEnd' ? 0 : 1 })); el.setPointerCapture = sp; }); }, [type, pts, ch]);
  const T = c ? (type, pts, o) => c.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map((q, i) => ({ x: q[0], y: q[1], id: (o && o.ids ? o.ids[i] : i) })) }) : null;
  const D = { name: kind, phone, errs, wait: sleep, trusted: !!c,
    goto: async (h) => { await p.goto('about:blank'); await p.goto(SITE + h, { waitUntil: 'domcontentloaded' }); }, reload: () => p.reload({ waitUntil: 'domcontentloaded' }),
    js: (f, ...a) => p.evaluate(src(f, a)), shot: (s) => p.screenshot({ path: path.join(out, s + '.png') }), files: () => F, clearFiles: () => { F = []; }, type: (t) => p.keyboard.type(t, { delay: 40 }),
    tap: (q) => phone ? p.touchscreen.tap(q[0], q[1]) : p.mouse.click(q[0], q[1]), close: () => b.close() };
  if (!phone) { D.drag = async (a, z, o = {}) => { await p.mouse.move(...a); await p.mouse.down(); await sleep(o.hold || 40); for (let i = 1; i <= (o.n || 12); i++) { await p.mouse.move(...arcPt(a, z, o, i / (o.n || 12))); await sleep(o.quick ? 4 : 14); } await p.mouse.up(); }; D.press = async (q, f) => { await p.mouse.move(q[0], q[1]); await p.mouse.down(); await sleep(500); const r = await f(); await p.mouse.up(); return r; }; return D; }
  const dn = T ? (q) => T('touchStart', q) : (q, ch) => syn('touchStart', q, ch), mv = T ? (q) => T('touchMove', q) : (q) => syn('touchMove', q), up = T ? () => T('touchEnd', []) : (q) => syn('touchEnd', q);
  D.drag = async (a, z, o = {}) => {
    if (!T && await p.evaluate(q => { const e = document.elementFromPoint(q[0], q[1]); return e && e.type === 'range'; }, a)) { await p.mouse.move(...a); await p.mouse.down(); for (let i = 1; i <= 12; i++) await p.mouse.move(...arcPt(a, z, o, i / 12)); await p.mouse.up(); return; }
    await dn([a]); await sleep(o.hold || 40); const n = o.n || 12; let q = a; for (let i = 1; i <= n; i++) { q = arcPt(a, z, o, i / n); await mv([q]); await sleep(o.quick ? 4 : 14); } await up([q]); };
  D.pinch = async (ctr, r0, r1, ang, stag) => { let q = two(ctr, r0, 0); if (stag) { await dn([q[0]]); await sleep(stag); T ? await dn(q) : await dn(q, [1]); } else await dn(q); await sleep(60); for (let i = 1; i <= 16; i++) { q = two(ctr, r0 + (r1 - r0) * i / 16, ang * i / 16); await mv(q); await sleep(14); } await up(q); };
  D.pinchLift = async (ctr, r0, r1) => { let q = two(ctr, r0, 0); await dn([q[0]]); await sleep(160); T ? await dn(q) : await dn(q, [1]); await sleep(60); for (let i = 1; i <= 12; i++) { q = two(ctr, r0 + (r1 - r0) * i / 12, 0); await mv(q); await sleep(14); } 
    if (T) { await T('touchEnd', [q[1]], { ids: [1] }); await sleep(50); for (let i = 1; i <= 4; i++) { await T('touchMove', [[q[1][0] + i, q[1][1]]], { ids: [1] }); await sleep(16); } await T('touchEnd', []); } else { await syn('touchEnd', q, [0]); await sleep(50); for (let i = 1; i <= 4; i++) { await syn('touchMove', [q[0], [q[1][0] + i, q[1][1]]], [1]); await sleep(16); } await syn('touchEnd', q, [1]); } };
  D.press = async (q, f) => { await dn([q]); await sleep(500); const r = await f(); await up([q]); return r; };
  return D;
}

// Raw W3C WebDriver, enough for safaridriver and Appium
function wd(base) {
  const http = require('http');   // not fetch: it gives up after 5 minutes, and a cold simulator needs longer
  const once = (m, u, b) => new Promise((ok, no) => { const d = b === undefined ? '' : JSON.stringify(b), q = http.request(base + u, { method: m, headers: { 'content-type': 'application/json', 'content-length': Buffer.byteLength(d) } }, (r) => { const L = []; r.on('data', (x) => L.push(x)); r.on('end', () => { try { ok(JSON.parse(Buffer.concat(L).toString())); } catch (e) { no(e); } }); }); q.on('error', no); q.end(d); });
  const call = async (m, u, b) => { const j = await once(m, u, b); if (j.value && j.value.error) throw new Error(j.value.error + ': ' + String(j.value.message).slice(0, 200)); return j.value; };
  return call;
}
const ptr = (id, type, acts) => ({ type: 'pointer', id, parameters: { pointerType: type }, actions: acts });
const move = (q, ms = 0) => ({ type: 'pointerMove', duration: ms, x: Math.round(q[0]), y: Math.round(q[1]), origin: 'viewport' }), DOWN = { type: 'pointerDown', button: 0 }, UP = { type: 'pointerUp', button: 0 }, pause = (ms) => ({ type: 'pause', duration: ms });

// Real desktop Safari
async function safari(out) {
  const call = wd('http://localhost:4445'), dir = path.join(os.homedir(), 'Downloads');
  const s = await call('POST', '/session', { capabilities: { alwaysMatch: { browserName: 'safari' } } }), S = '/session/' + s.sessionId; await call('POST', S + '/window/rect', { x: 0, y: 0, width: 1400, height: 860 });
  const js = (f, ...a) => call('POST', S + '/execute/async', { script: `var cb=arguments[arguments.length-1];Promise.resolve().then(function(){return (${f}).apply(null, ${JSON.stringify(a)})}).then(cb,function(e){cb('ERR '+e)})`, args: [] });
  const act = (a) => call('POST', S + '/actions', { actions: a }); let seen = new Set();
  const list = () => fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => !/\.download$|^\./.test(f)) : [];
  const soft = () => js(() => { const g = HTMLCanvasElement.prototype.getContext; if (g.__soft) return; HTMLCanvasElement.prototype.getContext = function (k, o) { return g.call(this, k, k === '2d' ? Object.assign({}, o, { willReadFrequently: true }) : o); }; HTMLCanvasElement.prototype.getContext.__soft = 1; });   // a cloud Mac has no graphics card: its fast canvas fails on every site, example.com too
  const info = { version: s.capabilities.browserVersion, build: s.capabilities['safari:platformBuildVersion'] }; console.log('Safari', JSON.stringify(info));
  return { name: 'real Safari ' + info.version, phone: false, wait: sleep, js,
    goto: async (h) => { await call('POST', S + '/url', { url: 'about:blank' }); await call('POST', S + '/url', { url: SITE + h }); if (process.env.SOFT !== '0') await soft(); }, reload: async () => { await call('POST', S + '/refresh', {}); if (process.env.SOFT !== '0') await soft(); }, outside: (u) => call('POST', S + '/url', { url: u }),
    shot: async (n) => fs.writeFileSync(path.join(out, n + '.png'), Buffer.from(await call('GET', S + '/screenshot'), 'base64')),
    files: () => list().filter(f => !seen.has(f)).map(f => path.join(dir, f)), clearFiles: () => { seen = new Set(list()); },
    onPrompt: async () => { try { execSync(`screencapture -x "${out}/desktop-last.png"`); } catch (e) {} },
    type: async (t) => { const k = []; for (const ch of t) k.push({ type: 'keyDown', value: ch }, { type: 'keyUp', value: ch }); await call('POST', S + '/actions', { actions: [{ type: 'key', id: 'k', actions: k }] }); },
    tap: (q) => act([ptr('m', 'mouse', [move(q), DOWN, pause(40), UP])]),
    drag: (a, z, o = {}) => { const n = o.n || 12, L = [move(a), DOWN, pause(o.hold || 60)]; for (let i = 1; i <= n; i++) L.push(move(arcPt(a, z, o, i / n), o.quick ? 5 : 16)); L.push(UP); return act([ptr('m', 'mouse', L)]); },
    press: async (q, f) => { await act([ptr('m', 'mouse', [move(q), DOWN, pause(400)])]); const r = await f(); await act([ptr('m', 'mouse', [UP])]); return r; },
    close: () => call('DELETE', S) };
}

// Mobile Safari in the iOS Simulator, through Appium's XCUITest driver. Every gesture is a native touch, not a script event.
async function ios(out) {
  const call = wd('http://127.0.0.1:4723'), udid = process.env.UDID;
  let s = null; for (let i = 0; !s; i++) try { s = await call('POST', '/session', { capabilities: { alwaysMatch: { platformName: 'iOS', browserName: 'Safari', 'appium:automationName': 'XCUITest', 'appium:udid': udid, 'appium:noReset': true, 'appium:newCommandTimeout': 900, 'appium:simulatorStartupTimeout': 600000, 'appium:reduceMotion': false, 'appium:wdaLaunchTimeout': 300000, 'appium:wdaConnectionTimeout': 300000, 'appium:webviewConnectTimeout': 60000, 'appium:includeSafariInWebviews': true, 'appium:safariInitialUrl': SITE, ...(process.env.WDA ? { 'appium:usePrebuiltWDA': false } : {}) }, firstMatch: [{}] } }); } catch (e) { console.log('  session try', i + 1, String(e.message).slice(0, 90)); if (i > 3) throw e; await sleep(15000); }
  const S = '/session/' + s.sessionId; await call('POST', S + '/timeouts', { script: 60000 }); console.log('iOS', s.capabilities.platformVersion || s.capabilities['appium:platformVersion'], s.capabilities.deviceName || s.capabilities['appium:deviceName']);
  const ctxs = async () => call('GET', S + '/contexts'); let web = null, cur = null; const toWeb = async () => { for (let i = 0; i < 30; i++) { const L = await ctxs(); const w = L.filter(x => /^WEBVIEW/.test(x)); if (w.length) { web = w[w.length - 1]; await call('POST', S + '/context', { name: web }); cur = 'web'; return; } await sleep(1000); } throw new Error('no web view'); };
  const nat = async () => { if (cur !== 'nat') { await call('POST', S + '/context', { name: 'NATIVE_APP' }); cur = 'nat'; } }, wb = async () => { if (cur !== 'web') { if (web) try { await call('POST', S + '/context', { name: web }); cur = 'web'; return; } catch (e) {} await toWeb(); } };
  await toWeb();
  const js = async (f, ...a) => { await wb(); return call('POST', S + '/execute/async', { script: `var cb=arguments[arguments.length-1];Promise.resolve().then(function(){return (${f}).apply(null, ${JSON.stringify(a)})}).then(cb,function(e){cb('ERR '+e)})`, args: [] }); };
  const x = (script, args) => call('POST', S + '/execute/sync', { script, args: [args || {}] });
  // where the page sits on the screen: read the web view's own frame
  let off = null; const where = async () => { await nat(); const el = await call('POST', S + '/elements', { using: 'class name', value: 'XCUIElementTypeWebView' }); let best = null; for (const e of el) { const r = await call('GET', S + '/element/' + Object.values(e)[0] + '/rect'); if (!best || r.height * r.width > best.height * best.width) best = r; } return best; };
  const calib = async () => { const m = await js(() => { window.__t = null; if (!window.__cal) { window.__cal = 1; } return [innerWidth, innerHeight, visualViewport.offsetTop, visualViewport.scale]; }); const r = await where(); off = { r, m }; return off; };
  // measured, not assumed: a native touch is made and the page says where it felt it
  const learn = async () => { await js(() => { window.__pt = null; const f = (e) => { window.__pt = [e.touches[0].clientX, e.touches[0].clientY]; e.stopImmediatePropagation(); e.preventDefault(); }; window.addEventListener('touchstart', f, { capture: true, passive: false, once: true }); const k = (e) => { e.stopImmediatePropagation(); e.preventDefault(); }; ['pointerdown', 'pointerup', 'click', 'touchend'].forEach(t => window.addEventListener(t, k, { capture: true, once: true, passive: false })); setTimeout(() => ['pointerdown', 'pointerup', 'click', 'touchend'].forEach(t => window.removeEventListener(t, k, true)), 1500); }); await nat(); const q = [200, 420]; await x('mobile: tap', { x: q[0], y: q[1] }); await sleep(1700); const p = await js(() => window.__pt); if (!p) return null; return [q[0] - p[0], q[1] - p[1]]; };
  let D0 = [0, 62]; /* measured on iPhone 17, iOS 26.5, three runs; the measuring tap itself turned the page to the next work */ const to = async (q) => { if (!D0) { D0 = await learn(); console.log('page offset on screen', JSON.stringify(D0)); if (!D0) { const c = await calib(); D0 = [c.r.x, c.r.y]; } } return [q[0] + D0[0], q[1] + D0[1]]; };
  const act = async (a) => { await nat(); await call('POST', S + '/actions', { actions: a }); };
  const store = `${os.homedir()}/Library/Developer/CoreSimulator/Devices/${udid}/data/Containers/Shared/AppGroup`; let seen = new Set();
  const list = () => { try { return execSync(`find "${store}" -path "*File Provider Storage*" -type f ! -name ".*" ! -name "*.download" ! -path "*.download/*" 2>/dev/null`).toString().split('\n').filter(Boolean); } catch (e) { return []; } };
  const find = (v) => call('POST', S + '/elements', { using: '-ios predicate string', value: v }).then(L => L.map(e => Object.values(e)[0]), () => []);
  let tipped = 0; const tip = async () => { if (tipped > 2) return; tipped++; await sleep(5000); await nat(); if ((await find(`label CONTAINS 'View Bookmarks'`)).length) { await x('mobile: tap', { x: 365, y: 619 }); console.log('  closed Safari\'s own first-run tip'); tipped = 9; await sleep(800); } };   // iOS 26 shows a tip over the bottom bar once
  const drv = { slow: 1, name: `iOS ${s.capabilities.platformVersion || s.capabilities['appium:platformVersion']} Simulator, Mobile Safari`, phone: true, wait: sleep, js, prompts: [], promptWait: 0,
    goto: async (h) => { await wb(); await call('POST', S + '/url', { url: SITE + '?t=' + Date.now() + h }); await sleep(1500); await tip(); }, reload: async () => { await wb(); await call('POST', S + '/refresh', {}); },
    shot: async (n) => { execSync(`xcrun simctl io ${udid} screenshot "${path.join(out, n + '.png')}" 2>/dev/null`); }, files: () => list().filter(f => !seen.has(f)), clearFiles: () => { seen = new Set(list()); },
    onPrompt: async () => { await nat(); const v = await find(`type == 'XCUIElementTypeButton' AND label == 'View' AND visible == 1`), dl = v.length ? await find(`type == 'XCUIElementTypeButton' AND label == 'Download' AND visible == 1`) : []; if (!dl.length) return false; let best = null; for (const id of dl) { const r = await call('GET', S + '/element/' + id + '/rect'); if (r.y > 250 && r.y < 600) best = r; } if (!best) return false;
      if (!drv.prompts.length) execSync(`xcrun simctl io ${udid} screenshot "${path.join(out, 'ios-download-prompt.png')}" 2>/dev/null`); if (drv.promptWait) { console.log('  waiting', drv.promptWait, 'ms before saying yes'); await sleep(drv.promptWait); } drv.prompts.push(1); await x('mobile: tap', { x: best.x + best.width / 2, y: best.y + best.height / 2 }); return true; },
    keysTop: 1, type: async (t) => { await nat(); for (const ch of t) { const k = await find(`type == 'XCUIElementTypeKey' AND label ==[c] '${ch}'`); if (k.length) await call('POST', S + '/element/' + k[0] + '/click', {}); else console.log('  no key', ch); } },
    hideKeys: async () => { await nat(); let k = await find(`type == 'XCUIElementTypeButton' AND label IN {'Done', 'done', 'selected'} AND visible == 1`); if (k.length) await call('POST', S + '/element/' + k[k.length - 1] + '/click', {}); else await x('mobile: tap', { x: 358, y: 531 }); await sleep(1200); },
    tap: async (q) => { const p = await to(q); await nat(); await x('mobile: tap', { x: p[0], y: p[1] }); },
    drag: async (a, z, o = {}) => { const n = o.n || 12, L = [move(await to(a)), DOWN, pause(o.hold || 60)]; for (let i = 1; i <= n; i++) L.push(move(await to(arcPt(a, z, o, i / n)), o.quick ? 12 : 30)); L.push(UP); await act([ptr('f1', 'touch', L)]); },
    pinch: async (ctr, r0, r1, ang, stag) => { const A = two(await to(ctr), r0, 0), L = [[move(A[0]), DOWN], [move(A[1]), ...(stag ? [pause(stag)] : []), DOWN]]; if (stag) L[0].push(pause(stag)); [0, 1].forEach(k => { L[k].push(pause(80)); }); const c = await to(ctr); for (let i = 1; i <= 12; i++) { const q = two(c, r0 + (r1 - r0) * i / 12, ang * i / 12); L[0].push(move(q[0], 30)); L[1].push(move(q[1], 30)); } L[0].push(UP); L[1].push(UP); await act([ptr('f1', 'touch', L[0]), ptr('f2', 'touch', L[1])]); },
    pinchLift: async (ctr, r0, r1) => { const c = await to(ctr), A = two(c, r0, 0), Z = two(c, r1, 0); await act([ptr('f1', 'touch', [move(A[0]), DOWN, pause(240), move(Z[0], 350), UP, pause(300)]), ptr('f2', 'touch', [move(A[1]), pause(160), DOWN, pause(80), move(Z[1], 350), pause(80), move([Z[1][0] + 5, Z[1][1]], 150), UP])]); },
    close: () => call('DELETE', S) };
  return drv;
}
module.exports = (name, out) => name === 'safari' ? safari(out) : name === 'ios' ? ios(out) : playwright(name, out);
