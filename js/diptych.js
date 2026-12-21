// Loaded on demand by window.pvLoad (pvDoors in index.html). Its icon, tips and routing live in pvDoors.
// ---- The diptych (9 Dec 2026): a picture on one side, a line on the other, credits under both. ----
// Pairs come from data/diptych.json (tools/pairs/build_diptych.py): ten per lane for every work, chosen by a hidden
// feeling fingerprint and tuned on Paul's scored test sheet. Nothing here is written: it only decides what sits together.
// 10 Dec 2026 (Paul: polish it for how people will use it): pictures cross-fade in, lines arrive word by word, and
// Save & share opens a sheet of finished pieces: Story 9:16, Post 4:5, Square, Wide; Dark, Paper or Full bleed;
// download, copy, the phone's share sheet, or a short video clip that builds the pair.
(function diptych() {
  const lb = document.getElementById('lightbox');
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const calm = () => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Paul, 9 Dec 2026: four lanes (Same moment folded into Echo; From Saved, Save pair and Copy link gone). It is for finding
  // inspiration and saving the image. Each side locks on its own; Spin changes every side that is not locked.
  const LANE_NAMES = { echo: 'Echo', clash: 'Clash', mood: 'Mood', chance: 'Chance' };
  const LANE_TIPS = { echo: 'The same thing, seen and said', clash: 'Opposite feelings on a shared subject', mood: 'The same feeling, a different subject',
    chance: 'A surprise that still fits' };
  let D = null, ix = null, nc = null, P = null;
  const v = () => ((document.querySelector('script[src*="data/wall.js"]') || {}).src || '').split('?')[1] || '';
  function load() {
    if (P) return P;
    P = window.__pvRestP.then(() => fetch('data/diptych.json?' + v())).then(r => r.json()).then(j => {
      D = j; ix = new Map(j.ids.map((k, i) => [k, i])); nc = new Set(j.nc || []);
    }).catch(() => { P = null; });
    return P;
  }
  let byId = null;
  const work = (id) => { if (!byId || byId.size < SEED_WORKS.length) byId = new Map(SEED_WORKS.map(w => [w.id, w])); return byId.get(id); };
  const isLit = (w) => w && w.itemType === 'literature';
  const yearOf = (w) => { const d = String(w.dateLabel || w.date || ''); if (/uncertain/i.test(d)) return ''; return d.split(/[;(]/)[0].replace(/^(Printed|Translated)\s+/i, '').replace(/^By\b/, 'by').trim(); };

  // state: art and lit are the two works; lock says which sides stay put; seed is the side the other is matched to
  const S = { art: null, lit: null, seed: 'art', lock: { art: true, lit: false }, lane: 'echo', pos: 0, list: [] };
  const el = document.createElement('div'); el.className = 'pv-dip'; el.hidden = true;
  el.innerHTML = '<button type="button" class="pv-dip-x" aria-label="Close">×</button>' +
    '<div class="pv-dip-stage"><div class="pv-dip-side pv-dip-art"><button type="button" class="pv-dip-lock" data-lock="art"></button><img alt=""></div>' +
    '<div class="pv-dip-side pv-dip-words"><button type="button" class="pv-dip-lock" data-lock="lit"></button><div class="pv-dip-q"></div></div></div>' +
    '<div class="pv-dip-cred"><div data-c="art"></div><div data-c="lit"></div></div>' +
    '<div class="pv-dip-note"></div><div class="pv-dip-bar"></div>' +
    '<div class="pv-dx" hidden><div class="pv-dx-in">' +
      '<div class="pv-dx-pv"><canvas></canvas><div class="pv-dx-msg"></div></div>' +
      '<div class="pv-dx-side">' +
        '<div class="pv-dx-h">Format</div><div class="pv-dx-g" data-g="fmt"></div>' +
        '<div class="pv-dx-h">Look</div><div class="pv-dx-g" data-g="look"></div>' +
        (window.pvMarkHtml ? window.pvMarkHtml() : '') +
        '<div class="pv-dx-acts">' +
          '<button type="button" class="pv-dx-main" data-x="download">Download image</button>' +
          '<button type="button" data-x="share" hidden>Share…</button>' +
          '<button type="button" data-x="copy">Copy image</button>' +
          '<button type="button" data-x="video">Make a video clip</button>' +
        '</div>' +
        '<div class="pv-dx-note"></div>' +
        '<button type="button" class="pv-dx-back" data-x="back">Back to the pair</button>' +
      '</div></div></div>';
  document.body.appendChild(el);
  const img = el.querySelector('.pv-dip-art img'), q = el.querySelector('.pv-dip-q'), bar = el.querySelector('.pv-dip-bar'), note = el.querySelector('.pv-dip-note');
  const credEls = { art: el.querySelector('[data-c="art"]'), lit: el.querySelector('[data-c="lit"]') };

  function candidates() {
    const seedW = S[S.seed]; if (!seedW) return [];
    const i = ix && ix.get(seedW.id); if (i == null) return [];
    const li = D.lanes.indexOf(S.lane);
    let a = (D.p[i][li] || []).map(k => D.ids[k]).filter(id => { const w = work(id); return w && !w._broken; });
    if (S.lane === 'chance') a = a.sort(() => Math.random() - .5);
    return a;
  }
  function drawBar() {
    const lanes = (D ? D.lanes : []).filter(l => LANE_NAMES[l]);
    bar.innerHTML = lanes.map(l => `<button type="button" data-lane="${l}" data-tip="${esc(LANE_TIPS[l])}" class="${S.lane === l ? 'on' : ''}">${LANE_NAMES[l]}</button>`).join('') +
      '<span class="pv-dip-sep"></span><button type="button" class="pv-dip-spin" data-a="spin" data-tip="Changes every side that is not locked (space bar)">Spin</button>' +
      '<button type="button" data-a="image" data-tip="Story, post, square or wide, as an image or a short clip">Save &amp; share</button>';
  }
  function artCredit(w) {
    return `<b>${esc(w.title)}</b><br>${esc([w.artist, yearOf(w)].filter(Boolean).join(', '))}` +
      (w.museum ? '<br>' + esc(w.museum) : '') + (w.photoCredit ? '<br>Photo: ' + esc(w.photoCredit) : '');
  }
  function litCredit(w) {
    return `<b>${esc(w.title)}</b><br>${esc([w.artist, yearOf(w)].filter(Boolean).join(', '))}` + (w.translator ? '<br>Translated by ' + esc(w.translator) : '');
  }

  // ---- motion in the tool: the picture cross-fades, the line arrives a word at a time, the credits follow ----
  let imgTok = 0, qTok = 0, credTok = { art: 0, lit: 0 }, first = false;
  function showImg(a) {
    if (img.dataset.id === a.id) return;
    const t = ++imgTok; img.dataset.id = a.id;
    const n = new Image(); n.src = a.imageUrl;
    const ready = (n.decode ? n.decode() : Promise.resolve()).catch(() => {});
    const had = !!img.getAttribute('src');
    if (had && !calm()) img.classList.add('pv-out');
    Promise.all([ready, new Promise(r => setTimeout(r, had && !calm() ? 200 : 0))]).then(() => {
      if (t !== imgTok) return;
      img.classList.remove('pv-in', 'pv-out'); img.src = a.imageUrl; img.alt = [a.title, a.artist].filter(Boolean).join(', ');
      if (!calm()) { void img.offsetWidth; img.classList.add('pv-in'); }
    });
  }
  function quoteHTML(text, d0) {
    let k = 0; const lines = String(text || '').split('\n'); const total = String(text || '').split(/\s+/).filter(Boolean).length;
    const step = Math.min(55, 650 / Math.max(1, total));
    return lines.map(ln => '<span class="pv-dq-l">' + (ln.split(/(\s+)/).map(p => /^\s+$/.test(p) || !p ? p : `<span class="pv-dq-w" style="animation-delay:${Math.round(d0 + (k++) * step)}ms">${esc(p)}</span>`).join('') || '&nbsp;') + '</span>').join('');
  }
  function showQuote(l, force) {
    const id = l ? l.id : '';
    if (q.dataset.id === id && !force) return;
    const t = ++qTok, had = q.dataset.id != null && q.dataset.id !== '';
    q.dataset.id = id;
    const put = () => { if (t !== qTok) return; q.classList.remove('pv-out'); q.scrollTop = 0; q.innerHTML = l ? quoteHTML(l.hook || '', calm() ? 0 : (first ? 380 : 60)) : ''; q.classList.toggle('pv-anim', !calm()); };
    if (had && !calm()) { q.classList.add('pv-out'); setTimeout(put, 180); } else put();
  }
  function showCred(side, w) {
    const e = credEls[side], id = w ? w.id : '';
    if (e.dataset.id === id) return; const t = ++credTok[side]; e.dataset.id = id;
    const html = w ? (side === 'art' ? artCredit(w) : litCredit(w)) : '';
    if (calm()) { e.innerHTML = html; return; }
    e.classList.add('pv-out');
    setTimeout(() => { if (t !== credTok[side]) return; e.innerHTML = html; e.classList.remove('pv-out'); }, e.innerHTML ? 200 : 0);
  }
  function draw() {
    const a = S.art, l = S.lit;
    el.querySelectorAll('.pv-dip-lock').forEach(b => { const on = !!S.lock[b.dataset.lock]; b.classList.toggle('on', on); b.textContent = on ? 'Locked' : 'Lock'; });
    const sp = bar.querySelector('.pv-dip-spin'); if (sp) sp.disabled = S.lock.art && S.lock.lit;
    if (a) showImg(a);
    showQuote(l); showCred('art', a); showCred('lit', l); first = false;
    note.textContent = (S.lock.art && S.lock.lit) ? 'Both sides are locked. Unlock one to spin.' : !S.list.length ? 'Nothing in this lane for this work yet.'
      : (l && nc && nc.has(l.id)) ? 'This line is free for non-commercial use only.' : '';
    bar.querySelectorAll('[data-lane]').forEach(b => b.classList.toggle('on', b.dataset.lane === S.lane));
    try { history.replaceState(null, '', location.pathname + location.search + '#d=' + (a ? a.id : '') + '~' + (l ? l.id : '')); } catch (e) {}
  }
  function setOther(id) { const w = work(id); if (!w) return; if (S.seed === 'art') S.lit = w; else S.art = w; }
  function pickLane(lane) {
    S.lane = lane; S.list = candidates(); S.pos = 0;
    if (S.list.length) setOther(S.list[0]);
    draw();
  }
  // a fresh starting work when both sides spin: a known picture, or a known line, half the time each
  function freshSeed() {
    const want = Math.random() < 0.5 ? 'art' : 'lit';
    let pool = D.ids.filter(id => { const w = work(id); return w && !w._broken && !w.isDetail && (isLit(w) ? 'lit' : 'art') === want && (want === 'art' ? (w.taste || 0) >= 45 : (w.fame || 0) >= 45); });
    if (pool.length < 50) pool = D.ids.filter(id => { const w = work(id); return w && !w._broken && (isLit(w) ? 'lit' : 'art') === want; });
    for (let t = 0; t < 20; t++) { const w = work(pool[Math.floor(Math.random() * pool.length)]); S.seed = want; S[want] = w; if (candidates().length) return; }
  }
  function spin() {
    if (S.lock.art && S.lock.lit) return;
    if (!S.lock.art && !S.lock.lit) {
      // both sides free: a new work on one side, then one of its best few in this lane on the other
      freshSeed(); S.list = candidates(); S.pos = Math.floor(Math.random() * Math.min(3, S.list.length || 1));
      if (S.list.length) setOther(S.list[S.pos]);
    } else {
      const keep = S.lock.art ? 'art' : 'lit';
      if (S.seed !== keep) { S.seed = keep; S.list = candidates(); S.pos = -1; }
      if (!S.list.length) return;
      S.pos = (S.pos + 1) % S.list.length; setOther(S.list[S.pos]);
    }
    draw();
  }
  let backHash = '';
  let oTok = 0;   // a pair still loading when the visitor moves on must not open over the next tool
  async function open(w, other) {
    const t = ++oTok; await load(); if (!D || t !== oTok) return;
    backHash = backHash || (location.hash.startsWith('#d=') ? '' : location.hash);
    S.seed = isLit(w) ? 'lit' : 'art'; S[S.seed] = w; S[S.seed === 'art' ? 'lit' : 'art'] = null;
    S.lock = { art: S.seed === 'art', lit: S.seed === 'lit' };
    // start clean, so the first pair arrives the same way every time
    img.removeAttribute('src'); img.dataset.id = ''; q.dataset.id = ''; q.innerHTML = ''; Object.values(credEls).forEach(e => { e.dataset.id = ''; e.innerHTML = ''; });
    first = true; el.hidden = false; document.documentElement.style.overflow = 'hidden'; drawBar();
    if (other) { setOther(other.id); S.lane = 'echo'; S.list = candidates(); S.pos = Math.max(0, S.list.indexOf(other.id)); draw(); }
    else pickLane('echo');
  }
  function close() {
    closeSheet(); el.hidden = true; document.documentElement.style.overflow = '';
    try { history.replaceState(null, '', location.pathname + location.search + backHash); } catch (e) {}
    backHash = '';
  }

  // ---- finished pieces: the export sheet ----
  // Formats are the sizes people post at; looks are the house dark, the favicon's cream, and the picture to the edges.
  const FMT = { story: { n: 'Story', s: '9:16', W: 1080, H: 1920 }, post: { n: 'Post', s: '4:5', W: 1080, H: 1350 },
    square: { n: 'Square', s: '1:1', W: 1080, H: 1080 }, wide: { n: 'Wide', s: '16:10', W: 2400, H: 1500, vW: 1920, vH: 1200 } };
  const LOOK = { dark: { n: 'Dark', bg: '#0b0b0c', fg: '#eceae4', mute: 'rgba(236,234,228,.56)' },
    paper: { n: 'Paper', bg: '#f1ece3', fg: '#161514', mute: 'rgba(22,21,20,.56)' },
    bleed: { n: 'Full bleed', bg: '#0b0b0c', fg: '#eceae4', mute: 'rgba(236,234,228,.6)', bleed: true },
    // 12 Dec 2026 (Paul: fold the tools): Quote as image lives here now, as the pair without its picture
    line: { n: 'Line only', bg: '#0b0b0c', fg: '#eceae4', mute: 'rgba(236,234,228,.56)', noPic: true } };
  let X = { fmt: 'post', look: 'dark' };
  try { const sv = JSON.parse(localStorage.getItem('pvDipExport') || '{}'); if (FMT[sv.fmt]) X.fmt = sv.fmt; if (LOOK[sv.look]) X.look = sv.look; } catch (e) {}
  const sheet = el.querySelector('.pv-dx'), pvc = sheet.querySelector('canvas'), msg = sheet.querySelector('.pv-dx-msg'), xnote = sheet.querySelector('.pv-dx-note');
  const canFiles = (f) => { try { return !!(navigator.canShare && navigator.share && navigator.canShare({ files: [f] })); } catch (e) { return false; } };

  function loadImg(src) { return new Promise((res, rej) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => res(i); i.onerror = rej; i.src = window.pvCors ? window.pvCors(src) : src; }); }
  // a sharper file for the export where the holder serves a bounded larger size; the screen file otherwise
  const picCache = new Map();
  function getPic(w) {
    if (picCache.has(w.id)) return picCache.get(w.id);
    let big = null; try { big = window.pvBigSrc ? window.pvBigSrc(w, 1) : null; } catch (e) {}
    if (big && !/(\/1920px-|\/2400,\/|\/jpg\/2000\/)/.test(big)) big = null;
    const timed = (p, ms) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(new Error('slow')), ms))]);
    const p = (big ? timed(loadImg(big), 7000).catch(() => loadImg(w.imageUrl)) : loadImg(w.imageUrl));
    picCache.set(w.id, p); p.catch(() => picCache.delete(w.id));
    if (picCache.size > 12) picCache.delete(picCache.keys().next().value);
    return p;
  }
  function wrap(x, text, maxW) {
    const out = []; String(text).split(/\n/).forEach(par => { const ws = par.split(/\s+/).filter(Boolean); let line = ''; if (!ws.length) { out.push(''); return; }
      ws.forEach(wd => { const t = line ? line + ' ' + wd : wd; if (x.measureText(t).width > maxW && line) { out.push(line); line = wd; } else line = t; }); out.push(line); });
    return out;
  }
  const qFont = (px) => `italic 400 ${px}px "Cormorant Garamond", Georgia, serif`;
  // the largest size at which the line fits the box; null if even the smallest is too tall
  function fitQuote(x, text, maxW, maxH, hi, lo) {
    for (let px = hi; px >= lo; px *= 0.95) { x.font = qFont(px); const lines = wrap(x, text, maxW); if (lines.length * px * 1.28 <= maxH) return { px, lines, h: lines.length * px * 1.28, w: Math.max(...lines.map(t => x.measureText(t).width)) }; }
    return null;
  }
  function ellipsize(x, t, maxW) { if (x.measureText(t).width <= maxW) return t; while (t.length > 4 && x.measureText(t + '…').width > maxW) t = t.slice(0, -1); return t.trim() + '…'; }
  function tracked(x, t, X0, y, tr, align) {
    const w = [...t].reduce((s, ch) => s + x.measureText(ch).width + tr, -tr); let cx = align === 'right' ? X0 - w : X0;
    [...t].forEach(ch => { x.fillText(ch, cx, y); cx += x.measureText(ch).width + tr; }); return w;
  }
  // lay a pair out once for a format and a look; paint() draws it at any moment of the clip
  async function prepare(fmtK, lookK, video) {
    const a = S.art, l = S.lit, F = FMT[fmtK], K = LOOK[lookK];
    const W = video && F.vW ? F.vW : F.W, H = video && F.vH ? F.vH : F.H, wide = W > H;
    try { await Promise.all([document.fonts.load(qFont(60)), document.fonts.load('500 30px "Cormorant Garamond"'), document.fonts.load('400 24px Inter'), document.fonts.load('500 24px Inter')]); } catch (e) {}
    const pic = K.noPic ? null : await getPic(a);
    const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d');
    const u = Math.min(W, H) / 1080, m = (wide ? 96 : 76) * u, foot = 92 * u, iw = pic ? pic.naturalWidth : 1, ih = pic ? pic.naturalHeight : 1;
    const L = { W, H, K, pic, wide, u, m, foot, text: l.hook || '', writer: l.artist || '' };
    const avail = H - m * 2 - foot;
    if (K.noPic) {
      // the line alone, as large as it fits, a little above the middle
      const qw = W - m * 2 * (wide ? 2.2 : 1.15), f = fitQuote(x, L.text, qw, avail * 0.78, (wide ? 92 : 84) * u, 30 * u) || fitQuote(x, L.text, qw, avail, 30 * u, 15 * u) || { px: 15 * u, lines: wrap(x, L.text, qw), h: avail * 0.8 };
      L.q = { x: (W - qw) / 2, w: qw, ...f, y: m + (avail - f.h - 50 * u) * 0.48 };
    } else if (K.bleed) {
      // the picture runs to the edges and fades into the dark under the words
      if (wide) {
        const pw = W * 0.6; L.pr = { x: 0, y: 0, w: pw, h: H, fade: 'right' };
        const qx = pw - W * 0.02, qw = W - qx - m; const f = fitQuote(x, L.text, qw, avail * 0.8, 70 * u, 30 * u) || fitQuote(x, L.text, qw, avail, 30 * u, 18 * u);
        L.q = { x: qx, w: qw, ...f, y: m + (avail - f.h - 50 * u) * 0.5 };
      } else {
        const f = fitQuote(x, L.text, W - m * 2, H * 0.4, 66 * u, 30 * u) || fitQuote(x, L.text, W - m * 2, H * 0.5, 30 * u, 18 * u);
        const qBottom = H - m - foot - 52 * u, qTop = qBottom - f.h;
        L.q = { x: m, w: W - m * 2, ...f, y: qTop };
        L.pr = { x: 0, y: 0, w: W, h: Math.min(H, qTop + H * 0.06), fade: 'down' };
      }
      const r = L.pr, s = Math.max(r.w / iw, r.h / ih); L.src = { s, ox: (r.w - iw * s) / 2, oy: (r.h - ih * s) * (wide ? 0.5 : 0.3) };
    } else if (wide) {
      const half = W / 2, bw = half - m * 1.25, bh = avail, s = Math.min(bw / iw, bh / ih), pw = iw * s, ph = ih * s;
      L.pr = { x: m + (bw - pw) / 2, y: m + (bh - ph) / 2, w: pw, h: ph };
      const qx = half + m * 0.5, qw = W - qx - m; const f = fitQuote(x, L.text, qw, bh * 0.8, 64 * u, 26 * u) || fitQuote(x, L.text, qw, bh, 26 * u, 16 * u);
      L.q = { x: qx, w: qw, ...f, y: m + (bh - f.h - 50 * u) / 2 };
    } else {
      // tall: the picture on top, the line under it; the picture gives way when the line is long
      const cw = W - m * 2, gap = 64 * u, att = 52 * u; let best = null;
      for (let fr = 0.62; fr >= 0.3; fr -= 0.04) {
        const s = Math.min(cw / iw, (avail * fr) / ih), pw = iw * s, ph = ih * s, qw = Math.max(pw, cw * 0.8);
        const f = fitQuote(x, L.text, qw, avail - ph - gap - att, 62 * u, 34 * u);
        if (f) { best = { pw, ph, qw, f }; break; }
      }
      if (!best) { const s = Math.min(cw / iw, (avail * 0.3) / ih), pw = iw * s, ph = ih * s, qw = cw; best = { pw, ph, qw, f: fitQuote(x, L.text, qw, avail - ph - gap - att, 34 * u, 15 * u) || { px: 15 * u, lines: wrap(x, L.text, qw), h: avail - ph - gap - att, w: qw } }; }
      const { pw, ph, qw, f } = best, group = ph + gap + f.h + att, top = m + Math.max(0, (avail - group) * 0.45);
      L.pr = { x: (W - pw) / 2, y: top, w: pw, h: ph };
      L.q = { x: (W - qw) / 2, w: qw, ...f, y: top + ph + gap };
    }
    // credits: one line per side, titles bright, the rest quiet; the photo credit and translator stay, as the licences ask
    x.font = `400 ${17 * u}px Inter, -apple-system, sans-serif`;
    const ac = [[a.title, 1], [' · ' + [a.artist, yearOf(a)].filter(Boolean).join(', '), 0]], lc = [[l.title, 1], [' · ' + [l.artist, yearOf(l)].filter(Boolean).join(', '), 0]];
    if (a.photoCredit) ac.push([' · Photo: ' + a.photoCredit, 0]); if (l.translator) lc.push([' · Translated by ' + l.translator, 0]);
    L.cred = K.noPic ? [lc] : [ac, lc];
    L.D = Math.min(12, Math.max(6.5, 1.2 + L.q.lines.length * 0.22 + 0.8 + 3.8));
    return L;
  }
  const ease = (t) => t <= 0 ? 0 : t >= 1 ? 1 : 1 - Math.pow(1 - t, 3);
  function paint(x, L, t) {
    const { W, H, K, pic, u, m, foot } = L, fin = t == null, at = (s0, d) => fin ? 1 : ease((t - s0) / d);
    x.save(); x.fillStyle = K.bg; x.fillRect(0, 0, W, H);
    // the picture: fades up with a slow push in
    const r = L.pr || { x: 0, y: 0, w: 0, h: 0 }, pa = at(0, 1.4), z = fin ? 1 : 1.045 - 0.045 * ease(t / L.D);
    if (pic) { x.globalAlpha = pa; x.save(); x.beginPath(); x.rect(r.x, r.y, r.w, r.h); x.clip();
    const cx = r.x + r.w / 2, cy = r.y + r.h / 2; x.translate(cx, cy); x.scale(z, z); x.translate(-cx, -cy);
    if (L.src) x.drawImage(pic, r.x + L.src.ox, r.y + L.src.oy, pic.naturalWidth * L.src.s, pic.naturalHeight * L.src.s);
    else x.drawImage(pic, r.x, r.y, r.w, r.h);
    x.restore(); x.globalAlpha = 1; }
    if (pic && r.fade) {
      const g = r.fade === 'down' ? x.createLinearGradient(0, r.h * 0.5, 0, r.h) : x.createLinearGradient(r.w * 0.55, 0, r.w, 0);
      g.addColorStop(0, 'rgba(11,11,12,0)'); g.addColorStop(0.6, 'rgba(11,11,12,.72)'); g.addColorStop(1, K.bg);
      x.fillStyle = g; x.fillRect(r.x, r.y, r.w, r.h);
      if (r.fade === 'down') { x.fillStyle = K.bg; x.fillRect(0, r.h - 1, W, H - r.h + 1); }
    }
    // the line, one row at a time, rising into place
    const Q = L.q, lh = Q.px * 1.28; x.font = qFont(Q.px); x.textBaseline = 'alphabetic'; x.fillStyle = K.fg;
    if (K.bleed) { x.shadowColor = 'rgba(0,0,0,.35)'; x.shadowBlur = 18 * u; }
    Q.lines.forEach((ln, i) => { const k = at(1.1 + i * 0.22, 0.8); if (!k) return; x.globalAlpha = k; x.fillText(ln, Q.x, Q.y + i * lh + Q.px * 0.98 + (1 - k) * 0.35 * lh); });
    x.shadowBlur = 0; x.shadowColor = 'transparent';
    const after = 1.1 + Q.lines.length * 0.22 + 0.5;
    // the writer, under the line
    x.globalAlpha = at(after, 0.8); x.font = `500 ${15 * u}px Inter, -apple-system, sans-serif`; x.fillStyle = K.mute;
    if (L.writer) tracked(x, L.writer.toUpperCase(), Q.x, Q.y + Q.h + 40 * u, 2.4 * u, 'left');
    // the footer: credits left, the wordmark right
    x.globalAlpha = at(after + 0.2, 0.9);
    const fy = H - m, fs = 17 * u, wm = `500 ${26 * u}px "Cormorant Garamond", Georgia, serif`;
    x.font = wm; const wmW = tracked(x, '', 0, 0, 0) || [...'THE OPEN ARTCHIVE'].reduce((s, ch) => s + x.measureText(ch).width + 3.4 * u, 0);
    if (!window.pvMark || window.pvMark()) { x.fillStyle = K.fg; tracked(x, 'THE OPEN ARTCHIVE', W - m, fy, 3.4 * u, 'right'); }   // the switch: 19 Dec 2026
    x.fillStyle = K.mute; x.fillRect(m, fy - fs * 1.6 * 2 - 10 * u, 28 * u, Math.max(1, u));
    x.font = `400 ${fs}px Inter, -apple-system, sans-serif`;
    const room = W - m * 2 - wmW - 40 * u;
    L.cred.forEach((parts, i) => {
      let xx = m, left = room; const y = fy - fs * 1.6 * (L.cred.length - 1 - i);
      parts.forEach(([s, bright]) => { if (left < 20 * u) return; const tt = ellipsize(x, s, left); x.fillStyle = bright ? K.fg : K.mute; x.fillText(tt, xx, y); const w = x.measureText(tt).width; xx += w; left -= w; });
    });
    x.restore();
  }
  document.addEventListener('artchive:mark', () => { if (typeof sheet !== 'undefined' && sheet && !sheet.hidden) preview(false); });
  async function renderFinal(fmtK, lookK) { const L = await prepare(fmtK, lookK); const c = document.createElement('canvas'); c.width = L.W; c.height = L.H; paint(c.getContext('2d'), L); return c; }
  const clean = (s) => String(s || '').replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim();
  const fname = (ext) => (LOOK[X.look].noPic ? [clean(S.lit.title), clean(S.lit.artist), clean(S.lit.dateLabel)].filter(Boolean).join(', ') : clean(S.art.title) + ' + ' + clean(S.lit.title)).slice(0, 110) + ' (' + FMT[X.fmt].n.toLowerCase() + ').' + ext;
  function download(blob, name) {
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  }
  // the preview: drawn at the format's own shape, played once when the sheet opens
  let pvTok = 0, pvL = null, raf = 0;
  async function preview(play) {
    const t = ++pvTok; cancelAnimationFrame(raf); msg.textContent = ''; sheet.classList.add('pv-busy');
    let L; try { L = await prepare(X.fmt, X.look); } catch (e) { if (t !== pvTok) return; sheet.classList.remove('pv-busy'); pvL = null; msg.textContent = "This museum's server won't let the picture be redrawn here, so it can't be saved as a piece. The picture itself is still free to download from its page."; setActs(false); return; }
    if (t !== pvTok) return; sheet.classList.remove('pv-busy'); pvL = L; setActs(true);
    pvc.width = L.W; pvc.height = L.H; sheet.querySelector('.pv-dx-pv').style.setProperty('--ar', L.W / L.H);
    const x = pvc.getContext('2d');
    if (!play || calm()) { paint(x, L); return; }
    const t0 = performance.now(), dur = Math.min(L.D, 1.1 + L.q.lines.length * 0.22 + 2.2);
    const step = (now) => { if (t !== pvTok) return; const s = (now - t0) / 1000; paint(x, L, Math.min(s, L.D)); if (s < dur) raf = requestAnimationFrame(step); else paint(x, L); };
    raf = requestAnimationFrame(step);
  }
  function setActs(ok) { sheet.querySelectorAll('[data-x]').forEach(b => { if (b.dataset.x !== 'back') b.disabled = !ok; }); }
  function drawOpts() {
    const opt = (g, k, o, sub) => `<button type="button" data-${g}="${k}" class="${X[g] === k ? 'on' : ''}">${o}${sub ? `<span>${sub}</span>` : ''}</button>`;
    sheet.querySelector('[data-g="fmt"]').innerHTML = Object.entries(FMT).map(([k, f]) => opt('fmt', k, f.n, f.s)).join('');
    sheet.querySelector('[data-g="look"]').innerHTML = Object.entries(LOOK).map(([k, f]) => opt('look', k, f.n)).join('');
    xnote.textContent = (S.lit && nc && nc.has(S.lit.id)) ? 'This line is free for non-commercial use only: fine to post, not to sell.' : '';
  }
  function openSheet() {
    if (!S.lit || (!S.art && !LOOK[X.look].noPic)) return;
    drawOpts(); sheet.hidden = false; el.classList.add('pv-dx-on');
    // a share sheet only where the phone or browser can take a file
    const sh = sheet.querySelector('[data-x="share"]'); sh.hidden = !canFiles(new File([new Blob(['x'], { type: 'image/png' })], 'x.png', { type: 'image/png' }));
    sheet.querySelector('[data-x="copy"]').hidden = !(navigator.clipboard && window.ClipboardItem);
    sheet.querySelector('[data-x="video"]').hidden = !(window.MediaRecorder && HTMLCanvasElement.prototype.captureStream);
    preview(true);
  }
  let lookWas = null;
  async function quote(w) { await open(w); if (!S.lit) return; lookWas = X.look; X.look = 'line'; openSheet(); }
  function closeSheet() { if (lookWas) { X.look = lookWas; lookWas = null; } if (sheet.hidden) return; pvTok++; recTok++; cancelAnimationFrame(raf); sheet.hidden = true; el.classList.remove('pv-dx-on'); }
  const flash = (b, t, back) => { const o = back || b.dataset.label || b.textContent; b.dataset.label = o; b.textContent = t; clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = o; }, 2400); };
  async function blobOf(type) { const c = await renderFinal(X.fmt, X.look); return new Promise(r => c.toBlob(r, type, type === 'image/jpeg' ? 0.93 : undefined)); }
  // the clip: the same piece, built in real time on a canvas and recorded (mp4 where the browser records it, else webm)
  let recTok = 0;
  async function record(b) {
    const types = ['video/mp4;codecs=avc1.42E01E', 'video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9', 'video/webm'];
    const mime = types.find(t => { try { return MediaRecorder.isTypeSupported(t); } catch (e) { return false; } }) || '';
    const L = await prepare(X.fmt, X.look, true), c = document.createElement('canvas'); c.width = L.W; c.height = L.H; const x = c.getContext('2d'); paint(x, L, 0);
    const stream = c.captureStream(30), rec = new MediaRecorder(stream, mime ? { mimeType: mime, videoBitsPerSecond: 10e6 } : { videoBitsPerSecond: 10e6 });
    const chunks = []; rec.ondataavailable = (e) => { if (e.data && e.data.size) chunks.push(e.data); };
    const t = ++recTok, done = new Promise(r => { rec.onstop = r; });
    rec.start(250); const t0 = performance.now();
    await new Promise(res => { const step = (now) => { const s = (now - t0) / 1000; paint(x, L, Math.min(s, L.D)); if (t !== recTok) { res(); return; } b.textContent = 'Recording ' + Math.max(0, Math.ceil(L.D - s)) + ' s'; if (s < L.D + 0.25) requestAnimationFrame(step); else res(); }; requestAnimationFrame(step); });
    rec.stop(); await done; stream.getTracks().forEach(tr => tr.stop());
    if (t !== recTok) return null;
    const type = (rec.mimeType || mime || 'video/webm').split(';')[0];
    return new File([new Blob(chunks, { type })], fname(type === 'video/mp4' ? 'mp4' : 'webm'), { type });
  }
  sheet.addEventListener('click', async (e) => {
    e.stopPropagation();
    if (e.target === sheet) { closeSheet(); return; }
    const f = e.target.closest('[data-fmt]'), k = e.target.closest('[data-look]');
    if (f || k) { if (f) X.fmt = f.dataset.fmt; if (k) { X.look = k.dataset.look; lookWas = null; } try { localStorage.setItem('pvDipExport', JSON.stringify(X)); } catch (er) {} drawOpts(); preview(false); return; }
    const b = e.target.closest('[data-x]'); if (!b || b.disabled) return;
    const a = b.dataset.x;
    if (a === 'back') { closeSheet(); return; }
    if (a === 'replay') { preview(true); return; }
    try {
      if (a === 'download') { b.textContent = 'Making…'; const bl = await blobOf('image/jpeg'); download(bl, fname('jpg')); flash(b, 'Saved', 'Download image'); }
      else if (a === 'copy') { const bl = await blobOf('image/png'); await navigator.clipboard.write([new ClipboardItem({ 'image/png': bl })]); flash(b, 'Copied', 'Copy image'); }
      else if (a === 'share') { const bl = await blobOf('image/png'); const file = new File([bl], fname('png'), { type: 'image/png' }); await navigator.share({ files: [file], title: S.art.title + ' + ' + S.lit.title }); }
      else if (a === 'video') {
        if (b.dataset.busy) { recTok++; return; }
        b.dataset.busy = '1'; const file = await record(b); delete b.dataset.busy; b.textContent = 'Make a video clip';
        if (!file) return;
        if (canFiles(file)) { try { await navigator.share({ files: [file], title: S.art.title + ' + ' + S.lit.title }); return; } catch (er) { if (er && er.name === 'AbortError') return; } }
        download(file, file.name); flash(b, file.type === 'video/mp4' ? 'Saved as MP4' : 'Saved as WebM', 'Make a video clip');
      }
    } catch (er) {
      if (er && er.name === 'AbortError') return;
      delete b.dataset.busy;
      flash(b, a === 'copy' ? "This browser won't copy images" : "That didn't work here", { download: 'Download image', copy: 'Copy image', share: 'Share…', video: 'Make a video clip' }[a]);
    }
  });

  el.addEventListener('click', (e) => {
    if (e.target.closest('.pv-dip-x')) { close(); return; }
    const lk = e.target.closest('.pv-dip-lock'); if (lk) {
      const side = lk.dataset.lock; S.lock[side] = !S.lock[side];
      // the side that stays is what the other is matched to
      if (S.lock[side] && !S.lock[side === 'art' ? 'lit' : 'art'] && S.seed !== side) { S.seed = side; S.list = candidates(); S.pos = Math.max(0, S.list.indexOf((S[side === 'art' ? 'lit' : 'art'] || {}).id)); }
      draw(); return; }
    const ln = e.target.closest('[data-lane]'); if (ln) { pickLane(ln.dataset.lane); return; }
    const ac = e.target.closest('[data-a]'); if (!ac) return;
    if (ac.dataset.a === 'spin') spin(); else if (ac.dataset.a === 'image') openSheet();
  });
  document.addEventListener('keydown', (e) => {
    if (el.hidden) return;
    if (!sheet.hidden) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); closeSheet(); } else if (['ArrowLeft', 'ArrowRight', ' ', 'j', 'k', 's', 'd', '/', '?'].includes(e.key)) e.stopImmediatePropagation(); return; }
    if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); }
    else if (e.key === ' ' || e.key === 'ArrowRight') { e.preventDefault(); e.stopImmediatePropagation(); spin(); }
    else if (['ArrowLeft', 'j', 'k', 's', 'd', '/', '?'].includes(e.key)) e.stopImmediatePropagation();
  }, true);

  // a #d=<art>~<line> link opens that pair
  function fromHash() {
    const m = location.hash.match(/^#d=([\w-]+)~([\w-]+)/); if (!m) return;
    window.__pvRestP.then(() => { const a = work(m[1]), l = work(m[2]); if (a && l) { backHash = ''; open(a, l); } });
  }
  fromHash(); window.addEventListener('hashchange', fromHash);
  window.pvDiptych = { cancel: () => { oTok++; }, open, quote, close, state: S, spin, openSheet, closeSheet, prepare, paint, renderFinal, record, X,
    render: () => renderFinal(X.fmt, X.look) };
})();
