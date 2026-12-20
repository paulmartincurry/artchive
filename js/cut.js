// Loaded on demand by window.pvLoad (pvDoors in index.html). Its icon, tips and routing live in pvDoors.
/* Board canvas (12 Dec 2026, Paul: collage making belongs to the boards). Every board has a canvas: whole works from the board,
   the visitor's own cut details, and ready-made cut-outs dealt from the Add pieces drawer. Pieces are kept per board in pvCanvas. */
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
  const LAYOUTS = { hero: ['Hero', 'one big, the rest around'], specimen: ['Specimen', 'a labelled grid'], strip: ['Strip', 'in a line'], scatter: ['Scatter', 'loose and tilted'] };
  const COUNTS = [3, 5, 7, 9];
  const THEME_WORDS = { 'Figures': 'figure|man|woman|nude', 'Faces': 'portrait|face|head', 'Statues': 'statue|sculpture|bust', 'Horses': 'horse', 'Cats': 'cat|kitten', 'Dogs': 'dog|hound|puppy',
    'Birds': 'bird|owl|crow|eagle|heron|crane|parrot|swan', 'Sea creatures': 'fish|whale|octopus|shell|crab|carp', 'Insects': 'insect|butterfly|butterflies|beetle|moth|dragonfly|dragonflies|bee', 'Beasts': 'lion|tiger|bear|elephant|leopard|wolf|deer|bull',
    'Monsters': 'monster|demon|dragon|devil', 'Flowers': 'flower|rose|lily|iris|peony|tulip', 'Fruit': 'fruit|apple|pear|grape|peach|melon', 'Vessels': 'vase|vessel|jar|bowl|ewer', 'Masks': 'mask',
    'Skulls': 'skull|skeleton', 'Gold': 'gold|golden|gilt', 'Angels & gods': 'angel|god|goddess|saint', 'Ships': 'ship|boat|sail', 'Armour': 'armou?r|helmet|knight', 'Dancers': 'dance|dancer|dancing', 'Music': 'music|guitar|violin|lute|flute|piano' };

  let K = { themes: {}, saved: 0, fmt: '45', ground: 'paper', layout: 'hero', count: 7, pal: false, shadow: true, pieces: [] };
  try { Object.assign(K, JSON.parse(localStorage.getItem('pvCut') || '{}')); } catch (e) {}
  if (!FMT[K.fmt]) K.fmt = '45'; if (!GROUNDS[K.ground]) K.ground = 'paper'; if (!LAYOUTS[K.layout]) K.layout = 'hero';
  K.pieces = []; K.saved = 0;
  let BOARD = 'ALL', dirty = 0, PB = {};
  try { PB = JSON.parse(localStorage.getItem('pvCanvas') || '{}') || {}; } catch (e) { PB = {}; }
  const packP = (p) => ({ id: p.id, x: +(+p.x).toFixed(4), y: +(+p.y).toFixed(4), s: +(+p.s).toFixed(4), r: +(p.r || 0).toFixed(2), f: p.f ? 1 : 0, lock: p.lock ? 1 : 0, whole: p.whole ? 1 : 0, dealt: p.dealt ? 1 : 0 });
  let LINK = false;   // a collage opened from a Studio link is not saved over the visitor's own
  const save = () => { if (LINK) return; try {
    PB[BOARD] = K.pieces.map(packP); localStorage.setItem('pvCanvas', JSON.stringify(PB)); localStorage.setItem('pvCanvasLast', BOARD);
    const o = Object.assign({}, K); delete o.pieces; delete o.saved; localStorage.setItem('pvCut', JSON.stringify(o)); } catch (e) {} };

  let CUTS = null, THEMES = [], cutsP = null;
  function loadCuts() {
    if (cutsP) return cutsP;
    cutsP = fetch('data/cuts.json' + (ver ? '?' + ver : '')).then(r => r.json()).then(j => { CUTS = j.w || {}; THEMES = j.themes || []; }).catch(() => { CUTS = {}; THEMES = []; });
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
  const boardName = () => BOARD === 'ALL' ? 'All saved' : BOARD;
  function boardIds() { try { const L = BOARD === 'ALL' ? [...(state.savedIds || [])] : ((state.stacks && state.stacks[BOARD]) || []); return L.filter(id => isArt(byId().get(id))); } catch (e) { return []; } }
  const inBoard = (id) => boardIds().includes(id);
  function keep(id) {   /* puts a dealt or searched piece on the board itself, at its end */
    try { state.savedIds.add(id); if (BOARD !== 'ALL') { const L = state.stacks[BOARD] || (state.stacks[BOARD] = []); if (!L.includes(id)) L.push(id); persistStacks(); } updateSavedCounter(); dirty = 1; } catch (e) { console.warn(e); }
  }

  /* the pool */
  function savedArt() { try { return (state.savedIds ? [...state.savedIds] : []).filter(id => isArt(byId().get(id))); } catch (e) { return []; } }
  function pool() {
    const inc = Object.keys(K.themes).filter(k => K.themes[k] === 1).map(Number), out = Object.keys(K.themes).filter(k => K.themes[k] === -1).map(Number);
    let ids;
    if (K.saved) ids = savedArt().filter(id => { const t = (CUTS[id] && CUTS[id].t) || []; return !t.some(i => out.includes(i)) && (!inc.length || t.some(i => inc.includes(i))); });
    else ids = Object.keys(CUTS || {}).filter(id => { const t = CUTS[id].t || []; return isArt(byId().get(id)) && !t.some(i => out.includes(i)) && (!inc.length || t.some(i => inc.includes(i))); });
    ids = ids.filter(id => !BAD.has(id));
    if (K.pal && K.pieces.length) {
      const m = [0, 0, 0]; let n = 0;
      K.pieces.forEach(p => { const c = hexRgb(colOf(p.id)); if (c) { m[0] += c[0]; m[1] += c[1]; m[2] += c[2]; n++; } });
      if (n) { m.forEach((v, i) => m[i] = v / n); ids = ids.map(id => { const c = hexRgb(colOf(id)) || [128, 128, 128]; return [id, (c[0] - m[0]) ** 2 + (c[1] - m[1]) ** 2 + (c[2] - m[2]) ** 2]; }).sort((a, b) => a[1] - b[1]).slice(0, 40).map(a => a[0]); }
    }
    return ids;
  }
  const colOf = (id) => (CUTS[id] && CUTS[id].c) || ((byId().get(id) || {}).palette || [])[0] || '#777777';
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

  let busy = 0;
  /* Deal adds pieces to the canvas without touching what is already there: only earlier dealt pieces that were not kept or locked are replaced */
  async function deal() {
    if (busy) return; busy = 1; root.querySelector('.pv-dx').classList.add('pv-busy');
    try {
      await loadCuts();
      const n = K.count, [, W, H] = FMT[K.fmt];
      const stay = K.pieces.filter(p => !p.dealt || p.lock), used = new Set(stay.map(p => p.id));
      const ids = pool().filter(id => !used.has(id)); for (let i = ids.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [ids[i], ids[j]] = [ids[j], ids[i]]; }
      const S = slots(n, 'scatter', W, H).map(o => Object.assign(o, { s: o.s * (stay.length ? .7 : 1) })); const next = [];
      let cur = 0;
      for (let i = 0; i < n; i++) {
        let got = null;
        for (let t = 0; t < 5 && cur < ids.length && !got; t++) { const id = ids[cur++]; if (await sprite(id)) got = id; }
        if (got) next.push(Object.assign({ id: got, f: Math.random() < .2 ? 1 : 0, dealt: 1 }, S[i]));
      }
      if (next.length < n) {   /* the cut pool is small for some themes: fill with whole pictures that carry the theme's words */
        const inc = Object.keys(K.themes).filter(k => K.themes[k] === 1).map(k => THEME_WORDS[THEMES[k]]).filter(Boolean);
        if (inc.length) {
          const rx = new RegExp('\\b(?:' + inc.join('|') + ')(?:s|es)?\\b', 'i'), have = new Set(next.map(p => p.id).concat(ids, [...used]));
          const cand = []; for (const w of byId().values()) { if (isArt(w) && !w.isDetail && !have.has(w.id) && !BAD.has(w.id) && rx.test((w.title || '') + ' ' + (w.searchTags || ''))) cand.push(w); }
          cand.sort((a, b) => (b.taste || 0) - (a.taste || 0)); const top = cand.slice(0, 160);
          for (let t = 0; t < 12 && next.length < n && top.length; t++) { const w = top.splice(Math.floor(Math.random() * top.length), 1)[0]; if (await sprite(w.id)) next.push(Object.assign({ id: w.id, f: 0, dealt: 1 }, S[next.length])); }
        }
      }
      K.pieces = stay.concat(next); sel = -1; save();
      msg(next.length ? '' : 'Nothing fits those themes. Clear a crossed-out one.');
    } finally { busy = 0; root.querySelector('.pv-dx').classList.remove('pv-busy'); }
    draw(); side();
  }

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
      if (K.layout === 'specimen') {
        x.save(); x.fillStyle = fg; x.globalAlpha = .7; x.font = '400 ' + Math.round(short * .016) + 'px Inter, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'top';
        const t = (i + 1) + '. ' + (sp.w.title || ''); x.fillText(ellipsize(x, t, short * .3), p.x * W, p.y * H + Math.max(dh, dw * .2) / 2 + short * .018); x.restore();
      }
      if (opt && opt.sel === i) {
        x.save(); x.translate(p.x * W, p.y * H); x.rotate((p.r || 0) * Math.PI / 180); x.setLineDash([6 * (opt.dpr || 1), 5 * (opt.dpr || 1)]); x.lineWidth = 1.2 * (opt.dpr || 1); x.strokeStyle = dark ? 'rgba(236,234,228,.8)' : 'rgba(22,21,20,.7)';
        x.strokeRect(-dw / 2 - 4, -dh / 2 - 4, dw + 8, dh + 8); x.restore();
      }
    }
    if (opt && opt.mark && (!window.pvMark || window.pvMark())) { x.save(); x.fillStyle = fg; x.globalAlpha = .5; x.font = '500 ' + Math.round(short * .015) + 'px "Cormorant Garamond", Georgia, serif'; x.textBaseline = 'alphabetic'; tracked(x, 'THE OPEN ARTCHIVE', W - short * .03, H - short * .028, short * .0045, 'right'); x.restore(); }
  }
  function lum(h) { const c = hexRgb(h) || [0, 0, 0]; return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255; }
  function shade(h) { const c = hexRgb(h) || [120, 120, 120]; const l = lum(h); const k = l > .6 ? .82 : l < .18 ? 1.6 : 1; const m = c.map(v => clamp(Math.round(v * k * .9 + 128 * .1), 0, 255)); return '#' + m.map(v => v.toString(16).padStart(2, '0')).join(''); }

  let root, cv, cbody, cmsg, sel = -1, drawing = 0, again = 0;
  const msg = (t) => { cmsg.textContent = t || ''; cmsg.hidden = !t; };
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

  /* side panel */
  function side() {
    if (!root || root.hidden) return;
    root.querySelector('.pv-cut-board').textContent = boardName();
    const counts = THEMES.map(() => 0); Object.values(CUTS || {}).forEach(c => (c.t || []).forEach(i => counts[i] = (counts[i] || 0) + 1));
    cbody.querySelector('.pv-cut-chips').innerHTML = THEMES.map((t, i) => `<button type="button" class="pv-cut-chip${K.themes[i] === 1 ? ' on' : K.themes[i] === -1 ? ' no' : ''}" data-t="${i}"${counts[i] ? '' : ' disabled'}>${esc(t)}<i>${counts[i] || 0}</i></button>`).join('');
    cbody.querySelector('.pv-cut-dn').innerHTML = COUNTS.map(n => `<button type="button" class="${K.count === n ? 'on' : ''}" data-o="count" data-v="${n}">${n}</button>`).join('');
    const ids = boardIds(), onC = new Set(K.pieces.map(p => p.id)), kit = cbody.querySelector('.pv-cut-kit'), bn = cbody.querySelector('.pv-cut-bnote');
    kit.innerHTML = ids.slice(0, 80).map(id => { const w = byId().get(id) || {}; const s = K.pieces.findIndex(p => p.id === id);
      return `<button type="button" data-bk="${esc(id)}" class="${onC.has(id) ? 'on' : ''}${s >= 0 && s === sel ? ' sel' : ''}${CUTS && CUTS[id] ? ' cx' : ''}" style="background-image:url('${esc(w.smallImageUrl || w.thumbUrl || w.imageUrl || '')}')${w.shape && window.pvShapeClip ? ';clip-path:' + window.pvShapeClip(w.shape) : ''}" data-tip="${esc((w.title || '') + (onC.has(id) ? ' · on the canvas' : ' · tap to add'))}" aria-label="${esc(w.title || 'work')}"></button>`; }).join('');
    bn.hidden = !!ids.length; bn.textContent = ids.length ? '' : 'Nothing on this board yet. Save works or cut details with the Details tool, or deal pieces from the drawer below.';
    const g = (key, map) => Object.entries(map).map(([k, v]) => `<button type="button" class="${String(K[key]) === String(k) ? 'on' : ''}" data-o="${key}" data-v="${k}">${esc(Array.isArray(v) ? v[0] : v)}${Array.isArray(v) && typeof v[1] === 'string' && key === 'layout' ? `<span>${esc(v[1])}</span>` : ''}</button>`).join('');
    cbody.querySelector('.pv-cut-opts').innerHTML =
      `<div class="pv-dx-h">Arrange</div><div class="pv-dx-g">${g('layout', LAYOUTS)}</div>` +
      `<details class="pv-st-fold" data-cfold${optOpen ? ' open' : ''}><summary>More settings</summary><div class="pv-dx-h">Format</div><div class="pv-dx-g" style="grid-template-columns:repeat(4,1fr)">${g('fmt', FMT)}</div>` +
      `<div class="pv-dx-h">Ground</div><div class="pv-dx-g">${g('ground', GROUNDS)}</div>` +
      `<div class="pv-cut-tg"><label><input type="checkbox" data-c="pal"${K.pal ? ' checked' : ''}> Deal in these colors</label><label><input type="checkbox" data-c="shadow"${K.shadow ? ' checked' : ''}> Shadow</label></div>${window.pvMarkHtml ? window.pvMarkHtml() : ''}</details>`;
    const pc = cbody.querySelector('.pv-cut-piece'); const p = K.pieces[sel];
    if (p) {
      const w = byId().get(p.id) || {};
      pc.hidden = false;
      const A = [['big', 'Bigger'], ['small', 'Smaller'], ['turn', 'Turn'], ['flip', 'Flip'], ['front', 'Front'], ['back', 'Back'], ['lock', p.lock ? 'Unlock' : 'Lock']];
      if (CUTS && CUTS[p.id] && !w.isDetail) A.push(['cutw', p.whole ? 'Cut out' : 'Whole picture']);
      if (!inBoard(p.id)) A.push(['keep', 'Keep on board']);
      if (p.dealt) A.push(['swap', 'Swap']);
      A.push(['del', 'Remove']);
      pc.innerHTML = `<b>${esc(w.title || '')}</b><span>${esc([w.artist, w.date || w.year].filter(Boolean).join(', '))}${p.dealt && !inBoard(p.id) ? ' · dealt, not on the board yet' : ''}</span><div class="pv-dx-g">` +
        A.map(([a, t]) => `<button type="button" data-a="${a}">${t}</button>`).join('') + '</div>';
    } else pc.hidden = true;
  }

  /* search to add */
  let qT = 0;
  function search(q) {
    const res = cbody.querySelector('.pv-cut-res'); q = String(q || '').toLowerCase().trim();
    if (q.length < 2) { res.innerHTML = ''; return; }
    const toks = q.split(/\s+/).filter(Boolean); const out = [];
    for (const w of byId().values()) {
      if (!isArt(w) || BAD.has(w.id)) continue;
      const hay = ((w.title || '') + ' ' + (w.artist || '') + ' ' + (w.movements || '') + ' ' + (w.searchTags || '') + ' ' + (w.emotionShort || '')).toLowerCase();
      if (toks.every(t => hay.includes(t))) out.push(w);
    }
    out.sort((a, b) => (!!CUTS[b.id] - !!CUTS[a.id]) || ((b.taste || 0) - (a.taste || 0)));
    res.innerHTML = out.slice(0, 12).map(w => `<button type="button" data-add="${esc(w.id)}" class="${CUTS[w.id] ? 'cx' : ''}" style="background-image:url('${esc(w.smallImageUrl || w.thumbUrl || w.imageUrl)}')" data-tip="${esc(w.title + (CUTS[w.id] ? ' · cut out' : ' · whole picture') + ' · adds it to the board')}" aria-label="${esc(w.title)}"></button>`).join('') || '';
    if (!out.length) res.innerHTML = '';
    msgQ(out.length ? '' : 'Nothing found.');
  }
  const msgQ = (t) => { const n = cbody.querySelector('.pv-cut-qn'); n.textContent = t; n.hidden = !t; };
  async function add(id, whole, toBoard) {
    const b = cbody.querySelector(`[data-add="${CSS.escape(id)}"], [data-bk="${CSS.escape(id)}"]`);
    if (!(await sprite(id, whole))) { if (b && b.dataset.add) b.remove(); const t = 'That picture’s host won’t let the browser cut it.'; if (b && b.dataset.bk) msg(t); else msgQ(t); return; }
    if (toBoard && !inBoard(id)) keep(id);
    K.pieces.push({ id, x: rnd(.4, .6), y: rnd(.4, .6), s: .42, r: 0, f: 0, whole: whole ? 1 : 0 }); sel = K.pieces.length - 1; save(); draw(); side();
  }

  /* the Cut room */
  async function credits() { return K.pieces.map((p, i) => { const w = byId().get(p.id); if (!w) return ''; const l = window.pvCreditLine ? window.pvCreditLine(w) : [w.title, w.artist, w.date, w.museum].filter(Boolean).join(', '); return (i + 1) + '. ' + l; }).filter(Boolean).join('\n'); }
  function fname(ext) { return (clean(boardName()).slice(0, 40) || 'Saved') + ' board (collage).' + ext; }   // 19 Dec 2026 (Paul): a file is named like the work's label, Title, Maker, Date, then what it is; nothing of ours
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
        files.push({ name: 'credits.txt', data: enc.encode('Pieces from The Open Artchive, board: ' + boardName() + '. Every picture is free to use.\n\n' + await credits() + '\n') });
        download(makeZip(files), fname('zip').replace('(collage).zip', '(pieces).zip')); flash(b, 'Saved');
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
        <div class="pv-dx-note">${TOUCH ? 'Tap a work below to put it on the canvas. Drag to move; pinch to size and turn.' : 'Tap a work below to put it on the canvas. Drag to move; scroll or pinch to size; [ and ] turn.'}</div>
        <div class="pv-cut-piece" hidden></div>
        <div class="pv-dx-h">On this board</div><div class="pv-cut-kit"></div><div class="pv-dx-note pv-cut-bnote" hidden></div>
        <details class="pv-cut-more"><summary>Add pieces</summary>
          <div class="pv-dx-note">Ready-cut pieces from the archive. Deal${TOUCH ? '' : ' (or space)'} adds a handful; deal again to swap them. Keep the ones you want on the board.</div>
          <button type="button" class="pv-cut-spin" data-deal="1">Deal</button>
          <div class="pv-dx-g pv-cut-dn" style="grid-template-columns:repeat(4,1fr)"></div>
          <div class="pv-dx-h">Themes</div><div class="pv-dx-note">Tap to pick, tap again to cross out.</div><div class="pv-cut-chips"></div>
          <div class="pv-dx-h">Search the archive</div><input class="pv-cut-q" type="search" placeholder="Search" aria-label="Search the archive to add a piece" autocomplete="off"><div class="pv-cut-res"></div><div class="pv-dx-note pv-cut-qn" hidden></div>
        </details>
        <div class="pv-cut-opts"></div>
        <div class="pv-dx-h">Save the collage</div>
        <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-r="png">Download PNG</button>
          <button type="button" class="pv-dx-quiet" data-r="jpg">JPEG</button><button type="button" class="pv-dx-quiet" data-r="zip">Pieces .zip</button><button type="button" class="pv-dx-quiet" data-r="pdf">Cut sheet PDF</button><button type="button" class="pv-dx-quiet" data-r="copy">Copy credits</button></div>
        <div class="pv-dx-note">Pieces come with transparent backgrounds and a credits file. Every picture is free to use.</div>
      </div></div></div></div><button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
    document.body.appendChild(root);
    cv = root.querySelector('canvas'); cbody = root.querySelector('.pv-st-body'); cmsg = root.querySelector('.pv-dx-msg');
    root.querySelector('.pv-dip-x').addEventListener('click', close);
    // 12 Dec 2026 (Paul: no more options than people use): count, format, ground and the toggles wait in More settings
    cbody.addEventListener('toggle', (e) => { if (e.target && e.target.hasAttribute && e.target.hasAttribute('data-cfold')) optOpen = e.target.open; }, true);
    cbody.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.deal) return deal();
      if (b.dataset.t != null) { const i = b.dataset.t, v = K.themes[i]; if (v === 1) K.themes[i] = -1; else if (v === -1) delete K.themes[i]; else K.themes[i] = 1; save(); side(); return deal(); }
      if (b.dataset.bk) { const i = K.pieces.findIndex(p => p.id === b.dataset.bk); if (i >= 0) { sel = i; draw(); side(); return; } return add(b.dataset.bk, true, false); }
      if (b.dataset.add) { const id = b.dataset.add; return add(id, !(CUTS && CUTS[id]), true); }
      if (b.dataset.r) return room(b.dataset.r, b);
      if (b.dataset.o) { const k = b.dataset.o, v = b.dataset.v; K[k] = k === 'count' ? +v : v; save();
        if (k === 'layout' || k === 'fmt') { relayAll(); save(); draw(); side(); } else if (k === 'count') deal(); else { draw(); side(); } return; }
      if (b.dataset.a) return act(b.dataset.a);
    });
    cbody.addEventListener('change', (e) => { const c = e.target.dataset && e.target.dataset.c; if (c) { K[c] = e.target.checked; save(); draw(); } });
    const q = cbody.querySelector('.pv-cut-q'); q.addEventListener('input', () => { clearTimeout(qT); qT = setTimeout(() => search(q.value), 220); });

    /* pointers: drag, wheel, pinch */
    const pts = new Map(); let drag = null;
    const at = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * cv.width / r.width, (e.clientY - r.top) * cv.height / r.height]; };
    cv.addEventListener('pointerdown', async (e) => {
      cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, at(e));
      if (pts.size === 2 && drag && drag.i >= 0) { const [a, b2] = [...pts.values()]; drag.pinch = { d: Math.hypot(a[0] - b2[0], a[1] - b2[1]), a: Math.atan2(b2[1] - a[1], b2[0] - a[0]), s: K.pieces[drag.i].s, r: K.pieces[drag.i].r || 0 }; return; }
      const [px, py] = at(e); const i = await hitAt(px, py); sel = i;
      if (i >= 0) { const p = K.pieces[i]; drag = { i, ox: px / cv.width - p.x, oy: py / cv.height - p.y }; cv.classList.add('pv-cut-drag'); } else drag = null;
      draw(); side();
    });
    cv.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, at(e)); if (!drag || drag.i < 0) return; const p = K.pieces[drag.i]; if (!p) return;
      if (drag.pinch && pts.size >= 2) { const [a, b2] = [...pts.values()]; const d = Math.hypot(a[0] - b2[0], a[1] - b2[1]), an = Math.atan2(b2[1] - a[1], b2[0] - a[0]);
        p.s = clamp(drag.pinch.s * d / drag.pinch.d, .05, 2); p.r = drag.pinch.r + (an - drag.pinch.a) * 180 / Math.PI; }
      else if (!drag.pinch) { const [px, py] = at(e); p.x = clamp(px / cv.width - drag.ox, -.2, 1.2); p.y = clamp(py / cv.height - drag.oy, -.2, 1.2); }
      draw();
    });
    const up = (e) => { pts.delete(e.pointerId); if (!pts.size) { if (drag) save(); drag = null; cv.classList.remove('pv-cut-drag'); } else if (drag) drag.pinch = null; };
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', (e) => { const p = K.pieces[sel]; if (!p) return; e.preventDefault(); p.s = clamp(p.s * Math.exp(-e.deltaY * .0015), .05, 2); draw(); clearTimeout(cv._w); cv._w = setTimeout(save, 300); }, { passive: false });
    window.addEventListener('resize', () => draw());

    document.addEventListener('keydown', (e) => {
      if (root.hidden) return;
      if (e.target.closest && e.target.closest('input, select')) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); e.target.blur(); } return; }
      const p = K.pieces[sel]; let h = true;
      if (e.key === 'Escape') { if (sel >= 0) { sel = -1; draw(); side(); } else close(); }
      else if (e.key === ' ') deal();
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
  async function act(a) {
    const p = K.pieces[sel]; if (!p) return;
    if (a === 'big') p.s = clamp(p.s * 1.15, .05, 2); else if (a === 'small') p.s = clamp(p.s / 1.15, .05, 2);
    else if (a === 'turn') p.r = (p.r || 0) + 15; else if (a === 'flip') p.f = !p.f; else if (a === 'lock') p.lock = !p.lock;
    else if (a === 'front') { K.pieces.splice(sel, 1); K.pieces.push(p); sel = K.pieces.length - 1; }
    else if (a === 'back') { K.pieces.splice(sel, 1); K.pieces.unshift(p); sel = 0; }
    else if (a === 'del') { K.pieces.splice(sel, 1); sel = -1; }
    else if (a === 'cutw') { p.whole = p.whole ? 0 : 1; if (!(await spr(p))) p.whole = p.whole ? 0 : 1; }
    else if (a === 'keep') { keep(p.id); p.dealt = 0; }
    else if (a === 'swap') {
      await loadCuts(); const used = new Set(K.pieces.map(q => q.id)); const ids = pool().filter(id => !used.has(id));
      for (let t = 0; t < 6 && ids.length; t++) { const id = ids.splice(Math.floor(Math.random() * ids.length), 1)[0]; if (await sprite(id)) { p.id = id; p.whole = 0; break; } }
    }
    save(); draw(); side();
  }

  // opt (20 Dec 2026, the Studio room): a collage from a Studio link, { k: its settings, pieces: [{ id, x, y, s, r, f, w }] }.
  // It opens on All saved and is not kept over the visitor's own layout (LINK) unless they open a board of their own again.
  async function open(name, opt) {
    if (!root) build();
    let b = name || (typeof state !== 'undefined' && state.activeStack) || localStorage.getItem('pvCanvasLast') || 'ALL';
    try { if (b !== 'ALL' && !(state.stacks && state.stacks[b])) b = 'ALL'; } catch (e) { b = 'ALL'; }
    LINK = !!(opt && Array.isArray(opt.pieces));
    if (LINK) { b = 'ALL'; if (opt.k && typeof opt.k === 'object') Object.keys(opt.k).forEach(n => { if (n in K && !['pieces', 'themes', 'saved'].includes(n)) K[n] = opt.k[n]; });
      if (!FMT[K.fmt]) K.fmt = '45'; if (!GROUNDS[K.ground]) K.ground = 'paper'; if (!LAYOUTS[K.layout]) K.layout = 'hero'; }
    BOARD = b; K.pieces = LINK ? opt.pieces.filter(p => p && typeof p.id === 'string').slice(0, 40).map(p => ({ id: p.id, x: +p.x || .5, y: +p.y || .5, s: +p.s || .4, r: +p.r || 0, f: p.f ? 1 : 0, whole: p.w ? 1 : 0 })) : (PB[b] || []).map(p => Object.assign({}, p)); sel = -1; dirty = 0;
    root.hidden = false; document.documentElement.style.overflow = 'hidden';
    try { if (location.hash !== '#cut') history.replaceState(history.state, '', location.pathname + location.search + '#cut'); } catch (e) {}
    root.querySelector('.pv-cut-board').textContent = boardName();
    msg('Laying out the board…'); draw();
    await Promise.resolve(window.__pvRestP); await loadCuts();
    try { if (typeof ensureDetail === 'function') ensureDetail(); } catch (e) {}
    BY = null; msg(''); side();
    const ok = []; for (const p of K.pieces) { if (byId().get(p.id) && await spr(p)) ok.push(p); }
    K.pieces = ok;
    if (!K.pieces.length) {   /* a first visit lays the board's own works out; an empty board gets a deal to start from */
      const ids = boardIds();
      for (const id of ids) { if (K.pieces.length >= 9) break; if (await sprite(id, true)) K.pieces.push({ id, whole: 1, f: 0, r: 0 }); }
      if (K.pieces.length) { relayAll(); save(); draw(); side(); }
      else await deal();
    } else { draw(); side(); }
  }
  function close() {
    if (!root || root.hidden) return; root.hidden = true; document.documentElement.style.overflow = ''; sel = -1;
    try { if (location.hash === '#cut') history.replaceState(history.state, '', location.pathname + location.search); } catch (e) {}
    if (dirty) { dirty = 0; try { if (state.onlySaved) filterWorks(true); } catch (e) {} }
  }
  window.pvCut = { open, close, deal, add, state: () => K, board: () => BOARD, sprite };
  // #cut arrivals open the Studio room on Collage (20 Dec 2026): pvDoors routes them to js/room.js
})();
