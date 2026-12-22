// Loaded on demand by window.pvLoad (pvDoors in index.html). Its icon, tips and routing live in pvDoors.
/* Board canvas (12 Dec 2026, Paul: collage making belongs to the boards). Every board has a canvas: whole works from the board,
   the visitor's own cut details, and pictures found with the panel's search; any piece can be cut down in Details (20 Dec 2026: the ready-cut deal is gone). Pieces are kept per board in pvCanvas. */
(function () {
  let optOpen = false;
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
  const GROUNDS = { paper: ['Paper', '#f1ece3'], white: ['White', '#ffffff'], dark: ['Dark', '#0b0b0c'], hero: ['From the work', null] };
  const LAYOUTS = { hero: ['Hero', 'one big, the rest around'], specimen: ['Specimen', 'a plain grid'], strip: ['Strip', 'in a line'], scatter: ['Scatter', 'loose and tilted'] };
  let K = { fmt: '45', ground: 'paper', layout: 'hero', shadow: true, pieces: [] };
  try { Object.assign(K, JSON.parse(localStorage.getItem('pvCut') || '{}')); } catch (e) {}
  if (!FMT[K.fmt]) K.fmt = '45'; if (!GROUNDS[K.ground]) K.ground = 'paper'; if (!LAYOUTS[K.layout]) K.layout = 'hero';
  K.pieces = []; ['themes', 'saved', 'count', 'pal'].forEach(k => delete K[k]);   // the ready-cut deal is gone (20 Dec 2026)
  let BOARD = 'ALL', dirty = 0, PB = {};
  try { PB = JSON.parse(localStorage.getItem('pvCanvas') || '{}') || {}; } catch (e) { PB = {}; }
  // pieces from the old ready-cut deal go, wherever they were left (Paul, 21 Dec 2026: "a bunch of stuff already cut out that's unrelated")
  Object.keys(PB).forEach(k => { PB[k] = (Array.isArray(PB[k]) ? PB[k] : []).filter(p => p && p.whole); });
  // '*' is the loose sheet, any other key is a board's own ('ALL' is All saved). A visit to the Studio starts a clean loose sheet;
  // the one before it is kept under '*last' and offered by name. LIVE: this visit's sheet is under way.
  let LIVE = false;
  const packP = (p) => ({ id: p.id, x: +(+p.x).toFixed(4), y: +(+p.y).toFixed(4), s: +(+p.s).toFixed(4), r: +(p.r || 0).toFixed(2), f: p.f ? 1 : 0, lock: p.lock ? 1 : 0, whole: p.whole ? 1 : 0 });
  let LINK = false;   // a collage opened from a Studio link is not saved over the visitor's own
  const save = () => { if (LINK) return; try {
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
  const spr = (p) => sprite(p.id, p.whole);
  function sprite(id, whole) {
    const key = id + (whole ? '|w' : '');
    if (SPR.has(key)) return SPR.get(key);
    const pr = (async () => {
      const w = byId().get(id); if (!isArt(w)) return null;
      const src = w.imageUrl; let img = null;
      for (const s of /^data:/.test(src) ? [src] : [src, src + (src.includes('?') ? '&' : '?') + 'pvcut=1']) {
        try { const i = await loadImg(s, 15000); if (readable(i)) { img = i; break; } } catch (e) {}
      }
      if (!img) { BAD.add(id); return null; }
      const cut = !whole && CUTS && CUTS[id]; const b = cut ? cut.b : [0, 0, 1000, 1000];
      const iw = img.naturalWidth, ih = img.naturalHeight;
      const sx = b[0] / 1000 * iw, sy = b[1] / 1000 * ih, sw = Math.max(1, (b[2] - b[0]) / 1000 * iw), sh = Math.max(1, (b[3] - b[1]) / 1000 * ih);
      const k = Math.min(1, 1600 / Math.max(sw, sh)); const cw = Math.max(1, Math.round(sw * k)), ch = Math.max(1, Math.round(sh * k));
      const c = document.createElement('canvas'); c.width = cw; c.height = ch; const x = c.getContext('2d');
      let polys = cut && cut.p && cut.p.length ? cut.p.map(p => { const o = []; for (let i = 0; i + 1 < p.length; i += 2) o.push([(p[i] / 1000 * iw - sx) / sw, (p[i + 1] / 1000 * ih - sy) / sh]); return o; }) : null;
      if (!polys && Array.isArray(w.shape) && w.shape.length > 2) polys = [w.shape.map(q => [+q[0], +q[1]])];   /* a detail cut with lasso, dots or wand */
      if (polys) { x.beginPath(); polys.forEach(p => { p.forEach(([u, v], i) => i ? x.lineTo(u * cw, v * ch) : x.moveTo(u * cw, v * ch)); x.closePath(); }); x.clip('evenodd'); }
      x.drawImage(img, sx, sy, sw, sh, 0, 0, cw, ch);
      const hk = 128 / Math.max(cw, ch), hw = Math.max(1, Math.round(cw * hk)), hh = Math.max(1, Math.round(ch * hk));
      const hc = document.createElement('canvas'); hc.width = hw; hc.height = hh; const hx = hc.getContext('2d'); hx.drawImage(c, 0, 0, hw, hh);
      let hit = null; try { hit = { w: hw, h: hh, d: hx.getImageData(0, 0, hw, hh).data }; } catch (e) {}
      return { c, ar: cw / ch, hit, polys, w, cut: !!cut, col: (cut && cut.c) || (w.palette && w.palette[0]) || '#777777' };
    })();
    SPR.set(key, pr); return pr;
  }

  /* the board */
  const boardName = () => BOARD === '*' ? '' : BOARD === 'ALL' ? 'All saved' : BOARD;
  function boardIds() { try { const L = BOARD === 'ALL' || BOARD === '*' ? [...(state.savedIds || [])] : ((state.stacks && state.stacks[BOARD]) || []); return L.filter(id => isArt(byId().get(id))); } catch (e) { return []; } }
  const inBoard = (id) => boardIds().includes(id);
  function keep(id) {   /* puts a dealt or searched piece on the board itself, at its end */
    try { state.savedIds.add(id); if (BOARD !== 'ALL' && BOARD !== '*') { const L = state.stacks[BOARD] || (state.stacks[BOARD] = []); if (!L.includes(id)) L.push(id); persistStacks(); } updateSavedCounter(); dirty = 1; } catch (e) { console.warn(e); }
  }

  const colOf = (id) => (CUTS && CUTS[id] && CUTS[id].c) || ((byId().get(id) || {}).palette || [])[0] || '#777777';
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
  function relayAll() { const [, W, H] = FMT[K.fmt]; const S = slots(K.pieces.length, K.layout, W, H); K.pieces.forEach((p, i) => Object.assign(p, S[i])); }

  const KNOB = 30;   // how far above the box the turn knob sits, in CSS px
  /* drawing */
  async function render(x, W, H, opt) {
    const short = Math.min(W, H);
    let g = GROUNDS[K.ground][1];
    if (!g) { const p0 = K.pieces[0]; g = p0 ? shade(colOf(p0.id)) : '#f1ece3'; }
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    const dark = lum(g) < .45, fg = dark ? '#eceae4' : '#161514';
    for (let i = 0; i < K.pieces.length; i++) {
      const p = K.pieces[i]; const sp = await spr(p); if (!sp) continue;
      const L = p.s * short, dw = sp.ar >= 1 ? L : L * sp.ar, dh = sp.ar >= 1 ? L / sp.ar : L;
      x.save(); x.translate(p.x * W, p.y * H); x.rotate((p.r || 0) * Math.PI / 180); if (p.f) x.scale(-1, 1);
      if (K.shadow) { x.shadowColor = dark ? 'rgba(0,0,0,.55)' : 'rgba(0,0,0,.26)'; x.shadowBlur = short * .012; x.shadowOffsetY = short * .006; }
      x.drawImage(sp.c, -dw / 2, -dh / 2, dw, dh); x.restore();
      if (opt && opt.sel === i) {
        x.save(); x.translate(p.x * W, p.y * H); x.rotate((p.r || 0) * Math.PI / 180); x.setLineDash([6 * (opt.dpr || 1), 5 * (opt.dpr || 1)]); x.lineWidth = 1.2 * (opt.dpr || 1); x.strokeStyle = dark ? 'rgba(236,234,228,.8)' : 'rgba(22,21,20,.7)';
        x.strokeRect(-dw / 2 - 4, -dh / 2 - 4, dw + 8, dh + 8);
        /* handles: a square on each corner sizes the piece, the knob above it turns it */
        const d = opt.dpr || 1, hw = dw / 2 + 4, hh = dh / 2 + 4, q = 5 * d; x.setLineDash([]); x.fillStyle = dark ? '#161514' : '#fff'; x.strokeStyle = dark ? '#eceae4' : '#161514'; x.lineWidth = 1.4 * d;
        [[-hw, -hh], [hw, -hh], [hw, hh], [-hw, hh]].forEach(([cx, cy]) => { x.fillRect(cx - q, cy - q, 2 * q, 2 * q); x.strokeRect(cx - q, cy - q, 2 * q, 2 * q); });
        x.beginPath(); x.moveTo(0, -hh); x.lineTo(0, -hh - KNOB * d + q); x.stroke(); x.beginPath(); x.arc(0, -hh - KNOB * d, q * 1.2, 0, Math.PI * 2); x.fill(); x.stroke();
        x.restore();
      }
    }
    if (opt && opt.mark && (!window.pvMark || window.pvMark())) { x.save(); x.fillStyle = fg; x.globalAlpha = .5; x.font = '500 ' + Math.round(short * .015) + 'px "Cormorant Garamond", Georgia, serif'; x.textBaseline = 'alphabetic'; tracked(x, 'THE OPEN ARTCHIVE', W - short * .03, H - short * .028, short * .0045, 'right'); x.restore(); }
  }
  function lum(h) { const c = hexRgb(h) || [0, 0, 0]; return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255; }
  function shade(h) { const c = hexRgb(h) || [120, 120, 120]; const l = lum(h); const k = l > .6 ? .82 : l < .18 ? 1.6 : 1; const m = c.map(v => clamp(Math.round(v * k * .9 + 128 * .1), 0, 255)); return '#' + m.map(v => v.toString(16).padStart(2, '0')).join(''); }

  let root, cv, cbody, cmsg, sel = -1, drawing = 0, again = 0;
  const msg = (t) => { cmsg.textContent = t || ''; cmsg.hidden = !t; cmsg.classList.toggle('pv-cut-empty', !!t && t === EMPTY() && !['dark', 'hero'].includes(K.ground)); };
  async function draw() {
    if (!root || root.hidden) return; if (drawing) { again = 1; return; } drawing = 1;
    try {
      const [, FW, FH] = FMT[K.fmt]; cv.style.setProperty('--ar', FW / FH);
      const r = cv.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
      const W = Math.max(50, Math.round(r.width * dpr)), H = Math.max(50, Math.round(W * FH / FW));
      if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
      await render(cv.getContext('2d'), W, H, { sel, dpr });
    } finally { drawing = 0; }
    if (again) { again = 0; draw(); }
  }

  /* hit test: top piece first, by its alpha */
  async function hitAt(px, py) {
    const W = cv.width, H = cv.height, short = Math.min(W, H);
    for (let i = K.pieces.length - 1; i >= 0; i--) {
      const p = K.pieces[i]; const sp = await spr(p); if (!sp) continue;
      const L = p.s * short, dw = sp.ar >= 1 ? L : L * sp.ar, dh = sp.ar >= 1 ? L / sp.ar : L;
      let dx = px - p.x * W, dy = py - p.y * H; const a = -(p.r || 0) * Math.PI / 180; const rx = dx * Math.cos(a) - dy * Math.sin(a), ry = dx * Math.sin(a) + dy * Math.cos(a);
      let u = rx / dw + .5, v = ry / dh + .5; if (p.f) u = 1 - u; if (u < 0 || u > 1 || v < 0 || v > 1) continue;
      if (!sp.hit) return i; const hx = Math.min(sp.hit.w - 1, Math.floor(u * sp.hit.w)), hy = Math.min(sp.hit.h - 1, Math.floor(v * sp.hit.h));
      if (sp.hit.d[(hy * sp.hit.w + hx) * 4 + 3] > 40) return i;
    }
    return -1;
  }

  /* is the pointer on a handle of the selected piece? 'size' for a corner, 'turn' for the knob */
  async function handleAt(px, py) {
    const p = K.pieces[sel]; if (!p) return null; const sp = await spr(p); if (!sp) return null;
    const W = cv.width, H = cv.height, short = Math.min(W, H), d = W / Math.max(1, cv.getBoundingClientRect().width);
    const L = p.s * short, hw = (sp.ar >= 1 ? L : L * sp.ar) / 2 + 4, hh = (sp.ar >= 1 ? L / sp.ar : L) / 2 + 4;
    const dx = px - p.x * W, dy = py - p.y * H, a = -(p.r || 0) * Math.PI / 180, rx = dx * Math.cos(a) - dy * Math.sin(a), ry = dx * Math.sin(a) + dy * Math.cos(a);
    const reach = (TOUCH ? 22 : 12) * d;
    if (Math.hypot(rx, ry + hh + KNOB * d) <= reach) return 'turn';
    if (Math.abs(Math.abs(rx) - hw) <= reach && Math.abs(Math.abs(ry) - hh) <= reach) return 'size';
    return null;
  }

  /* side panel */
  const EMPTY = () => matchMedia('(max-width: 720px)').matches ? 'Search below, or tap Saved, to add a picture.' : 'Tap a picture in the row below, or search, to add it.';
  function side() {
    if (!root || root.hidden) return;
    if (!K.pieces.length && cmsg.hidden) msg(EMPTY()); else if (K.pieces.length && cmsg.textContent === EMPTY()) msg('');
    const last = cbody.querySelector('.pv-cut-last'); last.hidden = BOARD !== '*' || LINK || !(PB['*last'] || []).length || K.pieces.length > 1;
    root.querySelector('.pv-cut-board').textContent = boardName();
    const g = (key, map) => Object.entries(map).map(([k, v]) => `<button type="button" class="${String(K[key]) === String(k) ? 'on' : ''}" data-o="${key}" data-v="${k}">${esc(Array.isArray(v) ? v[0] : v)}${Array.isArray(v) && typeof v[1] === 'string' && key === 'layout' ? `<span>${esc(v[1])}</span>` : ''}</button>`).join('');
    cbody.querySelector('.pv-cut-opts').innerHTML =
      (K.pieces.length > 1 ? `<button type="button" class="pv-cut-spin" data-re="1" data-tip="Lays the pieces out for you. Again for another way.">Rearrange</button><button type="button" class="pv-dx-quiet" data-clear="1">Clear the sheet</button>` : '') +
      `<details class="pv-st-fold" data-cfold${optOpen ? ' open' : ''}><summary>More settings</summary><div class="pv-dx-h">Format</div><div class="pv-dx-g" style="grid-template-columns:repeat(4,1fr)">${g('fmt', FMT)}</div>` +
      `<div class="pv-dx-h">Ground</div><div class="pv-dx-g">${g('ground', GROUNDS)}</div>` +
      `<div class="pv-cut-tg"><label><input type="checkbox" data-c="shadow"${K.shadow ? ' checked' : ''}> Shadow</label></div>${window.pvMarkHtml ? window.pvMarkHtml() : ''}</details>`;
    const any = K.pieces.length > 0; cbody.querySelector('.pv-cut-tip').hidden = K.pieces.length !== 1;   // how to handle a piece: said once, with the first one
     cbody.classList.toggle('pv-cut-none', !any);   // an empty sheet has nothing to drag or save
    const pc = cbody.querySelector('.pv-cut-piece'); const p = K.pieces[sel];
    if (p) {
      const w = byId().get(p.id) || {};
      pc.hidden = false;
      const A = [['flip', 'Flip'], ['front', 'Forward'], ['back', 'Back']];   // size and turn are the handles on the piece (19 Dec 2026)
      A.push(['detail', 'Cut a detail']);   // 20 Dec 2026 (Paul): any piece can be cut down with Box, Draw or Wand
      if (!inBoard(p.id)) A.push(['keep', 'Save it']);
      A.push(['del', 'Remove']);
      pc.innerHTML = `<b>${esc(w.title || '')}</b><span>${esc([w.artist, w.date || w.year].filter(Boolean).join(', '))}</span><div class="pv-dx-g">` +
        A.map(([a, t]) => `<button type="button" data-a="${a}">${t}</button>`).join('') + '</div>';
    } else pc.hidden = true;
  }

  async function add(id, whole, toBoard) {
    if (!(await sprite(id, whole))) { msg('That picture’s host won’t let the browser cut it.'); return; }
    if (toBoard && !inBoard(id)) keep(id);
    const one = !K.pieces.length; K.pieces.push({ id, x: one ? .5 : rnd(.35, .65), y: one ? .5 : rnd(.35, .65), s: one ? .72 : .42, r: 0, f: 0, whole: whole ? 1 : 0 }); sel = K.pieces.length - 1; save(); draw(); side();
  }

  /* the Cut room */
  async function credits() { return K.pieces.map((p, i) => { const w = byId().get(p.id); if (!w) return ''; const l = window.pvCreditLine ? window.pvCreditLine(w) : [w.title, w.artist, w.date, w.museum].filter(Boolean).join(', '); return (i + 1) + '. ' + l; }).filter(Boolean).join('\n'); }
  function fname(ext) { const n = clean(boardName()).slice(0, 40); return (n ? n + ' board (collage).' : 'Collage (collage).').replace('Collage (collage)', 'Collage') + ext; }   // 19 Dec 2026 (Paul): a file is named like the work's label, Title, Maker, Date, then what it is; nothing of ours
  async function exportCanvas() { await fonts(); const [, W, H] = FMT[K.fmt]; const c = document.createElement('canvas'); c.width = W; c.height = H; await render(c.getContext('2d'), W, H, { mark: 1 }); return c; }
  async function room(a, b) {
    if (!K.pieces.length) { flash(b, 'Add pieces first'); return; }
    try {
      if (a === 'png' || a === 'jpg') { const c = await exportCanvas(); download(await toBlob(c, a === 'png' ? 'image/png' : 'image/jpeg', .92), fname(a)); flash(b, 'Saved'); }
      else if (a === 'copy') { await navigator.clipboard.writeText(await credits()); flash(b, 'Copied'); }
      else if (a === 'zip') {
        flash(b, 'Packing…'); const files = []; const enc = new TextEncoder();
        for (let i = 0; i < K.pieces.length; i++) { const p = K.pieces[i], sp = await spr(p); if (!sp) continue; const bl = await toBlob(sp.c, 'image/png');
          files.push({ name: String(i + 1).padStart(2, '0') + ' ' + clean((sp.w.artist ? sp.w.artist + ' - ' : '') + sp.w.title).slice(0, 80) + '.png', data: new Uint8Array(await bl.arrayBuffer()) }); }
        files.push({ name: 'credits.txt', data: enc.encode('Pieces from The Open Artchive' + (boardName() ? ', board: ' + boardName() : '') + '. Every picture is free to use.\n\n' + await credits() + '\n') });
        download(makeZip(files), fname('zip').replace(/( \(collage\))?\.zip$/, ' (pieces).zip')); flash(b, 'Saved');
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
      x.drawImage(sp.c, x0, y0, dw, dh);
      x.save(); x.setLineDash([16, 12]); x.lineWidth = 3; x.strokeStyle = 'rgba(0,0,0,.55)';
      if (sp.polys) { x.beginPath(); sp.polys.forEach(p => { p.forEach(([u, v], j) => j ? x.lineTo(x0 + u * dw, y0 + v * dh) : x.moveTo(x0 + u * dw, y0 + v * dh)); x.closePath(); }); x.stroke(); }
      else x.strokeRect(x0, y0, dw, dh);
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
    root.innerHTML = `<div class="pv-dx"><div class="pv-dx-in"><div class="pv-dx-pv"><canvas aria-label="Board canvas"></canvas><div class="pv-dx-msg" hidden></div></div>
      <div class="pv-dx-side"><div class="pv-st-title">Collage</div><div class="pv-st-tabs"><span class="pv-st-mode pv-cut-board"></span></div><div class="pv-st-body">
<input type="search" class="pv-cut-q" placeholder="Search to add: hats, hands, gold" aria-label="Search the archive for pictures to add" autocomplete="off" enterkeyhint="search">
        <div class="pv-cut-res" role="list"></div>
        <button type="button" class="pv-dx-quiet pv-cut-last" data-last="1" hidden>Open your last collage</button>
        <div class="pv-dx-note pv-cut-qn" hidden></div><button type="button" class="pv-dx-quiet pv-cut-qm" data-qmore="1" hidden>Show more</button>
        <div class="pv-dx-note pv-cut-tip" hidden>${TOUCH ? 'Drag a piece to move it. Drag a corner to size it and the knob to turn it, or pinch.' : 'Drag a piece to move it. Drag a corner to size it, the knob on top to turn it.'}</div>
        <div class="pv-cut-piece" hidden></div>
        <div class="pv-cut-opts"></div>
                <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-r="png">Download</button></div>
        <details class="pv-st-fold"><summary>More ways to save</summary><div class="pv-dx-acts"><button type="button" class="pv-dx-quiet" data-r="jpg">JPEG</button><button type="button" class="pv-dx-quiet" data-r="zip">Pieces .zip</button><button type="button" class="pv-dx-quiet" data-r="pdf">Cut sheet PDF</button><button type="button" class="pv-dx-quiet" data-r="copy">Copy credits</button></div>
        <div class="pv-dx-note">Pieces come with transparent backgrounds and a credits file.</div></details>
        <div class="pv-dx-note">Every picture is free to use.</div>
      </div></div></div></div><button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
    document.body.appendChild(root);
    cv = root.querySelector('canvas'); cbody = root.querySelector('.pv-st-body'); cmsg = root.querySelector('.pv-dx-msg');
    root.querySelector('.pv-dip-x').addEventListener('click', close);
    // 12 Dec 2026 (Paul: no more options than people use): count, format, ground and the toggles wait in More settings
    cbody.addEventListener('toggle', (e) => { if (e.target && e.target.hasAttribute && e.target.hasAttribute('data-cfold')) optOpen = e.target.open; }, true);
    cbody.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.add) { add(b.dataset.add, true, false); return; }
      if (b.dataset.cut) { lookAt(b.dataset.cut, b.dataset.cutn); return; }
      if (b.dataset.qmore) { QN += 12; results(); return; }
      if (b.dataset.re) { const ks = Object.keys(LAYOUTS); K.layout = K.arranged ? ks[(ks.indexOf(K.layout) + 1) % ks.length] : (LAYOUTS[K.layout] ? K.layout : 'hero'); K.arranged = 1; relayAll(); save(); draw(); side(); return; }
      if (b.dataset.last) { const L = PB['*last'] || []; if (K.pieces.length > 1) PB['*last'] = K.pieces.map(packP); else delete PB['*last']; lay(L); return; }
      if (b.dataset.clear) { if (BOARD === '*') PB['*last'] = K.pieces.map(packP); K.pieces = []; sel = -1; save(); draw(); side(); return; }
      if (b.dataset.r) return room(b.dataset.r, b);
      if (b.dataset.o) { const k = b.dataset.o, v = b.dataset.v; K[k] = v; save();
        if (k === 'layout' || k === 'fmt') { relayAll(); save(); draw(); side(); } else { draw(); side(); } return; }
      if (b.dataset.a) return act(b.dataset.a);
    });
    cbody.querySelector('.pv-cut-res').addEventListener('error', (e) => { const b = e.target.closest && e.target.closest('button'); if (b) b.remove(); }, true);   // a picture that won't load can't come in either
    let qt = 0; const qel = cbody.querySelector('.pv-cut-q');
    qel.addEventListener('input', () => { clearTimeout(qt); qt = setTimeout(() => { Q = qel.value.trim(); QN = 12; QL = null; results(); }, 220); });
    cbody.addEventListener('change', (e) => { const c = e.target.dataset && e.target.dataset.c; if (c) { K[c] = e.target.checked; save(); draw(); } });


    /* pointers: drag, wheel, pinch */
    const pts = new Map(); let drag = null;
    const at = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * cv.width / r.width, (e.clientY - r.top) * cv.height / r.height]; };
    cv.addEventListener('pointerdown', async (e) => {
      cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, at(e));
      if (pts.size === 2 && drag && drag.i >= 0) { const [a, b2] = [...pts.values()]; drag.pinch = { d: Math.hypot(a[0] - b2[0], a[1] - b2[1]), a: Math.atan2(b2[1] - a[1], b2[0] - a[0]), s: K.pieces[drag.i].s, r: K.pieces[drag.i].r || 0 }; return; }
      const [px, py] = at(e);
      const h = await handleAt(px, py);
      if (h) { const p = K.pieces[sel], cx = p.x * cv.width, cy = p.y * cv.height; cv.classList.add('pv-cut-drag');
        drag = h === 'turn' ? { i: sel, turn: { a: Math.atan2(py - cy, px - cx), r: p.r || 0 } } : { i: sel, size: { d: Math.max(1, Math.hypot(px - cx, py - cy)), s: p.s } }; return; }
      const i = await hitAt(px, py); sel = i;
      if (i >= 0) { const p = K.pieces[i]; drag = { i, ox: px / cv.width - p.x, oy: py / cv.height - p.y }; cv.classList.add('pv-cut-drag'); } else drag = null;
      draw(); side();
    });
    cv.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, at(e)); if (!drag || drag.i < 0) return; const p = K.pieces[drag.i]; if (!p) return;
      if (drag.pinch && pts.size >= 2) { const [a, b2] = [...pts.values()]; const d = Math.hypot(a[0] - b2[0], a[1] - b2[1]), an = Math.atan2(b2[1] - a[1], b2[0] - a[0]);
        p.s = clamp(drag.pinch.s * d / drag.pinch.d, .05, 2); p.r = drag.pinch.r + (an - drag.pinch.a) * 180 / Math.PI; }
      else if (drag.size) { const [px, py] = at(e); p.s = clamp(drag.size.s * Math.hypot(px - p.x * cv.width, py - p.y * cv.height) / drag.size.d, .05, 2); }
      else if (drag.turn) { const [px, py] = at(e); let r = drag.turn.r + (Math.atan2(py - p.y * cv.height, px - p.x * cv.width) - drag.turn.a) * 180 / Math.PI; r = ((r + 180) % 360 + 360) % 360 - 180;
        const n = Math.round(r / 45) * 45; p.r = Math.abs(r - n) < 2.5 ? n : r; }   // settles on the straight and the diagonals
      else if (!drag.pinch) { const [px, py] = at(e); p.x = clamp(px / cv.width - drag.ox, -.2, 1.2); p.y = clamp(py / cv.height - drag.oy, -.2, 1.2); }
      draw();
    });
    const up = (e) => { pts.delete(e.pointerId); if (!pts.size) { if (drag) save(); drag = null; cv.classList.remove('pv-cut-drag'); } else if (drag) drag.pinch = null; };
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', (e) => { const p = K.pieces[sel]; if (!p) return; e.preventDefault(); p.s = clamp(p.s * Math.exp(-e.deltaY * .0015), .05, 2); draw(); clearTimeout(cv._w); cv._w = setTimeout(save, 300); }, { passive: false });
    window.addEventListener('resize', () => draw());

    document.addEventListener('keydown', (e) => {
      if (root.hidden || root.classList.contains('pv-cut-away')) return;
      if (e.target.closest && e.target.closest('input, select')) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); e.target.blur(); } return; }
      const p = K.pieces[sel]; let h = true;
      if (e.key === 'Escape') { if (sel >= 0) { sel = -1; draw(); side(); } else close(); }
      else if (p && (e.key === '[' || e.key === ']')) { p.r = (p.r || 0) + (e.key === '[' ? -5 : 5); }
      else if (p && (e.key === '+' || e.key === '=')) p.s = clamp(p.s * 1.08, .05, 2);
      else if (p && (e.key === '-' || e.key === '_')) p.s = clamp(p.s / 1.08, .05, 2);
      else if (p && e.key.startsWith('Arrow')) { const d = e.shiftKey ? .04 : .01; if (e.key === 'ArrowLeft') p.x -= d; if (e.key === 'ArrowRight') p.x += d; if (e.key === 'ArrowUp') p.y -= d; if (e.key === 'ArrowDown') p.y += d; }
      else if (p && (e.key === 'Delete' || e.key === 'Backspace')) { act('del'); }
      else if (p && e.key === 'f') p.f = !p.f;
      else if (p && e.key === 'l') { p.lock = !p.lock; side(); }
      else if (p && e.key === 'k') { act('keep'); return void (e.preventDefault(), e.stopImmediatePropagation()); }
      else h = ['j', 'k', 's', 'd', '/', '?', 'c', 'Delete', 'Backspace', 'Enter', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(e.key) ? 'swallow' : false;
      if (h) { e.preventDefault(); e.stopImmediatePropagation(); if (h === true) { save(); draw(); } }
    }, true);
  }
  /* search (20 Dec 2026, Paul): the wall's own search, in the panel; a tap adds the whole picture */
  let Q = '', QN = 12, QL = null;
  function thumb(w) { const u = w.imageUrl || ''; if (/^data:/.test(u)) return u; try { if (typeof smallImageUrl === 'function') { const t = smallImageUrl(u); if (t) return t; } } catch (e) {} return u; }
  function find(q) {
    const pool = []; for (const w of byId().values()) if (isArt(w) && !w.isDetail && !BAD.has(w.id)) pool.push(w);
    try { if (typeof runFiveStageArchiveSearch === 'function') return runFiveStageArchiveSearch(pool, q).items; } catch (e) {}
    const t = q.toLowerCase().split(/\s+/).filter(Boolean); return pool.filter(w => { const h = ((w.title || '') + ' ' + (w.artist || '') + ' ' + (w.searchTags || '')).toLowerCase(); return t.every(x => h.includes(x)); });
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
    return `<button type="button" role="listitem" ${attr} aria-label="${esc(say)}"><span class="pv-cut-fr">${pic}</span><b>${esc(w.title || 'Untitled')}</b><i>${esc(w.artist || '')}</i></button>`;
  }
  function boxTile(v) {
    const w = byId().get(v[0]), c = boxCrop(v[2]), bw = c[2] - c[0], bh = c[3] - c[1], a = bw * (+w.ar || 1) / bh, f = (n) => (n * 100).toFixed(2) + '%';
    const src = Math.min(bw, bh) < .4 ? w.imageUrl : thumb(w);   // a small part of a small picture is a smear, so those read the larger file
    return tile(w, `data-cut="${esc(v[0])}" data-cutn="${esc(v[1])}"`, `The ${v[1]} from ${[w.title, w.artist].filter(Boolean).join(', ')}`,
      `<span class="pv-cut-cr" style="width:${f(Math.min(1, a))};height:${f(Math.min(1, 1 / a))}"><img src="${esc(src)}" alt="" loading="lazy" decoding="async" style="width:${f(1 / bw)};height:${f(1 / bh)};left:${f(-c[0] / bw)};top:${f(-c[1] / bh)}"></span>`);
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
  async function cutBox(id, name) {
    const w = byId().get(id), v = (BOX[name] || []).find(x => x[0] === id); if (!w || !v || !window.pvDetailSave) return;
    const c = boxCrop(v[2]);
    const d = await window.pvDetailSave(w, c, ((c[2] - c[0]) * (+w.ar || 1)) / (c[3] - c[1]));
    if (!d || typeof d !== 'object') { msg(d === 'full' ? 'Your saved details are full. Remove a few and try again.' : 'That picture’s host won’t let the browser cut it.'); return; }
    BY = null; add(d.id, true, false);
  }
  function results() {
    const el = cbody.querySelector('.pv-cut-res'), nt = cbody.querySelector('.pv-cut-qn'), mb = cbody.querySelector('.pv-cut-qm');
    if (!Q) { el.innerHTML = ''; nt.hidden = true; mb.hidden = true; QL = null; return; }
    const BH = boxHits(Q);
    if (!QL) { QL = find(Q);
      // the meaning order, as on the wall: words first, then the same search again once the model has read the query
      const q = Q; try { const S = window.pvSem; if (S && S.embedQuery && Q.length >= 3) Promise.resolve(S.embedQuery(q, true)).then(() => { if (Q === q && !root.hidden) { const L = find(q); if (L.length) { QL = L; results(); } } }).catch(() => {}); } catch (e) {} }
    const whole = QL.slice(0, Math.max(4, QN - BH.length));
    const hd = (t) => `<div class="pv-cut-gh" role="presentation">${esc(t)}</div>`;
    // two kinds of result, said plainly: the thing cut out of a picture, and the picture itself
    el.innerHTML = (BH.length ? hd('Just the ' + (BH.every(v => v[1] === BH[0][1]) ? BH[0][1] : sing(Q))) + BH.map(boxTile).join('') : '')
      + (whole.length ? (BH.length ? hd('The whole artwork') : '') + whole.map(w => tile(w, `data-add="${esc(w.id)}"`, 'Add ' + [w.title, w.artist].filter(Boolean).join(', '), `<img src="${esc(thumb(w))}" alt="" loading="lazy" decoding="async">`)).join('') : '');
    nt.hidden = QL.length + BH.length > 0; nt.textContent = QL.length + BH.length ? '' : 'Nothing found for that. Try one plain word.';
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
    window.pvDetails.open(base, [], { label: 'Use in the collage', back: 'Back to the collage', cancel: back,
      use: async (ds) => {
        back(); BY = null; const at = K.pieces.indexOf(p); let n = 0;
        for (const d of ds) { if (!d || !d.id || !(await sprite(d.id, true))) continue;
          if (!n && at >= 0) { p.id = d.id; p.whole = 1; } else K.pieces.push({ id: d.id, x: clamp(p.x + .06 * n, .08, .92), y: clamp(p.y + .06 * n, .08, .92), s: p.s, r: 0, f: 0, whole: 1 });
          n++; }
        sel = n > 1 ? K.pieces.length - 1 : at; dirty = 1; save(); draw(); side();
      } });
  }

  async function act(a) {
    const p = K.pieces[sel]; if (!p) return;
    if (a === 'flip') p.f = !p.f;
    else if (a === 'front') { K.pieces.splice(sel, 1); K.pieces.push(p); sel = K.pieces.length - 1; }
    else if (a === 'back') { K.pieces.splice(sel, 1); K.pieces.unshift(p); sel = 0; }
    else if (a === 'del') { K.pieces.splice(sel, 1); sel = -1; }
    else if (a === 'detail') return cutDetail();
    else if (a === 'keep') keep(p.id);
    save(); draw(); side();
  }

  // opt (20 Dec 2026, the Studio room): a collage from a Studio link, { k: its settings, pieces: [{ id, x, y, s, r, f, w }] }.
  // It opens on All saved and is not kept over the visitor's own layout (LINK) unless they open a board of their own again.
  async function lay(L) { msg('Opening it…'); const ok = []; for (const p of L) { if (byId().get(p.id) && await spr(p)) ok.push(Object.assign({}, p)); } K.pieces = ok; sel = -1; msg(''); save(); draw(); side(); }
  async function open(name, opt, carry) {
    if (!root) build(); loadBoxes();
    let b = name || '*';
    try { if (b !== 'ALL' && b !== '*' && !(state.stacks && state.stacks[b])) b = 'ALL'; } catch (e) { b = 'ALL'; }
    LINK = !!(opt && Array.isArray(opt.pieces));
    if (LINK) { b = '*'; if (opt.k && typeof opt.k === 'object') Object.keys(opt.k).forEach(n => { if (n in K && !['pieces', 'themes', 'saved'].includes(n)) K[n] = opt.k[n]; });
      if (!FMT[K.fmt]) K.fmt = '45'; if (!GROUNDS[K.ground]) K.ground = 'paper'; if (!LAYOUTS[K.layout]) K.layout = 'hero'; }
    if (b === '*' && !LINK && !LIVE) { LIVE = true; if ((PB['*'] || []).length) PB['*last'] = PB['*']; PB['*'] = []; }
    BOARD = b; K.pieces = LINK ? opt.pieces.filter(p => p && typeof p.id === 'string').slice(0, 40).map(p => ({ id: p.id, x: +p.x || .5, y: +p.y || .5, s: +p.s || .4, r: +p.r || 0, f: p.f ? 1 : 0, whole: p.w ? 1 : 0 })) : (PB[b] || []).map(p => Object.assign({}, p)); sel = -1; dirty = 0;
    Q = ''; QL = null; { const qe = root.querySelector('.pv-cut-q'); if (qe) qe.value = ''; results(); }
    root.hidden = false; document.documentElement.style.overflow = 'hidden';
    try { if (location.hash !== '#cut') history.replaceState(history.state, '', location.pathname + location.search + '#cut'); } catch (e) {}
    root.querySelector('.pv-cut-board').textContent = boardName();
    if (K.pieces.length || b !== '*' || carry) msg('Laying it out…'); else msg(''); draw();
    await Promise.resolve(window.__pvRestP); if (K.pieces.some(p => !p.whole)) await loadCuts();   // only an old link can carry a ready-cut piece
    try { if (typeof ensureDetail === 'function') ensureDetail(); } catch (e) {}
    BY = null; msg(''); side();
    const ok = []; for (const p of K.pieces) { if (byId().get(p.id) && await spr(p)) ok.push(p); }
    K.pieces = ok;
    if (b === '*') { draw(); side(); if (carry && !LINK && !K.pieces.some(p => { const w = byId().get(p.id); return p.id === carry || (w && w.detailOf === carry); })) await add(carry, true, false); return; }
    if (!K.pieces.length) {   /* a first visit lays the board's own works out */
      const ids = boardIds();
      for (const id of ids) { if (K.pieces.length >= 9) break; if (await sprite(id, true)) K.pieces.push({ id, whole: 1, f: 0, r: 0 }); }
      if (K.pieces.length) { relayAll(); save(); }
      draw(); side();   // 19 Dec 2026 (Paul: "why are there random things precut out?"): an empty board stays empty, ready-cut pieces come only when asked for
    } else { draw(); side(); }
  }
  function close() {
    if (!root || root.hidden) return; lookHide(); root.hidden = true; root.classList.remove('pv-cut-away'); document.documentElement.style.overflow = ''; sel = -1;
    try { if (location.hash === '#cut') history.replaceState(history.state, '', location.pathname + location.search); } catch (e) {}
    if (dirty) { dirty = 0; try { if (state.onlySaved) filterWorks(true); } catch (e) {} }
  }
  window.pvCut = { done: () => { LIVE = false; }, open, close, add, state: () => K, board: () => BOARD, sprite };
  // #cut arrivals open the Studio room on Collage (20 Dec 2026): pvDoors routes them to js/room.js
})();
