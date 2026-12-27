// One walk through the live site, run on several engines through a small driver (see drivers.js).
// Reads the page only; changes nothing on the site. Usage: node run.js <driver> [part ...]
// Driver: goto(hash) reload() js(fnSource,...args) tap([x,y]) drag(a,z,opt) pinch(center,r0,r1,angle,stagger) shot(name) files() clearFiles() wait(ms) phone
const fs = require('fs'), path = require('path');
function dims(f) {   // width, height and kind from the file's own bytes
  const b = fs.readFileSync(f);
  if (b.slice(0, 4).toString('hex') === '89504e47') return ['png', b.readUInt32BE(16), b.readUInt32BE(20), b.slice(-12).toString('latin1').includes('IEND')];
  if (b.slice(0, 2).toString('hex') === 'ffd8') { let i = 2; while (i < b.length) { if (b[i] !== 0xff) { i++; continue; } const m = b[i + 1]; if (m === 0xff) { i++; continue; } if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return ['jpeg', b.readUInt16BE(i + 7), b.readUInt16BE(i + 5), b.slice(-64).includes(Buffer.from([0xff, 0xd9]))]; i += 2 + b.readUInt16BE(i + 2); } }
  if (b.slice(8, 12).toString() === 'WEBP') { const k = b.slice(12, 16).toString(); const wh = k === 'VP8 ' ? [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff] : k === 'VP8L' ? [(b.readUInt32LE(21) & 0x3fff) + 1, ((b.readUInt32LE(21) >> 14) & 0x3fff) + 1] : [b.readUIntLE(24, 3) + 1, b.readUIntLE(27, 3) + 1]; return ['webp', wh[0], wh[1], b.readUInt32LE(4) + 8 <= b.length]; }
  return ['unknown: ' + b.slice(0, 16).toString('latin1'), 0, 0, false];
}
module.exports = async (d, parts, out) => {
  const R = []; const rec = (area, what, ok, note) => { R.push({ engine: d.name, area, what, ok, note: note == null ? '' : typeof note === 'string' ? note : JSON.stringify(note) }); console.log(`${ok === true ? 'PASS' : ok === false ? 'FAIL' : 'NOTE'} [${area}] ${what}${note == null ? '' : ' :: ' + (typeof note === 'string' ? note : JSON.stringify(note))}`); fs.writeFileSync(path.join(out, 'results.json'), JSON.stringify(R, null, 1)); };
  const look = (s, txt, go) => d.js((s, txt, go) => {
    const e = [...document.querySelectorAll(s)].find(e => { const r = e.getBoundingClientRect(); return r.width && r.height && (!e.checkVisibility || e.checkVisibility()) && (!txt || (e.innerText || '').trim().toLowerCase().startsWith(txt.toLowerCase())); }); if (!e) return null;
    const hit = () => { const r = e.getBoundingClientRect(), h = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return !!h && (e.contains(h) || h.contains(e) && h.tagName === 'LABEL'); };
    if (go && !hit() && innerWidth > 720) e.scrollIntoView({ block: 'center', behavior: 'instant' }); else if (go && !hit()) { let p = e.parentElement; while (p && !(p.scrollHeight > p.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(p).overflowY))) p = p.parentElement; const r = e.getBoundingClientRect(), want = innerHeight - 90 - Math.min(r.height / 2, 60); if (p) p.scrollTo({ top: p.scrollTop + r.y + r.height / 2 - want, behavior: 'instant' }); else e.scrollIntoView({ block: 'center', behavior: 'instant' }); }
    const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, r.width, r.height, r.x, r.y, hit()]; }, s, txt || '', !!go);
  const box = async (s, txt) => { let b = await look(s, txt, 1), y = null; for (let i = 0; !b && i < (d.slow ? 25 : 8); i++) { await d.wait(400); b = await look(s, txt, 1); } for (let i = 0; b && i < 10 && b[5] !== y; i++) { y = b[5]; await d.wait(200); b = await look(s, txt); } if (b && !b[6]) console.log('  (covered: ' + s + ')'); return b; };   // measured until it has stopped moving
  const tap = async (s, txt) => { const b = await box(s, txt); if (!b) throw new Error('nothing to tap: ' + s + ' ' + (txt || '')); await d.tap([b[0], b[1]]); return b; };
  const until = async (fn, ms, ...a) => { const t = Date.now(); if (d.slow) ms *= 3; for (;;) { let v; try { v = await d.js(fn, ...a); } catch (e) { v = null; } if (v) return v; if (Date.now() - t > ms) return null; await d.wait(300); } };
  const newFile = async (ms, act) => { if (d.slow) ms *= 1.5; d.clearFiles(); await act(); const t = Date.now(); while (Date.now() - t < ms) { await d.wait(500); if (d.onPrompt) await d.onPrompt(); const f = d.files(); if (f.length) return { f: f[0], ms: Date.now() - t }; } return null; };
  const openWork = async (id) => { await d.goto('#w/' + id); const ok = await until((id) => window.__pvRestReady && document.getElementById('lightbox').classList.contains('open') && state.currentList[state.activeWorkIndex] && state.currentList[state.activeWorkIndex].id === id && document.getElementById('lbImage').naturalWidth > 0, 45000, id); for (let i = 0, y = null; i < 12; i++) { await d.wait(500); const z = await d.js((s) => { const e = document.querySelector(s); return e && [...document.querySelectorAll('.pv-sd-btn, .pv-ph-bar button')].map(b => Math.round(b.getBoundingClientRect().x + b.getBoundingClientRect().y)).join(); }, 'body'); if (z === y) break; y = z; } await d.wait(700); return ok; };   // until the buttons have stopped moving
  const DL = d.phone ? '.pv-ph-bar [data-k=dl]' : '#lbHighResLink', SV = d.phone ? '.pv-ph-bar [data-k=save]' : '#lbSaveBtn', ST = d.phone ? '.pv-ph-bar [data-k=studio]' : '.pv-sd-btn';
  const part = async (name, fn) => { if (parts.length && !parts.includes(name)) return; const t = Date.now(); try { await fn(); } catch (e) { rec(name, 'could not finish', null, String(e.message || e).slice(0, 300)); try { await d.shot(name + '-stuck'); } catch (x) {} } console.log(`  (${name}: ${Math.round((Date.now() - t) / 1000)} s)`); };

  await part('download', async () => {
    for (const [id, host] of [['VAULT-554', 'Wikimedia'], ['VAULT-009', 'The Met'], ['VAULT-057', 'Chicago'], ['VAULT-049', 'Cleveland']]) {
      if (!(await openWork(id))) { rec('download', `${id} (${host}) opens`, false); await d.shot('dl-' + id + '-noopen'); continue; }
      for (const [label, k] of [['Web', 'web'], ['Full size', 'orig']]) {
        await tap(DL); await d.wait(1000);
        const head = await d.js(() => { const h = document.querySelector('header'), l = document.getElementById('lightbox'), r = h.getBoundingClientRect(), e = document.elementFromPoint(innerWidth / 2, 30); return { headerOnTop: !!(e && h.contains(e)), dl: !!document.querySelector('.pv-dl:not([hidden])') }; });
        if (id === 'VAULT-554' && k === 'web') { await d.shot('dl-sheet'); rec('download', 'sheet opens', head.dl); if (d.phone) rec('download', 'the open painting stays on top behind the sheet', !head.headerOnTop, head.headerOnTop ? 'the wall header (search, filters) shows over the painting while the sheet is up' : ''); }
        const said = await d.js((k) => { const n = document.querySelector(`.pv-dl [data-n="${k}"]`); return n && n.textContent; }, k);
        const g = await newFile(60000, () => tap(`.pv-dl [data-k=${k}]`));
        const lab = await d.js((k) => { const n = document.querySelector(`.pv-dl [data-n="${k}"]`); return n && n.textContent; }, k);
        if (!g) { rec('download', `${host}, ${label}`, false, { nothingArrived: true, buttonSays: lab }); await d.shot(`dl-${id}-${k}-none`); }
        else { const [t, w, h, whole] = dims(g.f), m = /(\d+) × (\d+)/.exec(said || ''); const ok = t !== 'unknown' && w > 0 && whole && (!m || (+m[1] === w && +m[2] === h)); rec('download', `${host}, ${label}`, ok, { file: path.basename(g.f), kind: t, px: w + 'x' + h, MB: +(fs.statSync(g.f).size / 1e6).toFixed(2), whole, buttonSaid: said, sec: +(g.ms / 1000).toFixed(1) }); }
        if (await d.js(() => !!document.querySelector('.pv-dl:not([hidden])'))) { await tap('.pv-dl .pv-card-x'); await d.wait(500); }
      }
    }
  });

  await part('slowyes', async () => {   // iPhone Safari asks before it downloads; the page drops the file after 4 seconds (index.html, save())
    if (!('promptWait' in d)) return;
    for (const [w, t] of [[0, 'at once'], [8000, 'after 8 seconds']]) { await openWork('VAULT-049'); await tap(DL); await d.wait(900); d.promptWait = w; d.prompts.length = 0; const g = await newFile(45000, () => tap('.pv-dl [data-k=web]')); const p = d.prompts.length; let x = null; if (g) x = dims(g.f); rec('download', `saying yes to the prompt ${t}`, p ? !!(g && x[1] && x[3]) : null, { prompted: !!p, file: g && path.basename(g.f), px: x && x[1] + 'x' + x[2] }); await d.shot('slowyes-' + w); }
    d.promptWait = 0;
  });

  await part('save', async () => {
    await openWork('VAULT-554'); await tap(SV); await d.wait(800);
    const on = () => d.js(() => state.savedIds.has('VAULT-554'));
    rec('save', 'Save marks the painting', await on(), await d.js((s) => document.querySelector(s).innerText, SV)); await d.shot('save-on');
    await d.reload(); await d.wait(3000); await until(() => window.__pvRestReady, 40000); await d.wait(1500);
    rec('save', 'still saved after a reload', await on());
    await d.goto(''); await until(() => window.__pvRestReady, 40000); await d.wait(1500); if (await d.js(() => !!document.querySelector('.pv-welcome-in') && document.querySelector('.pv-welcome-in').getBoundingClientRect().width > 0)) { await d.shot('save-welcome'); await d.tap([d.phone ? 8 : 40, d.phone ? 300 : 400]); await d.wait(900); }
    await tap('#savedFilterBtn'); await d.wait(2500); await d.shot('save-view');
    rec('save', 'the Saved view shows it', await d.js(() => state.onlySaved && /Nighthawks/i.test(document.body.innerHTML) && [...document.querySelectorAll('main img, #wall img, img')].some(i => /Nighthawks/.test(i.src + i.alt) && i.getBoundingClientRect().width > 40)));
    await openWork('VAULT-554'); await tap(SV); await d.wait(700); await d.shot('save-card'); await tap('button', 'Remove from saved'); await d.wait(700); rec('save', 'a second tap offers Remove from saved, and it works', !(await on()));
  });

  await part('studio', async () => {
    await openWork('VAULT-554'); await tap(ST); const up = await until(() => window.pvSRoom && pvSRoom.state.open && document.querySelector('.pv-studio:not([hidden]) canvas'), 20000); await d.wait(2500);
    rec('studio', 'Studio opens on the painting', !!up); await d.shot('studio-open');
    const sig = () => d.js(() => { const c = document.querySelector('.pv-studio:not([hidden]) .pv-dx-pv canvas'), t = document.createElement('canvas'); t.width = t.height = 24; const x = t.getContext('2d'); x.drawImage(c, 0, 0, 24, 24); return [...x.getImageData(0, 0, 24, 24).data].reduce((a, v, i) => (a * 31 + v) % 1000003, 7) + ':' + c.width + 'x' + c.height; });
    const s0 = await sig(); await tap('.pv-studio [data-fx=duo]'); await d.wait(1500); const s1 = await sig(); rec('studio', 'a tap changes the look (Duotone)', s0 !== s1);
    await tap('.pv-studio [data-grp=print]'); await d.wait(800); const fx = await d.js(() => [...document.querySelectorAll('.pv-studio:not([hidden]) [data-fx]')].filter(b => b.getBoundingClientRect().width).map(b => b.dataset.fx)); const pick = fx.includes('half') ? 'half' : fx[0];
    await tap(`.pv-studio [data-fx="${pick}"]`); await d.wait(2500); const s2 = await sig(); rec('studio', `a print look (${pick})`, s2 !== s1); await d.shot('studio-print');
    rec('studio', 'the picture stays in view while settings scroll', await d.js(() => { const r = document.querySelector('.pv-studio:not([hidden]) .pv-dx-pv canvas').getBoundingClientRect(); return r.bottom > 60 && r.top < innerHeight * .6; }));
    await tap('.pv-studio:not([hidden]) details:not([open]) summary'); await d.wait(700);
    const rg = await box('.pv-studio:not([hidden]) input[type=range]');
    if (rg) { const v = () => d.js(() => { const e = [...document.querySelectorAll('.pv-studio:not([hidden]) input[type=range]')].find(e => e.getBoundingClientRect().width && (!e.checkVisibility || e.checkVisibility())); return [+e.value, +e.min, +e.max]; }); const v0 = await v(), f = (v0[0] - v0[1]) / (v0[2] - v0[1]), x0 = rg[4] + 8 + (rg[2] - 16) * f, x1 = rg[4] + rg[2] * (f > .5 ? .2 : .85); await d.drag([x0, rg[1]], [x1, rg[1]], { n: 12 }); await d.wait(1800); const v1 = await v(), s3 = await sig(); rec('studio', 'a slider drags and the picture follows', v1[0] !== v0[0] && s3 !== s2, { from: v0[0], to: v1[0] }); await d.shot('studio-slider'); }
    const cmp = await box('.pv-studio:not([hidden]) [data-cmp]'); if (cmp && d.press) { const a = await sig(); const mid = await d.press(cmp, sig); await d.wait(600); const z = await sig(); rec('studio', 'Hold to compare shows the original, letting go brings the look back', mid !== a && z === a); }
    const g = await newFile(40000, () => tap('.pv-studio:not([hidden]) [data-a=spng]')); if (!g) { rec('studio', 'Download arrives', false, 'nothing arrived'); await d.shot('studio-nofile'); } else { const [t, w, h, whole] = dims(g.f); rec('studio', 'Download arrives', t === 'png' && whole && w > 1000, { file: path.basename(g.f), px: w + 'x' + h, MB: +(fs.statSync(g.f).size / 1e6).toFixed(2) }); }
    const n0 = await d.js(() => state.savedIds.size); if (d.phone) { const tr = await box('.pv-rm-tg'); await d.tap(tr); await d.wait(800); await d.shot('studio-tray'); }
    await tap('.pv-rm-put'); await d.wait(1500); const n1 = await d.js(() => state.savedIds.size); rec('studio', 'Save this keeps the made picture', n1 === n0 + 1); await d.shot('studio-saved');
    await d.goto(''); await until(() => window.__pvRestReady, 40000); await d.wait(1000); rec('studio', 'the made picture survives a reload', await d.js((n) => state.savedIds.size === n && [...state.savedIds].some(i => /-MADE-/.test(i)) && (state.minedClips || []).some(c => /-MADE-/.test(c.id)), n1));
    rec('studio', 'the original painting is still in the library after its made version was saved', await d.js(() => WORKS.some(w => w.id === 'VAULT-554')));
    await d.goto('?q=nighthawks'); await until(() => window.__pvRestReady && state.currentList.length < 500, 30000); await d.wait(5000); await d.shot('studio-search-after'); rec('studio', 'and a search for it still finds it', await d.js(() => state.currentList.some(w => w.id === 'VAULT-554')), await d.js(() => { const m = /\d+ works?/.exec(document.body.innerText); return m && m[0]; }));
    // details: draw a box with a finger, on another painting
    await openWork('VAULT-049'); await tap(ST); await d.wait(3000); await tap('.pv-rm-t[data-tool=details]'); await until(() => document.querySelector('.pv-details:not([hidden]) .pv-de-wrap img, .pv-details:not([hidden]) .pv-de-wrap canvas'), 15000); await d.wait(2500);
    const w = await box('.pv-details:not([hidden]) .pv-de-wrap'); const a = [w[4] + w[2] * .45, w[5] + w[3] * .4], z = [w[4] + w[2] * .75, w[5] + w[3] * .85]; await d.drag(a, z, { n: 14 }); await d.wait(800); const bx = await d.js(() => JSON.stringify(pvDetails.boxes)); const B = JSON.parse(bx)[0]; rec('studio', 'Details: a dragged box lands where the finger went', !!B && Math.abs(B[0] - .45) < .05 && Math.abs(B[1] - .4) < .06 && Math.abs(B[2] - .75) < .05, bx); await d.shot('details-box');
  });

  await part('canvas', async () => {
    await d.goto('', true); await openWork('VAULT-554'); await tap(ST); await d.wait(3000); await tap('.pv-rm-t[data-tool=collage]');
    await until(() => window.pvCut && pvCut.state().pieces.length === 1, 25000); await d.wait(1500); await d.shot('canvas-open');
    const S = () => d.js(() => JSON.parse(JSON.stringify(pvCut.state().pieces.map(p => ({ id: p.id, x: +p.x.toFixed(3), y: +p.y.toFixed(3), s: +p.s.toFixed(3), r: +(p.r || 0).toFixed(1) })))));
    const C = () => d.js(() => { const c = document.querySelector('.pv-cut canvas'); let r = c.getBoundingClientRect(); if (r.top < 40 || r.bottom > innerHeight) { c.scrollIntoView({ block: 'nearest' }); r = c.getBoundingClientRect(); } return [r.x, r.y, r.width, r.height]; });
    let c = await C(); const P = (u, v) => [c[0] + c[2] * u, c[1] + c[3] * v];
    const near = (a, b, e = .04) => Math.abs(a - b) <= e;
    rec('canvas', 'opens with the painting on the sheet', (await S()).length === 1, await S());
    const y0 = await d.js(() => [scrollY, document.querySelector('.pv-cut .pv-dx') ? document.querySelector('.pv-cut .pv-dx').scrollTop : 0]);
    if (process.env.CANVAS2 && d.pinch) {   // what does the page hear when the second finger lands late? on the canvas, then on a bare box with no site code
      for (const where of ['the canvas', 'a bare box']) {
        await d.js((w) => { let t = document.querySelector('.pv-cut canvas'); if (w === 'a bare box') { t = document.createElement('div'); t.id = 'bare'; t.style.cssText = 'position:fixed;left:0;top:0;width:100vw;height:60vh;z-index:99999;background:#345;touch-action:none'; document.body.append(t); } window.__ev = []; const t0 = performance.now(); ['pointerdown', 'pointerup', 'pointercancel', 'touchstart', 'touchend', 'touchcancel', 'gesturestart'].forEach(k => t.addEventListener(k, (e) => window.__ev.push([Math.round(performance.now() - t0), k, e.pointerId || (e.touches && e.touches.length) || 0, Math.round(e.clientX || 0)]), true)); let n = {}; t.addEventListener('pointermove', (e) => { n[e.pointerId] = (n[e.pointerId] || 0) + 1; window.__mv = n; }, true); }, where);
        for (const st of [0, 40, 160, 400]) { await d.js(() => { window.__ev.length = 0; window.__mv = {}; }); const b = (await S())[0]; await d.pinch(P(.5, .5), 28, 62, 0, st); await d.wait(700); const q = (await S())[0]; rec('fingers', `${where}, second finger ${st} ms late`, null, { size: [b.s, q.s], moved: +(q.x - b.x).toFixed(3), heard: await d.js(() => window.__ev), moves: await d.js(() => window.__mv) }); await d.js(() => { const p = pvCut.state().pieces[0]; Object.assign(p, { x: .5, y: .5, s: .72, r: 0 }); window.dispatchEvent(new Event('resize')); }); await d.wait(300); }
        await d.js(() => { const e = document.getElementById('bare'); if (e) e.remove(); });
      }
    } else if (!process.env.CANVAS2) {
    // 1 drag, twice: slow and a flick
    let p0 = (await S())[0]; await d.drag(P(.5, .5), P(.68, .68), { n: 16 }); await d.wait(500); let p1 = (await S())[0];
    rec('canvas', 'one finger moves a piece by as much as it travels', near(p1.x - p0.x, .18) && near(p1.y - p0.y, .18), { from: [p0.x, p0.y], to: [p1.x, p1.y], want: '+0.18, +0.18' }); await d.shot('canvas-dragged');
    rec('canvas', 'the page does not scroll under the drag', JSON.stringify(y0) === JSON.stringify(await d.js(() => [scrollY, document.querySelector('.pv-cut .pv-dx') ? document.querySelector('.pv-cut .pv-dx').scrollTop : 0])));
    await d.drag(P(.68, .68), P(.3, .4), { n: 3, quick: 1 }); await d.wait(500); let p2 = (await S())[0]; rec('canvas', 'a fast flick keeps hold of it', near(p2.x, p1.x - .38, .05) && near(p2.y, p1.y - .28, .05), { to: [p2.x, p2.y], want: [+(p1.x - .38).toFixed(2), +(p1.y - .28).toFixed(2)] });
    // undo, redo
    console.log('  bar:', JSON.stringify(await d.js(() => [...document.querySelectorAll('.pv-cv-hist button')].map(b => b.dataset.a + (b.disabled ? ' off' : ' on') + [...'xy'].map(k => Math.round(b.getBoundingClientRect()[k]))))));
    await tap('.pv-cut [data-a=undo]'); await d.wait(500); let u = (await S())[0];
    if (near(u.x, p2.x, .01)) { rec('canvas', 'the first tap on Undo right after a flick is heard', false, 'needed a second tap'); await tap('.pv-cut [data-a=undo]'); await d.wait(500); u = (await S())[0]; } else rec('canvas', 'the first tap on Undo right after a flick is heard', true);
    rec('canvas', 'Undo steps back one move', near(u.x, p1.x, .01) && near(u.y, p1.y, .01), [u.x, u.y]);
    await tap('.pv-cut [data-a=redo]'); await d.wait(500); u = (await S())[0]; rec('canvas', 'Redo puts it back', near(u.x, p2.x, .01), [u.x, u.y]);
    await tap('.pv-cut [data-a=undo]'); await tap('.pv-cut [data-a=undo]'); await d.wait(600); u = (await S())[0]; rec('canvas', 'Undo twice returns to the start', near(u.x, p0.x, .01) && near(u.s, p0.s, .01), [u.x, u.y]);
    c = await C();
    if (d.pinch) for (const [label, stag] of [['one finger down, then the other', 160], ['both fingers down together', 0]]) {
      const b = (await S())[0]; await d.tap(P(.05, .04)); await d.wait(400);   // nothing selected first, as when you just grab it
      await d.pinch(P(b.x, b.y), 28, 62, 0, stag); await d.wait(700); const q = (await S())[0]; rec('canvas', `pinch out, ${label}`, q.s > b.s * 1.5, { size: [b.s, q.s], want: '×2.2', moved: [+(q.x - b.x).toFixed(3), +(q.y - b.y).toFixed(3)], turn: q.r }); await d.shot('canvas-pinch' + (stag ? '-stag' : '-same'));
      await d.pinch(P(q.x, q.y), 62, 28, 0, stag); await d.wait(700); const q2 = (await S())[0]; rec('canvas', `pinch in, ${label}`, q2.s < q.s * .7 || (q.s === b.s && q2.s < q.s * .7), { size: [q.s, q2.s] });
      await d.js(() => { const p = pvCut.state().pieces[0]; Object.assign(p, { x: .5, y: .5, s: .72, r: 0 }); window.dispatchEvent(new Event('resize')); }); await d.wait(300);
      await d.pinch(P(.5, .5), 50, 50, Math.PI / 6, stag); await d.wait(600); const t = (await S())[0]; rec('canvas', `two-finger turn, ${label}`, Math.abs(((t.r % 360) + 360) % 360 - 30) < 6, { turned: t.r, want: 30 });
      await d.js(() => { const p = pvCut.state().pieces[0]; Object.assign(p, { x: .5, y: .5, s: .72, r: 0 }); window.dispatchEvent(new Event('resize')); }); await d.wait(300);
    }
    if (d.pinchLift) { const b = (await S())[0]; await d.tap(P(.05, .04)); await d.wait(300); await d.pinchLift(P(b.x, b.y), 28, 50); await d.wait(600); const q = (await S())[0]; rec('canvas', 'after a pinch, lifting one finger does not make the piece jump', near(q.x, b.x, .06) && near(q.y, b.y, .06), { moved: [+(q.x - b.x).toFixed(3), +(q.y - b.y).toFixed(3)] }); await d.shot('canvas-lift'); await d.js(() => { const p = pvCut.state().pieces[0]; Object.assign(p, { x: .5, y: .5, s: .72, r: 0 }); window.dispatchEvent(new Event('resize')); }); await d.wait(300); }
    // corner handle and turn knob
    c = await C(); await d.js(() => { const p = pvCut.state().pieces[0]; Object.assign(p, { x: .5, y: .5, s: .6, r: 0 }); window.dispatchEvent(new Event('resize')); }); await d.wait(300); await d.tap(P(.5, .5)); await d.wait(500);
    const g = await d.js(async () => { const p = pvCut.state().pieces[0], s = await pvCut.sprite(p.id, 1); return s.ar; }); const short = Math.min(c[2], c[3]), hw = .6 * short / 2, hh = hw / g; const k = [c[0] + c[2] / 2, c[1] + c[3] / 2];
    await d.shot('canvas-handles'); await d.drag([k[0] + hw + 3, k[1] + hh + 3], [k[0] + hw * 1.4 + 3, k[1] + hh * 1.4 + 3], { n: 12, hold: 120 }); await d.wait(500); let h = (await S())[0]; rec('canvas', 'a corner handle resizes', near(h.s, .84, .06), { size: [.6, h.s], want: .84 });
    await d.js(() => { const p = pvCut.state().pieces[0]; Object.assign(p, { x: .5, y: .5, s: .6, r: 0 }); window.dispatchEvent(new Event('resize')); }); await d.wait(300);
    const kn = hh + 34; await d.drag([k[0], k[1] - kn], [k[0] + kn, k[1]], { n: 14, hold: 120, arc: k }); await d.wait(500); h = (await S())[0]; rec('canvas', 'the knob turns it', near(h.r, 90, 6), { turned: h.r, want: 90 }); await d.shot('canvas-turned');
    await tap('.pv-cut [data-a=undo]'); await d.wait(500);
    }
    // add by search, by tap
    const q = await box('.pv-cut-q'); await d.tap(q); await d.wait(700); await d.shot('canvas-keyboard'); await d.type('skull'); await d.wait(3500); await d.shot('canvas-search'); rec('canvas', 'the search box is in sight while the keyboard is up', d.keysTop ? await d.js((k) => { const r = document.querySelector('.pv-cut-q').getBoundingClientRect(); return r.top >= 0 && r.bottom - visualViewport.offsetTop < visualViewport.height; }) : null, await d.js(() => { const r = document.querySelector('.pv-cut-q').getBoundingClientRect(); return { typed: document.querySelector('.pv-cut-q').value, field: [Math.round(r.top), Math.round(r.bottom)], seen: Math.round(visualViewport.height), off: Math.round(visualViewport.offsetTop), inner: innerHeight }; })); if (d.hideKeys) await d.hideKeys(); await d.shot('canvas-keys-gone'); const nn = (await S()).length;
    const ad = await box('.pv-cut-res [data-add]'); if (!ad) rec('canvas', 'search brings pictures', false); else { await d.tap(ad); const ok = await until((n) => pvCut.state().pieces.length === n + 1, 20000, nn); rec('canvas', 'a tapped result lands on the sheet', !!ok); await d.wait(1500); await d.shot('canvas-added'); }
    if (d.hideKeys) await d.hideKeys();
    const kd = await box('.pv-cut [data-kind=words]'); await d.tap(kd); await d.wait(2500); const ln = await box('.pv-cut-res .pv-cv-line'); if (ln) { const n = (await S()).length; await d.tap(ln); const ok = await until((n) => pvCut.state().pieces.length === n + 1, 15000, n); await d.wait(1200); rec('canvas', 'a line of writing lands on the sheet', !!ok); } else rec('canvas', 'a line of writing lands on the sheet', false, 'no lines offered');
    c = await C(); await d.shot('canvas-three'); const L = await S(); const t = L[L.length - 1]; await d.drag(P(t.x, t.y), P(t.x < .5 ? t.x + .2 : t.x - .2, t.y - .1), { n: 12 }); await d.wait(500); const L2 = await S(); const mv = L2.findIndex((p, i) => Math.abs(p.x - L[i].x) > .1); rec('canvas', 'with three pieces, the top one moves and the others stay', mv === L.length - 1 && L2.filter((p, i) => Math.abs(p.x - L[i].x) > .01).length === 1, { moved: mv, of: L.length });
    const f = await newFile(40000, () => tap('.pv-cut [data-r=png]')); if (!f) { rec('canvas', 'Download arrives', false, 'nothing arrived'); await d.shot('canvas-nofile'); } else { const [ty, w, hh2, whole] = dims(f.f); rec('canvas', 'Download arrives', ty === 'png' && whole && w === 2400 && hh2 === 3000, { file: path.basename(f.f), px: w + 'x' + hh2, MB: +(fs.statSync(f.f).size / 1e6).toFixed(2) }); try { fs.copyFileSync(f.f, path.join(out, 'canvas-export.png')); } catch (e) {} }
    if (d.phone) { await tap('.pv-rm-tg'); await d.wait(800); } await tap('.pv-rm-put'); await d.wait(2500); await d.goto('', true); await until(() => window.__pvRestReady, 40000); await d.wait(1000);
    rec('canvas', 'Save this keeps the canvas through a reload', await d.js(() => [...state.savedIds].some(i => /-CANVAS-/.test(i))));
  });
  rec('page', 'script errors', d.errs ? d.errs.length === 0 : null, d.errs ? d.errs.slice(0, 5) : 'not collected');
  return R;
};
