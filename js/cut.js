// Loaded on demand by window.pvLoad (pvDoors in index.html). Its icon, tips and routing live in pvDoors.
/* The Canvas (21 Dec 2026, Paul: "instead of collage it should just be a canvas, some people can make collages, some will pair words").
   One sheet for art, details and lines of writing: search, tap, and it lands; the bar under the sheet belongs to the piece in hand.
   It was the Collage tool, and the Pair tool before that; this file keeps the old names (pvCut, pvCanvas, #cut, the room's `collage`) so old links and sheets open.
   Board canvas (12 Dec 2026, Paul: collage making belongs to the boards). Every board has a canvas: whole works from the board,
   the visitor's own cut details, and pictures found with the panel's search; any piece can be cut down in Details (20 Dec 2026: the ready-cut deal is gone). Pieces are kept per board in pvCanvas. */
(function () {
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const clean = (s) => String(s || '').replace(/×/g, 'x').normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[–—]/g, '-').replace(/[‘’]/g, "'").replace(/[^\x20-\x7e]/g, '').replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim();
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const V = (document.querySelector('script[src*="data/wall.js"]') || {}).src || ''; const ver = (V.split('?')[1] || '');
  function loadImg(src, ms) { return new Promise((res, rej) => { const i = new Image(); i.crossOrigin = 'anonymous'; let t = ms ? setTimeout(() => { i.src = ''; rej(new Error('slow')); }, ms) : 0;
    i.onload = () => { clearTimeout(t); res(i); }; i.onerror = (e) => { clearTimeout(t); rej(e); }; i.src = window.pvCors ? window.pvCors(src) : src; }); }
  function readable(img) { try { const c = document.createElement('canvas'); c.width = c.height = 2; const x = c.getContext('2d'); x.drawImage(img, 0, 0, 2, 2); x.getImageData(0, 0, 1, 1); return true; } catch (e) { return false; } }
  function download(blob, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); }
  const toBlob = (c, type, q) => new Promise(r => c.toBlob(r, type, q));
  function flash(b, t) { const o = b.dataset.o || b.textContent; b.dataset.o = o; b.textContent = t; clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = o; }, 1400); }
  function ellipsize(x, t, maxW) { if (x.measureText(t).width <= maxW) return t; while (t.length > 2 && x.measureText(t + '…').width > maxW) t = t.slice(0, -1); return t.trim() + '…'; }
  function tracked(x, t, X0, y, tr, align) {
    const w = [...t].reduce((s, ch) => s + x.measureText(ch).width + tr, -tr); let cx = align === 'right' ? X0 - w : align === 'center' ? X0 - w / 2 : X0;
    [...t].forEach(ch => { x.fillText(ch, cx, y); cx += x.measureText(ch).width + tr; }); return w; }
  async function fonts() { try { await Promise.all([document.fonts.load('400 22px Inter'), document.fonts.load('500 20px Inter'), document.fonts.load('500 20px "Cormorant Garamond"')]); } catch (e) {} }
  const rnd = (a, b) => a + Math.random() * (b - a);

  const FMT = { '45': ['4:5', 2400, 3000], 'sq': ['Square', 3000, 3000], '916': ['9:16', 1688, 3000], 'wide': ['16:10', 3000, 1875] };
  // the background (Paul, 21 Dec 2026: transparent, white, black, "whatever the competitor tools offer"): these, a few colors
  // from the pictures on the sheet, or any color at all, kept as its own hex
  const GROUNDS = { none: ['Transparent', ''], white: ['White', '#ffffff'], paper: ['Paper', '#f1ece3'], dark: ['Black', '#0b0b0c'] };
  const HEX = /^#[0-9a-f]{6}$/i, okGround = (g) => !!GROUNDS[g] || HEX.test(g || '');
  const groundOf = () => HEX.test(K.ground) ? K.ground : GROUNDS[K.ground][1];
  const LAYOUTS = { hero: 1, specimen: 1, strip: 1, scatter: 1 };   // the ways Rearrange goes through: one big, a plain grid, in a line, loose
  let K = { fmt: '45', ground: 'paper', layout: 'hero', shadow: true, pieces: [] };
  try { Object.assign(K, JSON.parse(localStorage.getItem('pvCut') || '{}')); } catch (e) {}
  if (!FMT[K.fmt]) K.fmt = '45'; if (!okGround(K.ground)) K.ground = 'paper'; if (!LAYOUTS[K.layout]) K.layout = 'hero';
  K.pieces = []; ['themes', 'saved', 'count', 'pal'].forEach(k => delete K[k]);   // the ready-cut deal is gone (20 Dec 2026)
  let BOARD = 'ALL', dirty = 0, PB = {};
  try { PB = JSON.parse(localStorage.getItem('pvCanvas') || '{}') || {}; } catch (e) { PB = {}; }
  // pieces from the old ready-cut deal go, wherever they were left (Paul, 21 Dec 2026: "a bunch of stuff already cut out that's unrelated")
  Object.keys(PB).forEach(k => { PB[k] = (Array.isArray(PB[k]) ? PB[k] : []).filter(p => p && p.whole); });
  // '*' is the loose sheet, any other key is a board's own ('ALL' is All saved). A visit to the Studio starts a clean loose sheet;
  // the one before it is kept under '*last' and offered by name. LIVE: this visit's sheet is under way.
  let LIVE = false;
  // a line of writing is a piece too: t marks it, n is how wide it runs in ems, c its color when one was picked
  const packP = (p) => { const o = { id: p.id, x: +(+p.x).toFixed(4), y: +(+p.y).toFixed(4), s: +(+p.s).toFixed(4), r: +(p.r || 0).toFixed(2), f: p.f ? 1 : 0, whole: p.whole ? 1 : 0 };
    if (p.t) { o.t = 1; if (p.n) o.n = +(+p.n).toFixed(1); if (p.c) o.c = p.c; } if (p.k) o.k = p.k; return o; };   // k: how it is cut out, see js/cutout.js
  /* undo: every saved state of the sheet, in order */
  let HIST = [], HP = -1;
  const shot = () => JSON.stringify({ p: K.pieces.map(packP), fmt: K.fmt, ground: K.ground, shadow: K.shadow });
  function mark() { const t = shot(); if (t === HIST[HP]) return; HIST.length = HP + 1; HIST.push(t); if (HIST.length > 80) HIST.shift(); HP = HIST.length - 1; }
  function step(d) { const t = HIST[HP + d]; if (!t) return; HP += d; const o = JSON.parse(t); K.pieces = o.p; K.fmt = o.fmt; K.ground = o.ground; K.shadow = o.shadow; sel = -1; EDIT = false; save(); draw(); side(); }
  let FROM = '';   // the saved canvas this sheet came from or went to: Save this again updates that one
  let LINK = false;   // a collage opened from a Studio link is not saved over the visitor's own
  const save = () => { mark(); if (LINK) return; try {
    PB[BOARD] = K.pieces.map(packP); localStorage.setItem('pvCanvas', JSON.stringify(PB)); localStorage.setItem('pvCanvasLast', BOARD);
    const o = Object.assign({}, K); delete o.pieces; localStorage.setItem('pvCut', JSON.stringify(o)); } catch (e) {} };

  let CUTS = null, cutsP = null;   // the old ready-cut outlines: no longer dealt (20 Dec 2026), still read so a collage made with them keeps its pieces
  function loadCuts() {
    if (cutsP) return cutsP;
    cutsP = fetch('data/cuts.json' + (ver ? '?' + ver : '')).then(r => r.json()).then(j => { CUTS = j.w || {}; }).catch(() => { CUTS = {}; });
    return cutsP;
  }
  let BY = null;
  function byId() {   /* the library plus saved details (they live in WORKS) */
    const L = (typeof SEED_WORKS !== 'undefined' && SEED_WORKS) || [], D = (typeof WORKS !== 'undefined' && WORKS) || [], n = L.length + D.length;
    if (!BY || BY._n !== n) { BY = new Map(); L.forEach(w => BY.set(w.id, w)); D.forEach(w => { if (w && !BY.has(w.id)) BY.set(w.id, w); }); BY._n = n; } return BY; }
  const isArt = (w) => w && /^VAULT-/.test(w.id) && !w._broken && w.imageUrl;

  /* sprites: each piece cut once on its own canvas */
  const SPR = new Map(), BAD = new Set();
  const spr = (p, col) => p.t ? words(p, col) : p.k ? cutSpr(p) : sprite(p.id, p.whole);
  /* a piece that has been cut out: its picture through its mask, kept for the last few settings */
  const CSP = new Map();
  function cutSpr(p) {
    const C = window.pvCutout, key = [p.id, p.whole ? 1 : 0, p.k.m.length, p.k.m.slice(60, 90), p.k.m.slice(-40), p.k.b, p.k.e, p.k.f].join('|');
    if (CSP.has(key)) return CSP.get(key);
    const pr = (async () => { const b = await sprite(p.id, p.whole); if (!b) return null; if (!C) await window.pvLoad('cutout');
      try { const c = await window.pvCutout.cut(b.c, p.k); return { c, ar: c.width / c.height, hit: hitOf(c), w: b.w, cut: true, out: true, col: b.col }; } catch (e) { return b; } })();
    if (CSP.size > 30) CSP.delete(CSP.keys().next().value); CSP.set(key, pr); return pr;
  }
  function hitOf(c) { const k = 128 / Math.max(c.width, c.height), w = Math.max(1, Math.round(c.width * k)), h = Math.max(1, Math.round(c.height * k)), t = document.createElement('canvas'); t.width = w; t.height = h; const x = t.getContext('2d'); x.drawImage(c, 0, 0, w, h); try { return { w, h, d: x.getImageData(0, 0, w, h).data }; } catch (e) { return null; } }
  /* a line of writing, drawn once per width and color. Sizes are in ems: s is 12 ems as a share of the sheet's short side,
     so a line keeps its type size when it is made to run wider. The words are the pull quote as the edition prints it, with who wrote it under it. */
  const isLit = (w) => !!(w && w.itemType === 'literature' && (w.hook || w.quote));
  const QF = (px) => `500 ${px}px "Cormorant Garamond", Georgia, serif`, CF = (px) => `400 ${px}px Inter, sans-serif`, CR = .3, LEAD = 1.1;
  let fontsP = null; const WSP = new Map(), wcx = document.createElement('canvas').getContext('2d');
  function wrap(x, text, maxW) {
    const out = []; String(text).split(/\n/).forEach(par => { const ws = par.split(/\s+/).filter(Boolean); if (!ws.length) { if (out.length) out.push(''); return; } let line = '';
      ws.forEach(wd => { const t = line ? line + ' ' + wd : wd; if (line && x.measureText(t).width > maxW) { out.push(line); line = wd; } else line = t; }); out.push(line); });
    return out; }
  const lineOf = (w) => String(w.hook || w.quote || '').trim();
  const runOf = (w) => { const n = lineOf(w).length; return n < 60 ? 9 : n < 150 ? 13 : n < 320 ? 18 : 24; };
  function wlay(w, n) {
    const E = 100; wcx.font = QF(E); const L = wrap(wcx, lineOf(w), n * E), wide = Math.max(...L.map(t => wcx.measureText(t).width)) / E;
    wcx.font = CF(E * CR); const room = Math.max(wide, 6), C = []; [[w.artist, w.title].filter(Boolean).join(', '), w.translator ? 'Translated by ' + w.translator : ''].filter(Boolean).forEach(t => C.push(...wrap(wcx, t, room * E)));
    const cw = Math.max(0, ...C.map(t => wcx.measureText(t).width)) / E;
    return { L, C, we: Math.max(wide, cw) + .1, he: L.length * LEAD + .55 + C.length * CR * 1.45 };
  }
  async function words(p, col, em) {   // em: how big an em is drawn, so a small line is set small and stays sharp
    await (fontsP || (fontsP = fonts())); const w = byId().get(p.id); if (!isLit(w)) return null;
    const n = p.n || runOf(w), c0 = col || p.c || '#161514', want = [24, 48, 96].find(v => v >= (em || 180)) || 180, key = [p.id, n.toFixed(1), c0, p.f ? 1 : 0, want].join('|');
    if (WSP.has(key)) return WSP.get(key);
    const g = wlay(w, n), E = Math.min(want, 2600 / Math.max(g.we, g.he)), c = document.createElement('canvas'); c.width = Math.max(1, Math.ceil(g.we * E)); c.height = Math.max(1, Math.ceil(g.he * E));
    const x = c.getContext('2d'), X = p.f ? c.width / 2 : .02 * E; x.textAlign = p.f ? 'center' : 'left'; x.textBaseline = 'alphabetic'; x.fillStyle = c0;
    x.font = QF(E); g.L.forEach((t, i) => x.fillText(t, X, (i * LEAD + .82) * E));
    x.font = CF(E * CR); x.globalAlpha = .78; g.C.forEach((t, i) => x.fillText(t, X, (g.L.length * LEAD + .55 + (i * 1.45 + .8) * CR) * E));
    const o = { c, ar: c.width / c.height, we: g.we, he: g.he, w, words: 1 };
    if (WSP.size > 60) WSP.delete(WSP.keys().next().value); WSP.set(key, o); return o;
  }
  const dims = (p, sp, short) => { if (p.t) { const e = p.s * short / 12; return [sp.we * e, sp.he * e]; } const L = p.s * short; return sp.ar >= 1 ? [L, L / sp.ar] : [L * sp.ar, L]; };
  const MAXS = 4;
  function sprite(id, whole) {
    const key = id + (whole ? '|w' : '');
    if (SPR.has(key)) return SPR.get(key);
    const pr = (async () => {
      const w = byId().get(id); if (!isArt(w)) return null;
      const src = w.imageUrl; let img = null;
      for (const s of /^data:/.test(src) ? [src] : [src, src + (src.includes('?') ? '&' : '?') + 'pvcut=1', ...(/^VAULT-\d+$/.test(id) ? [(window.pvFiles || 'https://files.openartchive.com/') + 'screen/' + id + '.webp'] : [])]) {   // the last is our own copy, for a holder that is slow or refuses
        try { const i = await loadImg(s, 15000); if (readable(i)) { img = i; break; } } catch (e) {}
      }
      if (!img) { BAD.add(id); return null; }
      const cut = !whole && CUTS && CUTS[id]; const b = cut ? cut.b : [0, 0, 1000, 1000];
      const iw = img.naturalWidth, ih = img.naturalHeight;
      const sx = b[0] / 1000 * iw, sy = b[1] / 1000 * ih, sw = Math.max(1, (b[2] - b[0]) / 1000 * iw), sh = Math.max(1, (b[3] - b[1]) / 1000 * ih);
      const k = Math.min(1, 1600 / Math.max(sw, sh)); const cw = Math.max(1, Math.round(sw * k)), ch = Math.max(1, Math.round(sh * k));
      const c = document.createElement('canvas'); c.width = cw; c.height = ch; const x = c.getContext('2d');
      let polys = cut && cut.p && cut.p.length ? cut.p.map(p => { const o = []; for (let i = 0; i + 1 < p.length; i += 2) o.push([(p[i] / 1000 * iw - sx) / sw, (p[i + 1] / 1000 * ih - sy) / sh]); return o; }) : null;
      if (!polys && Array.isArray(w.shape) && w.shape.length > 2) polys = [w.shape.map(q => [+q[0], +q[1]])];   /* a detail cut with a free outline */
      if (polys) { x.beginPath(); polys.forEach(p => { p.forEach(([u, v], i) => i ? x.lineTo(u * cw, v * ch) : x.moveTo(u * cw, v * ch)); x.closePath(); }); x.clip('evenodd'); }
      x.drawImage(img, sx, sy, sw, sh, 0, 0, cw, ch);
      const hit = hitOf(c);
      return { c, ar: cw / ch, hit, polys, w, cut: !!cut, col: (cut && cut.c) || (w.palette && w.palette[0]) || '#777777' };
    })();
    SPR.set(key, pr); return pr;
  }

  /* the board */
  const boardName = () => BOARD === '*' ? '' : BOARD === 'ALL' ? 'All saved' : BOARD;
  function boardIds() { try { const L = BOARD === 'ALL' || BOARD === '*' ? [...(state.savedIds || [])] : ((state.stacks && state.stacks[BOARD]) || []); return L.filter(id => isArt(byId().get(id)) && !byId().get(id).sheet); } catch (e) { return []; } }
  const inBoard = (id) => boardIds().includes(id);
  function keep(id) {   /* puts a dealt or searched piece on the board itself, at its end */
    try { state.savedIds.add(id); if (BOARD !== 'ALL' && BOARD !== '*') { const L = state.stacks[BOARD] || (state.stacks[BOARD] = []); if (!L.includes(id)) L.push(id); persistStacks(); } updateSavedCounter(); dirty = 1; } catch (e) { console.warn(e); }
  }

  function hexRgb(h) { const m = /^#?([0-9a-f]{6})$/i.exec(String(h || '')); if (!m) return null; const n = parseInt(m[1], 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }

  /* layouts give each slot a centre (x, y as fractions), a size s (long side as a share of the short side) and a turn */
  function slots(n, kind, W, H) {
    const out = [], short = Math.min(W, H);
    if (kind === 'specimen') {
      const cols = Math.max(1, Math.round(Math.sqrt(n * W / H))), rows = Math.ceil(n / cols), mx = .07, my = .07;
      const cw = (1 - 2 * mx) / cols, rh = (1 - 2 * my) / rows;
      for (let i = 0; i < n; i++) { const c = i % cols, r = Math.floor(i / cols); out.push({ x: mx + cw * (c + .5), y: my + rh * (r + .44), s: .74 * Math.min(cw * W, rh * H * .82) / short, r: 0 }); }
    } else if (kind === 'strip') {
      const across = W >= H; for (let i = 0; i < n; i++) { const t = (i + .5) / n; out.push({ x: across ? .04 + .92 * t : .5, y: across ? .5 : .04 + .92 * t, s: Math.min(.92 * (across ? W : H) / n * 1.15, .8 * (across ? H : W)) / short, r: rnd(-3, 3) }); }
    } else if (kind === 'scatter') {
      for (let i = 0; i < n; i++) out.push({ x: rnd(.2, .8), y: rnd(.18, .82), s: rnd(.26, .46), r: rnd(-25, 25) });
    } else {
      out.push({ x: .5, y: .5, s: n > 1 ? .7 : .86, r: 0 });
      const m = n - 1; const rx = W >= H ? .36 : .33, ry = W >= H ? .33 : .36; const a0 = rnd(0, Math.PI * 2);
      for (let i = 0; i < m; i++) { const a = a0 + i / m * Math.PI * 2; out.push({ x: .5 + rx * Math.cos(a), y: .5 + ry * Math.sin(a), s: rnd(.22, .32), r: rnd(-8, 8) }); }
    }
    return out;
  }
  // Rearrange. Pictures alone take the layouts above; with a line of writing on the sheet the words get a place of their own:
  // under the pictures, over a single picture that fills the sheet, or above them.
  const PLACES = { under: 1, over: 1, above: 1 };
  async function relayAll(place) {
    const [, W, H] = FMT[K.fmt], short = Math.min(W, H), pics = K.pieces.filter(p => !p.t), txt = K.pieces.filter(p => p.t);
    if (!txt.length) { const S = slots(pics.length, K.layout, W, H); pics.forEach((p, i) => Object.assign(p, S[i])); return; }
    K.pieces = [...pics, ...txt]; const M = .07 * short, wide = W > H * 1.2, one = pics.length === 1;
    if (!PLACES[place] || (place === 'over' && !one)) place = 'under';
    let A = null, B;   // A holds the pictures, B the words: x, y, w, h in px
    if (!pics.length) B = [M, M, W - 2 * M, H - 2 * M];
    else if (place === 'over') B = [M * 1.4, H * .5, W - 2.8 * M, H * .5 - M * 1.4];
    else {
      const long = Math.max(...txt.map(p => lineOf(byId().get(p.id) || {}).length)), k = clamp(.56 - (long - 60) / 1400 - .06 * (txt.length - 1), .4, .6);
      if (wide) { const a = (W - 3 * M) * k; A = [M, M, a, H - 2 * M]; B = [2 * M + a, M, W - 3 * M - a, H - 2 * M]; if (place === 'above') { B[0] = M; A[0] = W - M - a; } }
      else { const a = (H - 3 * M) * (k + .06); A = [M, M, W - 2 * M, a]; B = [M, 2 * M + a, W - 2 * M, H - 3 * M - a]; if (place === 'above') { B[1] = M; A[1] = H - M - a; } }
    }
    if (place === 'over' && one) { const sp = await spr(pics[0]); if (sp) { const k = Math.max(W / sp.c.width, H / sp.c.height); Object.assign(pics[0], { x: .5, y: .5, r: 0, s: Math.max(sp.c.width, sp.c.height) * k * 1.002 / short }); } }
    else if (A && one) { const sp = await spr(pics[0]); if (sp) { const k = Math.min(A[2] / sp.c.width, A[3] / sp.c.height); Object.assign(pics[0], { x: (A[0] + A[2] / 2) / W, y: (A[1] + A[3] / 2) / H, r: 0, s: Math.max(sp.c.width, sp.c.height) * k / short }); } }
    else if (A) slots(pics.length, K.layout, A[2], A[3]).forEach((q, i) => Object.assign(pics[i], { x: (A[0] + q.x * A[2]) / W, y: (A[1] + q.y * A[3]) / H, r: q.r, s: q.s * Math.min(A[2], A[3]) / short }));
    await (fontsP || (fontsP = fonts()));
    const each = (B[3] - M * .6 * (txt.length - 1)) / txt.length;
    txt.forEach((p, i) => {   // the width that lets the type run biggest in its place
      const w = byId().get(p.id), own = lineOf(w).split('\n').length; let best = null; for (let n = 6; n <= 34; n += 1) { const g = wlay(w, n), e = Math.min(B[2] / g.we, each / g.he, short * .1), v = e * (own > 1 && g.L.length > own ? .7 : 1); if (!best || v > best.v * 1.01) best = { n, e, g, v }; }   // a verse keeps its own lines when it can
      const y0 = B[1] + i * (each + M * .6), h = best.g.he * best.e, bw = best.g.we * best.e;
      Object.assign(p, { n: best.n, s: best.e * 12 / short, r: 0, x: (p.f ? B[0] + B[2] / 2 : B[0] + bw / 2) / W, y: (place === 'over' ? y0 + each - h / 2 : wide ? y0 + each / 2 : place === 'above' ? y0 + h / 2 + (each - h) * .5 : y0 + h / 2) / H });
    });
  }

  const KNOB = 30;   // how far above the box the turn knob sits, in CSS px
  /* drawing */
  async function render(x, W, H, opt) {
    const short = Math.min(W, H);
    const g = opt && opt.flat && !groundOf() ? '#ffffff' : groundOf();   // flat: a JPEG has no transparency, so it goes on white
    x.clearRect(0, 0, W, H); if (g) { x.fillStyle = g; x.fillRect(0, 0, W, H); }
    const dark = !!g && lum(g) < .45, fg = dark ? '#eceae4' : '#161514';
    for (let i = 0; i < K.pieces.length; i++) {
      const p = K.pieces[i]; let sp = await spr(p); if (!sp) continue;
      const [dw, dh] = dims(p, sp, short);
      let halo = '';
      if (p.t) {   // reads on whatever it sits on: light or dark by itself, with a soft shade behind it over a busy picture
        const [l, busy] = under(x, p.x * W, p.y * H, dw, dh), col = p.c || (l < (busy ? .62 : .5) ? '#f1ece3' : '#161514');
        if (busy) halo = lum(col) > .5 ? 'rgba(8,8,8,.85)' : 'rgba(250,247,240,.9)'; sp = await words(p, col, dw / sp.we) || sp; }
      if (opt && opt.edit && opt.sel === i && p.k) { const full = await sprite(p.id, p.whole), b = p.k.b; if (full) {   // while it is being cut, the rest of the picture shows faintly, to tap on
        const fw = dw / (b[2] - b[0]), fh = dh / (b[3] - b[1]); x.save(); x.globalAlpha = .26; x.translate(p.x * W, p.y * H); x.rotate((p.r || 0) * Math.PI / 180); if (p.f) x.scale(-1, 1); x.drawImage(full.c, -dw / 2 - b[0] * fw, -dh / 2 - b[1] * fh, fw, fh); x.restore(); } }
      const ask = opt && opt.edit && opt.sel === i && !p.k;   // nothing kept yet: the whole picture faint, waiting for a tap
      x.save(); if (ask) x.globalAlpha = .5; else if (opt && opt.edit && opt.sel !== i) x.globalAlpha = .12; x.imageSmoothingQuality = 'high'; x.translate(p.x * W, p.y * H); x.rotate((p.r || 0) * Math.PI / 180); if (p.f && !p.t) x.scale(-1, 1);
      if (K.shadow && !p.t && !ask && !(opt && opt.edit && opt.sel !== i)) { x.shadowColor = dark ? 'rgba(0,0,0,.55)' : 'rgba(0,0,0,.26)'; x.shadowBlur = short * .012; x.shadowOffsetY = short * .006; }
      if (halo) { x.shadowColor = halo; x.shadowBlur = dw / sp.we * .7; x.drawImage(sp.c, -dw / 2, -dh / 2, dw, dh); x.drawImage(sp.c, -dw / 2, -dh / 2, dw, dh); x.shadowBlur = dw / sp.we * .16; }
      x.drawImage(sp.c, -dw / 2, -dh / 2, dw, dh); x.restore();
      if (opt && opt.sel === i && !opt.edit) {
        x.save(); x.translate(p.x * W, p.y * H); x.rotate((p.r || 0) * Math.PI / 180); x.setLineDash([6 * (opt.dpr || 1), 5 * (opt.dpr || 1)]); x.lineWidth = 1.2 * (opt.dpr || 1); x.strokeStyle = dark ? 'rgba(236,234,228,.8)' : 'rgba(22,21,20,.7)';
        x.strokeRect(-dw / 2 - 4, -dh / 2 - 4, dw + 8, dh + 8);
        /* handles: a square on each corner sizes the piece, the knob above it turns it */
        const d = opt.dpr || 1, hw = dw / 2 + 4, hh = dh / 2 + 4, q = 5 * d; x.setLineDash([]); x.fillStyle = dark ? '#161514' : '#fff'; x.strokeStyle = dark ? '#eceae4' : '#161514'; x.lineWidth = 1.4 * d;
        [[-hw, -hh], [hw, -hh], [hw, hh], [-hw, hh]].forEach(([cx, cy]) => { x.fillRect(cx - q, cy - q, 2 * q, 2 * q); x.strokeRect(cx - q, cy - q, 2 * q, 2 * q); });
        if (p.t) [-hw, hw].forEach(cx => { x.fillRect(cx - q * .7, -q * 2, q * 1.4, q * 4); x.strokeRect(cx - q * .7, -q * 2, q * 1.4, q * 4); });   /* the sides of a line set how wide it runs */
        x.beginPath(); x.moveTo(0, -hh); x.lineTo(0, -hh - KNOB * d + q); x.stroke(); x.beginPath(); x.arc(0, -hh - KNOB * d, q * 1.2, 0, Math.PI * 2); x.fill(); x.stroke();
        x.restore();
      }
    }
    if (opt && opt.guide) { x.save(); x.strokeStyle = 'rgba(179,58,44,.9)'; x.lineWidth = opt.dpr || 1; x.beginPath(); if (opt.guide.x) { x.moveTo(W / 2, 0); x.lineTo(W / 2, H); } if (opt.guide.y) { x.moveTo(0, H / 2); x.lineTo(W, H / 2); } x.stroke(); x.restore(); }
    if (opt && opt.mark && (!window.pvMark || window.pvMark())) { x.save(); x.fillStyle = fg; x.globalAlpha = .5; x.font = '500 ' + Math.round(short * .015) + 'px "Cormorant Garamond", Georgia, serif'; x.textBaseline = 'alphabetic'; tracked(x, 'THE OPEN ARTCHIVE', W - short * .03, H - short * .028, short * .0045, 'right'); x.restore(); }
  }
  const ux = (() => { const c = document.createElement('canvas'); c.width = c.height = 8; return c.getContext('2d', { willReadFrequently: true }); })();
  function under(x, cx, cy, w, h) {   // how light the sheet is where the words will sit, 0 to 1, and whether it is busy there
    const W = x.canvas.width, H = x.canvas.height, x0 = clamp(cx - w / 2, 0, W - 1), y0 = clamp(cy - h / 2, 0, H - 1), x1 = clamp(cx + w / 2, x0 + 1, W), y1 = clamp(cy + h / 2, y0 + 1, H);
    try { ux.clearRect(0, 0, 8, 8); ux.drawImage(x.canvas, x0, y0, x1 - x0, y1 - y0, 0, 0, 8, 8); const d = ux.getImageData(0, 0, 8, 8).data; const L = []; for (let i = 0; i < 256; i += 4) L.push((.2126 * d[i] + .7152 * d[i + 1] + .0722 * d[i + 2] + 255 - d[i + 3]) / 255); const m = L.reduce((a, b) => a + b, 0) / 64; return [m, Math.sqrt(L.reduce((a, b) => a + (b - m) ** 2, 0) / 64) > .06]; } catch (e) { return [1, false]; }
  }
  function lum(h) { const c = hexRgb(h) || [0, 0, 0]; return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255; }

  let root, cv, cbody, cmsg, bar, sel = -1, drawing = 0, again = 0, guide = null, EDIT = false, busy = '', cutTok = 0;
  const msg = (t) => { cmsg.textContent = t || ''; cmsg.hidden = !t; cmsg.classList.toggle('pv-cut-empty', !!t && t === EMPTY() && !(groundOf() && lum(groundOf()) < .45)); };
  async function draw() {
    if (!root || root.hidden) return; if (drawing) { again = 1; return; } drawing = 1;
    try {
      const [, FW, FH] = FMT[K.fmt]; cv.style.setProperty('--ar', FW / FH); cv.classList.toggle('pv-cv-chk', !groundOf());
      const r = cv.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
      const W = Math.max(50, Math.round(r.width * dpr)), H = Math.max(50, Math.round(W * FH / FW));
      if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
      await render(cv.getContext('2d'), W, H, { sel, dpr, guide, edit: EDIT });
    } finally { drawing = 0; }
    if (again) { again = 0; draw(); }
  }

  /* hit test: top piece first, by its alpha */
  async function hitAt(px, py) {
    const W = cv.width, H = cv.height, short = Math.min(W, H);
    for (let i = K.pieces.length - 1; i >= 0; i--) {
      const p = K.pieces[i]; const sp = await spr(p); if (!sp) continue;
      const [dw, dh] = dims(p, sp, short);
      let dx = px - p.x * W, dy = py - p.y * H; const a = -(p.r || 0) * Math.PI / 180; const rx = dx * Math.cos(a) - dy * Math.sin(a), ry = dx * Math.sin(a) + dy * Math.cos(a);
      let u = rx / dw + .5, v = ry / dh + .5; if (p.f && !p.t) u = 1 - u; if (u < 0 || u > 1 || v < 0 || v > 1) continue;
      if (!sp.hit) return i; const hx = Math.min(sp.hit.w - 1, Math.floor(u * sp.hit.w)), hy = Math.min(sp.hit.h - 1, Math.floor(v * sp.hit.h));
      if (sp.hit.d[(hy * sp.hit.w + hx) * 4 + 3] > 40) return i;
    }
    return -1;
  }

  /* is the pointer on a handle of the selected piece? 'size' for a corner, 'turn' for the knob */
  async function handleAt(px, py) {
    const p = K.pieces[sel]; if (!p) return null; const sp = await spr(p); if (!sp) return null;
    const W = cv.width, H = cv.height, short = Math.min(W, H), d = W / Math.max(1, cv.getBoundingClientRect().width);
    const D = dims(p, sp, short), hw = D[0] / 2 + 4, hh = D[1] / 2 + 4;
    const dx = px - p.x * W, dy = py - p.y * H, a = -(p.r || 0) * Math.PI / 180, rx = dx * Math.cos(a) - dy * Math.sin(a), ry = dx * Math.sin(a) + dy * Math.cos(a);
    const reach = (TOUCH ? 22 : 12) * d;
    if (Math.hypot(rx, ry + hh + KNOB * d) <= reach) return 'turn';
    if (Math.abs(Math.abs(rx) - hw) <= reach && Math.abs(Math.abs(ry) - hh) <= reach) return 'size';
    if (p.t && Math.abs(Math.abs(rx) - hw) <= reach * .8 && Math.abs(ry) < hh) return 'wide';
    return null;
  }

  /* side panel: what to add, then the sheet itself. What can be done to a piece is in the bar under the sheet */
  const PHONE = () => matchMedia('(max-width: 720px)').matches;
  const EMPTY = () => PHONE() ? 'Search below for art or a line of writing, or tap Saved.' : 'Search for art or a line of writing' + ((state.savedIds || []).size ? ', or tap something in the row below.' : '.');
  const SV = (d) => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>';
  const IC = {
    undo: '<path d="M8 5L4 9l4 4"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H9"/>', redo: '<path d="M16 5l4 4-4 4"/><path d="M20 9H9.500a5.5 5.5 0 0 0 0 11H15"/>',
    detail: '<path d="M7 3v14h14M3 7h14v14"/>', flip: '<path d="M12 3v18M9 7L3 18h6zM15 7l6 11h-6z"/>',
    front: '<path d="M12 14V4M8 8l4-4 4 4M4 14l8 5 8-5"/>',
    cut: '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.600 7.600L20 17M8.600 16.400L20 7"/>',
    copy: '<rect x="8" y="8" width="12" height="12"/><path d="M16 8V4H4v12h4"/>', del: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    lay: '<rect x="3" y="3" width="8" height="11"/><rect x="14" y="3" width="7" height="6"/><rect x="14" y="12" width="7" height="9"/><path d="M3 18h8v3H3z"/>',
    mid: '<path d="M4 5h16M7 10h10M4 15h16M8 20h8"/>', left: '<path d="M4 5h16M4 10h10M4 15h16M4 20h8"/>'
  };
  const ncOf = (w) => w && w.nc ? 'is free for non-commercial use only' : w && w.audit === 'quoted' ? 'is quoted from a book still in copyright' : '';
  function inks() { const out = ['#161514', '#f1ece3']; K.pieces.forEach(p => { if (!p.t) ((byId().get(p.id) || {}).palette || []).forEach(h => { if (out.length < 5 && /^#[0-9a-f]{6}$/i.test(h) && !out.some(o => { const a = hexRgb(o), b = hexRgb(h); return Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) < 90; })) out.push(h); }); }); return out; }
  const grounds = () => [...Object.entries(GROUNDS).map(([k, v]) => [k, v[0], v[1]]), ...inks().slice(2).map(h => [h, 'From the picture, ' + h, h])];
  function drawBar() {
    if (!K.pieces[sel]) EDIT = false;
    bar.classList.toggle('pv-cv-busy', !!busy); bar.classList.toggle('pv-cv-edit', EDIT); if (!EDIT) bar.classList.remove('pv-cv-ask');
    if (EDIT) {   // the bar turns into the two sliders while a piece is being cut
      const k = K.pieces[sel].k || {}, on = !!k.m, sl = (n, t, lo, hi, v) => `<label class="pv-cv-sl"><span>${t}</span><input type="range" data-k="${n}" min="${lo}" max="${hi}" step="0.5" value="${v}"></label>`;
      bar.querySelector('.pv-cv-cap').textContent = busy || (on ? (TOUCH ? 'Tap' : 'Click') + ' a faded part to add it, a kept part to take it away' : (TOUCH ? 'Tap' : 'Click') + ' the thing you want to keep');
      bar.classList.toggle('pv-cv-ask', !on);
      if (on !== !!bar.querySelector('.pv-cv-sl') || !bar.querySelector('.pv-cv-ok')) bar.querySelector('.pv-cv-acts').innerHTML = !on ? '<div class="pv-cv-ok"><button type="button" class="pv-cv-done" data-a="done">Cancel</button></div>' : `${sl('e', 'How close', -8, 8, k.e || 0)}${sl('f', 'How soft', 0, 24, k.f || 0)}<div class="pv-cv-ok"><button type="button" class="pv-cv-tx" data-a="uncut">Undo cut</button><button type="button" class="pv-cv-done" data-a="done">Done</button></div>`;
      return;
    }
    const p = K.pieces[sel], w = p && (byId().get(p.id) || {}), B = (a, t, off, tip) => `<button type="button" data-a="${a}"${off ? ' disabled' : ''}${tip ? ` data-tip="${esc(tip)}"` : ''}>${SV(IC[a === 'align' ? (p.f ? 'left' : 'mid') : a])}<b>${t}</b></button>`;
    const any = K.pieces.length > 0;
    let h = `<div class="pv-cv-g pv-cv-hist">${B('undo', 'Undo', HP < 1)}${B('redo', 'Redo', HP >= HIST.length - 1)}</div><div class="pv-cv-g">`;
    if (p && p.t) h += `<div class="pv-cv-ink" role="group" aria-label="Color">${inks().map(c => `<button type="button" data-ink="${c}" class="${p.c === c ? 'on' : ''}" style="--c:${c}" aria-label="Color ${c}"></button>`).join('')}</div>` + B('align', p.f ? 'Left' : 'Center') + B('front', 'Front') + B('copy', 'Copy') + B('del', 'Remove');
    else if (p) h += B('cut', p.k ? 'Edge' : 'Cut out', busy, p.k ? 'Move or soften its edge, or change what is kept' : 'Finds the thing in the picture and cuts round it') + B('detail', 'Crop', 0, 'Keep only a part of it: a box, or drawn by hand') + B('flip', 'Flip') + B('front', 'Front', 0, 'Brings it in front of the others') + B('copy', 'Copy') + B('del', 'Remove');
    else if (any) h += (K.pieces.length > 1 || K.pieces[0].t ? B('lay', 'Rearrange', 0, 'Lays everything out for you. Again for another way.') : '') + B('clear', 'Clear');
    bar.querySelector('.pv-cv-acts').innerHTML = h + '</div>';
    bar.querySelector('.pv-cv-cap').textContent = busy ? busy : p ? [w.title, w.artist].filter(Boolean).join(', ') : any ? (TOUCH ? 'Tap a piece to change it' : 'Click a piece to change it') : '';
    bar.classList.toggle('pv-cv-has', !!p); bar.classList.toggle('pv-cv-w', !!(p && p.t)); bar.classList.toggle('pv-cv-off', !any && HIST.length < 2);
  }
  IC.clear = IC.del;
  function side() {
    if (!root || root.hidden) return;
    if (!K.pieces.length && cmsg.hidden) msg(EMPTY()); else if (K.pieces.length && cmsg.textContent === EMPTY()) msg('');
    const last = cbody.querySelector('.pv-cut-last'); last.hidden = BOARD !== '*' || LINK || !(PB['*last'] || []).length || K.pieces.length > 1;
    root.querySelector('.pv-cut-board').textContent = boardName();
    const g = (key, map, order) => (order || Object.keys(map)).map(k => [k, map[k]]).map(([k, v]) => `<button type="button" class="${String(K[key]) === String(k) ? 'on' : ''}" data-o="${key}" data-v="${k}">${esc(Array.isArray(v) ? v[0] : v)}</button>`).join('');
    cbody.querySelector('.pv-cut-opts').innerHTML =
      `<div class="pv-dx-h">Shape</div><div class="pv-dx-g" style="grid-template-columns:repeat(4,1fr)">${g('fmt', FMT, ['45', 'sq', '916', 'wide'])}</div>` +
      `<div class="pv-dx-h">Background</div><div class="pv-cv-bg" role="group" aria-label="Background">${grounds().map(([k, n, c]) => `<button type="button" data-o="ground" data-v="${k}" class="${K.ground === k ? 'on' : ''}${c ? '' : ' pv-cv-chk'}" style="--c:${c || 'transparent'}" aria-label="${n}" data-tip="${n}"></button>`).join('')}<label class="pv-cv-any${HEX.test(K.ground) && !grounds().some(x => x[0] === K.ground) ? ' on' : ''}" data-tip="Any color"><input type="color" data-c="ground" value="${HEX.test(K.ground) ? K.ground : '#b33a2c'}" aria-label="Any color"></label></div>`;
    cbody.querySelector('.pv-cv-more').innerHTML = `<div class="pv-cut-tg"><label><input type="checkbox" data-c="shadow"${K.shadow ? ' checked' : ''}> Shadow under pictures</label></div>${window.pvMarkHtml ? window.pvMarkHtml() : ''}`;
    cbody.classList.toggle('pv-cut-none', !K.pieces.length);   // an empty sheet has nothing to save
    const bad = [...new Set(K.pieces.filter(p => p.t && ncOf(byId().get(p.id))).map(p => { const w = byId().get(p.id); return `“${w.title}” ${ncOf(w)}`; }))];
    cbody.querySelector('.pv-cv-use').textContent = bad.length ? bad.join('. ') + '. Fine to post or print for yourself, not to sell. The pictures are free to use.' : 'Everything on it is free to use.';
    drawBar(); document.dispatchEvent(new CustomEvent('artchive:sheet'));   // the room shows Save this once there is something to save
    if (KIND === 'words' && !Q) results();   // the lines on offer go with the pictures on the sheet
  }

  // at: where it was dropped, as fractions of the sheet
  async function add(id, whole, toBoard, at) {
    const t = isLit(byId().get(id)) ? 1 : 0;
    if (!t && !(await sprite(id, whole))) { msg('That picture’s host won’t let the browser cut it.'); return; }
    if (toBoard && !inBoard(id)) keep(id);
    const one = !K.pieces.length, p = { id, x: one ? .5 : rnd(.35, .65), y: one ? .5 : rnd(.35, .65), s: one ? .72 : .42, r: 0, f: 0, whole: whole || t ? 1 : 0 };
    if (t) { p.t = 1; p.s = .7; }
    if (at) { p.x = at[0]; p.y = at[1]; }
    K.pieces.push(p); sel = K.pieces.length - 1;
    if (t || (K.pieces.length === 2 && K.pieces[0].t)) {   // the first picture and the first line find their places together; a line after that comes in at a size that fits
      if (!at && (one || (K.pieces.length === 2 && K.pieces.some(q => !q.t)))) { K.place = 'under'; await relayAll('under'); sel = K.pieces.indexOf(p); }
      else if (t) { await (fontsP || (fontsP = fonts())); const [, W, H] = FMT[K.fmt], w = byId().get(id); p.n = runOf(w); const g = wlay(w, p.n), e = Math.min(.62 * W / g.we, .4 * H / g.he, .06 * Math.min(W, H)); p.s = e * 12 / Math.min(W, H); if (!at) { p.x = .5; p.y = .5; } }
    }
    save(); draw(); side();
  }

  /* the Cut room */
  async function credits() { return K.pieces.map((p, i) => { const w = byId().get(p.id); if (!w) return ''; const l = window.pvCreditLine ? window.pvCreditLine(w) : [w.title, w.artist, w.date, w.museum].filter(Boolean).join(', '); return (i + 1) + '. ' + l + (p.t && ncOf(w) ? ' (not for sale)' : ''); }).filter(Boolean).join('\n'); }
  function fname(ext) {
    const n = clean(boardName()).slice(0, 40); if (n) return n + ' board (canvas).' + ext;
    const T = [...new Set(K.pieces.map(p => clean((byId().get(p.id) || {}).title)).filter(Boolean))]; return (T.length && T.length < 3 ? T.join(' + ').slice(0, 100) + ' (canvas).' : 'Canvas.') + ext; }   // 19 Dec 2026 (Paul): a file is named like the work's label, Title, Maker, Date, then what it is; nothing of ours
  async function exportCanvas(flat) { await fonts(); const [, W, H] = FMT[K.fmt]; const c = document.createElement('canvas'); c.width = W; c.height = H; await render(c.getContext('2d'), W, H, { mark: 1, flat }); return c; }
  /* Save this (22 Dec 2026): the whole sheet goes to Saved as one tile, with everything needed to open it again (rec.sheet) */
  async function keepSheet() {
    if (!K.pieces.length) return 'empty';
    await fonts(); const [, FW, FH] = FMT[K.fmt], k = 1000 / Math.max(FW, FH), c = document.createElement('canvas'); c.width = Math.round(FW * k); c.height = Math.round(FH * k);
    await render(c.getContext('2d'), c.width, c.height, { flat: true });
    const d = c.toDataURL('image/jpeg', .85), sheet = { fmt: K.fmt, ground: K.ground, shadow: K.shadow, pieces: K.pieces.map(packP) }, L = state.minedClips || [];
    const had = FROM && state.savedIds.has(FROM) && L.find(w => w.id === FROM), put = { imageUrl: d, highResUrl: d, ar: c.width / c.height, sheet };
    const n = 1 + Math.max(0, ...L.filter(w => w.sheet).map(w => +(/(\d+)$/.exec(w.title) || [0, 0])[1]));
    const rec = had || Object.assign({ id: 'VAULT-CANVAS-' + Date.now().toString(36), itemType: 'art', title: 'Canvas ' + n, artist: '', isDetail: true, made: 'Canvas' }, put), was = had && Object.assign({}, had);
    if (had) Object.assign(had, put); else state.minedClips = [rec, ...L];
    try { localStorage.setItem('archive_mined_clips_v1', JSON.stringify(state.minedClips)); }
    catch (e) { if (had) Object.assign(had, was); else state.minedClips = L; return 'full'; }
    if (!had) { WORKS = [rec, ...WORKS]; state.savedIds.add(rec.id); }
    FROM = rec.id; dirty = 1; if (typeof updateSavedCounter === 'function') updateSavedCounter(); side(); return rec;
  }
  async function openSheet(w) {   // a saved canvas, back on the sheet to go on with
    const s = w && w.sheet; if (!s || !Array.isArray(s.pieces)) return;
    if (K.pieces.length && FROM !== w.id && !LINK) PB['*last'] = K.pieces.map(packP);
    LINK = false; LIVE = true; BOARD = '*'; EDIT = false; busy = ''; cutTok++; HIST = []; HP = -1;
    if (FMT[s.fmt]) K.fmt = s.fmt; if (okGround(s.ground)) K.ground = s.ground; K.shadow = s.shadow !== false; FROM = w.id;
    BY = null; await lay(s.pieces);
  }
  async function room(a, b) {
    if (!K.pieces.length) { flash(b, 'Add pieces first'); return; }
    try {
      if (a === 'png' || a === 'jpg') { const c = await exportCanvas(a === 'jpg'); download(await toBlob(c, a === 'png' ? 'image/png' : 'image/jpeg', .92), fname(a)); flash(b, 'Saved'); }
      else if (a === 'copy') { await navigator.clipboard.writeText(await credits()); flash(b, 'Copied'); }
      else if (a === 'zip') {
        flash(b, 'Packing…'); const files = []; const enc = new TextEncoder();
        for (let i = 0; i < K.pieces.length; i++) { const p = K.pieces[i], sp = await spr(p); if (!sp) continue; const bl = await toBlob(sp.c, 'image/png');
          files.push({ name: String(i + 1).padStart(2, '0') + ' ' + clean((sp.w.artist ? sp.w.artist + ' - ' : '') + sp.w.title).slice(0, 80) + '.png', data: new Uint8Array(await bl.arrayBuffer()) }); }
        files.push({ name: 'credits.txt', data: enc.encode('Pieces from The Open Artchive' + (boardName() ? ', board: ' + boardName() : '') + '. Every picture is free to use.\n' + (K.pieces.some(p => p.t && ncOf(byId().get(p.id))) ? 'Lines marked “not for sale” are quoted from books still in copyright, or are free for non-commercial use only.\n' : '') + '\n' + await credits() + '\n') });
        download(makeZip(files), fname('zip').replace(/( \(canvas\))?\.zip$/, ' (pieces).zip')); flash(b, 'Saved');
      }
      else if (a === 'pdf') { flash(b, 'Laying out…'); const c = await cutSheet(); const bl = await toBlob(c, 'image/jpeg', .9); await window.pvLoad('studio'); download(await window.pvStudio.pdfOf(new Uint8Array(await bl.arrayBuffer()), 595.28, 841.89, c.width, c.height, 'Cut sheet - The Open Artchive'), fname('pdf').replace('.pdf', ' - cut sheet.pdf')); flash(b, 'Saved'); }
    } catch (e) { flash(b, 'Couldn’t'); console.warn(e); }
  }
  /* A4 sheet: every piece large, a dashed line to cut along, numbered, credits at the foot */
  async function cutSheet() {
    await fonts(); const W = 2480, H = 3508, M = 150, c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d');
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    const n = K.pieces.length, cols = n <= 2 ? 1 : n <= 6 ? 2 : 3, rows = Math.ceil(n / cols), foot = 140 + n * 46;
    const cw = (W - 2 * M) / cols, rh = (H - 2 * M - foot) / rows;
    for (let i = 0; i < n; i++) {
      const sp = await spr(K.pieces[i]); if (!sp) continue; const cx = M + cw * (i % cols) + cw / 2, cy = M + rh * Math.floor(i / cols) + rh / 2;
      const k = Math.min((cw - 70) / sp.c.width, (rh - 90) / sp.c.height), dw = sp.c.width * k, dh = sp.c.height * k, x0 = cx - dw / 2, y0 = cy - dh / 2;
      if (sp.out) {   // cut out already: a line round its own shape, to cut along
        const t = document.createElement('canvas'); t.width = Math.ceil(dw) + 24; t.height = Math.ceil(dh) + 24; const y = t.getContext('2d');
        for (let q = 0; q < 24; q++) y.drawImage(sp.c, 12 + 9 * Math.cos(q * Math.PI / 12), 12 + 9 * Math.sin(q * Math.PI / 12), dw, dh); y.globalCompositeOperation = 'source-in'; y.fillStyle = '#777'; y.fillRect(0, 0, t.width, t.height);
        y.globalCompositeOperation = 'source-over'; const w = document.createElement('canvas'); w.width = t.width; w.height = t.height; const z = w.getContext('2d'); for (let q = 0; q < 24; q++) z.drawImage(sp.c, 12 + 6 * Math.cos(q * Math.PI / 12), 12 + 6 * Math.sin(q * Math.PI / 12), dw, dh); z.globalCompositeOperation = 'source-in'; z.fillStyle = '#fff'; z.fillRect(0, 0, w.width, w.height);
        y.drawImage(w, 0, 0); x.drawImage(t, x0 - 12, y0 - 12); }
      x.drawImage(sp.c, x0, y0, dw, dh);
      x.save(); x.setLineDash([16, 12]); x.lineWidth = 3; x.strokeStyle = 'rgba(0,0,0,.55)';
      if (sp.polys) { x.beginPath(); sp.polys.forEach(p => { p.forEach(([u, v], j) => j ? x.lineTo(x0 + u * dw, y0 + v * dh) : x.moveTo(x0 + u * dw, y0 + v * dh)); x.closePath(); }); x.stroke(); }
      else if (!sp.out) x.strokeRect(x0, y0, dw, dh);
      x.restore(); x.fillStyle = '#161514'; x.font = '500 34px Inter, sans-serif'; x.fillText(String(i + 1), x0 - 10, y0 - 14);
    }
    let y = H - M - foot + 70; x.fillStyle = '#161514'; x.font = '500 26px Inter, sans-serif'; tracked(x, 'CUT SHEET', M, y, 4, 'left'); if (!window.pvMark || window.pvMark()) { x.font = '500 34px "Cormorant Garamond", Georgia, serif'; tracked(x, 'THE OPEN ARTCHIVE', W - M, y, 34 * .3, 'right'); } y += 60;
    x.font = '400 27px Inter, sans-serif'; const lines = (await credits()).split('\n'); lines.forEach(l => { x.fillText(ellipsize(x, l, W - 2 * M), M, y); y += 46; });
    return c;
  }

  // On a phone or tablet the keyboard hints mean nothing: say what the fingers do (simulated iPhone pass, 14 Dec 2026).
  const TOUCH = (() => { try { return matchMedia('(pointer: coarse)').matches && !matchMedia('(pointer: fine)').matches; } catch (e) { return false; } })();
  function build() {
    root = document.createElement('div'); root.className = 'pv-dip pv-studio pv-cut'; root.hidden = true;
    root.innerHTML = `<div class="pv-dx"><div class="pv-dx-in"><div class="pv-dx-pv"><canvas aria-label="The sheet"></canvas><div class="pv-cv-bar" role="toolbar" aria-label="Tools for the sheet"><p class="pv-cv-cap"></p><div class="pv-cv-acts"></div></div><div class="pv-dx-msg" hidden></div></div>
      <div class="pv-dx-side"><div class="pv-st-title">Canvas</div><div class="pv-st-tabs"><span class="pv-st-mode pv-cut-board"></span></div><div class="pv-st-body">
<input type="search" class="pv-cut-q" placeholder="Search art and writing" aria-label="Search the archive for art or writing to add" autocomplete="off" enterkeyhint="search">
        <div class="pv-st-seg pv-cv-kind" role="group" aria-label="What to look for"><button type="button" data-grp="art" data-kind="art">Pictures</button><button type="button" data-grp="words" data-kind="words">Words</button></div>
        <div class="pv-cut-res" role="list"></div>
        <div class="pv-dx-note pv-cut-qn" hidden></div><button type="button" class="pv-dx-quiet pv-cut-qm" data-qmore="1" hidden>Show more</button>
        <button type="button" class="pv-dx-quiet pv-cut-last" data-last="1" hidden>Open your last canvas</button>
        <div class="pv-cut-opts"></div>
                <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-r="png">Download</button></div>
        <details class="pv-st-fold"><summary>More</summary><div class="pv-cv-more"></div><div class="pv-dx-acts"><button type="button" class="pv-dx-quiet" data-r="jpg">JPEG</button><button type="button" class="pv-dx-quiet" data-r="zip">Each piece, .zip</button><button type="button" class="pv-dx-quiet" data-r="pdf">Cut sheet PDF</button><button type="button" class="pv-dx-quiet" data-r="copy">Copy credits</button></div>
        <div class="pv-dx-note">Pieces come with transparent backgrounds and a credits file.</div></details>
        <div class="pv-dx-note pv-cv-use"></div>
      </div></div></div></div><button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
    document.body.appendChild(root);
    cv = root.querySelector('canvas'); cbody = root.querySelector('.pv-st-body'); cmsg = root.querySelector('.pv-dx-msg'); bar = root.querySelector('.pv-cv-bar');
    bar.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b || b.disabled) return; const p = K.pieces[sel];
      if (b.dataset.ink) { if (p) { p.c = p.c === b.dataset.ink ? '' : b.dataset.ink; save(); draw(); side(); } return; }   // the same color again: back to reading on its own
      act(b.dataset.a); });
    bar.addEventListener('input', (e) => { const p = K.pieces[sel], n = e.target.dataset && e.target.dataset.k; if (!n || !p || !p.k) return; p.k = Object.assign({}, p.k, { [n]: +e.target.value }); draw(); });
    bar.addEventListener('change', (e) => { if (e.target.dataset && e.target.dataset.k) save(); });
    root.querySelector('.pv-dip-x').addEventListener('click', close);
    cbody.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.kind) { KIND = b.dataset.kind; QN = 12; QL = null; results(); return; }
      if (b.dataset.add) { add(b.dataset.add, true, false); return; }
      if (b.dataset.cut) { lookAt(b.dataset.cut, b.dataset.cutn); return; }
      if (b.dataset.qmore) { QN += 12; results(); return; }
      if (b.dataset.last) { const L = PB['*last'] || []; if (K.pieces.length > 1) PB['*last'] = K.pieces.map(packP); else delete PB['*last']; lay(L); return; }
      if (b.dataset.r) return room(b.dataset.r, b);
      if (b.dataset.o) { const k = b.dataset.o, v = b.dataset.v; K[k] = v; save(); draw(); side(); return; }
    });
    cbody.querySelector('.pv-cut-res').addEventListener('error', (e) => { const b = e.target.closest && e.target.closest('button'); if (b) b.remove(); }, true);   // a picture that won't load can't come in either
    let qt = 0; const qel = cbody.querySelector('.pv-cut-q');
    qel.addEventListener('input', () => { clearTimeout(qt); qt = setTimeout(() => { Q = qel.value.trim(); QN = 12; QL = null; results(); }, 220); });
    /* typing (27 Dec 2026): on a phone the keyboard covers the page instead of shrinking it, so the search box sat under it.
       While the box has the keyboard the panel is held to the part of the screen still in view (html.pv-typing, index.html). */
    const VV = window.visualViewport, dx = root.querySelector('.pv-dx'), de = document.documentElement; let tt = 0;
    const seen = () => { de.style.setProperty('--vv-top', VV.offsetTop + 'px'); de.style.setProperty('--vv-h', VV.height + 'px'); };
    qel.addEventListener('focus', () => { clearTimeout(tt); if (!VV || !TOUCH || !matchMedia('(max-width: 720px)').matches || de.classList.contains('pv-typing')) return;
      seen(); de.classList.add('pv-typing'); dx.scrollTop = 0; VV.addEventListener('resize', seen); VV.addEventListener('scroll', seen); });
    const typed = () => { if (!de.classList.contains('pv-typing')) return; de.classList.remove('pv-typing'); VV.removeEventListener('resize', seen); VV.removeEventListener('scroll', seen);
      dx.scrollTop += qel.getBoundingClientRect().top - root.querySelector('.pv-dx-pv').getBoundingClientRect().bottom - 12; };   // the results, just under the sheet
    qel.addEventListener('blur', () => { clearTimeout(tt); tt = setTimeout(typed, 160); });   // after the tap that took the focus has landed
    qel.addEventListener('keydown', (e) => { if (e.key === 'Enter' && TOUCH) qel.blur(); });
    cbody.addEventListener('click', (e) => { if (e.target.closest('[data-add], [data-cut]')) qel.blur(); });   // a picked piece: show it on the sheet
    /* a result can be dragged to its place as well as tapped */
    const dropAt = (e) => { const r = cv.getBoundingClientRect(); return [clamp((e.clientX - r.left) / r.width, .02, .98), clamp((e.clientY - r.top) / r.height, .02, .98)]; };
    cbody.addEventListener('dragstart', (e) => { const b = e.target.closest && e.target.closest('.pv-cut-res button'); if (!b) return; DRAGGED = b.dataset.cut ? { id: b.dataset.cut, name: b.dataset.cutn } : { id: b.dataset.add }; e.dataTransfer.effectAllowed = 'copy'; e.dataTransfer.setData('text/plain', b.getAttribute('aria-label') || ''); });
    cbody.addEventListener('dragend', () => { DRAGGED = null; });
    cv.addEventListener('dragover', (e) => { if (DRAGGED) { e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; } });
    cv.addEventListener('drop', (e) => { const d = DRAGGED; if (!d) return; e.preventDefault(); DRAGGED = null; const at = dropAt(e); if (d.name) cutBox(d.id, d.name, at); else add(d.id, true, false, at); });
    cbody.addEventListener('input', (e) => { if (e.target.dataset && e.target.dataset.c === 'ground') { K.ground = e.target.value; draw(); } });   // seen while the color is still being picked
    cbody.addEventListener('change', (e) => { const c = e.target.dataset && e.target.dataset.c; if (c) { K[c] = c === 'ground' ? e.target.value : e.target.checked; save(); draw(); side(); } });


    /* pointers: drag, wheel, pinch */
    const pts = new Map(); let drag = null;
    const at = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * cv.width / r.width, (e.clientY - r.top) * cv.height / r.height]; };
    cv.addEventListener('pointerdown', async (e) => {
      cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, at(e));
      if (pts.size === 2 && drag && drag.i >= 0) { const [a, b2] = [...pts.values()]; drag.pinch = { d: Math.hypot(a[0] - b2[0], a[1] - b2[1]), a: Math.atan2(b2[1] - a[1], b2[0] - a[0]), s: K.pieces[drag.i].s, r: K.pieces[drag.i].r || 0 }; return; }
      const [px, py] = at(e);
      if (EDIT) { drag = null; pick(px, py); return; }
      const h = await handleAt(px, py);
      if (h) { const p = K.pieces[sel], cx = p.x * cv.width, cy = p.y * cv.height; cv.classList.add('pv-cut-drag');
        drag = h === 'wide' ? { i: sel, wide: { sx: px, sy: py, r: (p.r || 0) * Math.PI / 180, we: (await spr(p)).we, x: p.x, y: p.y, side: ((px - cx) * Math.cos((p.r || 0) * Math.PI / 180) + (py - cy) * Math.sin((p.r || 0) * Math.PI / 180)) < 0 ? -1 : 1 } } : h === 'turn' ? { i: sel, turn: { a: Math.atan2(py - cy, px - cx), r: p.r || 0 } } : { i: sel, size: { d: Math.max(1, Math.hypot(px - cx, py - cy)), s: p.s } }; return; }
      const i = await hitAt(px, py); sel = i;
      if (i >= 0) { const p = K.pieces[i]; drag = { i, ox: px / cv.width - p.x, oy: py / cv.height - p.y }; cv.classList.add('pv-cut-drag'); } else drag = null;
      draw(); side();
    });
    cv.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, at(e)); if (!drag || drag.i < 0) return; const p = K.pieces[drag.i]; if (!p) return;
      if (drag.pinch && pts.size >= 2) { const [a, b2] = [...pts.values()]; const d = Math.hypot(a[0] - b2[0], a[1] - b2[1]), an = Math.atan2(b2[1] - a[1], b2[0] - a[0]);
        p.s = clamp(drag.pinch.s * d / drag.pinch.d, .05, MAXS); p.r = drag.pinch.r + (an - drag.pinch.a) * 180 / Math.PI; }
      else if (drag.size) { const [px, py] = at(e); p.s = clamp(drag.size.s * Math.hypot(px - p.x * cv.width, py - p.y * cv.height) / drag.size.d, .05, MAXS); }
      else if (drag.wide) { const [px, py] = at(e), q = drag.wide, em = p.s * Math.min(cv.width, cv.height) / 12, d = ((px - q.sx) * Math.cos(q.r) + (py - q.sy) * Math.sin(q.r)) * q.side;
        p.n = clamp(q.we + d / em, 3, 40); const g = wlay(byId().get(p.id), p.n), off = (g.we - q.we) * em / 2 * q.side; p.x = q.x + off * Math.cos(q.r) / cv.width; p.y = q.y + off * Math.sin(q.r) / cv.height; }   // the other side stays where it is
      else if (drag.turn) { const [px, py] = at(e); let r = drag.turn.r + (Math.atan2(py - p.y * cv.height, px - p.x * cv.width) - drag.turn.a) * 180 / Math.PI; r = ((r + 180) % 360 + 360) % 360 - 180;
        const n = Math.round(r / 45) * 45; p.r = Math.abs(r - n) < 2.5 ? n : r; }   // settles on the straight and the diagonals
      else if (!drag.pinch) { const [px, py] = at(e); p.x = clamp(px / cv.width - drag.ox, -.2, 1.2); p.y = clamp(py / cv.height - drag.oy, -.2, 1.2);
        const near = 6 * cv.width / Math.max(1, cv.getBoundingClientRect().width); guide = { x: Math.abs(p.x - .5) * cv.width < near, y: Math.abs(p.y - .5) * cv.height < near }; if (guide.x) p.x = .5; if (guide.y) p.y = .5; }   // settles on the middle of the sheet
      draw();
    });
    const up = (e) => { pts.delete(e.pointerId); if (!pts.size) { if (drag) { save(); drawBar(); } drag = null; if (guide) { guide = null; draw(); } cv.classList.remove('pv-cut-drag'); } else if (drag) drag.pinch = null; };
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', (e) => { const p = K.pieces[sel]; if (!p) return; e.preventDefault(); p.s = clamp(p.s * Math.exp(-e.deltaY * .0015), .05, MAXS); draw(); clearTimeout(cv._w); cv._w = setTimeout(() => { save(); drawBar(); }, 300); }, { passive: false });
    window.addEventListener('resize', () => draw());

    document.addEventListener('keydown', (e) => {
      if (root.hidden || root.classList.contains('pv-cut-away')) return;
      if (e.target.closest && e.target.closest('input, select')) { if (e.key === 'Enter' && EDIT) act('done'); else if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); e.target.blur(); } return; }
      const p = K.pieces[sel]; let h = true;
      if (e.metaKey || e.ctrlKey) { const k = e.key.toLowerCase(), go = k === 'z' ? (e.shiftKey ? 'redo' : 'undo') : k === 'y' ? 'redo' : k === 'd' && p ? 'copy' : ''; if (go) { e.preventDefault(); e.stopImmediatePropagation(); act(go); } return; }
      if (e.key === 'Escape') { if (EDIT) act('done'); else if (sel >= 0) { sel = -1; draw(); side(); } else close(); }
      else if (p && (e.key === '[' || e.key === ']')) { p.r = (p.r || 0) + (e.key === '[' ? -5 : 5); }
      else if (p && (e.key === '+' || e.key === '=')) p.s = clamp(p.s * 1.08, .05, MAXS);
      else if (p && (e.key === '-' || e.key === '_')) p.s = clamp(p.s / 1.08, .05, MAXS);
      else if (p && e.key.startsWith('Arrow')) { const d = e.shiftKey ? .04 : .01; if (e.key === 'ArrowLeft') p.x -= d; if (e.key === 'ArrowRight') p.x += d; if (e.key === 'ArrowUp') p.y -= d; if (e.key === 'ArrowDown') p.y += d; }
      else if (p && (e.key === 'Delete' || e.key === 'Backspace')) { act('del'); }
      else if (p && e.key === 'f') p.f = !p.f;
      else if (p && e.key === 'x') { act('cut'); return void (e.preventDefault(), e.stopImmediatePropagation()); }
      else if (EDIT && e.key === 'Enter') { act('done'); return void (e.preventDefault(), e.stopImmediatePropagation()); }
      else if (p && e.key === 'k') { act('keep'); return void (e.preventDefault(), e.stopImmediatePropagation()); }
      else h = ['j', 'k', 's', 'd', '/', '?', 'c', 'Delete', 'Backspace', 'Enter', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(e.key) ? 'swallow' : false;
      if (h) { e.preventDefault(); e.stopImmediatePropagation(); if (h === true) { save(); draw(); drawBar(); } }
    }, true);
  }
  /* search (20 Dec 2026, Paul): the wall's own search, in the panel; a tap adds the whole picture */
  let Q = '', QN = 12, QL = null, KIND = 'art', DRAGGED = null;
  function thumb(w) { const u = w.imageUrl || ''; if (/^data:/.test(u)) return u; try { if (typeof smallImageUrl === 'function') { const t = smallImageUrl(u); if (t) return t; } } catch (e) {} return u; }
  function find(q) {
    const pool = []; for (const w of byId().values()) if (KIND === 'words' ? isLit(w) : isArt(w) && !w.isDetail && !BAD.has(w.id)) pool.push(w);
    try { if (typeof runFiveStageArchiveSearch === 'function') return runFiveStageArchiveSearch(pool, q).items; } catch (e) {}
    const t = q.toLowerCase().split(/\s+/).filter(Boolean); return pool.filter(w => { const h = ((w.title || '') + ' ' + (w.artist || '') + ' ' + (w.searchTags || '')).toLowerCase(); return t.every(x => h.includes(x)); });
  }
  /* lines that go with what is on the sheet (data/pairs.json, the same list the open work reads): offered before anything is typed */
  let PAIRS = null, pairsP = null;
  function goesWith() {
    if (!PAIRS) { if (!pairsP) pairsP = fetch('data/pairs.json' + (ver ? '?' + ver : '')).then(r => r.json()).then(j => { PAIRS = j; }).catch(() => { PAIRS = {}; }).then(() => { if (KIND === 'words' && !Q && root && !root.hidden) results(); }); return null; }
    const out = [], on = new Set(K.pieces.map(p => p.id)), lists = K.pieces.filter(p => !p.t).map(p => { const w = byId().get(p.id); return PAIRS[(w && w.detailOf) || p.id] || []; });
    for (let i = 0; i < 12; i++) lists.forEach(L => { if (L[i] && !on.has(L[i]) && !out.includes(L[i])) out.push(L[i]); });
    const near = out.map(id => byId().get(id)).filter(isLit).slice(0, 9);
    return near.length ? near : sameThings(on);
  }
  // about half the pictures have no pairs of their own: lines that name the same things, then the same mood, best known first
  function sameThings(on) {
    const pics = K.pieces.filter(p => !p.t).map(p => { const w = byId().get(p.id) || {}; return (w.detailOf && byId().get(w.detailOf)) || w; }); if (!pics.length) return [];
    const T = (w) => w._things ? [...w._things] : [], have = new Set(pics.flatMap(T)), mood = new Set(pics.map(w => w.emotionShort).filter(Boolean)), L = [];
    for (const w of byId().values()) { if (!isLit(w) || on.has(w.id) || lineOf(w).length > 260) continue; const n = new Set(T(w).filter(t => have.has(t))).size; if (!n && !mood.has(w.emotionShort)) continue; L.push([Math.min(n, 3) * 40 + (mood.has(w.emotionShort) ? 30 : 0) + (w.fame || 0), w]); }
    const who = new Set(); return L.sort((a, b) => b[0] - a[0]).map(x => x[1]).filter(w => !who.has(w.artist) && who.add(w.artist)).slice(0, 9);
  }
  function lineTile(w) {
    const t = window.pvQuote ? window.pvQuote(lineOf(w), 150) : lineOf(w);
    return `<button type="button" role="listitem" class="pv-cv-line" draggable="true" data-add="${esc(w.id)}" aria-label="Add the line from ${esc([w.title, w.artist].filter(Boolean).join(', '))}"><q>${esc(t)}</q><i>${esc([w.artist, w.title].filter(Boolean).join(', '))}</i></button>`;
  }
  /* things already boxed (20 Dec 2026, the object pass): data/boxes.json says where a hat, a skull or a dog sits in a picture,
     so a search for hats hands over the hat itself; a tap cuts it as a saved detail. Only the boxes that passed a check by eye ship. */
  let BOX = null, boxP = null;
  function loadBoxes() {
    if (boxP) return boxP;
    boxP = fetch('data/boxes.json' + (ver ? '?' + ver : '')).then(r => r.json()).then(j => {
      const ix = {}; const put = (k, v) => { (ix[k] || (ix[k] = [])).push(v); };
      for (const id in (j.w || {})) for (const name in j.w[id]) { const b = j.w[id][name], v = [id, name, b.slice(0, 4), b[4] || 0]; put(name, v); const last = name.split(' ').pop(); if (last !== name) put(last, v); }
      for (const k in ix) ix[k].sort((a, b) => b[3] - a[3]); BOX = ix; if (Q && root && !root.hidden) results();
    }).catch(() => { BOX = {}; });
    return boxP;
  }
  function sing(t) { t = t.toLowerCase().trim(); return /ies$/.test(t) ? t.slice(0, -3) + 'y' : /(ches|shes|xes)$/.test(t) ? t.slice(0, -2) : /[^s]s$/.test(t) && t.length > 3 ? t.slice(0, -1) : t; }
  function boxHits(q) {
    if (!BOX) { loadBoxes(); return []; }
    const t = q.toLowerCase().replace(/[^a-z ]/g, ' ').trim().split(/\s+/).filter(Boolean); if (!t.length || t.length > 3) return [];
    const L = BOX[t.map(sing).join(' ')] || BOX[sing(t[t.length - 1])] || []; const seen = new Set(), out = [];
    for (const v of L) { const w = byId().get(v[0]); if (!isArt(w) || BAD.has(v[0]) || seen.has(v[0])) continue; seen.add(v[0]); out.push(v); if (out.length >= 8) break; }
    return out;
  }
  // the piece a tap brings in: the thing with a little room round it
  function boxCrop(b) { const [x0, y0, x1, y1] = b, px = (x1 - x0) * .06, py = (y1 - y0) * .06; return [Math.max(0, x0 - px), Math.max(0, y0 - py), Math.min(1, x1 + px), Math.min(1, y1 + py)]; }
  // Every result shows whole, never cropped to a square, with its title and maker under it (Paul, 21 Dec 2026: "make it easier to see what artwork you are bringing in")
  function tile(w, attr, say, pic) {
    return `<button type="button" role="listitem" draggable="true" ${attr} aria-label="${esc(say)}"><span class="pv-cut-fr">${pic}</span><b>${esc(w.title || 'Untitled')}</b><i>${esc(w.artist || '')}</i></button>`;
  }
  function boxTile(v) {
    const w = byId().get(v[0]), c = boxCrop(v[2]), bw = c[2] - c[0], bh = c[3] - c[1], a = bw * (+w.ar || 1) / bh, f = (n) => (n * 100).toFixed(2) + '%';
    const src = Math.min(bw, bh) < .4 ? w.imageUrl : thumb(w);   // a small part of a small picture is a smear, so those read the larger file
    return tile(w, `data-cut="${esc(v[0])}" data-cutn="${esc(v[1])}"`, `The ${v[1]} from ${[w.title, w.artist].filter(Boolean).join(', ')}`,
      `<span class="pv-cut-cr" style="width:${f(Math.min(1, a))};height:${f(Math.min(1, 1 / a))}"><img src="${esc(src)}" alt="" loading="lazy" decoding="async" draggable="false" style="width:${f(1 / bw)};height:${f(1 / bh)};left:${f(-c[0] / bw)};top:${f(-c[1] / bh)}"></span>`);
  }
  // A detail opens first (Paul, 21 Dec 2026): the thing big, the full artwork small beside it with the spot marked, and either one can come in
  let look = null, lookV = null;
  function lookHide() { if (look) look.hidden = true; lookV = null; }
  function lookAt(id, name) {
    const w = byId().get(id), v = ((BOX || {})[name] || []).find(x => x[0] === id); if (!w || !v) return;
    if (!look) {
      look = document.createElement('div'); look.className = 'pv-cut-look'; look.hidden = true; look.setAttribute('role', 'dialog');
      root.querySelector('.pv-dx').appendChild(look);
      look.addEventListener('click', (e) => { const b = e.target.closest('[data-look]'), V = lookV; if (!b && e.target !== look) return; lookHide();
        if (b && V) { if (b.dataset.look === 'cut') cutBox(V[0], V[1]); else if (b.dataset.look === 'whole') add(V[0], true, false); } });
    }
    lookV = v; const c = boxCrop(v[2]), bw = c[2] - c[0], bh = c[3] - c[1], ar = +w.ar || 1, f = (n) => (n * 100).toFixed(2) + '%';
    const im = `style="width:${f(1 / bw)};height:${f(1 / bh)};left:${f(-c[0] / bw)};top:${f(-c[1] / bh)}"`;
    look.setAttribute('aria-label', `The ${v[1]}, from ${w.title || ''}`);
    look.innerHTML = `<div class="pv-cut-lk"><button type="button" class="pv-cut-lx" data-look="no" aria-label="Close">×</button>
      <button type="button" class="pv-cut-big" data-look="cut" aria-label="Add the ${esc(v[1])}" style="--a:${(bw * ar / bh).toFixed(4)}"><img src="${esc(w.imageUrl)}" alt="" ${im}></button>
      <div class="pv-cut-from"><button type="button" class="pv-cut-sm" data-look="whole" aria-label="Add the whole artwork" style="--a:${ar}"><img src="${esc(thumb(w))}" alt=""><span style="left:${f(c[0])};top:${f(c[1])};width:${f(bw)};height:${f(bh)}"></span></button>
        <div><em>From</em><b>${esc(w.title || 'Untitled')}</b><i>${esc([w.artist, w.dateLabel || w.date].filter(Boolean).join(', '))}</i></div>
        <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-look="cut">Add the ${esc(v[1])}</button><button type="button" data-look="whole">Add the whole artwork</button></div></div></div>`;
    look.hidden = false; try { look.querySelector('.pv-dx-main').focus({ preventScroll: true }); } catch (e) {}
    // the larger file, when there is one, replaces the first picture once it has arrived
    try { const big = window.pvBigSrc && window.pvBigSrc(w, 1); if (big && big !== w.imageUrl) { const n = new Image(); n.onload = () => { if (lookV === v && Math.abs(n.naturalWidth / n.naturalHeight / ar - 1) < .02) look.querySelector('.pv-cut-big img').src = big; }; n.src = big; } } catch (e) {}
  }
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && look && !look.hidden && root && !root.hidden) { e.preventDefault(); e.stopImmediatePropagation(); lookHide(); } }, true);
  async function cutBox(id, name, at) {
    const w = byId().get(id), v = (BOX[name] || []).find(x => x[0] === id); if (!w || !v || !window.pvDetailSave) return;
    const c = boxCrop(v[2]);
    const d = await window.pvDetailSave(w, c, ((c[2] - c[0]) * (+w.ar || 1)) / (c[3] - c[1]));
    if (!d || typeof d !== 'object') { msg(d === 'full' ? 'Your saved details are full. Remove a few and try again.' : 'That picture’s host won’t let the browser cut it.'); return; }
    BY = null; add(d.id, true, false, at);
  }
  function results() {
    const el = cbody.querySelector('.pv-cut-res'), nt = cbody.querySelector('.pv-cut-qn'), mb = cbody.querySelector('.pv-cut-qm');
    cbody.querySelectorAll('[data-kind]').forEach(b => { const on = b.dataset.kind === KIND; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    const hd = (t) => `<div class="pv-cut-gh" role="presentation">${esc(t)}</div>`, none = (t) => { nt.hidden = !t; nt.textContent = t || ''; };
    if (!Q) {
      const L = KIND === 'words' ? goesWith() : []; mb.hidden = true; QL = null;
      const k = L && L.length ? L.map(w => w.id).join() : ''; if (el.dataset.k !== k || !k) { el.dataset.k = k; el.innerHTML = k ? hd(K.pieces.filter(p => !p.t).length > 1 ? 'They go with your pictures' : 'They go with your picture') + L.map(lineTile).join('') : ''; el.scrollTop = 0; }
      none(KIND === 'words' && L && !L.length ? 'Search for a word, a writer or a feeling. With a picture on the sheet, lines that go with it show here.' : ''); return;
    }
    el.dataset.k = '';
    const BH = KIND === 'words' ? [] : boxHits(Q);
    if (!QL) { QL = find(Q);
      // the meaning order, as on the wall: words first, then the same search again once the model has read the query
      const q = Q; try { const S = window.pvSem; if (S && S.embedQuery && Q.length >= 3) Promise.resolve(S.embedQuery(q, true)).then(() => { if (Q === q && !root.hidden) { const L = find(q); if (L.length) { QL = L; results(); } } }).catch(() => {}); } catch (e) {} }
    if (KIND === 'words') { el.innerHTML = QL.slice(0, QN).map(lineTile).join(''); none(QL.length ? '' : 'No lines found for that. Try one plain word.'); mb.hidden = QL.length <= QN; return; }
    const whole = QL.slice(0, Math.max(4, QN - BH.length));
    // two kinds of result, said plainly: the thing cut out of a picture, and the picture itself
    el.innerHTML = (BH.length ? hd('Just the ' + (BH.every(v => v[1] === BH[0][1]) ? BH[0][1] : sing(Q))) + BH.map(boxTile).join('') : '')
      + (whole.length ? (BH.length ? hd('The whole artwork') : '') + whole.map(w => tile(w, `data-add="${esc(w.id)}"`, 'Add ' + [w.title, w.artist].filter(Boolean).join(', '), `<img src="${esc(thumb(w))}" alt="" loading="lazy" decoding="async" draggable="false">`)).join('') : '');
    none(QL.length + BH.length ? '' : 'No pictures found for that. Try one plain word.');
    mb.hidden = QL.length <= Math.max(4, QN - BH.length);
  }

  /* Cut a detail (20 Dec 2026, Paul): the piece's picture opens in Details; what is cut there takes the piece's place */
  async function cutDetail() {
    const i = sel, p = K.pieces[i]; if (!p) return;
    const w0 = byId().get(p.id); if (!w0) return;
    const base = (w0.isDetail && w0.detailOf && byId().get(w0.detailOf)) || w0;
    try { await window.pvLoad('details'); } catch (e) { msg('That tool didn’t load. Check the connection and try again.'); return; }
    if (root.hidden || K.pieces[i] !== p) return;
    const back = () => { root.classList.remove('pv-cut-away'); };
    root.classList.add('pv-cut-away');
    window.pvDetails.open(base, [], { label: 'Use on the canvas', back: 'Back to the canvas', cancel: back,
      use: async (ds) => {
        back(); BY = null; const at = K.pieces.indexOf(p); let n = 0;
        for (const d of ds) { if (!d || !d.id || !(await sprite(d.id, true))) continue;
          if (!n && at >= 0) { p.id = d.id; p.whole = 1; delete p.k; } else K.pieces.push({ id: d.id, x: clamp(p.x + .06 * n, .08, .92), y: clamp(p.y + .06 * n, .08, .92), s: p.s, r: 0, f: 0, whole: 1 });
          n++; }
        sel = n > 1 ? K.pieces.length - 1 : at; dirty = 1; save(); draw(); side();
      } });
  }

  /* ---- Cut it out ----
     The picture's own subject first, from the outlines worked out ahead of time (window.pvCutout.ready), else its biggest figure, else
     it asks for a tap on the thing to keep. What isn't worked out ahead is found by the model in this browser. Then a tap adds or takes away a part, and two sliders move and soften the edge. */
  const say = (t) => { busy = t || ''; drawBar(); };
  const telling = (tok) => (k, n) => { if (tok !== cutTok) return; say(k === 'load' ? `Loading the cutter, ${Math.min(51, Math.round(n / 1e6))} of 51 MB. First time only` : 'Looking for its outline…'); };
  // the artwork behind a piece, and where the piece sits in it
  function rootOf(p) { const w = byId().get(p.id) || {}, r = w.detailOf || w.id, c = w.isDetail && Array.isArray(w.crop) && w.crop.length === 4 ? w.crop.map(Number) : [0, 0, 1, 1]; return { id: r, c }; }
  async function known(p) {   // outlines already worked out, moved into the piece's own frame: [{ c, m, q, box }]
    const { id, c } = rootOf(p), [j] = await Promise.all([window.pvCutout.ready(id), loadBoxes()]); if (!j) return [];
    const inn = (r) => [(r[0] - c[0]) / (c[2] - c[0]), (r[1] - c[1]) / (c[3] - c[1]), (r[2] - c[0]) / (c[2] - c[0]), (r[3] - c[1]) / (c[3] - c[1])];
    return Object.keys(j).map(n => { if (n === '*') return { n, q: j[n].q, c: inn(j[n].c), box: inn(j[n].b), m: 'data:image/webp;base64,' + j[n].m }; const v = ((BOX || {})[n] || []).find(x => x[0] === id); return v && { n, q: j[n].q, c: inn(j[n].c), box: inn(v[2]), m: 'data:image/webp;base64,' + j[n].m }; }).filter(Boolean);
  }
  const area = (b) => Math.max(0, b[2] - b[0]) * Math.max(0, b[3] - b[1]);
  const over = (a, b) => { const i = area([Math.max(a[0], b[0]), Math.max(a[1], b[1]), Math.min(a[2], b[2]), Math.min(a[3], b[3])]); return i / (area(a) + area(b) - i || 1); };
  // the piece keeps its place and size on the sheet when its frame goes from box a to box b of its picture
  function reframe(p, sp, a, b) {
    const [, W, H] = FMT[K.fmt], w = sp.c.width, h = sp.c.height, k = p.s / Math.max((a[2] - a[0]) * w, (a[3] - a[1]) * h), r = (p.r || 0) * Math.PI / 180, short = Math.min(W, H);
    const dx = ((b[0] + b[2] - a[0] - a[2]) / 2) * w * k * short * (p.f ? -1 : 1), dy = ((b[1] + b[3] - a[1] - a[3]) / 2) * h * k * short;
    p.x += (dx * Math.cos(r) - dy * Math.sin(r)) / W; p.y += (dx * Math.sin(r) + dy * Math.cos(r)) / H; p.s = Math.max((b[2] - b[0]) * w, (b[3] - b[1]) * h) * k;
  }
  const ALL = [0, 0, 1, 1];
  async function setMask(p, sp, o, c) {   // o: scores over region c of the piece's picture
    const C = window.pvCutout, bb = C.bounds(o); if (!bb) return false;
    const w = c[2] - c[0], h = c[3] - c[1], b = [clamp(c[0] + bb[0] * w, 0, 1), clamp(c[1] + bb[1] * h, 0, 1), clamp(c[0] + bb[2] * w, 0, 1), clamp(c[1] + bb[3] * h, 0, 1)]; if (b[2] - b[0] < .01 || b[3] - b[1] < .01) return false;
    const was = p.k; reframe(p, sp, was ? was.b : ALL, b);
    p.k = { m: C.pack(o), c: c.map(v => +v.toFixed(4)), b: b.map(v => +v.toFixed(4)), e: was ? was.e : 1, f: was ? was.f : 1 }; return true;
  }
  const WHO = /\b(wom[ae]n|m[ae]n|girl|boy|child|baby|figure|person|couple|nude|angel|saint|king|queen|soldier|dancer|cat|dog|horse|bird|lion|tiger)$/;   // who a picture is of, before what they wear
  async function cutOut() {
    const p = K.pieces[sel]; if (!p || p.t || busy) return; const tok = ++cutTok;
    if (p.k) { EDIT = true; drawBar(); draw(); return; }
    say('Looking for its outline…');
    try {
      await window.pvLoad('cutout'); const C = window.pvCutout, sp = await sprite(p.id, p.whole); if (!sp) throw new Error('picture');
      const { c } = rootOf(p), whole = area(c) > .98, L = await known(p); let o, r;
      // a detail is cut to the thing it was cut for; a whole picture to its biggest thing that is not the picture itself
      const fit = L.filter(k => k.q >= .75).map(k => ({ k, v: whole ? (k.n === '*' ? 9 : WHO.test(k.n) && area(k.box) < .85 ? area(k.box) : 0) : k.n === '*' ? 0 : over(k.box, [.05, .05, .95, .95]) })).filter(x => x.v > (whole ? .08 : .55)).sort((a, b) => b.v - a.v)[0];
      if (fit) { o = C.tidy((await C.open(fit.k.m)).slice()); r = fit.k.c; }
      else {
        let box = whole ? null : [.05, .05, .95, .95], best = .08;
        if (whole && BOX) { const id = rootOf(p).id; for (const n in BOX) if (WHO.test(n)) for (const v of BOX[n]) if (v[0] === id && area(v[2]) > best && area(v[2]) < .85) { best = area(v[2]); box = v[2]; } }
        if (!box) { if (tok !== cutTok || !K.pieces.includes(p)) return; sel = K.pieces.indexOf(p); EDIT = true; busy = ''; drawBar(); draw(); return; }   // no clear subject: ask for a tap
        const m = await C.live(sp.c, p.id + (p.whole ? 'w' : ''), ALL, { box }, telling(tok)); o = C.tidy(m.m); r = ALL;
      }
      if (tok !== cutTok || !K.pieces.includes(p)) return;
      if (!(await setMask(p, sp, o, r))) throw new Error('nothing');
      sel = K.pieces.indexOf(p); EDIT = true; busy = ''; save(); drawBar(); draw(); side();
    } catch (e) { console.warn(e); if (tok === cutTok) { busy = ''; drawBar(); note('No clean outline in this one. Crop lets you draw round it by hand.'); } }
  }
  let nT = 0; function note(t) { msg(t); clearTimeout(nT); nT = setTimeout(() => { if (cmsg.textContent === t) msg(''); }, 5000); }
  async function pick(px, py) {   // a tap while cutting: keep a part, or drop one
    const p = K.pieces[sel]; if (!p || p.t || busy) return; const tok = ++cutTok, C = window.pvCutout, sp = await sprite(p.id, p.whole), now = await spr(p); if (!sp || !now) return;
    const W = cv.width, H = cv.height, [dw, dh] = dims(p, now, Math.min(W, H)), a = -(p.r || 0) * Math.PI / 180, dx = px - p.x * W, dy = py - p.y * H, rx = (dx * Math.cos(a) - dy * Math.sin(a)) * (p.f ? -1 : 1), ry = dx * Math.sin(a) + dy * Math.cos(a), b = p.k ? p.k.b : ALL;
    const u = b[0] + (rx / dw + .5) * (b[2] - b[0]), v = b[1] + (ry / dh + .5) * (b[3] - b[1]); if (u < 0 || v < 0 || u > 1 || v > 1) { act('done'); return; }   // a tap outside the picture finishes
    say('Looking for its outline…');
    try {
      const have = p.k && await C.open(p.k.m), c = p.k && p.k.c, on = (o, r) => { const x = (u - r[0]) / (r[2] - r[0]), y = (v - r[1]) / (r[3] - r[1]); return x >= 0 && y >= 0 && x <= 1 && y <= 1 && C.at(o, x, y) > 0; }, less = !!have && on(have, c);
      let o = null, r = ALL; const L = (await known(p)).filter(k => k.n !== '*' && k.q >= .8 && area(k.box) < .85 && u > k.box[0] && u < k.box[2] && v > k.box[1] && v < k.box[3]).sort((x, y) => area(x.box) - area(y.box));
      if (!less) for (const k of L) { const t = C.tidy((await C.open(k.m)).slice()); if (on(t, k.c)) { o = t; r = k.c; break; } }
      if (!o) { const m = await C.live(sp.c, p.id + (p.whole ? 'w' : ''), ALL, { pt: [u, v] }, telling(tok)); o = m.m; }
      if (tok !== cutTok || !K.pieces.includes(p)) return;
      const j = have ? C.join(have, c, o, r, less) : { o: C.tidy(o), c: r }; if (!j || !(await setMask(p, sp, j.o, j.c))) note(have ? 'That would leave nothing.' : 'Couldn’t find a part there. Try another spot.');
      busy = ''; save(); drawBar(); draw();
    } catch (e) { console.warn(e); if (tok === cutTok) { busy = ''; drawBar(); note('Couldn’t find a part there. Try another spot.'); } }
  }

  async function act(a) {
    if (a === 'cut') return cutOut();
    if (a === 'done') { EDIT = false; cutTok++; busy = ''; drawBar(); draw(); return; }
    if (a === 'uncut') { const p = K.pieces[sel], sp = p && p.k && await sprite(p.id, p.whole); if (sp) { reframe(p, sp, p.k.b, ALL); delete p.k; } EDIT = false; cutTok++; busy = ''; save(); draw(); side(); return; }
    if (a === 'undo' || a === 'redo') return step(a === 'undo' ? -1 : 1);
    if (a === 'clear') { if (BOARD === '*') PB['*last'] = K.pieces.map(packP); K.pieces = []; sel = -1; FROM = ''; save(); draw(); side(); return; }
    if (a === 'lay') {   // each press is another way
      if (K.pieces.some(q => q.t)) { const ks = Object.keys(PLACES).filter(k => k !== 'over' || K.pieces.filter(q => !q.t).length === 1); K.place = ks[(ks.indexOf(K.place) + 1) % ks.length]; }
      else { const ks = Object.keys(LAYOUTS); K.layout = K.arranged ? ks[(ks.indexOf(K.layout) + 1) % ks.length] : K.layout; K.arranged = 1; }
      sel = -1; await relayAll(K.place); save(); draw(); side(); return;
    }
    const p = K.pieces[sel]; if (!p) return;
    if (a === 'flip' || a === 'align') p.f = !p.f;
    else if (a === 'front') { K.pieces.splice(sel, 1); K.pieces.push(p); sel = K.pieces.length - 1; }
    else if (a === 'copy') { K.pieces.splice(sel + 1, 0, Object.assign({}, p, { x: clamp(p.x + .05, 0, 1), y: clamp(p.y + .05, 0, 1) })); sel++; }
    else if (a === 'del') { K.pieces.splice(sel, 1); sel = -1; }
    else if (a === 'detail') return p.t ? null : cutDetail();
    else if (a === 'keep') keep(p.id);
    save(); draw(); side();
  }

  // a cut that came in a link: only what a cut is made of, and only a picture address
  function okCut(k) { const four = (a) => Array.isArray(a) && a.length === 4 && a.every(v => isFinite(v)); return k && /^data:image\/(webp|png);base64,[\w+/=]+$/.test(k.m || '') && k.m.length < 60000 && four(k.c) && four(k.b) ? { m: k.m, c: k.c, b: k.b, e: +k.e || 0, f: +k.f || 0 } : undefined; }
  // small copies of the outlines, for a link
  async function forLink() { const out = []; for (const p of K.pieces) out.push(p.k && window.pvCutout ? Object.assign({}, p.k, { m: window.pvCutout.pack(await window.pvCutout.open(p.k.m), 96) }) : undefined); return out; }
  // opt (20 Dec 2026, the Studio room): a collage from a Studio link, { k: its settings, pieces: [{ id, x, y, s, r, f, w }] }.
  // It opens on All saved and is not kept over the visitor's own layout (LINK) unless they open a board of their own again.
  async function lay(L) { msg('Opening it…'); const ok = []; let gone = 0; for (const p of L) { if (!byId().get(p.id)) continue; if (!(await spr(p))) gone++; ok.push(Object.assign({}, p)); } K.pieces = ok; sel = -1; msg(''); save(); draw(); side(); if (gone) note(gone > 1 ? gone + ' pictures didn’t load. They are still on the sheet; open it again later.' : 'One picture didn’t load. It is still on the sheet; open it again later.'); }   // a picture that didn't load keeps its place, or saving again would lose it
  async function open(name, opt, carry) {
    if (!root) build(); loadBoxes();
    let b = name || '*';
    try { if (b !== 'ALL' && b !== '*' && !(state.stacks && state.stacks[b])) b = 'ALL'; } catch (e) { b = 'ALL'; }
    LINK = !!(opt && Array.isArray(opt.pieces));
    if (LINK) { b = '*'; if (opt.k && typeof opt.k === 'object') Object.keys(opt.k).forEach(n => { if (n in K && !['pieces', 'themes', 'saved'].includes(n)) K[n] = opt.k[n]; });
      if (!FMT[K.fmt]) K.fmt = '45'; if (!okGround(K.ground)) K.ground = 'paper'; if (!LAYOUTS[K.layout]) K.layout = 'hero'; }
    if (b !== '*' || LINK || !LIVE) FROM = '';
    if (b === '*' && !LINK && !LIVE) { LIVE = true; if ((PB['*'] || []).length) PB['*last'] = PB['*']; PB['*'] = []; }
    BOARD = b; K.pieces = LINK ? opt.pieces.filter(p => p && typeof p.id === 'string').slice(0, 40).map(p => ({ id: p.id, x: +p.x || .5, y: +p.y || .5, s: +p.s || .4, r: +p.r || 0, f: p.f ? 1 : 0, whole: p.w ? 1 : 0, t: p.t ? 1 : 0, n: +p.n || 0, c: /^#[0-9a-f]{6}$/i.test(p.c || '') ? p.c : '', k: okCut(p.k) })) : (PB[b] || []).map(p => Object.assign({}, p)); sel = -1; EDIT = false; busy = ''; cutTok++; dirty = 0; HIST = []; HP = -1;
    Q = ''; QL = null; KIND = 'art'; { const qe = root.querySelector('.pv-cut-q'); if (qe) qe.value = ''; results(); }
    root.hidden = false; document.documentElement.style.overflow = 'hidden';
    root.querySelector('.pv-cut-board').textContent = boardName();
    if (K.pieces.length || b !== '*' || carry) msg('Laying it out…'); else msg(''); draw();
    await Promise.resolve(window.__pvRestP); if (K.pieces.some(p => !p.whole)) await loadCuts();   // only an old link can carry a ready-cut piece
    try { if (typeof ensureDetail === 'function') ensureDetail(); } catch (e) {}
    BY = null; msg(''); side();
    const ok = []; for (const p of K.pieces) { if (byId().get(p.id)) { await spr(p); ok.push(p); } }
    K.pieces = ok; mark();
    if (b === '*') { draw(); side(); if (carry && !LINK && !K.pieces.some(p => { const w = byId().get(p.id); return p.id === carry || (w && w.detailOf === carry); })) await add(carry, true, false); return; }
    if (!K.pieces.length) {   /* a first visit lays the board's own works out */
      const ids = boardIds();
      for (const id of ids) { if (K.pieces.length >= 9) break; if (await sprite(id, true)) K.pieces.push({ id, whole: 1, f: 0, r: 0 }); }
      if (K.pieces.length) { await relayAll(); HIST = []; HP = -1; save(); }
      draw(); side();   // 19 Dec 2026 (Paul: "why are there random things precut out?"): an empty board stays empty, ready-cut pieces come only when asked for
    } else { draw(); side(); }
  }
  function close() {
    if (!root || root.hidden) return; lookHide(); root.hidden = true; root.classList.remove('pv-cut-away'); document.documentElement.style.overflow = ''; sel = -1;
    if (dirty) { dirty = 0; try { if (state.onlySaved) filterWorks(true); } catch (e) {} }
  }
  window.pvCut = { done: () => { LIVE = false; }, open, close, add, keep: keepSheet, openSheet, state: () => K, board: () => BOARD, sprite, forLink };
  // #cut arrivals open the Studio room on Collage (20 Dec 2026): pvDoors routes them to js/room.js
})();
