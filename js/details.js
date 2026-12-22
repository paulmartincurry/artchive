// Loaded on demand by window.pvLoad (pvDoors in index.html). Its icon, tips and routing live in pvDoors.
// Details and Collage (Paul, 11 Dec 2026). Details is its own icon in the open work: box as many parts of a picture
// as you like (free or a fixed shape), then save them all to a board or download the cuts.
// The idea is a board of hands, or eyes, or skies, gathered from many works. Collage, in the Saved view, turns the
// board in view into one picture: edge to edge (the collage is the art) or a reference sheet with numbers and labels.
(function details() {
  const lb = document.getElementById('lightbox'), shareBtn = document.getElementById('lbShareBtn');
  if (!lb || !shareBtn) return;
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const isLit = (w) => w && w.itemType === 'literature';
  const yearOf = (w) => { const d = String(w.dateLabel || w.date || ''); if (/uncertain/i.test(d)) return ''; return d.split(/[;(]/)[0].replace(/^(Printed|Translated)\s+/i, '').replace(/^By\b/, 'by').trim(); };
  const clean = (s) => String(s || '').replace(/×/g, 'x').normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[–—]/g, '-').replace(/[‘’]/g, "'").replace(/[^\x20-\x7e]/g, '').replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim();
  const touch = window.matchMedia && matchMedia('(pointer: coarse)').matches;
  const LOOK = { dark: { bg: '#0b0b0c', fg: '#eceae4', mute: 'rgba(236,234,228,.56)', rule: 'rgba(236,234,228,.28)' },
                 paper: { bg: '#f1ece3', fg: '#161514', mute: 'rgba(22,21,20,.56)', rule: 'rgba(22,21,20,.3)' } };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  function loadImg(src, ms) { return new Promise((res, rej) => { const i = new Image(); i.crossOrigin = 'anonymous'; let t = ms ? setTimeout(() => { i.src = ''; rej(new Error('slow')); }, ms) : 0;
    i.onload = () => { clearTimeout(t); res(i); }; i.onerror = (e) => { clearTimeout(t); rej(e); }; i.src = window.pvCors ? window.pvCors(src) : src; }); }
  function readable(img) { try { const c = document.createElement('canvas'); c.width = c.height = 2; const x = c.getContext('2d'); x.drawImage(img, 0, 0, 2, 2); x.getImageData(0, 0, 1, 1); return true; } catch (e) { return false; } }
  function download(blob, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); }
  const toBlob = (c, type, q) => new Promise(r => c.toBlob(r, type, q));
  function flash(b, t) { const o = b.dataset.o || b.textContent; b.dataset.o = o; b.textContent = t; clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = o; }, 1400); }
  function ellipsize(x, t, maxW) { if (x.measureText(t).width <= maxW) return t; while (t.length > 2 && x.measureText(t + '…').width > maxW) t = t.slice(0, -1); return t.trim() + '…'; }
  function tracked(x, t, X0, y, tr, align) {
    const w = [...t].reduce((s, ch) => s + x.measureText(ch).width + tr, -tr); let cx = align === 'right' ? X0 - w : align === 'center' ? X0 - w / 2 : X0;
    [...t].forEach(ch => { x.fillText(ch, cx, y); cx += x.measureText(ch).width + tr; }); return w;
  }
  async function fonts() { try { await Promise.all([document.fonts.load('400 22px Inter'), document.fonts.load('500 20px Inter'), document.fonts.load('500 20px "Cormorant Garamond"')]); } catch (e) {} }
  const boardNames = () => Object.keys(state.stacks || {});
  function keyTrap(el, close, extra) {
    document.addEventListener('keydown', (e) => {
      if (el.hidden) return;
      if (e.target.closest && e.target.closest('input, select')) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); } return; }
      if (extra && extra(e)) { e.preventDefault(); e.stopImmediatePropagation(); return; }
      if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); return; }
      if (['ArrowLeft', 'ArrowRight', ' ', 'j', 'k', 's', 'd', '/', '?', 'Delete', 'Backspace'].includes(e.key)) e.stopImmediatePropagation();
    }, true);
  }
  function openBoard(name) {
    state.onlySaved = true; state.activeStack = name || 'ALL';
    const sb = document.getElementById('savedFilterBtn'); if (sb) sb.classList.add('active');
    if (typeof updateSavedCounter === 'function') updateSavedCounter();
    if (typeof filterWorks === 'function') filterWorks(false);
    try { window.scrollTo(0, 0); } catch (e) {}
  }

  // ================= Details =================
  // Select modes: Box, Draw and Cut out (22 Dec 2026; it took the place of the colour-picking Wand). Draw (20 Dec 2026, Paul's pick) is the old Lasso and Points in one: drag for a freehand line, or click to drop corners. A free shape saves as a true cutout.
  const SHAPES = [['free', 'Free', 0], ['1', '1:1', 1], ['45', '4:5', 4 / 5], ['32', '3:2', 3 / 2], ['916', '9:16', 9 / 16]];
  const MODES = [['box', 'Box'], ['draw', 'Draw'], ['cut', 'Cut out']];
  const MAXB = 12;
  const el = document.createElement('div'); el.className = 'pv-dip pv-studio pv-details'; el.hidden = true;
  el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Details');
  el.innerHTML = `<div class="pv-dx"><div class="pv-dx-in"><div class="pv-dx-pv"><div class="pv-de-wrap"><img alt=""><svg class="pv-de-svg" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true"></svg><div class="pv-de-ov"></div><div class="pv-de-dots"></div><div class="pv-de-tip" hidden></div></div><div class="pv-dx-msg"></div></div>
    <div class="pv-dx-side"><div class="pv-st-title"></div><div class="pv-st-tabs"><span class="pv-st-mode">Details</span></div><div class="pv-st-body"></div></div></div></div>
    <button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
  document.body.appendChild(el);
  const wrap = el.querySelector('.pv-de-wrap'), img = wrap.querySelector('img'), ov = wrap.querySelector('.pv-de-ov'), svg = wrap.querySelector('.pv-de-svg'), dotsEl = wrap.querySelector('.pv-de-dots'), tip = wrap.querySelector('.pv-de-tip'), body = el.querySelector('.pv-st-body'), msg = el.querySelector('.pv-dx-msg');
  const D = { shape: 'free', board: '', mode: 'box', smooth: false };
  try { const o = JSON.parse(localStorage.getItem('pvDetails') || '{}'); if (o.shape) D.shape = o.shape; if (typeof o.board === 'string') D.board = o.board;
    if (o.mode === 'lasso' || o.mode === 'points') o.mode = 'draw'; if (o.mode === 'wand') o.mode = 'cut'; if (MODES.some(m => m[0] === o.mode)) D.mode = o.mode; D.smooth = !!o.smooth; } catch (e) {}
  const keepD = () => { try { localStorage.setItem('pvDetails', JSON.stringify({ shape: D.shape, board: D.board, mode: D.mode, smooth: D.smooth })); } catch (e) {} };
  // boxes[i] is the bounding box; polys[i] is null for a plain box, else the outline as picture fractions
  let W = null, boxes = [], polys = [], sel = -1, ar = 1, drag = null, note = '', lastBoard = null, busy = false, pend = [], hover = null;
  // things: what is known to be in this picture, smallest first; over: the one under the mouse; tell: a line under the picture while the cutter works
  let things = [], over = null, tell = '', cutting = 0;
  const ratio = () => (SHAPES.find(s => s[0] === D.shape) || SHAPES[0])[2];
  const reset = () => { boxes = []; polys = []; sel = -1; pend = []; hover = null; over = null; };
  const drop = (i) => { boxes.splice(i, 1); polys.splice(i, 1); sel = Math.min(sel, boxes.length - 1); };
  const bboxOf = (p) => { let x0 = 1, y0 = 1, x1 = 0, y1 = 0; for (const q of p) { if (q[0] < x0) x0 = q[0]; if (q[1] < y0) y0 = q[1]; if (q[0] > x1) x1 = q[0]; if (q[1] > y1) y1 = q[1]; } return [x0, y0, x1, y1]; };
  function inPoly(p, poly) { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j];
    if ((a[1] > p[1]) !== (b[1] > p[1]) && p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
  // Smooth edges (12 Dec 2026, Paul: an option that smooths shaky lassoing and harsh corners). The drawn outline is kept on .raw,
  // so the toggle can be turned off again and nothing is lost. Works in screen pixels: resample every 3 px, then two passes of a
  // ring average about 15 px wide, which irons out hand wobble and rounds sharp corners without moving the shape.
  function smoothPoly(p) {
    if (!p || p.length < 3) return p;
    const [sw, sh] = scr(), q = p.map(v => [v[0] * sw, v[1] * sh]), out = [], step = 3;
    let per = 0; for (let i = 0; i < q.length; i++) { const a = q[i], b = q[(i + 1) % q.length]; per += Math.hypot(b[0] - a[0], b[1] - a[1]); }
    if (per < step * 12) return p;
    let carry = 0;
    for (let i = 0; i < q.length; i++) { const a = q[i], b = q[(i + 1) % q.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (!L) continue;
      let t = carry; while (t < L) { out.push([a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L]); t += step; } carry = t - L; }
    const n = out.length, r = Math.max(1, Math.min(5, Math.floor(n / 8))); let cur = out;
    for (let pass = 0; pass < 2; pass++) { const nx = new Array(n);
      for (let i = 0; i < n; i++) { let x = 0, y = 0; for (let k = -r; k <= r; k++) { const v = cur[(i + k + n) % n]; x += v[0]; y += v[1]; } nx[i] = [x / (2 * r + 1), y / (2 * r + 1)]; }
      cur = nx; }
    const f = cur.map(v => [clamp(v[0] / sw, 0, 1), clamp(v[1] / sh, 0, 1)]), s = simplify(f, 0.35, sw, sh);
    return s.length >= 3 ? s : p;
  }
  const shaped = (raw) => { const p = D.smooth ? smoothPoly(raw) : raw.map(v => v.slice()); p.raw = raw; return p; };
  function addShape(raw) {
    const poly = shaped(raw), bb = bboxOf(poly);
    if (bb[2] - bb[0] < 0.015 || bb[3] - bb[1] < 0.015) { note = 'Too small to keep. Draw a little larger.'; return false; }
    if (boxes.length >= MAXB) { note = 'Twelve at a time. Save these, then select more.'; return false; }
    boxes.push(bb); polys.push(poly); sel = boxes.length - 1; note = ''; return true;
  }
  // the outline relative to its own box, which is what a saved detail keeps
  function rel(i) { const p = polys[i]; if (!p) return null; const c = boxes[i], wf = c[2] - c[0], hf = c[3] - c[1];
    return p.map(q => [Math.round(clamp((q[0] - c[0]) / wf, 0, 1) * 1e4) / 1e4, Math.round(clamp((q[1] - c[1]) / hf, 0, 1) * 1e4) / 1e4]); }
  // Douglas-Peucker, in a space where x is stretched by sx so the tolerance is in screen pixels
  function simplify(pts, eps, sx, sy) {
    if (pts.length < 4) return pts.slice();
    const keep = new Uint8Array(pts.length); keep[0] = keep[pts.length - 1] = 1; const st = [[0, pts.length - 1]];
    while (st.length) { const [a, b] = st.pop(); const ax = pts[a][0] * sx, ay = pts[a][1] * sy, bx = pts[b][0] * sx, by = pts[b][1] * sy, dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy) || 1;
      let md = -1, mi = -1; for (let i = a + 1; i < b; i++) { const d = Math.abs(dy * (pts[i][0] * sx - ax) - dx * (pts[i][1] * sy - ay)) / L; if (d > md) { md = d; mi = i; } }
      if (md > eps) { keep[mi] = 1; st.push([a, mi], [mi, b]); } }
    return pts.filter((p, i) => keep[i]);
  }

  // pick (20 Dec 2026, Collage's Cut a detail): { label, back, use(details), cancel() }. The panel then offers one button that
  // hands what was cut back to the caller instead of saving to a board.
  let PICK = null, held = false;
  function open(w, crops, pick) {
    PICK = pick && typeof pick.use === 'function' ? pick : null;
    W = w; reset(); (crops || []).filter(Boolean).forEach(c => { boxes.push(c.slice()); polys.push(null); }); sel = boxes.length - 1; note = ''; lastBoard = null; busy = false;
    if (crops && crops.length && D.mode !== 'box') { D.mode = 'box'; keepD(); }
    things = []; tell = ''; cutting = 0; tok++; findThings(w);
    held = PICK && D.mode === 'cut'; if (held) D.mode = 'box';   // the Canvas has its own Cut out, so its Crop is Box and Draw
    ar = Number(w.ar) > 0 ? Number(w.ar) : 1; wrap.style.setProperty('--ar', ar);
    img.onload = () => { if (img.naturalWidth && img.naturalHeight) { ar = img.naturalWidth / img.naturalHeight; wrap.style.setProperty('--ar', ar); } };
    if (img.getAttribute('src') !== w.imageUrl) img.removeAttribute('src');   // the last work's picture goes before this one arrives
    img.src = w.imageUrl; img.alt = w.title || '';
    el.querySelector('.pv-st-title').innerHTML = esc(w.title) + '<span>' + esc([w.artist, yearOf(w)].filter(Boolean).join(', ')) + '</span>';
    if (D.board && D.board !== '__new' && !boardNames().includes(D.board)) D.board = '';
    el.hidden = false; document.documentElement.style.overflow = 'hidden';
    draw(); side();
  }
  function close() { if (held) { held = false; D.mode = 'cut'; keepD(); } if (PICK) { const p = PICK; PICK = null; try { p.cancel && p.cancel(); } catch (e) {} } el.hidden = true; document.documentElement.style.overflow = ''; W = null; drag = null; pend = []; things = []; over = null; tok++; }
  el.querySelector('.pv-dip-x').addEventListener('click', close);

  // a box is [x0, y0, x1, y1] as fractions of the picture; a shape is width over height in the picture's own pixels
  function fit(ax, ay, px, py) {
    const r = ratio(), sx = px >= ax ? 1 : -1, sy = py >= ay ? 1 : -1, maxW = sx > 0 ? 1 - ax : ax, maxH = sy > 0 ? 1 - ay : ay;
    let wf = Math.min(Math.abs(px - ax), maxW), hf;
    if (r) { hf = wf * ar / r; if (hf > maxH) { hf = maxH; wf = hf * r / ar; } }
    else hf = Math.min(Math.abs(py - ay), maxH);
    return [Math.min(ax, ax + sx * wf), Math.min(ay, ay + sy * hf), Math.max(ax, ax + sx * wf), Math.max(ay, ay + sy * hf)];
  }
  function reshape(c) {
    const r = ratio(); if (!r) return c;
    const cx = (c[0] + c[2]) / 2, cy = (c[1] + c[3]) / 2; let wf = c[2] - c[0], hf = wf * ar / r;
    if (hf > 1) { hf = 1; wf = hf * r / ar; } if (wf > 1) { wf = 1; hf = wf * ar / r; }
    const x0 = clamp(cx - wf / 2, 0, 1 - wf), y0 = clamp(cy - hf / 2, 0, 1 - hf); return [x0, y0, x0 + wf, y0 + hf];
  }
  const pxAr = (c) => ((c[2] - c[0]) * ar) / (c[3] - c[1]);
  function pt(e) { const r = wrap.getBoundingClientRect(); return [clamp((e.clientX - r.left) / r.width, 0, 1), clamp((e.clientY - r.top) / r.height, 0, 1)]; }
  const scr = () => { const r = wrap.getBoundingClientRect(); return [r.width || 1, r.height || 1]; };
  const near = (a, b, px) => { const [sw, sh] = scr(); return Math.hypot((a[0] - b[0]) * sw, (a[1] - b[1]) * sh) <= px; };
  function closePend() {
    if (pend.length >= 3) { addShape(pend.slice()); }
    else if (pend.length) note = 'Three points at least to make a shape.';
    pend = []; hover = null; draw(); side();
  }
  wrap.addEventListener('pointerdown', (e) => {
    if (e.button > 0 || !W) return;
    const t = e.target, bx = t.closest('.pv-de-box'), p = pt(e);
    if (t.closest('.pv-de-x')) { drop(+bx.dataset.i); note = ''; draw(); side(); e.preventDefault(); return; }
    e.preventDefault(); setOver(null); if (!cutting) tell = '';
    // a shape being dotted: keep dotting, close on the first dot
    if (D.mode === 'draw' && pend.length) {
      if (pend.length >= 3 && near(p, pend[0], touch ? 20 : 12)) { closePend(); return; }
      if (!near(p, pend[pend.length - 1], 4)) pend.push(p); drawLive(); return;
    }
    // picking an existing free shape moves it
    for (let i = boxes.length - 1; i >= 0; i--) if (polys[i] && inPoly(p, polys[i])) {
      try { wrap.setPointerCapture(e.pointerId); } catch (er) {}
      sel = i; drag = { k: 'pmove', i, p, poly: polys[i].map(q => q.slice()), raw: (polys[i].raw || polys[i]).map(q => q.slice()), bb: boxes[i].slice() }; draw(); return; }
    try { wrap.setPointerCapture(e.pointerId); } catch (er) {}
    const i = bx ? +bx.dataset.i : -1;
    if (t.closest('.pv-de-h') && !polys[i]) { sel = i; drag = { k: 'size', i }; draw(); return; }
    if (bx && !polys[i]) { sel = i; drag = { k: 'move', i, p, c: boxes[i].slice() }; draw(); return; }
    if (boxes.length >= MAXB) { note = 'Twelve at a time. Save these, then select more.'; side(); return; }
    if (D.mode === 'draw') { drag = { k: 'lasso', pts: [p] }; drawLive(); }
    else { drag = { k: 'new', p, i: -1 }; draw(); }
  });
  wrap.addEventListener('pointermove', (e) => {
    if (!drag) { if (D.mode === 'draw') { if (pend.length) { hover = pt(e); drawLive(); } } else if (e.pointerType === 'mouse') setOver(e.target.closest('.pv-de-x, .pv-de-h') ? null : thingAt(pt(e))); return; }
    const p = pt(e);
    if (!drag.moved && drag.p) { if (near(p, drag.p, touch ? 8 : 4)) return; drag.moved = true; }   // a press that stays put is a click, not a drag
    if (drag.k === 'lasso') { const L = drag.pts[drag.pts.length - 1]; if (!near(p, L, 3)) { drag.pts.push(p); drawLive(); } return; }
    if (drag.k === 'pmove') { const b = drag.bb, dx = clamp(p[0] - drag.p[0], -b[0], 1 - b[2]), dy = clamp(p[1] - drag.p[1], -b[1], 1 - b[3]);
      polys[drag.i] = drag.poly.map(q => [q[0] + dx, q[1] + dy]); polys[drag.i].raw = drag.raw.map(q => [q[0] + dx, q[1] + dy]); boxes[drag.i] = [b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy]; draw(); return; }
    if (drag.k === 'move') { const c = drag.c, wf = c[2] - c[0], hf = c[3] - c[1], x0 = clamp(c[0] + p[0] - drag.p[0], 0, 1 - wf), y0 = clamp(c[1] + p[1] - drag.p[1], 0, 1 - hf); boxes[drag.i] = [x0, y0, x0 + wf, y0 + hf]; }
    else if (drag.k === 'size') { const c = boxes[drag.i]; boxes[drag.i] = fit(c[0], c[1], Math.max(p[0], c[0] + 0.01), Math.max(p[1], c[1] + 0.01)); }
    else if (D.mode === 'cut') { drag.c = [Math.min(drag.p[0], p[0]), Math.min(drag.p[1], p[1]), Math.max(drag.p[0], p[0]), Math.max(drag.p[1], p[1])]; drawLive(); return; }
    else { const c = fit(drag.p[0], drag.p[1], p[0], p[1]); if (drag.i < 0) { if (c[2] - c[0] < 0.012 && c[3] - c[1] < 0.012) return; boxes.push(c); polys.push(null); drag.i = sel = boxes.length - 1; } else boxes[drag.i] = c; }
    draw();
  });
  const end = (e) => {
    if (!drag) return; const d = drag; drag = null;
    if (d.p && !d.moved && d.k !== 'size') { if (e.type === 'pointerup') clickAt(d); else { draw(); side(); } return; }
    if (d.k === 'new' && d.c) { if (e.type === 'pointerup' && d.c[2] - d.c[0] > .015 && d.c[3] - d.c[1] > .015) cutAt({ box: d.c }); else draw(); return; }
    if (d.k === 'lasso') { if (d.pts.every(q => near(q, d.pts[0], touch ? 12 : 8))) { pend = [d.pts[0]]; hover = null; note = ''; drawLive(); return; } const [sw, sh] = scr(); const s = simplify(d.pts, 1.5, sw, sh); if (s.length >= 3) addShape(s); else note = d.pts.length > 2 ? 'Too small to keep. Draw a little larger.' : ''; draw(); side(); return; }
    if (d.k === 'pmove') { draw(); side(); return; }
    const i = d.i; if (i >= 0 && boxes[i] && !polys[i] && (boxes[i][2] - boxes[i][0] < 0.015 || boxes[i][3] - boxes[i][1] < 0.015)) { drop(i); sel = boxes.length - 1; }
    note = ''; draw(); side();
  };
  wrap.addEventListener('pointerup', end); wrap.addEventListener('pointercancel', end);
  wrap.addEventListener('pointerleave', () => setOver(null));
  wrap.addEventListener('dblclick', (e) => { if (D.mode === 'draw' && pend.length) { e.preventDefault(); closePend(); } });

  // ---- things in the picture (22 Dec 2026, Paul: click a thing and it's selected). Their outlines were worked out ahead of time
  // (window.pvCutout, tools/cutouts/masks.py); what isn't known is found by the model in this browser, in Cut out only ----
  // the outline of a score map's biggest part, or of the part at `on`, as picture fractions. c: the region the map covers
  function outline(o, c, on) {
    const C = window.pvCutout, G = 384, m = new Uint8Array(G * G), lab = new Int32Array(G * G), st = new Int32Array(G * G); let best = 0, size = 0;
    for (let j = 0, k = 0; j < G; j++) for (let i = 0; i < G; i++, k++) m[k] = C.at(o, (i + .5) / G, (j + .5) / G) > 0 ? 1 : 0;
    const want = on ? clamp(Math.floor((on[1] - c[1]) / (c[3] - c[1]) * G), 0, G - 1) * G + clamp(Math.floor((on[0] - c[0]) / (c[2] - c[0]) * G), 0, G - 1) : -1;
    for (let s = 0, n = 0; s < m.length; s++) { if (!m[s] || lab[s]) continue; n++; let h = 0, t = 0, hit = false; st[h++] = s; lab[s] = n;
      while (h) { const q = st[--h], x = q % G; t++; if (q === want) hit = true;
        for (const r of [x ? q - 1 : -1, x < G - 1 ? q + 1 : -1, q - G, q + G]) if (r >= 0 && r < m.length && m[r] && !lab[r]) { lab[r] = n; st[h++] = r; } }
      if (hit) t = G * G + 1; if (t > size) { size = t; best = n; } }
    if (!best) return null;
    for (let k = 0; k < m.length; k++) m[k] = lab[k] === best ? 1 : 0;
    const pts = trace(m, G, G); let eps = .6, s = simplify(pts, eps, G, G);
    while (s.length > 260 && eps < 40) { eps *= 1.4; s = simplify(pts, eps, G, G); }
    return s.length < 3 ? null : s.map(q => [clamp(c[0] + q[0] * (c[2] - c[0]), 0, 1), clamp(c[1] + q[1] * (c[3] - c[1]), 0, 1)]);
  }
  const areaOf = (b) => (b[2] - b[0]) * (b[3] - b[1]);
  const iou = (a, b) => { const w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), h = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); return w > 0 && h > 0 ? w * h / (areaOf(a) + areaOf(b) - w * h) : 0; };
  let tok = 0;
  async function findThings(w) {
    const t = tok, out = [];
    try {
      await window.pvLoad('cutout'); const C = window.pvCutout, j = await C.ready(w.id); if (!j || t !== tok) return;
      for (const n of Object.keys(j).sort((a, b) => (a === '*') - (b === '*'))) {   // the main subject last: it often is one of the named things
        if (!(j[n].q >= .6)) continue;
        const poly = outline(await C.open('data:image/webp;base64,' + j[n].m), j[n].c); if (t !== tok) return; if (!poly) continue;
        const bb = bboxOf(poly); if (bb[2] - bb[0] < .015 || bb[3] - bb[1] < .015 || out.some(x => iou(x.bb, bb) > .85)) continue;
        out.push({ n: n === '*' ? '' : n, poly, bb });
      }
    } catch (e) { return; }
    if (t !== tok || !W) return;
    things = out.sort((a, b) => areaOf(a.bb) - areaOf(b.bb)); draw();
  }
  const taken = (x) => boxes.some(b => iou(b, x.bb) > .75);
  // the smallest known thing at a point, with a little give for small ones and for fingers
  function thingAt(p, under) {
    const [sw, sh] = scr(), g = touch ? 14 : 5, ring = [[0, 0], [g, 0], [-g, 0], [0, g], [0, -g]].map(d => [p[0] + d[0] / sw, p[1] + d[1] / sh]);
    const ok = things.filter(x => !taken(x) && (under == null || areaOf(x.bb) < under));
    return ok.find(x => inPoly(p, x.poly)) || ok.find(x => ring.some(q => inPoly(q, x.poly))) || null;
  }
  function setOver(x) {
    if (x && boxes.length >= MAXB) x = null;
    if (x === over) return; over = x; wrap.classList.toggle('pv-de-hit', !!x); drawLive();
  }
  function take(x) {
    if (D.mode === 'cut') { addShape(x.poly); return; }
    const px = (x.bb[2] - x.bb[0]) * .03, py = (x.bb[3] - x.bb[1]) * .03;   // a little air round it
    boxes.push(reshape([clamp(x.bb[0] - px, 0, 1), clamp(x.bb[1] - py, 0, 1), clamp(x.bb[2] + px, 0, 1), clamp(x.bb[3] + py, 0, 1)])); polys.push(null); sel = boxes.length - 1; note = '';
  }
  function clickAt(d) {
    const own = d.i >= 0 && d.k !== 'new', x = D.mode === 'draw' || boxes.length >= MAXB ? null : thingAt(d.p, own ? areaOf(boxes[d.i]) : null);
    if (x) take(x); else if (!own && D.mode === 'cut') { cutAt({ pt: d.p }); return; }
    draw(); side();
  }
  async function cutAt(ask) {
    if (cutting) return;
    if (ask.box) { const x = things.find(v => iou(v.bb, ask.box) > .7 && !taken(v)); if (x) { take(x); draw(); side(); return; } }
    const w = W, t = tok; cutting = 1; tell = 'Looking for its outline…'; draw();
    const fail = (m) => { tell = m; };
    try {
      await window.pvLoad('cutout'); const C = window.pvCutout, im = await source(w); if (t !== tok) return;
      if (!im) fail('This holder doesn’t let the browser read its picture. Box and Draw still work.');
      else {
        const k = Math.min(1, 1600 / Math.max(im.naturalWidth, im.naturalHeight)), c = document.createElement('canvas'); c.width = Math.round(im.naturalWidth * k); c.height = Math.round(im.naturalHeight * k); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height);
        const all = [0, 0, 1, 1], r = await C.live(c, 'details-' + w.id, all, ask, (s, n) => { if (t !== tok) return; tell = s === 'load' ? 'Loading the cutter, ' + Math.min(51, Math.round(n / 1e6)) + ' of 51 MB. First time only.' : 'Looking for its outline…'; msg.textContent = tell; });
        if (t !== tok) return;
        const poly = outline(C.tidy(r.m), all, ask.pt), bb = poly && bboxOf(poly);
        if (!poly || areaOf(bb) > .97 || !addShape(poly)) fail('No clean outline there. Draw lets you go round it by hand.'); else tell = '';
        note = '';
      }
    } catch (e) { console.warn(e); if (t === tok) fail('The cutter didn’t load. Box and Draw still work.'); }
    if (t !== tok) return; cutting = 0; draw(); side();
  }
  // Moore-neighbour tracing of the outer edge of a single component
  function trace(m, w, h) {
    let s = -1; for (let k = 0; k < w * h; k++) if (m[k]) { s = k; break; } if (s < 0) return [];
    const on = (x, y) => x >= 0 && y >= 0 && x < w && y < h && m[y * w + x];
    const dirs = [[-1, 0], [-1, -1], [0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1]];
    const sx = s % w, sy = (s - sx) / w; let cx = sx, cy = sy, back = 0, first = -1; const pts = [[cx, cy]];
    for (let it = 0; it < w * h * 4; it++) {
      let found = -1; for (let j = 1; j <= 8; j++) { const d = (back + j) % 8, nx = cx + dirs[d][0], ny = cy + dirs[d][1]; if (on(nx, ny)) { found = d; break; } }
      if (found < 0) break;
      if (cx === sx && cy === sy) { if (first < 0) first = found; else if (found === first && pts.length > 2) break; }
      cx += dirs[found][0]; cy += dirs[found][1]; back = (found + 4) % 8;
      if (cx === sx && cy === sy && first >= 0 && pts.length > 2) { /* back at the start: the next move decides */ }
      else pts.push([cx, cy]);
    }
    return pts.map(p => [(p[0] + 0.5) / w, (p[1] + 0.5) / h]);
  }
  const ptsAttr = (p) => p.map(q => q[0].toFixed(4) + ',' + q[1].toFixed(4)).join(' ');
  function liveSvg() {
    let s = '';
    if (drag && drag.k === 'lasso' && drag.pts.length > 1) s += `<polyline points="${ptsAttr(drag.pts)}" class="u"/><polyline points="${ptsAttr(drag.pts)}" class="t"/>`;
    if (drag && drag.k === 'new' && drag.c) { const c = drag.c, q = ptsAttr([[c[0], c[1]], [c[2], c[1]], [c[2], c[3]], [c[0], c[3]]]); s += `<polygon points="${q}" class="u"/><polygon points="${q}" class="t"/>`; }
    if (over && !drag) { const c = over.bb, q = ptsAttr(D.mode === 'cut' ? over.poly : [[c[0], c[1]], [c[2], c[1]], [c[2], c[3]], [c[0], c[3]]]); s += `<polygon points="${q}" class="u"/><polygon points="${q}" class="t h"/>`; }
    if (pend.length) { const pp = hover ? pend.concat([hover]) : pend; if (pp.length > 1) s += `<polyline points="${ptsAttr(pp)}" class="u"/><polyline points="${ptsAttr(pp)}" class="t"/>`; }
    return s;
  }
  function drawLive() {
    const g = svg.querySelector('.pv-de-live'); if (g) g.innerHTML = liveSvg();
    const nm = over && !drag && over.n; tip.hidden = !nm; if (nm) { tip.textContent = over.n; tip.style.left = over.bb[0] * 100 + '%'; tip.style.top = over.bb[1] * 100 + '%'; tip.classList.toggle('in', over.bb[1] < .06); }
    const can = pend.length >= 3;
    dotsEl.innerHTML = pend.map((q, i) => `<span class="pv-de-dot${i === 0 && can ? ' on' : ''}" style="left:${q[0] * 100}%;top:${q[1] * 100}%"></span>`).join('');
    if (pend.length || (drag && drag.k === 'lasso')) msg.textContent = '';
  }
  const hint = () => D.mode === 'draw' ? (touch ? 'Draw round a detail with your finger, or tap to drop corners and tap the first one to close.' : 'Drag to draw round a detail, or click to drop corners. Click the first corner or double-click to close.')
    : D.mode === 'cut' ? (touch ? 'Tap a thing to cut it out, or drag a box round it.' : 'Click a thing to cut it out, or drag a box round it.')
    : things.length ? (touch ? 'Tap a thing to select it, or drag to box anything.' : 'Click a thing to select it, or drag to box anything.')
    : 'Drag on the picture to box a detail.';
  // a free shape's × sits on its own upper right edge, not on the corner of a box nobody sees
  function xAt(i) { const c = boxes[i], w = c[2] - c[0], h = c[3] - c[1]; let b = polys[i][0]; for (const q of polys[i]) if ((q[0] - c[0]) / w - (q[1] - c[1]) / h > (b[0] - c[0]) / w - (b[1] - c[1]) / h) b = q;
    return ` style="left:${(b[0] - c[0]) / w * 100}%;top:${(b[1] - c[1]) / h * 100}%"`; }
  function draw() {
    ov.innerHTML = boxes.map((c, i) => `<div class="pv-de-box${polys[i] ? ' sh' : ''}${i === sel ? ' on' : ''}" data-i="${i}" style="left:${c[0] * 100}%;top:${c[1] * 100}%;width:${(c[2] - c[0]) * 100}%;height:${(c[3] - c[1]) * 100}%">`
      + (polys[i] ? '' : `<span class="pv-de-n">${i + 1}</span>`) + `<button type="button" class="pv-de-x" aria-label="Remove ${i + 1}"${polys[i] ? xAt(i) : ''}>×</button>${polys[i] ? '' : '<span class="pv-de-h" aria-hidden="true"></span>'}</div>`).join('');
    const holes = boxes.map((c, i) => polys[i] ? `<polygon points="${ptsAttr(polys[i])}" fill="#000"/>` : `<rect x="${c[0]}" y="${c[1]}" width="${c[2] - c[0]}" height="${c[3] - c[1]}" fill="#000"/>`).join('');
    const outl = boxes.map((c, i) => polys[i] ? `<polygon points="${ptsAttr(polys[i])}" class="u"/><polygon points="${ptsAttr(polys[i])}" class="t${i === sel ? ' on' : ''}"/>` : '').join('');
    svg.innerHTML = `<defs><mask id="pvDeMask" maskUnits="userSpaceOnUse" x="0" y="0" width="1" height="1"><rect x="0" y="0" width="1" height="1" fill="#fff"/>${holes}</mask></defs>`
      + (boxes.length ? '<rect x="0" y="0" width="1" height="1" fill="rgba(0,0,0,.18)" mask="url(#pvDeMask)"/>' : '') + outl + `<g class="pv-de-live">${liveSvg()}</g>`;
    el.dataset.mode = D.mode;
    wrap.classList.toggle('pv-de-empty', !boxes.length);
    msg.textContent = tell || (boxes.length || pend.length ? '' : hint());
    drawLive();
    const strip = body.querySelector('.pv-de-strip'); if (strip) strip.innerHTML = thumbs();
  }
  function thumbs() {
    if (!W) return '';
    return boxes.map((c, i) => { const wf = c[2] - c[0], hf = c[3] - c[1], a = clamp(pxAr(c), 0.35, 3);
      const bx = wf < 0.999 ? c[0] / (1 - wf) * 100 : 0, by = hf < 0.999 ? c[1] / (1 - hf) * 100 : 0, r = rel(i);
      const cp = r && window.pvShapeClip ? ';clip-path:' + window.pvShapeClip(r) + ';box-shadow:none' : '';
      return `<div title="${i + 1}" style="width:${Math.round(52 * a)}px;background-image:url(&quot;${esc(W.imageUrl)}&quot;);background-size:${100 / wf}% ${100 / hf}%;background-position:${bx}% ${by}%${cp}"></div>`; }).join('');
  }
  // 12 Dec 2026 (Paul: no more options than people use): shape and split wait in a fold; a free box is the default
  let shapeOpen = false;
  document.addEventListener('toggle', (e) => { if (e.target && e.target.hasAttribute && e.target.hasAttribute('data-defold')) shapeOpen = e.target.open; }, true);
  function side() {
    if (!W) return;
    const modes = MODES.filter(m => !PICK || m[0] !== 'cut'), n = boxes.length, bn = boardNames(), isNew = D.board === '__new', box = D.mode === 'box';
    body.innerHTML = `<div class="pv-dx-h">Select</div><div class="pv-dx-g pv-de-g3"${PICK ? ' style="grid-template-columns:1fr 1fr"' : ''}>${modes.map(m => `<button type="button" data-mode="${m[0]}" class="${D.mode === m[0] ? 'on' : ''}">${m[1]}</button>`).join('')}</div>
      ${box ? `<details class="pv-st-fold" data-defold${shapeOpen || D.shape !== 'free' ? ' open' : ''}><summary>Shape${D.shape !== 'free' ? ' · ' + (SHAPES.find(x => x[0] === D.shape) || [0, ''])[1] : ''}</summary><div class="pv-dx-g pv-de-g5">${SHAPES.map(s => `<button type="button" data-shape="${s[0]}" class="${D.shape === s[0] ? 'on' : ''}">${s[1]}</button>`).join('')}</div></details>` : ''}
      ${box ? '' : `<label class="pv-de-sm" data-tip="Rounds off a shaky line and sharp corners. Turn it off to get your line back."><input type="checkbox" class="pv-de-smooth"${D.smooth ? ' checked' : ''}> Smooth edges</label>`}
      <div class="pv-de-strip">${thumbs()}</div>
      ${PICK ? `<div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="use"${n && !busy ? '' : ' disabled'}>${busy ? 'Cutting…' : esc(PICK.label || 'Use it')}</button>
      <button type="button" class="pv-dx-quiet" data-a="back">${esc(PICK.back || 'Back')}</button>
      ${n ? '<button type="button" class="pv-dx-quiet" data-a="clear">Clear all</button>' : ''}</div>` : `<div class="pv-dx-h">Save to</div>
      <select class="pv-de-board" aria-label="Board"><option value="">Saved, no board</option>${bn.map(b => `<option value="${esc(b)}"${D.board === b ? ' selected' : ''}>${esc(b)}</option>`).join('')}<option value="__new"${isNew ? ' selected' : ''}>New board…</option></select>
      ${isNew ? '<input class="pv-de-new" type="text" maxlength="40" placeholder="Name it: hands, skies, eyes" aria-label="New board name">' : ''}
      <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="save"${n && !busy ? '' : ' disabled'}>${busy ? 'Saving…' : n > 1 ? 'Save ' + n + ' details' : 'Save detail'}</button>
      <button type="button" class="pv-dx-quiet" data-a="dl"${n ? '' : ' disabled'}>${n > 1 ? 'Download all (.zip)' : 'Download'}</button>
      ${n ? '<button type="button" class="pv-dx-quiet" data-a="clear">Clear all</button>' : ''}</div>`}
      <div class="pv-dx-note">${note}</div>`;
    const ni = body.querySelector('.pv-de-new'); if (ni) { ni.value = D.newName || ''; ni.addEventListener('input', () => { D.newName = ni.value; }); if (isNew && !D.newName) setTimeout(() => ni.focus(), 0); }
  }
  body.addEventListener('change', (e) => {
    if (e.target.matches('.pv-de-smooth')) { D.smooth = e.target.checked; keepD();
      polys.forEach((p, i) => { if (!p) return; const raw = p.raw || p, q = shaped(raw); polys[i] = q; boxes[i] = bboxOf(q); }); draw(); side(); return; }
    if (e.target.matches('.pv-de-board')) { D.board = e.target.value; keepD(); note = ''; side(); } });
  body.addEventListener('click', async (e) => {
    const b = e.target.closest('button'); if (!b || !W) return;
    if (b.dataset.mode) { D.mode = b.dataset.mode; keepD(); pend = []; hover = null; note = ''; if (!cutting) tell = ''; draw(); side(); return; }
    if (b.dataset.shape) { D.shape = b.dataset.shape; keepD(); boxes = boxes.map((c, i) => polys[i] ? c : reshape(c)); draw(); side(); return; }
    if (b.dataset.open !== undefined) { const name = b.dataset.open; close(); if (typeof closeLightbox === 'function') closeLightbox(); openBoard(name); return; }
    const a = b.dataset.a;
    if (a === 'clear') { reset(); note = ''; draw(); side(); }
    else if (a === 'save') save();
    else if (a === 'use') usePick();
    else if (a === 'back') close();
    else if (a === 'dl') dl(b);
  });
  async function usePick() {
    if (!PICK || !boxes.length || busy || typeof window.pvDetailSave !== 'function') return;
    busy = true; side();
    const w = W, list = boxes.map((c, i) => [c, rel(i)]), out = []; let refused = 0, full = false;
    for (const [c, s] of list) { const r = await window.pvDetailSave(w, c, pxAr(c), null, s); if (r === 'full') { full = true; break; } else if (r === 'refused' || r === 'none') refused++; else if (r) out.push(r); }
    if (W !== w) return;
    busy = false;
    if (!out.length) { note = full ? 'This browser’s storage is full: remove a few saved details first.' : 'This holder doesn’t let the browser cut its files, so nothing could be cut here.'; draw(); side(); return; }
    const p = PICK; PICK = null; close(); p.use(out);
  }
  async function save() {
    if (!boxes.length || busy || typeof window.pvDetailSave !== 'function') return;
    let board = D.board === '__new' ? String(D.newName || '').trim() : D.board;
    if (D.board === '__new' && !board) { note = 'Name the board first.'; side(); return; }
    busy = true; side();
    let ok = 0, refused = 0, full = false; const w = W, list = boxes.map((c, i) => [c, rel(i)]);
    for (const [c, s] of list) { if (full) break; const r = await window.pvDetailSave(w, c, pxAr(c), board || null, s);
      if (r === 'full') full = true; else if (r === 'refused' || r === 'none') refused++; else if (r) ok++; }
    if (W !== w) return;
    busy = false;
    if (board && D.board === '__new') { D.board = board; D.newName = ''; keepD(); }
    if (ok) reset();
    note = (ok ? `Saved ${ok} ${ok > 1 ? 'details' : 'detail'}${board ? ' to “' + esc(board) + '”' : ''}. <button type="button" class="pv-de-open" data-open="${esc(board || 'ALL')}">Open ${board ? 'board' : 'Saved'}</button>` : '')
      + (refused ? (ok ? ' ' : '') + 'This holder doesn’t let the browser cut its files, so ' + (ok ? 'some' : 'none') + ' could be saved.' : '')
      + (full ? ' This browser’s storage is full: remove a few saved details first.' : '');
    draw(); side();
  }
  async function source(w) {
    let big = null; try { big = window.pvBigSrc ? window.pvBigSrc(w, 1) : null; } catch (e) {}
    if (big && big !== w.imageUrl) {
      try { const i = await loadImg(big, 9000); if (readable(i) && Math.abs(i.naturalWidth / i.naturalHeight / ar - 1) < 0.02) return i; } catch (e) {}
    }
    try { const i = await loadImg(w.imageUrl, 15000); return readable(i) ? i : null; } catch (e) { return null; }
  }
  async function dl(b) {
    if (!boxes.length) return; const w = W, list = boxes.map((c, i) => [c, rel(i)]); flash(b, 'Cutting…');
    const pic = await source(w); if (W !== w) return;
    if (!pic) { note = 'This holder doesn’t let the browser cut its files. Saving still works where it can.'; side(); return; }
    const nw = pic.naturalWidth, nh = pic.naturalHeight, base = [clean(w.title), /^maker unknown$/i.test(w.artist || '') ? '' : clean(w.artist), clean(w.dateLabel)].filter(Boolean).join(', ').slice(0, 110);   // 19 Dec 2026 (Paul): a file is named like the work's label, Title, Maker, Date, then what it is; nothing of ours
    const files = [];
    for (let i = 0; i < list.length; i++) { const [c, s] = list[i], sw = (c[2] - c[0]) * nw, sh = (c[3] - c[1]) * nh, k = Math.min(1, 2400 / Math.max(sw, sh));
      const cv = document.createElement('canvas'); cv.width = Math.max(1, Math.round(sw * k)); cv.height = Math.max(1, Math.round(sh * k)); const x = cv.getContext('2d');
      if (s) { x.beginPath(); s.forEach((q, j) => { const X = q[0] * cv.width, Y = q[1] * cv.height; if (j) x.lineTo(X, Y); else x.moveTo(X, Y); }); x.closePath(); x.clip(); }
      x.drawImage(pic, c[0] * nw, c[1] * nh, sw, sh, 0, 0, cv.width, cv.height);
      const png = !!s; files.push({ name: base + ' (detail ' + (i + 1) + ').' + (png ? 'png' : 'jpg'), blob: await toBlob(cv, png ? 'image/png' : 'image/jpeg', 0.92) }); }
    if (files.length === 1) download(files[0].blob, files[0].name);
    else { const zf = []; for (const f of files) zf.push({ name: f.name, data: new Uint8Array(await f.blob.arrayBuffer()) }); download(makeZip(zf), base + ' (details).zip'); }
    flash(b, 'Downloaded');
  }
  keyTrap(el, close, (e) => {
    if (D.mode === 'draw' && pend.length) {
      if (e.key === 'Escape') { pend = []; hover = null; draw(); return true; }
      if (e.key === 'Enter') { closePend(); return true; }
      if (e.key === 'Backspace' || e.key === 'Delete') { pend.pop(); if (!pend.length) hover = null; draw(); return true; }
    }
    if ((e.key === 'Delete' || e.key === 'Backspace') && sel >= 0 && boxes[sel]) { drop(sel); sel = boxes.length - 1; draw(); side(); return true; }
    return false;
  });

  if (typeof closeLightbox === 'function') { const c = closeLightbox; closeLightbox = function () { if (!el.hidden) close(); if (!cel.hidden) cclose(); return c.apply(this, arguments); }; }

  // ================= Collage =================
  const FMT = [['sq', 'Square', 2400, 2400], ['45', '4:5', 2160, 2700], ['916', '9:16', 1800, 3200], ['wide', '16:10', 3000, 1875]];
  const C = { style: 'collage', look: 'dark', fmt: 'sq' }; try { Object.assign(C, JSON.parse(localStorage.getItem('pvCollage') || '{}')); } catch (e) {}
  const keepC = () => { try { localStorage.setItem('pvCollage', JSON.stringify({ style: C.style, look: C.look, fmt: C.fmt })); } catch (e) {} };
  const cel = document.createElement('div'); cel.className = 'pv-dip pv-studio pv-collage'; cel.hidden = true;
  cel.setAttribute('role', 'dialog'); cel.setAttribute('aria-label', 'Tear sheet');
  cel.innerHTML = `<div class="pv-dx"><div class="pv-dx-in"><div class="pv-dx-pv"><canvas></canvas><div class="pv-dx-msg"></div></div>
    <div class="pv-dx-side"><div class="pv-st-title"></div><div class="pv-st-tabs"><span class="pv-st-mode">Tear sheet</span></div><div class="pv-st-body"></div></div></div></div>
    <button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
  document.body.appendChild(cel);
  const cv = cel.querySelector('canvas'), cbody = cel.querySelector('.pv-st-body'), cmsg = cel.querySelector('.pv-dx-msg');
  let items = [], skipped = { lit: 0, refused: 0, extra: 0 }, ctok = 0, boardLabel = '';
  function works() {
    let list;
    if (state.activeStack && state.activeStack !== 'ALL') { const ids = state.stacks[state.activeStack] || []; list = ids.map(id => WORKS.find(w => w.id === id)).filter(Boolean); }
    else list = (typeof getSavedWorksList === 'function' ? getSavedWorksList() : WORKS.filter(w => state.savedIds.has(w.id)));
    return list;
  }
  async function copen() {
    const t = ++ctok, list = works(); boardLabel = state.activeStack && state.activeStack !== 'ALL' ? state.activeStack : 'Saved';
    const art = list.filter(w => !isLit(w)); skipped = { lit: list.length - art.length, refused: 0, extra: Math.max(0, art.length - 48) };
    const use = art.slice(0, 48); items = [];
    cel.querySelector('.pv-st-title').innerHTML = esc(boardLabel) + '<span>' + use.length + (use.length === 1 ? ' work' : ' works') + '</span>';
    cel.hidden = false; document.documentElement.style.overflow = 'hidden';
    cside(); cmsg.textContent = use.length ? 'Gathering the pictures…' : 'Nothing here to lay out yet. Save some pictures or details first.';
    cv.width = 10; cv.height = 10; cel.querySelector('.pv-dx').classList.add('pv-busy');
    const got = new Array(use.length); let k = 0;
    async function worker() { while (k < use.length) { const i = k++, w = use[i];
      try { const im = await loadImg(w.imageUrl, 15000); if (readable(im)) got[i] = { w, im, ar: im.naturalWidth / im.naturalHeight }; else skipped.refused++; } catch (e) { skipped.refused++; } } }
    await Promise.all([worker(), worker(), worker(), worker()]); await fonts();
    if (t !== ctok) return;
    items = got.filter(Boolean); cel.querySelector('.pv-dx').classList.remove('pv-busy'); render(); cside();
  }
  function cclose() { cel.hidden = true; ctok++; document.documentElement.style.overflow = ''; items = []; }
  cel.querySelector('.pv-dip-x').addEventListener('click', cclose);
  keyTrap(cel, cclose);
  // rows: try 1..n, split greedily by summed aspect ratio, keep the layout that fills best
  function rowsOf(ars, k) {
    const tot = ars.reduce((s, a) => s + a, 0), T = tot / k, rows = []; let row = [], acc = 0;
    ars.forEach((a, i) => { const left = ars.length - i; if (row.length && rows.length < k - 1 && (acc + a / 2 > T * (rows.length + 1) || left <= k - rows.length - 1)) { rows.push(row); row = []; } row.push(i); acc += a; });
    if (row.length) rows.push(row); return rows;
  }
  function layout(Wd, Ht) {
    const ars = items.map(it => it.ar), n = ars.length; if (!n) return null;
    const ref = C.style === 'reference', m = ref ? Math.round(Wd * 0.0375) : 0, g = ref ? Math.round(Wd * 0.01) : 0, cap = ref ? 104 : 0, foot = ref ? 90 : 0;
    const AW = Wd - 2 * m, AH = Ht - 2 * m - foot; let best = null;
    for (let k = 1; k <= n; k++) {
      const rows = rowsOf(ars, k); if (rows.length !== k) continue;
      const hs = rows.map(r => (AW - g * (r.length - 1)) / r.reduce((s, i) => s + ars[i], 0)), sumH = hs.reduce((s, h) => s + h, 0);
      if (!ref) { const s = AH / sumH, score = -Math.abs(Math.log(s)); if (!best || score > best.score) best = { score, rows, hs, s }; continue; }
      const fixed = cap * k + g * (k - 1), s = Math.min(1, (AH - fixed) / sumH); if (s <= 0) continue;
      const cover = (sumH * s * AW * s) / (AW * AH); if (!best || cover > best.score) best = { score: cover, rows, hs, s };
    }
    if (!best) return null;
    const cells = [], ref2 = ref; let y;
    if (!ref2) { y = 0; best.rows.forEach((r, ri) => { const h = best.hs[ri] * best.s, y0 = Math.round(y), y1 = ri === best.rows.length - 1 ? Ht : Math.round(y + h); let x = 0;
        r.forEach((i, j) => { const wd = ars[i] * best.hs[ri], x0 = Math.round(x), x1 = j === r.length - 1 ? Wd : Math.round(x + wd); cells.push({ i, x: x0, y: y0, w: x1 - x0, h: y1 - y0 }); x += wd; }); y += h; }); }
    else { const tot = best.rows.reduce((s, r, ri) => s + best.hs[ri] * best.s + cap, 0) + g * (best.rows.length - 1); y = m + Math.max(0, (AH - tot) / 2);
      best.rows.forEach((r, ri) => { const h = best.hs[ri] * best.s, rw = r.reduce((s, i) => s + ars[i] * h, 0) + g * (r.length - 1); let x = m + (AW - rw) / 2;
        r.forEach(i => { const wd = ars[i] * h; cells.push({ i, x: Math.round(x), y: Math.round(y), w: Math.round(wd), h: Math.round(h) }); x += wd + g; }); y += h + cap + g; }); }
    return { cells, m, foot };
  }
  function cover(x, im, dx, dy, dw, dh, shape) {
    const nw = im.naturalWidth, nh = im.naturalHeight, sr = nw / nh, dr = dw / dh; let sx = 0, sy = 0, sw = nw, sh = nh;
    if (sr > dr) { sw = nh * dr; sx = (nw - sw) / 2; } else { sh = nw / dr; sy = (nh - sh) / 2; }
    if (shape && shape.length > 2) { x.save(); x.beginPath(); shape.forEach((p, i) => { const X = dx + (p[0] * nw - sx) / sw * dw, Y = dy + (p[1] * nh - sy) / sh * dh; i ? x.lineTo(X, Y) : x.moveTo(X, Y); }); x.closePath(); x.clip(); }
    x.drawImage(im, sx, sy, sw, sh, dx, dy, dw, dh);
    if (shape && shape.length > 2) x.restore();
  }
  function fitShaped(x, im, c, shape) {
    if (!(shape && shape.length > 2)) { x.drawImage(im, c.x, c.y, c.w, c.h); return; }
    x.save(); x.beginPath(); shape.forEach((p, i) => { const X = c.x + p[0] * c.w, Y = c.y + p[1] * c.h; i ? x.lineTo(X, Y) : x.moveTo(X, Y); }); x.closePath(); x.clip();
    x.drawImage(im, c.x, c.y, c.w, c.h); x.restore();
  }
  function render() {
    const f = FMT.find(a => a[0] === C.fmt) || FMT[0], Wd = f[2], Ht = f[3], L = LOOK[C.look] || LOOK.dark;
    cv.width = Wd; cv.height = Ht; cv.style.setProperty('--ar', Wd / Ht);
    const x = cv.getContext('2d'); x.fillStyle = L.bg; x.fillRect(0, 0, Wd, Ht);
    const lay = layout(Wd, Ht);
    if (!lay) { cmsg.textContent = items.length ? '' : (skipped.refused ? 'None of these holders let the browser draw their files. Download pile still works.' : 'Nothing here to lay out yet. Save some pictures or details first.'); return; }
    const ref = C.style === 'reference';
    lay.cells.forEach((c, n) => { const it = items[c.i]; if (ref) fitShaped(x, it.im, c, it.w.shape); else cover(x, it.im, c.x, c.y, c.w, c.h, it.w.shape);
      if (ref) {   // the label under each picture (19 Dec 2026): number and title in ink, over two lines when it needs them, then maker and date, quieter
        x.textBaseline = 'top'; x.font = '400 22px Inter, sans-serif'; const num = String(n + 1).padStart(2, '0'), ind = x.measureText(num + '  ').width, y0 = c.y + c.h + 12;
        x.fillStyle = L.mute; x.fillText(num, c.x, y0); if (c.w <= 140) return;
        const words = String(it.w.title || '').split(/\s+/), lines = ['']; words.forEach(wd => { const t = lines[lines.length - 1] ? lines[lines.length - 1] + ' ' + wd : wd; if (x.measureText(t).width <= c.w - ind || !lines[lines.length - 1]) lines[lines.length - 1] = t; else lines.push(wd); });
        if (lines.length > 2) { lines[1] = lines.slice(1).join(' '); lines.length = 2; }
        x.fillStyle = L.fg; lines.forEach((ln, i) => x.fillText(ellipsize(x, ln, c.w - ind), c.x + ind, y0 + i * 29));
        const by = [it.w.artist && it.w.artist !== 'Maker unknown' ? it.w.artist : '', it.w.dateLabel].filter(Boolean).join(', ');
        if (by) { x.fillStyle = L.mute; x.fillText(ellipsize(x, by, c.w - ind), c.x + ind, y0 + lines.length * 29); } } });
    if (ref) {   // the foot: the board's name on the left, the wordmark (Cormorant, wide, behind the one switch) on the right, over a hairline
      const fy = Ht - lay.m + 6; x.fillStyle = L.rule; x.fillRect(lay.m, fy - 50, Wd - 2 * lay.m, 1);
      x.fillStyle = L.mute; x.font = '500 20px Inter, sans-serif'; x.textBaseline = 'alphabetic';
      tracked(x, (boardLabel + ' · ' + items.length + (items.length === 1 ? ' work' : ' works')).toUpperCase(), lay.m, fy, 3, 'left');
      if (!window.pvMark || window.pvMark()) { x.font = '500 27px "Cormorant Garamond", Georgia, serif'; tracked(x, 'THE OPEN ARTCHIVE', Wd - lay.m, fy, 27 * .3, 'right'); } }
    const notes = []; if (skipped.refused) notes.push(skipped.refused + (skipped.refused > 1 ? ' pictures' : ' picture') + ' left out: the holder doesn’t let the browser draw them.');
    if (skipped.lit) notes.push('Writing is left out.'); if (skipped.extra) notes.push('The first 48 pictures only.');
    cmsg.textContent = ''; const nb = cbody.querySelector('.pv-dx-note'); if (nb) nb.textContent = notes.join(' ');
  }
  function cside() {
    const g = (key, opts) => `<div class="pv-dx-g">${opts.map(o => `<button type="button" data-k="${key}" data-v="${o[0]}" class="${C[key] === o[0] ? 'on' : ''}">${o[1]}${o[2] ? '<span>' + o[2] + '</span>' : ''}</button>`).join('')}</div>`;
    cbody.innerHTML = `<div class="pv-dx-h">Style</div>${g('style', [['collage', 'Edge to edge', 'Pictures only'], ['reference', 'Reference', 'Numbered, with labels']])}
      <div class="pv-dx-h">Background</div>${g('look', [['dark', 'Dark'], ['paper', 'Paper']])}
      <div class="pv-dx-h">Format</div>${g('fmt', FMT.map(f => [f[0], f[1]]))}
      <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="png"${items.length ? '' : ' disabled'}>Download</button>
      <button type="button" class="pv-dx-quiet" data-a="jpg"${items.length ? '' : ' disabled'}>JPEG</button>
      <button type="button" class="pv-dx-quiet" data-a="page">Printable page with notes</button></div>${C.style === 'reference' && window.pvMarkHtml ? window.pvMarkHtml() : ''}<div class="pv-dx-note"></div>`;
    if (items.length) render();
  }
  cbody.addEventListener('click', async (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.k) { C[b.dataset.k] = b.dataset.v; keepC(); cside(); return; }
    if (b.dataset.a === 'page') { const t = document.getElementById('exportTearSheetBtn'); if (t) t.click(); return; }
    if (!items.length) return; render();
    const jpg = b.dataset.a === 'jpg', blob = await toBlob(cv, jpg ? 'image/jpeg' : 'image/png', 0.92);
    download(blob, clean(boardLabel || 'Saved') + ' (' + C.style + ').' + (jpg ? 'jpg' : 'png')); flash(b, 'Downloaded');
  });

  document.addEventListener('artchive:mark', () => { if (!cel.hidden && items.length) render(); });
  window.pvDetails = { open, close, get boxes() { return boxes; } };
  window.pvCollage = { open: copen, close: cclose, layout, state: C, get items() { return items; } };
})();
