// The Studio room (Paul, 19 Dec 2026: "wall, then the artwork, then the studio of the artwork"). One room holds every making
// tool: Looks (the old Studio effects), Vector, Colors, Details, Pair and Collage, down a rail on the left, with the table of
// pieces along the bottom. Print stays outside: it is the exit. The tools themselves are the same files as before
// (js/studio.js, vector.js, details.js, diptych.js, cut.js); while the room is open, html.pv-in-room moves their full-screen
// panels into the room's stage, hides their own close buttons, and the room opens and closes them as you switch.
// Two doors: Studio on an open work (the work goes on the table) and Studio in the header, which asks for a picture first
// (the table, Saved, the wall, or a search). It never reopens the last visit's picture (Paul, 21 Dec 2026). Addresses: #studio, #studio/<slug>/<tool>, and #studio/<slug>/<tool>/<settings> where settings is
// base64url JSON that the tool reads back (the room's Copy link writes it). #cut and #d= still work and land in the room.
// The table is localStorage pvTable (ids, newest first, at most 30). "Put on the table" keeps a Looks or Vector result as a
// made piece: a saved detail record (isDetail, detailOf, made) with the picture as a JPEG data address, so every tool,
// boards and Collage can use it. Like saved details, made pieces live in this browser only.
(function () {
  if (window.pvSRoom) return;
  const SVGA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">';
  const IC = {
    looks: '<path d="M4 7h9M17 7h3M4 12h3M11 12h9M4 17h11M19 17h1"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="17" r="2"/>',
    vector: '<path d="M5 19C8 9 16 15 19 5"/><rect x="3" y="17" width="4" height="4"/><rect x="17" y="3" width="4" height="4"/><path d="M9 8h6"/>',
    colors: '<rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/>',
    details: '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><rect x="9" y="9" width="6" height="6"/>',
    pair: '<rect x="2.5" y="5" width="8.5" height="14"/><path d="M2.5 16l3-3.2 2.4 2.4L11 12.4"/><rect x="13" y="5" width="8.5" height="14"/><path d="M15.5 9.5h3.5M15.5 12.2h3.5M15.5 14.9h2"/>',
    collage: '<rect x="3" y="5" width="10" height="9" transform="rotate(-6 8 9.5)"/><rect x="10" y="10" width="11" height="9" transform="rotate(5 15.5 14.5)"/>',
    print: '<rect x="3" y="3" width="18" height="18"/><rect x="7" y="7" width="10" height="10"/>'
  };
  const TOOLS = [
    ['looks', 'Looks', 'Effects and print looks: riso, halftone, stencil, dither, cross-stitch and more'],
    ['vector', 'Vector', 'Trace the picture into shapes or lines, as SVG'],
    ['colors', 'Colors', 'Its five colors as a swatch card, .ase or .css'],
    ['details', 'Details', 'Cut parts of the picture out and keep them on a board'],
    ['pair', 'Pair', 'Set the picture beside a line of writing'],
    ['collage', 'Collage', 'Lay pieces out on one sheet, from a board, the table or ready-cut']
  ];
  const TOOL = Object.fromEntries(TOOLS.map(t => [t[0], t]));
  const MAKERS = { looks: 1, vector: 1 };   // tools whose result can go on the table
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const isArt = (w) => !!(w && w.itemType !== 'literature' && w.imageUrl && !w._broken);
  const mob = () => matchMedia('(max-width: 720px)').matches;

  // ---- the library ----
  let BY = null, BS = null;
  function byId() {
    const L = (typeof SEED_WORKS !== 'undefined' && SEED_WORKS) || [], D = (typeof WORKS !== 'undefined' && WORKS) || [], n = L.length + D.length;
    if (!BY || BY._n !== n) { BY = new Map(); L.forEach(w => BY.set(w.id, w)); D.forEach(w => { if (w && !BY.has(w.id)) BY.set(w.id, w); }); BY._n = n; BS = null; }
    return BY;
  }
  function bySlug(s) {
    if (!s) return null; byId();
    if (!BS) { BS = new Map(); for (const w of BY.values()) if (w.slug) BS.set(w.slug, w); }
    return BS.get(s) || BY.get(s) || null;
  }
  const rootOf = (w) => (w && w.detailOf && byId().get(w.detailOf)) || w;
  const slugOf = (w) => { const r = rootOf(w); return (r && (r.slug || r.id)) || '-'; };
  const shareable = (id) => !/-DETAIL-|-MADE-/.test(id || '');

  // ---- the table ----
  const T = {
    get() { try { const a = JSON.parse(localStorage.getItem('pvTable') || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } },
    set(a) { try { localStorage.setItem('pvTable', JSON.stringify(a.slice(0, 30))); } catch (e) {} }
  };
  function onTable(id) { if (!id) return; const a = T.get().filter(x => x !== id); a.unshift(id); T.set(a); }
  function offTable(id) { T.set(T.get().filter(x => x !== id)); }
  const tableWorks = () => T.get().map(id => byId().get(id)).filter(isArt);
  function savedWorks() { try { return [...(state.savedIds || [])].reverse().map(id => byId().get(id)).filter(isArt); } catch (e) { return []; } }
  function todayWorks() {
    let L = []; try { L = (state.currentList && state.currentList.length ? state.currentList : SEED_WORKS) || []; } catch (e) { L = []; }
    return L.filter(w => isArt(w) && !w.isDetail).slice(0, 12);
  }
  function thumb(w) {
    const u = w.imageUrl || '';
    if (/^data:/.test(u)) return u;
    try { if (typeof smallImageUrl === 'function') { const s = smallImageUrl(u); if (s) return s; } } catch (e) {}
    return u;
  }

  // ---- state ----
  const R = { open: false, tool: 'looks', w: null, back: '', tok: 0, switching: 0, chk: 0, q: '', tray: false };
  let root = null, rail, strip, trayEl, msgEl, backEl, qEl, pickEl, pickQ, pickG, putBtns = [], countEls = [];

  function build() {
    if (root) return;
    root = document.createElement('div'); root.className = 'pv-sroom'; root.hidden = true;
    root.setAttribute('role', 'dialog'); root.setAttribute('aria-label', 'Studio');
    const acts = (cls) => `<div class="pv-rm-acts ${cls}"><button type="button" class="pv-rm-a pv-rm-put" data-act="put" data-tip="Keeps what you made as a piece on the table, to use in another tool">Put on the table</button><button type="button" class="pv-rm-a" data-act="link" data-tip="Copies a link to this work in this tool, with these settings">Copy link</button></div>`;
    root.innerHTML = `<div class="pv-rm-top"><button type="button" class="pv-rm-back" data-act="close"><span aria-hidden="true">←</span> <span class="pv-rm-bk"></span></button>
      <span class="pv-rm-name">Studio</span>${acts('pv-rm-desk')}<button type="button" class="pv-rm-a pv-rm-tg" data-act="tray" aria-expanded="false">Table · <b>0</b></button>
      <button type="button" class="pv-rm-x" data-act="close" aria-label="Close the Studio">×</button></div>
      <nav class="pv-rm-rail" aria-label="Tools">${TOOLS.map(([k, n, tip]) => `<button type="button" class="pv-rm-t" data-tool="${k}" data-tip="${esc(tip)}">${SVGA}${IC[k]}</svg><b>${n}</b></button>`).join('')}
        <button type="button" class="pv-rm-t pv-rm-print" data-act="print" data-tip="Leave the Studio for Print: frame sizes, a mat, a print PDF">${SVGA}${IC.print}</svg><b>Print ↗</b></button></nav>
      <div class="pv-rm-pick" hidden><div class="pv-rm-ph"><h2>Pick a picture to start</h2><input type="search" placeholder="Search for one" aria-label="Search the archive for a picture to start with" autocomplete="off"></div><div class="pv-rm-pg"></div></div>
      <div class="pv-rm-tray"><div class="pv-rm-th"><span class="pv-rm-tl">On the table</span>${acts('pv-rm-mob')}</div>
        <div class="pv-rm-strip" role="list"></div>
        <input type="search" class="pv-rm-q" placeholder="Bring any work: search" aria-label="Search the archive for a work to bring to the table" autocomplete="off"></div>
      <div class="pv-rm-msg" role="status" hidden></div>`;
    document.body.appendChild(root);   // the message goes on body so it shows above the open tool
    rail = root.querySelector('.pv-rm-rail'); strip = root.querySelector('.pv-rm-strip'); trayEl = root.querySelector('.pv-rm-tray');
    msgEl = root.querySelector('.pv-rm-msg'); document.body.appendChild(msgEl); backEl = root.querySelector('.pv-rm-bk'); qEl = root.querySelector('.pv-rm-q');
    putBtns = [...root.querySelectorAll('.pv-rm-put')]; countEls = [...root.querySelectorAll('.pv-rm-tg b')];
    root.addEventListener('click', onClick);
    pickEl = root.querySelector('.pv-rm-pick'); pickQ = pickEl.querySelector('input'); pickG = pickEl.querySelector('.pv-rm-pg');
    const redraw = () => { drawTray(); drawPick(); };
    let qt = 0;
    [qEl, pickQ].forEach(box => {
      box.addEventListener('input', () => { clearTimeout(qt); qt = setTimeout(() => { R.q = box.value.trim(); redraw(); const q = R.q; try { const S = window.pvSem; if (q.length >= 3 && S && S.embedQuery) Promise.resolve(S.embedQuery(q, true)).then(() => { if (R.q === q && R.open) redraw(); }).catch(() => {}); } catch (e) {} }, 200); });
      box.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.stopPropagation(); if (box.value) { box.value = ''; R.q = ''; redraw(); } else box.blur(); } });
    });
  }

  function onClick(e) {
    const t = e.target.closest('[data-tool]');
    if (t) { if (mob()) setTray(false); if (t.dataset.tool !== R.tool || !visTool()) use(t.dataset.tool); return; }
    const rm = e.target.closest('[data-rm]');
    if (rm) { e.stopPropagation(); offTable(rm.dataset.rm); drawTray(); drawPick(); return; }
    const p = e.target.closest('[data-id]');
    if (p) { const w = byId().get(p.dataset.id); if (w) pickPiece(w); return; }
    const a = e.target.closest('[data-act]'); if (!a) return;
    const k = a.dataset.act;
    if (k === 'close') close();
    else if (k === 'tray') setTray(!R.tray);
    else if (k === 'put') put(a);
    else if (k === 'link') copyLink(a);
    else if (k === 'print') toPrint();
  }
  function setTray(on) { R.tray = !!on; root.classList.toggle('pv-rm-trayon', R.tray); root.querySelectorAll('.pv-rm-tg').forEach(b => b.setAttribute('aria-expanded', R.tray ? 'true' : 'false')); }

  function pickPiece(w) {
    if (R.tool === 'collage' && window.pvCut && window.pvCut.add) {   // Collage: a piece from the table goes onto the sheet
      window.pvCut.add(w.id, true, true); flash('Added to the collage.'); return;
    }
    R.w = w; onTable(w.id);
    if (mob()) setTray(false);
    if (R.q) { R.q = ''; qEl.value = ''; }
    drawTray(); use(R.tool);
  }

  // ---- the tools ----
  function visTool() { return [...document.querySelectorAll('.pv-dip:not([hidden])')].find(el => !el.classList.contains('pv-sroom')) || null; }
  function kindOf(el) {
    if (!el) return '';
    const c = el.classList;
    if (c.contains('pv-vec')) return 'vector';
    if (c.contains('pv-details')) return 'details';
    if (c.contains('pv-cut')) return 'collage';
    if (c.contains('pv-collage')) return 'sheet';
    if (c.contains('pv-studio')) { const a = el.getAttribute('aria-label') || ''; return a === 'Colors' ? 'colors' : a === 'Print' ? 'print' : 'looks'; }
    return 'pair';
  }
  function closeTools() {
    try { window.pvDiptych && window.pvDiptych.cancel(); } catch (e) {}
    document.querySelectorAll('.pv-dip:not([hidden])').forEach(el => {
      const k = kindOf(el);
      try {
        if (k === 'looks' || k === 'colors' || k === 'print') window.pvStudio && window.pvStudio.close();
        else if (k === 'vector') window.pvVector && window.pvVector.close();
        else if (k === 'details') window.pvDetails && window.pvDetails.close();
        else if (k === 'collage') window.pvCut && window.pvCut.close();
        else if (k === 'sheet') window.pvCollage && window.pvCollage.close();
        else if (k === 'pair') window.pvDiptych && window.pvDiptych.close();
      } catch (er) {}
      el.hidden = true;
    });
  }
  const until = (f, ms) => new Promise(res => { const t0 = Date.now(); (function tick() { if (f() || Date.now() - t0 > ms) return res(); setTimeout(tick, 60); })(); });

  async function use(tool, set, o) {
    o = o || {};
    if (!TOOL[tool]) tool = 'looks';
    R.tool = tool; drawRail(); drawTop();
    const w = R.w, t = ++R.tok;
    R.switching++;
    try {
      closeTools();
      msg(''); drawPick(); drawTray();
      if (picking()) { hashNow(); return; }
      if (tool === 'looks' || tool === 'colors') {
        await window.pvLoad('studio'); if (t !== R.tok) return;
        if (tool === 'looks') { if (set) applyLooks(set); else if (R.fresh) { window.pvStudio.state.fx = 'orig'; window.pvStudio.state.grp = 'tone'; } R.fresh = false; }   // each visit starts on the picture as it is; a look picked in this visit stays (21 Dec 2026)
        window.pvStudio.open(w, tool === 'looks' ? 'studio' : 'colours');
      } else if (tool === 'vector') {
        await window.pvLoad('vector'); if (t !== R.tok) return;
        window.pvVector.open(w, set || null);
      } else if (tool === 'details') {
        await window.pvLoad('details'); if (t !== R.tok) return;
        window.pvDetails.open(w, (set && Array.isArray(set.b) ? set.b : o.crops) || []);
      } else if (tool === 'pair') {
        await window.pvLoad('diptych'); if (t !== R.tok) return;
        if (set && set.x && window.pvDiptych.X) { const X = window.pvDiptych.X; ['fmt', 'look'].forEach(k => { if (set.x[k]) X[k] = set.x[k]; }); }
        const l = set && set.l && byId().get(set.l);
        window.pvDiptych.open(w, l || undefined);
      } else if (tool === 'collage') {
        await window.pvLoad('cut'); if (t !== R.tok) return;
        let b = o.board; try { if (!b) b = state.activeStack || undefined; } catch (e) {}
        const laid = window.pvCut.open(b, set && set.pieces ? set : null);
        if (o.bring && w) laid.then(() => { if (t === R.tok && R.open && !window.pvCut.state().pieces.some(p => p.id === w.id)) window.pvCut.add(w.id, true, false); }).catch(() => {});   // the work brought in lands on the sheet, whatever was laid out before
      }
      await until(() => visTool() || t !== R.tok, 10000);
    } catch (e) { if (t === R.tok) msg('That tool didn’t load. Check the connection and try again.'); }
    finally { R.switching = Math.max(0, R.switching - 1); }
    if (t !== R.tok || !R.open) return;
    if (tool === 'collage' && !visTool()) msg('');
    hashNow(); drawTop();
  }
  function applyLooks(s) {
    const st = window.pvStudio.state, L = window.pvStudio.LOOKS || [];
    const f = L.find(x => x.id === s.fx); if (!f) return;
    st.fx = f.id; st.grp = f.g; st.gfx = st.gfx || {}; st.gfx[f.g] = f.id;
    if (s.p && typeof s.p === 'object') { st.fp = st.fp || {}; st.fp[f.id] = s.p; }
    if (s.paper) st.paper = s.paper;
  }

  // the room notices when a tool closes itself (its Esc, a link out) and when a tool opens another
  const mo = new MutationObserver(() => {
    if (!R.open || R.switching || picking()) return;
    clearTimeout(R.chk);
    R.chk = setTimeout(() => {
      if (!R.open || R.switching || picking()) return;
      const v = visTool(), k = kindOf(v);
      if (!v) close();
      else if (k === 'print' || k === 'sheet') close({ keep: true });
      else if (k && k !== R.tool) { R.tool = k; drawRail(); drawTop(); hashNow(); }
    }, 90);
  });

  // ---- open and close ----
  async function open(o) {
    o = o || {}; build();
    if (!R.open) { R.fresh = true; R.back = location.hash; mo.observe(document.body, { attributes: true, attributeFilter: ['hidden'], subtree: true }); }
    const w = o.w || (o.id && byId().get(o.id)) || null;
    R.w = isArt(w) ? w : null;   // only the work that was brought in; with none, the room asks
    if (R.w) onTable(w.id);
    R.open = true; root.hidden = false; setTray(false);
    document.documentElement.classList.add('pv-in-room'); document.documentElement.style.overflow = 'hidden';
    drawTray();
    await use(o.tool || 'looks', o.set, Object.assign({ bring: !o.set }, o));   // no tool named: Looks, not whatever tool was used last
    return true;
  }
  function close(o) {
    if (!R.open) return;
    R.open = false; R.tok++; clearTimeout(R.chk); mo.disconnect();
    if (!(o && o.keep)) { R.switching++; closeTools(); R.switching--; }
    root.hidden = true; document.documentElement.classList.remove('pv-in-room');
    if (!(o && o.keep)) document.documentElement.style.overflow = '';
    const b = /^#(studio|cut|d=)/.test(R.back || '') ? '' : (R.back || '');
    try { history.replaceState(history.state, '', location.pathname + location.search + b); } catch (e) {}
    R.w = null; R.q = ''; if (qEl) qEl.value = ''; if (pickQ) pickQ.value = '';
  }
  function toPrint() {
    const w = R.w; if (!w) return;
    close();
    window.pvLoad('studio').then(() => window.pvStudio.open(w, 'print')).catch(() => {});
  }

  // ---- drawing ----
  function drawRail() { if (!rail) return; rail.querySelectorAll('[data-tool]').forEach(b => { const on = b.dataset.tool === R.tool; b.classList.toggle('on', on); if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); }); }
  function drawTop() {
    if (!root) return;
    let lb = false; try { lb = document.getElementById('lightbox').classList.contains('open'); } catch (e) {}
    const r = R.w && rootOf(R.w);
    backEl.textContent = lb && r ? r.title : 'Wall';
    const can = !!(R.w && MAKERS[R.tool]);
    putBtns.forEach(b => { b.hidden = !can; });
    const pr = rail.querySelector('.pv-rm-print'); if (pr) pr.hidden = !R.w || !!(R.w && R.w.noPrint);
    countEls.forEach(b => { b.textContent = String(tableWorks().length); });
  }
  function piece(w, cls, rmable) {
    const tag = w.made ? esc(w.made) : w.isDetail ? 'Detail' : '';
    const lab = [w.title, w.isDetail ? '' : w.artist].filter(Boolean).join(', ');
    return `<div class="pv-rm-pw" role="listitem"><button type="button" class="pv-rm-p${R.w && R.w.id === w.id ? ' on' : ''}${cls ? ' ' + cls : ''}" data-id="${esc(w.id)}" data-tip="${esc(lab)}" aria-label="${esc(lab)}"><img src="${esc(thumb(w))}" alt="" loading="lazy" decoding="async">${tag ? `<em>${tag}</em>` : ''}</button>${rmable ? `<button type="button" class="pv-rm-rm" data-rm="${esc(w.id)}" aria-label="Take ${esc(w.title)} off the table">×</button>` : ''}</div>`;
  }
  function search(q) {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean); if (!terms.length) return [];
    try { if (typeof runFiveStageArchiveSearch === 'function') { const pool = []; for (const w of byId().values()) if (isArt(w) && !w.isDetail) pool.push(w); return runFiveStageArchiveSearch(pool, q).items.slice(0, 36); } } catch (e) {}   // the wall's own search (20 Dec 2026)
    const out = [];
    for (const w of byId().values()) {
      if (!isArt(w) || w.isDetail) continue;
      const h = ((w.title || '') + ' ' + (w.artist || '') + ' ' + (w.searchTags || '')).toLowerCase();
      if (terms.every(t => h.includes(t))) { out.push(w); if (out.length >= 24) break; }
    }
    return out;
  }
  // no picture in the room yet: the stage is a choice of them (every tool but Collage works on one picture)
  const picking = () => R.open && !R.w && R.tool !== 'collage';
  function drawPick() {
    if (!pickEl) return;
    const on = picking(); pickEl.hidden = !on; root.classList.toggle('pv-rm-picking', on);
    if (!on) return;
    const seen = new Set(), sec = (n, L, rm) => { L = L.filter(w => !seen.has(w.id) && seen.add(w.id)); return L.length ? `<section><h3>${n}</h3><div>${L.map(w => piece(w, '', rm)).join('')}</div></section>` : ''; };
    if (R.q) { const L = search(R.q); pickG.innerHTML = sec('Found', L, false) || '<section><h3>Nothing found</h3></section>'; }
    else pickG.innerHTML = sec('On the table', tableWorks(), true) + sec('Saved', savedWorks().slice(0, 40), false) + sec('On the wall', todayWorks(), false);
  }
  function drawTray() {
    if (!strip) return;
    const lab = root.querySelector('.pv-rm-tl');
    if (R.q) {
      const L = search(R.q);
      lab.textContent = L.length ? 'Found' : 'Nothing found';
      strip.innerHTML = L.map(w => piece(w, '', false)).join('');
    } else {
      const tb = tableWorks(), ids = new Set(tb.map(w => w.id));
      const sv = savedWorks().filter(w => !ids.has(w.id)).slice(0, 40);
      let html = tb.map(w => piece(w, '', true)).join('');
      if (sv.length) html += `<span class="pv-rm-sep">Saved</span>` + sv.map(w => piece(w, '', false)).join('');
      if (tb.length <= 1 && !sv.length) { const td = todayWorks().filter(w => !ids.has(w.id)); if (td.length) html += `<span class="pv-rm-sep">Wall today</span>` + td.map(w => piece(w, '', false)).join(''); }
      lab.textContent = R.tool === 'collage' ? 'Tap to add' : 'On the table';
      strip.innerHTML = html;
    }
    countEls.forEach(b => { b.textContent = String(tableWorks().length); });
    const on = strip.querySelector('.pv-rm-p.on'); if (on && on.scrollIntoView) try { on.scrollIntoView({ block: 'nearest', inline: 'nearest' }); } catch (e) {}
  }
  let mt = 0;
  function msg(t) { if (!msgEl) return; msgEl.textContent = t || ''; msgEl.hidden = !t; }
  function flash(t) { msg(t); clearTimeout(mt); mt = setTimeout(() => msg(''), 2600); }

  // ---- put on the table ----
  async function put(btn) {
    const w = R.w; if (!w || !MAKERS[R.tool]) return;
    let r = null;
    try { r = R.tool === 'looks' ? (window.pvStudio.result && window.pvStudio.result()) : (window.pvVector.result && await window.pvVector.result()); } catch (e) { r = null; }
    if (!r || !r.cv) { flash(R.tool === 'looks' ? 'This picture’s host won’t let the browser redraw it, so it can’t go on the table.' : 'Still tracing. Try again in a moment.'); return; }
    let c = r.cv; const k = Math.min(1, 1400 / Math.max(c.width, c.height));
    if (k < 1) { const s = document.createElement('canvas'); s.width = Math.round(c.width * k); s.height = Math.round(c.height * k); const x = s.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, s.width, s.height); c = s; }
    let d = ''; try { d = c.toDataURL('image/jpeg', 0.88); } catch (e) { flash('This picture’s host won’t let the browser keep a copy.'); return; }
    const base = rootOf(w);
    const rec = Object.assign({}, w, { imageUrl: d, highResUrl: d, id: base.id + '-MADE-' + Date.now().toString(36), isDetail: true, detailOf: base.id, isDetailClip: false,
      made: r.tag, title: w.title + ' (' + r.tag + ')', ar: c.width / c.height });
    ['crop', 'shape', 'slug', 'palette', 'detailCrop', 'parentWorkId'].forEach(n => { delete rec[n]; });
    try {
      state.minedClips = [rec, ...(state.minedClips || [])];
      try { localStorage.setItem('archive_mined_clips_v1', JSON.stringify(state.minedClips)); }
      catch (er) { state.minedClips.shift(); flash('The table is full. Remove a made piece or a detail in Saved to make room.'); return; }
      WORKS = [rec, ...WORKS]; state.savedIds.add(rec.id);
      if (typeof updateSavedCounter === 'function') updateSavedCounter();
    } catch (e) { flash('Couldn’t keep that piece.'); return; }
    onTable(rec.id); drawTray(); drawTop();
    if (btn) { const o = btn.textContent; btn.textContent = 'On the table'; setTimeout(() => { btn.textContent = o; }, 1600); }
    flash('“' + rec.title + '” is on the table. Open it from the tray in any tool.');
  }

  // ---- addresses ----
  const b64e = (o) => btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  function b64d(s) { try { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; return JSON.parse(decodeURIComponent(escape(atob(s)))); } catch (e) { return null; } }
  const r4 = (v) => +(+v || 0).toFixed(4);
  function snap() {
    const t = R.tool;
    try {
      if (t === 'looks') { const S = window.pvStudio.state; return { fx: S.fx, p: (S.fp && S.fp[S.fx]) || undefined, paper: S.paper }; }
      if (t === 'vector') { const s = window.pvVector.state; return { look: s.look, ink: s.S && s.S.ink, paper: s.S && s.S.paper }; }
      if (t === 'details') { const b = window.pvDetails.boxes; return b && b.length ? { b: b.map(c => c.map(r4)) } : null; }
      if (t === 'pair') { const S = window.pvDiptych.state, X = window.pvDiptych.X; return { l: S.lit && S.lit.id, x: { fmt: X.fmt, look: X.look } }; }
      if (t === 'collage') {
        const K = window.pvCut.state(), k = {};
        Object.keys(K).forEach(n => { if (n !== 'pieces' && n !== 'themes' && n !== 'saved') k[n] = K[n]; });
        return { k, pieces: K.pieces.filter(p => shareable(p.id)).map(p => ({ id: p.id, x: r4(p.x), y: r4(p.y), s: r4(p.s), r: Math.round(p.r || 0), f: p.f ? 1 : 0, w: p.whole ? 1 : 0 })) };
      }
    } catch (e) {}
    return null;
  }
  function addr(withSet) {
    const s = withSet ? snap() : null;
    const head = R.tool === 'collage' && !R.w ? '#studio/-/collage' : '#studio/' + slugOf(R.w) + '/' + R.tool;
    return head + (s ? '/' + b64e(s) : '');
  }
  function hashNow() { if (!R.open) return; try { if (!/^#(d=|cut)/.test(location.hash)) history.replaceState(history.state, '', location.pathname + location.search + addr(false)); } catch (e) {} }
  async function copyLink(btn) {
    const host = /(^|\.)openartchive\.com$/.test(location.hostname) || /^(localhost|127\.)/.test(location.hostname) ? location.origin + location.pathname : 'https://openartchive.com/';
    const u = host + addr(true);
    let ok = false; try { await navigator.clipboard.writeText(u); ok = true; } catch (e) {}
    if (btn) { const o = btn.textContent; btn.textContent = ok ? 'Link copied' : 'Couldn’t copy'; setTimeout(() => { btn.textContent = o; }, 1600); }
    if (R.w && !shareable(R.w.id)) flash('Made pieces and details live in this browser, so the link opens the original work.');
  }
  async function fromHash() {
    const h = location.hash;
    if (/^#cut\b/.test(h)) { await Promise.resolve(window.__pvRestP); return open({ tool: 'collage', keepWork: true }); }
    const m = /^#studio(?:\/([^/]*))?(?:\/([a-z]+))?(?:\/([\w-]+))?/.exec(h); if (!m) return;
    if (R.open && h === addr(false)) return;
    await Promise.resolve(window.__pvRestP);
    const sl = m[1] && m[1] !== '-' ? decodeURIComponent(m[1]) : '';
    let w = sl ? bySlug(sl) : null;
    // slugs arrive with data/detail.json; a link that lands cold waits for it
    if (sl && !w && window.pvEnsureDetail) { try { await window.pvEnsureDetail(); } catch (e) {} BS = null; w = bySlug(sl); }
    const set = m[3] ? b64d(m[3]) : null;
    const tool = TOOL[m[2]] ? m[2] : 'looks';
    if (R.open) { R.w = isArt(w) ? w : null; if (R.w) onTable(R.w.id); return use(tool, set); }
    return open({ w: w || undefined, tool, set });
  }
  // a pair opened from a #d= link is taken into the room around it
  function adoptPair(artId) {
    build(); const w = byId().get(artId);
    if (R.open) return;
    R.back = ''; R.w = isArt(w) ? w : null; if (R.w) onTable(R.w.id);
    R.open = true; R.tool = 'pair'; root.hidden = false; setTray(false);
    mo.observe(document.body, { attributes: true, attributeFilter: ['hidden'], subtree: true });
    document.documentElement.classList.add('pv-in-room'); document.documentElement.style.overflow = 'hidden';
    drawRail(); drawTop(); drawTray();
  }

  document.addEventListener('keydown', (e) => {
    if (!R.open) return;
    if (e.key === 'Escape' && !visTool()) { e.preventDefault(); close(); }
  });
  window.addEventListener('hashchange', () => { if (/^#(studio|cut)\b/.test(location.hash)) fromHash(); });
  document.addEventListener('artchive:rest', () => { BY = null; if (R.open) { drawTray(); drawPick(); } });

  window.pvSRoom = { open, close, use, fromHash, adoptPair, put, get state() { return { open: R.open, tool: R.tool, w: R.w }; }, table: () => T.get(), link: () => addr(true), TOOLS };
})();
