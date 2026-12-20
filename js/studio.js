// Loaded on demand by window.pvLoad (pvDoors in index.html). Its icon, tips and routing live in pvDoors.
// Colours and Studio (Paul, 10 Dec 2026). Two icons beside Pair in the open work. Colours (four squares): the five
// colours as hex, a swatch card, .ase and .css. Studio (sliders): sixteen looks in three groups (tone, print, pixel),
// each with its own settings, inks and paper, then Adjust, Crop and turn, Hold to compare and three export sizes.
// For writing the sliders open the Poster (A3 or 18 x 24, print-ready PDF). All drawn by hand in the browser.
// 12 Dec 2026 (Paul: fold tools, trim options): the Poster is Print's mode for writing and shares its size picker;
// Colours opens from the Colours fold and the Download card, not its own icon; Invert is gone; a look shows three
// settings and keeps the rest in More settings; export size is a dropdown.
(function studio() {
  const lb = document.getElementById('lightbox'), shareBtn = document.getElementById('lbShareBtn');
  if (!lb || !shareBtn) return;
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const isLit = (w) => w && w.itemType === 'literature';
  const yearOf = (w) => { const d = String(w.dateLabel || w.date || ''); if (/uncertain/i.test(d)) return ''; return d.split(/[;(]/)[0].replace(/^(Printed|Translated)\s+/i, '').replace(/^By\b/, 'by').trim(); };
  // file names stay plain ASCII: some browsers drop a name with accents or dashes and save it as "download"
  const clean = (s) => String(s || '').replace(/\u00d7/g, 'x').normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[\u2013\u2014]/g, '-').replace(/[\u2018\u2019]/g, "'").replace(/[^\x20-\x7e]/g, '').replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim();
  const fname = (w, tag, ext) => [clean(w.title), /^maker unknown$/i.test(w.artist || '') ? '' : clean(w.artist), clean(w.dateLabel)].filter(Boolean).join(', ').slice(0, 110) + (tag ? ' (' + clean(tag) + ')' : '') + '.' + ext;   // 19 Dec 2026 (Paul): a file is named like the work's label, Title, Maker, Date, then what it is; nothing of ours
  const touch = window.matchMedia && matchMedia('(pointer: coarse)').matches;
  const LOOK = { dark: { bg: '#0b0b0c', fg: '#eceae4', mute: 'rgba(236,234,228,.56)', rule: 'rgba(236,234,228,.28)' },
                 paper: { bg: '#f1ece3', fg: '#161514', mute: 'rgba(22,21,20,.56)', rule: 'rgba(22,21,20,.3)' } };
  const PAPER = [241, 236, 227], INK = [22, 21, 20];
  const SDEF = { look: 'paper', size: 'a3', lay: 'flush', plook: 'paper', fx: '', fp: {}, paper: 'cream', osz: 'screen', grp: '', gfx: {}, folds: {}, psz: '8x10', mat: 'thin', matc: 'white', cap: 'on' };
  const S = (() => { let o = {}; try { o = JSON.parse(localStorage.getItem('pvStudio') || '{}') || {}; } catch (e) {}
    const s = Object.assign({}, SDEF, o); if (!s.fx) s.fx = { screen: 'scr', bw: 'bw', duo: 'duo', half: 'half' }[o.filter] || 'bw'; if (!o.fx && !o.grp) s.grp = 'tone';   // first open (11 Dec 2026): the most-used look, Black & white
    if (!s.fp || typeof s.fp !== 'object') s.fp = {}; if (!s.gfx || typeof s.gfx !== 'object') s.gfx = {}; if (!s.folds || typeof s.folds !== 'object') s.folds = {}; return s; })();
  const keep = () => { try { const { look, size, lay, plook, fx, fp, paper, osz, grp, gfx, folds, psz, mat, matc, cap } = S; localStorage.setItem('pvStudio', JSON.stringify({ look, size, lay, plook, fx, fp, paper, osz, grp, gfx, folds, psz, mat, matc, cap })); } catch (e) {} };
  let W = null, M = 'colours', pal = [], pic = null, picErr = false, tok = 0;

  // ---- shared bits ----
  function loadImg(src) { return new Promise((res, rej) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => res(i); i.onerror = rej; i.src = window.pvCors ? window.pvCors(src) : src; }); }
  function getPic(w) {
    let big = null; try { big = window.pvBigSrc ? window.pvBigSrc(w, 1) : null; } catch (e) {}
    if (big && !/(\/1920px-|\/2400,\/|\/jpg\/2000\/)/.test(big)) big = null;
    const timed = (p, ms) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(new Error('slow')), ms))]);
    return big ? timed(loadImg(big), 7000).catch(() => loadImg(w.imageUrl)) : loadImg(w.imageUrl);
  }
  function readable(img) { try { const c = document.createElement('canvas'); c.width = c.height = 2; const x = c.getContext('2d'); x.drawImage(img, 0, 0, 2, 2); x.getImageData(0, 0, 1, 1); return true; } catch (e) { return false; } }
  function download(blob, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); }
  const toBlob = (c, type, q) => new Promise(r => c.toBlob(r, type, q));
  function flash(b, t) { const o = b.dataset.o || b.textContent; b.dataset.o = o; b.textContent = t; clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = o; }, 1400); }
  async function copyText(t, b) { try { await navigator.clipboard.writeText(t); if (b) flash(b, 'Copied'); } catch (e) { if (b) flash(b, 'Copy blocked'); } }
  async function copyCanvas(c, b) {
    try { const blob = await toBlob(c, 'image/png'); await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]); flash(b, 'Copied'); }
    catch (e) { flash(b, 'Copy not allowed here'); }
  }
  function wrap(x, text, maxW) {
    const out = []; String(text).split(/\n/).forEach(par => { const ws = par.split(/\s+/).filter(Boolean); let line = ''; if (!ws.length) { out.push(''); return; }
      ws.forEach(wd => { const t = line ? line + ' ' + wd : wd; if (x.measureText(t).width > maxW && line) { out.push(line); line = wd; } else line = t; }); out.push(line); });
    return out;
  }
  function tracked(x, t, X0, y, tr, align) {
    const w = [...t].reduce((s, ch) => s + x.measureText(ch).width + tr, -tr); let cx = align === 'right' ? X0 - w : align === 'center' ? X0 - w / 2 : X0;
    [...t].forEach(ch => { x.fillText(ch, cx, y); cx += x.measureText(ch).width + tr; }); return w;
  }
  function ellipsize(x, t, maxW) { if (x.measureText(t).width <= maxW) return t; while (t.length > 4 && x.measureText(t + '…').width > maxW) t = t.slice(0, -1); return t.trim() + '…'; }
  const rgb = (h) => { const n = parseInt(String(h).replace('#', ''), 16); return [n >> 16, n >> 8 & 255, n & 255]; };
  const hexOf = (c) => '#' + c.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('').toUpperCase();
  const lum = (c) => (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255;
  const chroma = (c) => Math.max(...c) - Math.min(...c);
  const near = (h) => { try { const n = window.pvNearPigment ? window.pvNearPigment(h, 0.06) : h; return n === h ? '' : n; } catch (e) { return ''; } };
  async function fonts() { try { await Promise.all([document.fonts.load('italic 400 60px "Cormorant Garamond"'), document.fonts.load('500 60px "Cormorant Garamond"'), document.fonts.load('italic 500 40px "Cormorant Garamond"'), document.fonts.load('400 24px Inter'), document.fonts.load('500 24px Inter')]); } catch (e) {} }
  const credit = (w) => w.photoCredit ? 'Free to use with credit. Photo: ' + w.photoCredit : 'Free to use.';

  // ---- the panel ----
  const el = document.createElement('div'); el.className = 'pv-dip pv-studio'; el.hidden = true;
  el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Design tools');
  el.innerHTML = `<div class="pv-dx"><div class="pv-dx-in"><div class="pv-dx-pv"><canvas></canvas><div class="pv-dx-msg"></div></div>
    <div class="pv-dx-side"><div class="pv-st-title"></div><div class="pv-st-tabs"></div><div class="pv-st-body"></div></div></div></div>
    <button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
  document.body.appendChild(el);
  const pvc = el.querySelector('canvas'), msg = el.querySelector('.pv-dx-msg'), body = el.querySelector('.pv-st-body'), tabs = el.querySelector('.pv-st-tabs'), dx = el.querySelector('.pv-dx');
  const setAr = (a) => el.querySelector('.pv-dx-pv').style.setProperty('--ar', a);
  const busy = (on) => dx.classList.toggle('pv-busy', !!on);

  // the work's five colours: the measured palette from data/detail.json, else read from the picture
  async function getPalette(w) {
    const norm = (a) => (a || []).map(h => String(h).toUpperCase()).filter(h => /^#[0-9A-F]{6}$/.test(h));
    if (!w.slug) await new Promise(r => { const t = setTimeout(r, 6000); window.addEventListener('artchive:detail', () => { clearTimeout(t); r(); }, { once: true }); });
    let p = norm(w.palette);
    if (p.length < 3 && window.pvPaletteOf) { try { const i = await getPic(w); if (readable(i)) p = norm(await window.pvPaletteOf(i)); } catch (e) {} }
    return p.slice(0, 5);
  }

  function open(w, mode, opt) {
    if (opt && opt.grp && FX.some(f => f.g === opt.grp)) { S.grp = opt.grp; S.fx = (S.gfx[opt.grp] && FXM[S.gfx[opt.grp]]) ? S.gfx[opt.grp] : FX.find(f => f.g === opt.grp).id; }
    if (w && w.noPrint && mode === 'print' && !isLit(w)) mode = 'studio';   // works kept off Print (15 Dec 2026)
    W = w; pal = []; pic = null; picErr = false; const t = ++tok;
    const lit = isLit(w); M = lit ? 'poster' : (mode === 'studio' ? 'studio' : mode === 'print' ? 'print' : 'colours');
    A = Object.assign({}, A0); FR = Object.assign({}, FR0); gCache = null; lastOut = null; pick = ''; cmp = false;
    el.querySelector('.pv-st-title').innerHTML = esc(w.title) + '<span>' + esc([w.artist, yearOf(w)].filter(Boolean).join(', ')) + '</span>';
    const name = { colours: 'Colors', studio: 'Looks', poster: 'Print', print: 'Print' }[M];   // the room is the Studio now; its effects are Looks (20 Dec 2026)
    tabs.innerHTML = `<span class="pv-st-mode">${name}</span>`; el.setAttribute('aria-label', name);
    el.classList.toggle('pv-st-isstudio', M === 'studio');
    el.hidden = false; document.documentElement.style.overflow = 'hidden';
    if (!lit) {
      getPic(w).then(i => { if (t !== tok) return; pic = i; picErr = !readable(i); if (M === 'studio' || M === 'print') drawTab(); if (M === 'print') biggerPic(w, t); }, () => { if (t !== tok) return; picErr = true; if (M === 'studio' || M === 'print') drawTab(); if (M === 'print') biggerPic(w, t); });
      getPalette(w).then(p => { if (t !== tok) return; pal = p; drawTab(); });
    }
    drawTab();
  }
  function close() { el.hidden = true; tok++; document.documentElement.style.overflow = ''; W = null; gCache = null; }

  function drawTab() {
    if (!W) return;
    msg.textContent = '';
    if (M === 'colours') palettePanel(); else if (M === 'studio') studioPanel(); else if (M === 'print') printPanel(); else posterPanel();
  }

  // ================= Palette =================
  document.addEventListener('artchive:mark', () => { try { if (typeof drawTab === 'function' && W) drawTab(); } catch (e) {} });
  function palettePanel() {
    const sw = pal.length ? pal.map(h => `<button type="button" data-hex="${h}" data-tip="Copy ${h}"><i style="background:${h}"></i><b>${h}</b><em>${esc(near(h).replace(/^Near /, ''))}</em></button>`).join('') : '<div class="pv-dx-note">Reading the colors…</div>';
    body.innerHTML = `<div class="pv-dx-h">Palette</div><div class="pv-st-sw">${sw}</div>
      <div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-a="hexall">Copy all hex</button><button type="button" class="pv-dx-quiet" data-a="find">Find works in these colors</button></div>
      <div class="pv-dx-h">Card</div><div class="pv-dx-g">${['paper', 'dark'].map(k => `<button type="button" data-look="${k}" class="${S.look === k ? 'on' : ''}">${k === 'paper' ? 'Paper' : 'Dark'}</button>`).join('')}</div>
      ${window.pvMarkHtml ? window.pvMarkHtml() : ''}
      <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="card">Download swatch card</button>
      <div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-a="ase">.ase swatches</button><button type="button" class="pv-dx-quiet" data-a="css">.css file</button></div></div>
      <div class="pv-dx-note">The .ase file opens as a swatch group in Illustrator, Photoshop and InDesign.</div>`;
    body.querySelectorAll('.pv-dx-acts button').forEach(b => { b.disabled = !pal.length; });
    renderCard(true).then(c => { if (c) paintPreview(c); });
  }
  function paintPreview(c) { pvc.width = c.width; pvc.height = c.height; pvc.getContext('2d').drawImage(c, 0, 0); setAr(c.width / c.height); }
  // a 4:5 card: the picture above, the five colours as bands, hex and pigment under each, then the label
  async function renderCard(preview) {
    const w = W, t = tok, K = LOOK[S.look], CW = 1600, CH = 2000; await fonts();
    let img = null; try { img = pic || await getPic(w); if (!readable(img)) img = null; } catch (e) { img = null; }
    if (t !== tok || W !== w) return null;
    const c = document.createElement('canvas'); c.width = CW; c.height = CH; const x = c.getContext('2d');
    x.fillStyle = K.bg; x.fillRect(0, 0, CW, CH);
    const m = 110, bandTop = img ? 1080 : 300, bandH = img ? 400 : 900;
    if (img) { const bw = CW - 2 * m, bh = bandTop - m - 60, s = Math.min(bw / img.naturalWidth, bh / img.naturalHeight), dw = img.naturalWidth * s, dh = img.naturalHeight * s;
      x.drawImage(img, (CW - dw) / 2, m + (bh - dh) / 2, dw, dh); }
    else { x.fillStyle = K.fg; x.font = 'italic 400 76px "Cormorant Garamond", Georgia, serif'; wrap(x, w.title, CW - 2 * m).slice(0, 2).forEach((ln, i) => x.fillText(ln, m, m + 70 + i * 86)); }
    const cols = pal.length ? pal : ['#777777'], gw = (CW - 2 * m) / cols.length;
    cols.forEach((h, i) => {
      x.fillStyle = h; x.fillRect(m + i * gw, bandTop, gw + 0.5, bandH);
      x.fillStyle = K.fg; x.font = '500 30px Inter, sans-serif'; x.fillText(h, m + i * gw + 4, bandTop + bandH + 56);
      x.fillStyle = K.mute; x.font = '400 22px Inter, sans-serif'; x.fillText(ellipsize(x, near(h).replace(/^Near /, '').toLowerCase(), gw - 16), m + i * gw + 4, bandTop + bandH + 92);
    });
    const y0 = CH - m - 96; x.fillStyle = K.rule; x.fillRect(m, y0 - 40, CW - 2 * m, 1.5);
    x.fillStyle = K.fg; x.font = 'italic 400 44px "Cormorant Garamond", Georgia, serif'; x.fillText(ellipsize(x, w.title, CW - 2 * m - 340), m, y0 + 10);
    x.fillStyle = K.mute; x.font = '400 24px Inter, sans-serif'; x.fillText(ellipsize(x, [w.artist, yearOf(w), w.museum].filter(Boolean).join(' · '), CW - 2 * m - 500), m, y0 + 56);
    if (!window.pvMark || window.pvMark()) { x.font = '500 30px "Cormorant Garamond", Georgia, serif'; tracked(x, 'THE OPEN ARTCHIVE', CW - m, y0 + 56, 30 * 0.3, 'right'); }   // 19 Dec 2026: the wordmark is always Cormorant, and has a switch
    return c;
  }
  // Adobe Swatch Exchange: one group named for the work, the colours named by hex and pigment
  function ase(name, hexes) {
    const parts = []; const u16 = (v) => { const b = new DataView(new ArrayBuffer(2)); b.setUint16(0, v); parts.push(b.buffer); };
    const u32 = (v) => { const b = new DataView(new ArrayBuffer(4)); b.setUint32(0, v); parts.push(b.buffer); };
    const f32 = (v) => { const b = new DataView(new ArrayBuffer(4)); b.setFloat32(0, v); parts.push(b.buffer); };
    const str = (s) => { s = String(s).slice(0, 120); u16(s.length + 1); for (const ch of s) u16(ch.charCodeAt(0) & 0xffff); u16(0); };
    const nameLen = (s) => 2 + (Math.min(String(s).length, 120) + 1) * 2;
    parts.push(new TextEncoder().encode('ASEF').buffer); u16(1); u16(0); u32(hexes.length + 2);
    u16(0xC001); u32(nameLen(name)); str(name);
    hexes.forEach(h => { const nm = h + (near(h) ? ' ' + near(h).replace(/^Near /, '') : ''), c = rgb(h);
      u16(0x0001); u32(nameLen(nm) + 4 + 12 + 2); str(nm); parts.push(new TextEncoder().encode('RGB ').buffer); c.forEach(v => f32(v / 255)); u16(2); });
    u16(0xC002); u32(0);
    return new Blob(parts, { type: 'application/octet-stream' });
  }
  function css(w, hexes) {
    const slug = (String(w.title).normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 24).replace(/-$/, '')) || 'palette';
    return `/* ${String(w.title).replace(/\*\//g, '')}${w.artist ? ' — ' + w.artist : ''}${yearOf(w) ? ', ' + yearOf(w) : ''}\n   Colors measured from the picture · The Open Artchive */\n:root {\n` +
      hexes.map((h, i) => `  --${slug}-${i + 1}: ${h};${near(h) ? ' /* ' + near(h).toLowerCase() + ' */' : ''}`).join('\n') + '\n}\n';
  }

  // ================= Studio =================
  // Looks are drawn by hand, pixel by pixel (ctx.filter is missing in Safari). Every look works on a cropped, rotated,
  // adjusted copy: geom() then mkCtx(). Print looks build ink plates (coverage 0..1) and lay them on paper.
  const PAPERS = { cream: ['Cream', [241, 236, 227]], white: ['White', [251, 250, 247]], news: ['Newsprint', [230, 225, 211]], kraft: ['Kraft', [201, 171, 132]], black: ['Black', [20, 20, 20]] };
  // close to common risograph drum colours, not official values: the note says check the printer's swatches
  const RISO = [['Black', '#000000'], ['Blue', '#0078BF'], ['Teal', '#00838A'], ['Green', '#00A95C'], ['Yellow', '#FFE800'], ['Orange', '#FF6C2F'], ['Red', '#FF665E'], ['Fluorescent pink', '#FF48B0'], ['Burgundy', '#914E72'], ['Purple', '#765BA7'], ['Brown', '#925F52'], ['Gold', '#BB8B41']];
  const LIGHT = [237, 232, 223], DARKINK = [22, 21, 20];
  const RATIOS = [['orig', 'Original'], ['1:1', '1:1'], ['4:5', '4:5'], ['9:16', '9:16'], ['16:9', '16:9'], ['3:2', '3:2']];
  const A0 = { bri: 0, con: 100, sat: 100, warm: 0, grain: 0 }, FR0 = { ratio: 'orig', rot: 0, flip: false, cx: 0.5, cy: 0.5 };
  let A = Object.assign({}, A0), FR = Object.assign({}, FR0), gCache = null, lastOut = null, pick = '', cmp = false, gInfo = null;
  const PREV = touch ? 800 : 1100, OUTS = { screen: ['Screen', 1600], large: ['Large', touch ? 2000 : 2800] };
  const clamp01 = (v) => v < 0 ? 0 : v > 1 ? 1 : v;
  const lerp3 = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  const deep = (c) => lum(c) < 0.32 ? c : c.map(v => v * 0.32);

  function geom(maxSide) {
    const key = W.id + ':' + maxSide + ':' + JSON.stringify(FR);
    if (gCache && gCache.key === key) return gCache;
    const iw = pic.naturalWidth, ih = pic.naturalHeight, rot = ((FR.rot % 360) + 360) % 360, sw = rot % 180 ? ih : iw, sh = rot % 180 ? iw : ih;
    let cw = sw, ch = sh; if (FR.ratio !== 'orig') { const [a, b] = FR.ratio.split(':').map(Number), r = a / b; if (sw / sh > r) cw = sh * r; else ch = sw / r; }
    const ox = (sw - cw) * FR.cx, oy = (sh - ch) * FR.cy, s = Math.min(maxSide / Math.max(cw, ch), 2);
    const w = Math.max(1, Math.round(cw * s)), h = Math.max(1, Math.round(ch * s));
    const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true });
    x.imageSmoothingQuality = 'high'; x.scale(s, s); x.translate(-ox, -oy); x.translate(sw / 2, sh / 2);
    if (FR.flip) x.scale(-1, 1); x.rotate(rot * Math.PI / 180); x.drawImage(pic, -iw / 2, -ih / 2);
    const g = { key, w, h, canvas: c, data: x.getImageData(0, 0, w, h), cw, ch, sw, sh };
    gInfo = g; if (maxSide <= PREV) gCache = g; return g;
  }
  // adjustments, in order: saturation, contrast, brightness, warmth
  function mkCtx(g) {
    const { w, h } = g, d = g.data.data, n = w * h, R = new Float32Array(n), G = new Float32Array(n), B = new Float32Array(n), L = new Float32Array(n);
    const sat = A.sat / 100, con = A.con / 100, bri = A.bri / 200, wm = A.warm / 200;
    for (let p = 0, i = 0; p < n; p++, i += 4) {
      let r = d[i] / 255, gg = d[i + 1] / 255, b = d[i + 2] / 255; const l = 0.2126 * r + 0.7152 * gg + 0.0722 * b;
      r = l + (r - l) * sat; gg = l + (gg - l) * sat; b = l + (b - l) * sat;
      r = clamp01((r - 0.5) * con + 0.5 + bri + wm); gg = clamp01((gg - 0.5) * con + 0.5 + bri); b = clamp01((b - 0.5) * con + 0.5 + bri - wm);
      R[p] = r; G[p] = gg; B[p] = b; L[p] = 0.2126 * r + 0.7152 * gg + 0.0722 * b;
    }
    return { w, h, R, G, B, L, side: Math.max(w, h) };
  }
  const O = (w, h) => { const o = new Uint8ClampedArray(w * h * 4); for (let i = 3; i < o.length; i += 4) o[i] = 255; return o; };
  function fromRGB(C) { const o = O(C.w, C.h); for (let p = 0, i = 0; p < C.L.length; p++, i += 4) { o[i] = C.R[p] * 255; o[i + 1] = C.G[p] * 255; o[i + 2] = C.B[p] * 255; } return o; }
  function fillO(o, c) { for (let i = 0; i < o.length; i += 4) { o[i] = c[0]; o[i + 1] = c[1]; o[i + 2] = c[2]; } }
  function overlay(o, T, ink) { for (let p = 0, i = 0; p < T.length; p++, i += 4) { const v = T[p]; if (!v) continue; o[i] += (ink[0] - o[i]) * v; o[i + 1] += (ink[1] - o[i + 1]) * v; o[i + 2] += (ink[2] - o[i + 2]) * v; } }
  function boxBlur(T, w, h, r) {
    r = Math.round(r); if (r < 1) return T; const t = new Float32Array(T.length), o = new Float32Array(T.length), k = 2 * r + 1;
    for (let y = 0; y < h; y++) { const row = y * w; let s = 0; for (let x = -r; x <= r; x++) s += T[row + Math.min(w - 1, Math.max(0, x))];
      for (let x = 0; x < w; x++) { t[row + x] = s / k; s += T[row + Math.min(w - 1, x + r + 1)] - T[row + Math.max(0, x - r)]; } }
    for (let x = 0; x < w; x++) { let s = 0; for (let y = -r; y <= r; y++) s += t[Math.min(h - 1, Math.max(0, y)) * w + x];
      for (let y = 0; y < h; y++) { o[y * w + x] = s / k; s += t[Math.min(h - 1, y + r + 1) * w + x] - t[Math.max(0, y - r) * w + x]; } }
    return o;
  }
  const blur = (T, w, h, r) => r < 1 ? T : boxBlur(boxBlur(T, w, h, r / 2), w, h, r / 2);
  // one halftone screen: cell size in px, angle in radians; coverage is antialiased against the dot's edge
  function scrn(T, w, h, cell, ang, shape) {
    const o = new Float32Array(w * h), ca = Math.cos(ang), sa = Math.sin(ang);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const p = y * w + x, t = T[p]; if (t <= 0.003) continue; if (t >= 0.997) { o[p] = 1; continue; }
      const u = (x * ca + y * sa) / cell, v = (-x * sa + y * ca) / cell, fu = u - Math.floor(u) - 0.5, fv = v - Math.floor(v) - 0.5; let d, r;
      if (shape === 'line') { d = Math.abs(fv); r = 0.5 * t; }
      else if (shape === 'square') { d = Math.max(Math.abs(fu), Math.abs(fv)); r = 0.5 * Math.sqrt(t); }
      else { d = Math.hypot(fu, fv); r = t < 0.785 ? Math.sqrt(t / Math.PI) : 0.5 + (t - 0.785) / 0.215 * 0.207; }
      o[p] = clamp01((r - d) * cell + 0.5);
    }
    return o;
  }
  const hash = (x, y) => { let h = (x * 374761393 + y * 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };
  function vnoise(x, y) { const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy);
    const a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1); return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy; }
  function bayer(n) { let m = [[0]]; while (m.length < n) { const s = m.length, q = []; for (let y = 0; y < 2 * s; y++) { q[y] = []; for (let x = 0; x < 2 * s; x++) q[y][x] = m[y % s][x % s] * 4 + [[0, 2], [3, 1]][(y / s) | 0][(x / s) | 0]; } m = q; }
    const N = n * n; return m.map(r => r.map(v => (v + 0.5) / N)); }
  const KERN = { fs: [[1, 0, 7 / 16], [-1, 1, 3 / 16], [0, 1, 5 / 16], [1, 1, 1 / 16]], atk: [[1, 0, 1 / 8], [2, 0, 1 / 8], [-1, 1, 1 / 8], [0, 1, 1 / 8], [1, 1, 1 / 8], [0, 2, 1 / 8]] };
  // ink plates laid on paper: 'mul' darkens like transparent ink (CMYK, riso), 'over' covers like opaque ink (screen print)
  const DOFF = [[0, 0], [1, -0.6], [-0.8, 1], [0.5, 0.9], [-1, -0.4]];
  function compose(w, h, paper, plates, mode, reg) {
    const n = w * h, R = new Float32Array(n).fill(paper[0]), G = new Float32Array(n).fill(paper[1]), B = new Float32Array(n).fill(paper[2]), sh = reg * Math.max(w, h) * 0.0007;
    plates.forEach((pl, k) => {
      const dx = Math.round(DOFF[k % 5][0] * sh), dy = Math.round(DOFF[k % 5][1] * sh), I = pl.ink, T = pl.T;
      for (let y = 0; y < h; y++) { const sy = Math.min(h - 1, Math.max(0, y - dy)) * w; for (let x = 0; x < w; x++) {
        const v = T[sy + Math.min(w - 1, Math.max(0, x - dx))]; if (!v) continue; const p = y * w + x;
        if (mode === 'mul') { R[p] *= 1 - v * (1 - I[0] / 255); G[p] *= 1 - v * (1 - I[1] / 255); B[p] *= 1 - v * (1 - I[2] / 255); }
        else { R[p] += (I[0] - R[p]) * v; G[p] += (I[1] - G[p]) * v; B[p] += (I[2] - B[p]) * v; } } }
    });
    const o = O(w, h); for (let p = 0, i = 0; p < n; p++, i += 4) { o[i] = R[p]; o[i + 1] = G[p]; o[i + 2] = B[p]; } return o;
  }
  function grainOn(o, w, h, amt) { const gs = Math.max(1, Math.round(Math.max(w, h) / 900)), k = amt * 0.55;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const n = (hash((x / gs) | 0, ((y / gs) | 0) + 7777) - 0.5) * k, i = (y * w + x) * 4; o[i] += n; o[i + 1] += n; o[i + 2] += n; } }
  const nearestOf = (cols) => (r, g, b) => { let bi = 0, bd = 1e12; for (let k = 0; k < cols.length; k++) { const c = cols[k], d = (r - c[0]) ** 2 * 0.3 + (g - c[1]) ** 2 * 0.59 + (b - c[2]) ** 2 * 0.11; if (d < bd) { bd = d; bi = k; } } return bi; };
  const fmt = (v) => Math.round(v * 10) / 10;

  const seg = (k, n, o, d) => ({ k, n, t: 'seg', o, d }), sl = (k, n, min, max, d, u) => ({ k, n, t: 'sl', min, max, d, u: u || '' });
  const RISONOTE = 'The drum colors are close to common risograph drums. Check your printer’s swatches before you send it.';
  const PLATENOTE = 'Plates gives one grayscale file per ink, black where the ink goes, ready to print as separate layers.';
  const lightInk = (e) => e.onBlack ? LIGHT : DARKINK;
  const scrInks = (e) => { const n = (e.P && e.P.n) || 3; let c = e.byL.filter(v => lum(v) < 0.86).slice(); if (!c.length) c = [DARKINK];
    while (c.length < n) c.push(c.length % 2 ? deep(e.vivid) : lerp3(c[c.length - 1], e.paper, 0.45));
    if (c.length > n) { const pickN = []; for (let i = 0; i < n; i++) pickN.push(c[Math.round(i * (c.length - 1) / (n - 1))]); c = pickN; }
    return c.sort((a, b) => lum(b) - lum(a)); };

  // cross-stitch and knitting charts: average each cell, reduce to a few colours, draw grid, symbols and a key
  const SYMS = ['●', '▲', '■', '◆', '✕', '○', '△', '□', '◇', '+', '★', '♥'];
  function kmeansCols(px, k) { // deterministic: farthest-point start, then a few rounds
    const c = []; let first = 0, bl = 2; px.forEach((q, i) => { const l = lum(q); if (l < bl) { bl = l; first = i; } }); c.push(px[first].slice());
    const dist = (a, b) => (a[0] - b[0]) ** 2 * 0.3 + (a[1] - b[1]) ** 2 * 0.59 + (a[2] - b[2]) ** 2 * 0.11;
    while (c.length < k) { let bi = 0, bd = -1; px.forEach((q, i) => { let m = 1e12; c.forEach(cc => { const d = dist(q, cc); if (d < m) m = d; }); if (m > bd) { bd = m; bi = i; } }); if (bd <= 1) break; c.push(px[bi].slice()); }
    for (let it = 0; it < 8; it++) { const s = c.map(() => [0, 0, 0, 0]), nr = nearestOf(c); px.forEach(q => { const j = nr(q[0], q[1], q[2]); s[j][0] += q[0]; s[j][1] += q[1]; s[j][2] += q[2]; s[j][3]++; });
      s.forEach((v, j) => { if (v[3]) c[j] = [v[0] / v[3], v[1] / v[3], v[2] / v[3]]; }); }
    return c.map(v => v.map(Math.round)); }
  function chartRun(C, e, P, kind) {
    const cols = P.st, cw = C.w / cols, rows = Math.max(1, Math.round(C.h / (cw * (kind === 'k' ? 0.78 : 1)))), ch = C.h / rows, cells = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { let R = 0, G = 0, B = 0, n = 0;
      for (let y = Math.floor(r * ch); y < Math.min(C.h, Math.floor((r + 1) * ch)); y++) for (let x = Math.floor(c * cw); x < Math.min(C.w, Math.floor((c + 1) * cw)); x++) { const p = y * C.w + x; R += C.R[p]; G += C.G[p]; B += C.B[p]; n++; }
      n = n || 1; cells.push([R / n * 255, G / n * 255, B / n * 255]); }
    let pal = P.src === 'pal' && e.p.length >= 2 ? e.p.slice(0, P.nc).map(v => v.slice()) : kmeansCols(cells, P.nc);
    const nr = nearestOf(pal), idx = cells.map(q => nr(q[0], q[1], q[2])), cnt = pal.map(() => 0); idx.forEach(i => cnt[i]++);
    const order = pal.map((_, i) => i).filter(i => cnt[i]).sort((a, b) => cnt[b] - cnt[a]), sym = {}; order.forEach((i, k) => { sym[i] = SYMS[k % SYMS.length]; });
    const o = O(C.w, C.h);
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const col = pal[idx[r * cols + c]], y0 = Math.floor(r * ch), y1 = Math.min(C.h, Math.floor((r + 1) * ch)), x0 = Math.floor(c * cw), x1 = Math.min(C.w, Math.floor((c + 1) * cw));
      for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = (y * C.w + x) * 4; o[i] = col[0]; o[i + 1] = col[1]; o[i + 2] = col[2]; } }
    const name = kind === 'k' ? 'Knitting chart' : 'Cross-stitch chart', unit = kind === 'k' ? 'stitches' : 'stitches';
    const text = [name + ' — ' + cols + ' × ' + rows + ' ' + unit + ', ' + order.length + ' colors', ...order.map(i => sym[i] + '  ' + hexOf(pal[i]) + '  ' + cnt[i] + ' ' + unit)].join('\n');
    const keyRows = Math.ceil(order.length / 3), foot = Math.round(Math.max(90, C.w * 0.05) + keyRows * Math.max(34, C.w * 0.03));
    return { out: o, text, foot,
      draw(x) { const showSym = P.sym === 'on' && cw >= 9;
        if (showSym) { x.font = `600 ${Math.min(cw, ch) * 0.62}px system-ui, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
          for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const i = idx[r * cols + c], col = pal[i]; x.fillStyle = lum(col) > 0.55 ? 'rgba(20,20,20,.8)' : 'rgba(255,255,255,.88)'; x.fillText(sym[i], (c + 0.5) * cw, (r + 0.53) * ch); } }
        if (kind === 'k' && cw >= 7) { x.strokeStyle = 'rgba(0,0,0,.16)'; x.lineWidth = Math.max(1, cw * 0.06); x.beginPath();
          for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const X = c * cw, Y = r * ch; x.moveTo(X + cw * 0.2, Y + ch * 0.25); x.lineTo(X + cw * 0.5, Y + ch * 0.8); x.lineTo(X + cw * 0.8, Y + ch * 0.25); } if (!showSym) x.stroke(); }
        if (cw >= 4) { x.strokeStyle = 'rgba(0,0,0,.22)'; x.lineWidth = 1; x.beginPath(); for (let c = 0; c <= cols; c++) { const X = Math.round(c * cw) + 0.5; x.moveTo(X, 0); x.lineTo(X, C.h); } for (let r = 0; r <= rows; r++) { const Y = Math.round(r * ch) + 0.5; x.moveTo(0, Y); x.lineTo(C.w, Y); } x.stroke();
          x.strokeStyle = 'rgba(0,0,0,.6)'; x.lineWidth = Math.max(1.5, cw * 0.09); x.beginPath(); for (let c = 0; c <= cols; c += 10) { const X = Math.round(c * cw); x.moveTo(X, 0); x.lineTo(X, C.h); } for (let r = 0; r <= rows; r += 10) { const Y = Math.round(r * ch); x.moveTo(0, Y); x.lineTo(C.w, Y); } x.stroke(); } },
      drawFoot(x, y0, W2) { const pad = Math.round(W2 * 0.04), rh = Math.max(34, W2 * 0.03), fs = Math.max(13, Math.round(rh * 0.42));
        x.fillStyle = '#f1ece3'; x.fillRect(0, y0, W2, foot); x.fillStyle = '#161514'; x.textBaseline = 'middle'; x.textAlign = 'left';
        x.font = `500 ${fs}px Inter, system-ui, sans-serif`; x.fillText(name + ' · ' + cols + ' × ' + rows + ' · ' + order.length + ' colors', pad, y0 + Math.max(45, W2 * 0.025));
        const colW = (W2 - pad * 2) / 3, top = y0 + Math.max(90, W2 * 0.05) - rh * 0.1;
        order.forEach((i, k) => { const cx = pad + (k % 3) * colW, cy = top + Math.floor(k / 3) * rh, sz = rh * 0.7, col = pal[i];
          x.fillStyle = hexOf(col); x.fillRect(cx, cy - sz / 2, sz, sz); x.strokeStyle = 'rgba(0,0,0,.3)'; x.lineWidth = 1; x.strokeRect(cx + 0.5, cy - sz / 2 + 0.5, sz - 1, sz - 1);
          x.fillStyle = lum(col) > 0.55 ? '#161514' : '#fff'; x.textAlign = 'center'; x.font = `600 ${Math.round(sz * 0.6)}px system-ui, sans-serif`; x.fillText(sym[i], cx + sz / 2, cy + 1);
          x.fillStyle = '#161514'; x.textAlign = 'left'; x.font = `400 ${fs}px Inter, system-ui, sans-serif`; x.fillText(hexOf(col) + '  ·  ' + cnt[i], cx + sz + fs * 0.7, cy); }); } };
  }
  const FX = [
    { id: 'orig', g: 'tone', n: 'Original', sub: 'As it is', run: (C) => ({ out: fromRGB(C) }) },
    { id: 'bw', g: 'tone', n: 'Black & white', sub: 'With a tint',
      p: [seg('tint', 'Tint', [['neutral', 'Neutral'], ['sepia', 'Sepia'], ['plat', 'Platinum'], ['cyan', 'Cyanotype']], 'neutral'),
          seg('filt', 'Lens filter', [['none', 'None'], ['red', 'Red'], ['yellow', 'Yellow'], ['green', 'Green'], ['blue', 'Blue']], 'none')],
      run(C, e, P) {
        const T = { neutral: [[0, 0, 0], [255, 255, 255]], sepia: [[38, 24, 12], [245, 233, 210]], plat: [[28, 28, 32], [241, 237, 229]], cyan: [[14, 42, 86], [234, 240, 238]] }[P.tint] || [[0, 0, 0], [255, 255, 255]];
        const F = { red: [0.8, 0.2, 0], yellow: [0.5, 0.45, 0.05], green: [0.2, 0.7, 0.1], blue: [0.1, 0.2, 0.7] }[P.filt];
        const o = O(C.w, C.h); for (let p = 0, i = 0; p < C.L.length; p++, i += 4) { const v = F ? C.R[p] * F[0] + C.G[p] * F[1] + C.B[p] * F[2] : C.L[p], c = lerp3(T[0], T[1], v); o[i] = c[0]; o[i + 1] = c[1]; o[i + 2] = c[2]; }
        return { out: o };
      } },
    { id: 'duo', g: 'tone', n: 'Duotone', sub: 'One ink and a light',
      inks: [{ k: 'a', n: 'Ink', d: (e) => e.vivid }, { k: 'b', n: 'Light', d: (e) => e.paper }], p: [sl('bal', 'Balance', 20, 80, 55)],
      run(C, e, P) { const a = e.ink('a'), b = e.ink('b'), s0 = a.map(v => v * 0.28), m = P.bal / 100, o = O(C.w, C.h);
        for (let p = 0, i = 0; p < C.L.length; p++, i += 4) { const t = C.L[p], c = t < m ? lerp3(s0, a, t / m) : lerp3(a, b, (t - m) / (1 - m)); o[i] = c[0]; o[i + 1] = c[1]; o[i + 2] = c[2]; }
        return { out: o }; } },
    { id: 'grad', g: 'tone', n: 'Gradient map', sub: 'Three colors',
      inks: [{ k: 's', n: 'Shadow', d: (e) => deep(e.dark) }, { k: 'm', n: 'Middle', d: (e) => e.vivid }, { k: 'h', n: 'Light', d: (e) => lum(e.light) > 0.7 ? e.light : LIGHT }], p: [sl('mid', 'Midpoint', 20, 80, 50)],
      run(C, e, P) { const s = e.ink('s'), m = e.ink('m'), h = e.ink('h'), md = P.mid / 100, o = O(C.w, C.h);
        for (let p = 0, i = 0; p < C.L.length; p++, i += 4) { const t = C.L[p], c = t < md ? lerp3(s, m, t / md) : lerp3(m, h, (t - md) / (1 - md)); o[i] = c[0]; o[i + 1] = c[1]; o[i + 2] = c[2]; }
        return { out: o }; } },
    { id: 'post', g: 'tone', n: 'Posterize', sub: 'Flat steps of tone',
      p: [sl('steps', 'Steps', 2, 8, 4), seg('col', 'Colors', [['own', 'Its own'], ['pal', 'The palette']], 'own'), seg('edge', 'Edges', [['soft', 'Smoothed'], ['raw', 'Raw']], 'soft')],
      run(C, e, P) { const n = P.steps, r = P.edge === 'soft' ? C.side * 0.003 : 0, R = blur(C.R, C.w, C.h, r), G = blur(C.G, C.w, C.h, r), B = blur(C.B, C.w, C.h, r), o = O(C.w, C.h);
        const q = (v) => Math.round(v * (n - 1)) / (n - 1) * 255;
        let cols = null; if (P.col === 'pal') { const s = e.byL; cols = []; for (let k = 0; k < n; k++) { const f = k / (n - 1) * (s.length - 1), i0 = Math.floor(f); cols.push(lerp3(s[i0], s[Math.min(s.length - 1, i0 + 1)], f - i0)); } }
        for (let p = 0, i = 0; p < C.L.length; p++, i += 4) {
          if (cols) { const l = 0.2126 * R[p] + 0.7152 * G[p] + 0.0722 * B[p], c = cols[Math.min(n - 1, Math.floor(l * n))]; o[i] = c[0]; o[i + 1] = c[1]; o[i + 2] = c[2]; }
          else { o[i] = q(R[p]); o[i + 1] = q(G[p]); o[i + 2] = q(B[p]); } }
        return { out: o }; } },
    { id: 'sten', g: 'tone', n: 'Stencil', sub: 'One cut, one ink', paper: true, blackOk: true,
      inks: [{ k: 'a', n: 'Ink', d: lightInk }], p: [sl('lvl', 'Level', 10, 90, 50), sl('edge', 'Rounding', 0, 10, 3)],
      run(C, e, P) { const L = blur(C.L, C.w, C.h, P.edge * C.side * 0.0015), t = P.lvl / 100, T = new Float32Array(L.length), o = O(C.w, C.h);
        for (let p = 0; p < L.length; p++) T[p] = clamp01((t - L[p]) / 0.03 + 0.5);
        fillO(o, e.paper); overlay(o, T, e.ink('a')); return { out: o }; } },
    { id: 'half', g: 'print', n: 'Halftone', sub: 'One screen of dots', paper: true, blackOk: true, svg: true,
      inks: [{ k: 'a', n: 'Ink', d: (e) => e.onBlack ? LIGHT : (lum(e.dark) < 0.3 ? e.dark : DARKINK) }],
      p: [seg('shape', 'Dot', [['round', 'Round'], ['square', 'Square'], ['line', 'Line']], 'round'), sl('lines', 'Lines', 30, 200, 90), sl('ang', 'Angle', 0, 90, 45, '°')],
      tone(C, e, P) { const cell = C.side / P.lines, T = new Float32Array(C.L.length); for (let p = 0; p < T.length; p++) T[p] = e.onBlack ? C.L[p] : 1 - C.L[p]; return { cell, T: blur(T, C.w, C.h, cell * 0.3) }; },
      run(C, e, P) { const { cell, T } = this.tone(C, e, P), cov = scrn(T, C.w, C.h, cell, P.ang * Math.PI / 180, P.shape), o = O(C.w, C.h);
        fillO(o, e.paper); overlay(o, cov, e.ink('a')); return { out: o }; },
      svgOf(C, e, P) { const { cell, T } = this.tone(C, e, P), ang = P.ang * Math.PI / 180, ca = Math.cos(ang), sa = Math.sin(ang), R = Math.hypot(C.w, C.h) / 2 + cell, parts = [];
        for (let v = -R; v < R; v += cell) for (let u = -R; u < R; u += cell) {
          const px = C.w / 2 + u * ca - v * sa, py = C.h / 2 + u * sa + v * ca; if (px < -cell || py < -cell || px > C.w + cell || py > C.h + cell) continue;
          const t = T[Math.min(C.h - 1, Math.max(0, py | 0)) * C.w + Math.min(C.w - 1, Math.max(0, px | 0))]; if (t < 0.02) continue;
          if (P.shape === 'line') parts.push(`<rect x="${fmt(u - cell / 2)}" y="${fmt(v - cell * t / 2)}" width="${fmt(cell + 0.2)}" height="${fmt(cell * t)}"/>`);
          else if (P.shape === 'square') { const s = cell * Math.sqrt(t); parts.push(`<rect x="${fmt(u - s / 2)}" y="${fmt(v - s / 2)}" width="${fmt(s)}" height="${fmt(s)}"/>`); }
          else parts.push(`<circle cx="${fmt(u)}" cy="${fmt(v)}" r="${fmt(cell * Math.min(0.707, t < 0.785 ? Math.sqrt(t / Math.PI) : 0.5 + (t - 0.785) / 0.215 * 0.207))}"/>`);
        }
        return `<svg xmlns="http://www.w3.org/2000/svg" width="${C.w}" height="${C.h}" viewBox="0 0 ${C.w} ${C.h}"><rect width="100%" height="100%" fill="${hexOf(e.paper)}"/>` +
          `<g fill="${hexOf(e.ink('a'))}" transform="translate(${fmt(C.w / 2)} ${fmt(C.h / 2)}) rotate(${P.ang})">${parts.join('')}</g></svg>`; } },
    { id: 'cmyk', g: 'print', n: 'CMYK', sub: 'Four-colour dots', plates: true,
      p: [sl('lines', 'Lines', 30, 160, 70), sl('gcr', 'Black', 0, 100, 60, '%'), sl('reg', 'Off register', 0, 10, 1)],
      run(C, e, P) { const n = C.L.length, cell = C.side / P.lines, g = P.gcr / 100, Cc = new Float32Array(n), Mm = new Float32Array(n), Yy = new Float32Array(n), Kk = new Float32Array(n);
        for (let p = 0; p < n; p++) { const c = 1 - C.R[p], m = 1 - C.G[p], y = 1 - C.B[p], k = Math.min(c, m, y) * g, d = 1 - k || 1; Cc[p] = (c - k) / d; Mm[p] = (m - k) / d; Yy[p] = (y - k) / d; Kk[p] = k; }
        const mk = (T, deg, name, ink) => ({ name, ink, T: scrn(blur(T, C.w, C.h, cell * 0.3), C.w, C.h, cell, deg * Math.PI / 180, 'round') });
        const plates = [mk(Yy, 0, 'Yellow', [255, 241, 0]), mk(Cc, 15, 'Cyan', [0, 174, 239]), mk(Mm, 75, 'Magenta', [236, 0, 140]), mk(Kk, 45, 'Black', [35, 31, 32])];
        return { out: compose(C.w, C.h, PAPERS.white[1], plates, 'mul', P.reg), plates }; } },
    { id: 'riso', g: 'print', n: 'Riso', sub: 'Two drums, grain', paper: true, plates: true, note: RISONOTE,
      inks: [{ k: 'a', n: 'Drum 1', d: () => rgb('#0078BF') }, { k: 'b', n: 'Drum 2', d: () => rgb('#FF48B0') }],
      p: [seg('tex', 'Texture', [['grain', 'Grain'], ['dots', 'Dots']], 'grain'), sl('lines', 'Dot lines', 40, 160, 80), sl('mottle', 'Ink texture', 0, 100, 40, '%'), sl('reg', 'Off register', 0, 10, 3)],
      run(C, e, P) { const ia = e.ink('a'), ib = e.ink('b'), a = ia.map(v => 1 - v / 255), b = ib.map(v => 1 - v / 255), n = C.L.length;
        const aa = a[0] * a[0] + a[1] * a[1] + a[2] * a[2], bb = b[0] * b[0] + b[1] * b[1] + b[2] * b[2], ab = a[0] * b[0] + a[1] * b[1] + a[2] * b[2], det = aa * bb - ab * ab;
        const Ta = new Float32Array(n), Tb = new Float32Array(n);
        for (let p = 0; p < n; p++) { const A1 = 1 - C.R[p], A2 = 1 - C.G[p], A3 = 1 - C.B[p], aA = a[0] * A1 + a[1] * A2 + a[2] * A3, bA = b[0] * A1 + b[1] * A2 + b[2] * A3;
          if (det > 1e-4) { Ta[p] = clamp01((bb * aA - ab * bA) / det); Tb[p] = clamp01((aa * bA - ab * aA) / det); } else { Ta[p] = 1 - C.L[p]; } }
        const sc = C.side * 0.02, mo = P.mottle / 100 * 0.4, gs = Math.max(1, Math.round(C.side / 800)), cell = C.side / P.lines;
        const tex = (T, k) => { for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const p = y * C.w + x; T[p] *= 1 - mo * vnoise(x / sc, y / sc + k * 53); } 
          if (P.tex === 'dots') return scrn(blur(T, C.w, C.h, cell * 0.3), C.w, C.h, cell, (k ? 75 : 15) * Math.PI / 180, 'round');
          const o = new Float32Array(T.length); for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const p = y * C.w + x; o[p] = clamp01((T[p] - hash((x / gs) | 0, ((y / gs) | 0) + k * 9999)) * 3 + 0.5); } return o; };
        const plates = [{ name: 'Drum 1', ink: ia, T: tex(Ta, 0) }, { name: 'Drum 2', ink: ib, T: tex(Tb, 1) }];
        return { out: compose(C.w, C.h, e.paper, plates, 'mul', P.reg), plates }; } },
    { id: 'scr', g: 'print', n: 'Screen print', sub: 'Flat inks, layered', paper: true, plates: true,
      inks: [0, 1, 2, 3, 4].map(i => ({ k: 'k' + i, n: 'Ink ' + (i + 1), d: (e) => scrInks(e)[Math.min(i, scrInks(e).length - 1)], on: (P) => i < P.n })),
      p: [sl('n', 'Inks', 2, 5, 3), sl('soft', 'Softness', 0, 10, 3), sl('reg', 'Off register', 0, 10, 2)],
      run(C, e, P) { const r = P.soft * C.side * 0.0012, R = blur(C.R, C.w, C.h, r), G = blur(C.G, C.w, C.h, r), B = blur(C.B, C.w, C.h, r);
        const inks = []; for (let i = 0; i < P.n; i++) inks.push(e.ink('k' + i)); const set = [e.paper].concat(inks), nr = nearestOf(set), idx = new Uint8Array(C.L.length);
        for (let p = 0; p < idx.length; p++) idx[p] = nr(R[p] * 255, G[p] * 255, B[p] * 255);
        const order = inks.map((c, i) => i).sort((x, y) => lum(inks[y]) - lum(inks[x]));
        const plates = order.map((i, k) => { const T = new Float32Array(idx.length); for (let p = 0; p < idx.length; p++) T[p] = idx[p] === i + 1 ? 1 : 0; return { name: 'Ink ' + (i + 1), ink: inks[i], T: blur(T, C.w, C.h, Math.max(1, C.side / 1400)) }; });
        const o = compose(C.w, C.h, e.paper, plates, 'over', P.reg); grainOn(o, C.w, C.h, 14); return { out: o, plates }; } },
    { id: 'copy', g: 'print', n: 'Photocopy', sub: 'Toner and grit', paper: true,
      inks: [{ k: 'a', n: 'Toner', d: () => [20, 20, 20] }], p: [sl('dark', 'Darkness', 0, 100, 50), sl('toner', 'Grit', 0, 100, 40)],
      run(C, e, P) { const L = blur(C.L, C.w, C.h, C.side * 0.0012), c = 0.72 - P.dark * 0.005, g = P.toner / 100, sc = C.side * 0.03, T = new Float32Array(L.length);
        for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const p = y * C.w + x; let v = clamp01((1 - L[p] - c) * 5 + 0.5);
          v *= 0.82 + 0.18 * vnoise(x / sc, y / sc); v += (vnoise(x * 0.04, 3.3) - 0.62) * g * 0.6; if (hash(x, y) < g * 0.004) v = 1; T[p] = clamp01(v); }
        const o = O(C.w, C.h); fillO(o, e.paper); overlay(o, T, e.ink('a')); return { out: o }; } },
    { id: 'engr', g: 'print', n: 'Engraving', sub: 'Lines that follow tone', paper: true, blackOk: true,
      inks: [{ k: 'a', n: 'Ink', d: lightInk }], p: [sl('lines', 'Lines', 40, 220, 110), sl('wave', 'Wave', 0, 100, 30), sl('ang', 'Angle', 0, 180, 30, '°'), seg('x', 'Cross-hatch', [['on', 'On'], ['off', 'Off']], 'on')],
      run(C, e, P) { const cell = C.side / P.lines, a = P.ang * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), Lb = blur(C.L, C.w, C.h, cell), wv = P.wave / 100, T = new Float32Array(C.L.length);
        for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const p = y * C.w + x, t = e.onBlack ? C.L[p] : 1 - C.L[p];
          const u = (x * ca + y * sa) / cell, v = (-x * sa + y * ca) / cell + wv * (0.5 * Math.sin(u * 0.5) + 1.2 * (Lb[p] - 0.5)), fv = v - Math.floor(v) - 0.5;
          let c = clamp01((0.5 * t - Math.abs(fv)) * cell + 0.5);
          if (P.x === 'on' && t > 0.45) { const v2 = (x * ca + y * sa) / cell, f2 = v2 - Math.floor(v2) - 0.5; c = Math.max(c, clamp01((0.5 * (t - 0.45) / 0.55 - Math.abs(f2)) * cell + 0.5)); }
          T[p] = c; }
        const o = O(C.w, C.h); fillO(o, e.paper); overlay(o, T, e.ink('a')); return { out: o }; } },

    { id: 'dith', g: 'pixel', n: 'Dither', sub: 'One bit and friends',
      inks: [{ k: 'a', n: 'Dark', d: () => DARKINK, on: (P) => P.col === 'two' }, { k: 'b', n: 'Light', d: () => LIGHT, on: (P) => P.col === 'two' }],
      p: [seg('alg', 'Pattern', [['atk', 'Atkinson'], ['fs', 'Floyd–Steinberg'], ['b4', 'Bayer 4'], ['b8', 'Bayer 8']], 'atk'), seg('col', 'Colors', [['two', 'Two'], ['pal', 'The palette']], 'two'), sl('px', 'Pixel size', 1, 8, 2)],
      run(C, e, P) { const ps = P.px, w = C.w, h = C.h, sw = Math.ceil(w / ps), sh = Math.ceil(h / ps), n = sw * sh, R = new Float32Array(n), G = new Float32Array(n), B = new Float32Array(n), N = new Float32Array(n);
        for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const q = ((y / ps) | 0) * sw + ((x / ps) | 0), p = y * w + x; R[q] += C.R[p]; G[q] += C.G[p]; B[q] += C.B[p]; N[q]++; }
        for (let q = 0; q < n; q++) { R[q] = R[q] / N[q] * 255; G[q] = G[q] / N[q] * 255; B[q] = B[q] / N[q] * 255; }
        const two = P.col === 'two', cols = two ? [e.ink('a'), e.ink('b')] : e.p.slice(0, 5), idx = new Uint8Array(n), bm = P.alg[0] === 'b' ? bayer(P.alg === 'b4' ? 4 : 8) : null, K = KERN[P.alg];
        if (two) { const a = cols[0], d = [cols[1][0] - a[0], cols[1][1] - a[1], cols[1][2] - a[2]], dd = (d[0] * d[0] + d[1] * d[1] + d[2] * d[2]) || 1, V = new Float32Array(n);
          for (let q = 0; q < n; q++) V[q] = ((R[q] - a[0]) * d[0] + (G[q] - a[1]) * d[1] + (B[q] - a[2]) * d[2]) / dd;
          for (let y = 0; y < sh; y++) for (let x = 0; x < sw; x++) { const q = y * sw + x, v = V[q];
            if (bm) { idx[q] = v > bm[y % bm.length][x % bm.length] ? 1 : 0; continue; }
            const t = v > 0.5 ? 1 : 0, er = v - t; idx[q] = t; K.forEach(([dx, dy, f]) => { const X = x + dx, Y = y + dy; if (X >= 0 && X < sw && Y < sh) V[Y * sw + X] += er * f; }); } }
        else { const nr = nearestOf(cols);
          for (let y = 0; y < sh; y++) for (let x = 0; x < sw; x++) { const q = y * sw + x;
            if (bm) { const o = (bm[y % bm.length][x % bm.length] - 0.5) * 72; idx[q] = nr(R[q] + o, G[q] + o, B[q] + o); continue; }
            const k = nr(R[q], G[q], B[q]), c = cols[k], er = [R[q] - c[0], G[q] - c[1], B[q] - c[2]]; idx[q] = k;
            K.forEach(([dx, dy, f]) => { const X = x + dx, Y = y + dy; if (X >= 0 && X < sw && Y < sh) { const z = Y * sw + X; R[z] += er[0] * f; G[z] += er[1] * f; B[z] += er[2] * f; } }); } }
        const o = O(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const c = cols[idx[((y / ps) | 0) * sw + ((x / ps) | 0)]], i = (y * w + x) * 4; o[i] = c[0]; o[i + 1] = c[1]; o[i + 2] = c[2]; }
        return { out: o }; } },
    { id: 'pix', g: 'pixel', n: 'Pixel', sub: 'Big blocks', svg: true,
      p: [sl('n', 'Blocks', 12, 200, 60), seg('col', 'Colors', [['own', 'Its own'], ['pal', 'The palette']], 'own'), seg('grid', 'Grid', [['off', 'Off'], ['on', 'On']], 'off')],
      blocks(C, e, P) { const cell = C.side / P.n, bw = Math.ceil(C.w / cell), bh = Math.ceil(C.h / cell), n = bw * bh, S3 = new Float32Array(n * 3), N = new Float32Array(n);
        for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const q = Math.min(bh - 1, (y / cell) | 0) * bw + Math.min(bw - 1, (x / cell) | 0), p = y * C.w + x; S3[q * 3] += C.R[p]; S3[q * 3 + 1] += C.G[p]; S3[q * 3 + 2] += C.B[p]; N[q]++; }
        const nr = P.col === 'pal' ? nearestOf(e.p) : null, cols = [];
        for (let q = 0; q < n; q++) { const c = [S3[q * 3] / (N[q] || 1) * 255, S3[q * 3 + 1] / (N[q] || 1) * 255, S3[q * 3 + 2] / (N[q] || 1) * 255]; cols.push(nr ? e.p[nr(c[0], c[1], c[2])] : c); }
        return { cell, bw, bh, cols }; },
      run(C, e, P) { const { cell, bw, bh, cols } = this.blocks(C, e, P), o = O(C.w, C.h), grid = P.grid === 'on' && cell >= 6;
        for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const q = Math.min(bh - 1, (y / cell) | 0) * bw + Math.min(bw - 1, (x / cell) | 0), c = cols[q], i = (y * C.w + x) * 4;
          const edge = grid && ((x % cell) < 1 || (y % cell) < 1) ? 0.82 : 1; o[i] = c[0] * edge; o[i + 1] = c[1] * edge; o[i + 2] = c[2] * edge; }
        return { out: o }; },
      svgOf(C, e, P) { const { cell, bw, bh, cols } = this.blocks(C, e, P), parts = [];
        for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) parts.push(`<rect x="${fmt(x * cell)}" y="${fmt(y * cell)}" width="${fmt(cell + 0.3)}" height="${fmt(cell + 0.3)}" fill="${hexOf(cols[y * bw + x])}"${P.grid === 'on' ? ' stroke="rgba(0,0,0,.18)" stroke-width="1"' : ''}/>`);
        return `<svg xmlns="http://www.w3.org/2000/svg" width="${C.w}" height="${C.h}" viewBox="0 0 ${C.w} ${C.h}" shape-rendering="crispEdges">${parts.join('')}</svg>`; } },
    { id: 'ascii', g: 'pixel', n: 'ASCII', sub: 'Made of type', paper: true, blackOk: true, text: true,
      inks: [{ k: 'a', n: 'Type', d: lightInk, on: (P) => P.col === 'ink' }], p: [sl('cols', 'Columns', 40, 200, 100), seg('col', 'Color', [['ink', 'One ink'], ['own', 'Its own']], 'ink')],
      run(C, e, P) { const ramp = ' .:-=+*#%@', cols = P.cols, cw = C.w / cols, rows = Math.max(1, Math.floor(C.h / (cw * 1.8))), ch = C.h / rows, cells = [];
        for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { let l = 0, R = 0, G = 0, B = 0, n = 0;
          for (let y = Math.floor(r * ch); y < Math.min(C.h, Math.floor((r + 1) * ch)); y++) for (let x = Math.floor(c * cw); x < Math.min(C.w, Math.floor((c + 1) * cw)); x++) { const p = y * C.w + x; l += C.L[p]; R += C.R[p]; G += C.G[p]; B += C.B[p]; n++; }
          n = n || 1; l /= n; const k = Math.round((e.onBlack ? l : 1 - l) * (ramp.length - 1)); cells.push([ramp[k], [R / n * 255, G / n * 255, B / n * 255]]); }
        const text = []; for (let r = 0; r < rows; r++) text.push(cells.slice(r * cols, r * cols + cols).map(x => x[0]).join('').replace(/\s+$/, ''));
        const o = O(C.w, C.h); fillO(o, e.paper); const ink = hexOf(e.ink('a')), own = P.col === 'own';
        return { out: o, text: text.join('\n'), draw(x) { x.font = `500 ${Math.min(ch * 0.95, cw / 0.6)}px ui-monospace, "SF Mono", Menlo, Consolas, monospace`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = ink;
          cells.forEach(([chh, c], i) => { if (chh === ' ') return; if (own) x.fillStyle = 'rgb(' + c.map(Math.round).join(',') + ')'; x.fillText(chh, ((i % cols) + 0.5) * cw, (Math.floor(i / cols) + 0.5) * ch); }); } }; } },
    // Maker looks: things people make by hand from a picture
    { id: 'lino', g: 'make', n: 'Linocut', sub: 'Carved and rolled', paper: true, blackOk: true,
      inks: [{ k: 'a', n: 'Ink', d: lightInk }], p: [sl('lvl', 'Darks', 10, 90, 45), sl('cut', 'Cuts', 20, 140, 60), sl('ang', 'Gouge angle', 0, 180, 20, '°'), sl('rough', 'Rough edges', 0, 100, 45)],
      run(C, e, P) { const sm = Math.max(1, C.side / 600), Lb = blur(C.L, C.w, C.h, sm * 2), cell = C.side / P.cut, a = P.ang * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), wob = P.rough / 100, s = 1 - P.lvl / 100, band = 0.42, T = new Float32Array(C.L.length);
        for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const p = y * C.w + x; let t = e.onBlack ? Lb[p] : 1 - Lb[p];
          t += wob * 0.14 * (vnoise(x / (5 * sm), y / (5 * sm)) - 0.5);
          if (t >= s) { T[p] = (wob && vnoise(x / (1.6 * sm) + 91, y / (1.6 * sm)) > 0.9 - wob * 0.05) ? 0.15 : 1; continue; }
          const k = (t - (s - band)) / band; if (k <= 0) continue;
          const u = (x * ca + y * sa) / cell, v = (-x * sa + y * ca) / cell + wob * 0.5 * (vnoise(u * 0.35, Math.floor((-x * sa + y * ca) / cell) * 3.1) - 0.5), fv = v - Math.floor(v) - 0.5;
          const taper = 0.75 + 0.25 * vnoise(u * 0.8, v * 2);
          T[p] = clamp01((0.5 * k * taper - Math.abs(fv)) * cell + 0.5); }
        const o = O(C.w, C.h); fillO(o, e.paper); overlay(o, T, e.ink('a')); return { out: o }; } },
    { id: 'tattoo', g: 'make', n: 'Tattoo stencil', sub: 'Linework for transfer', paper: true, blackOk: true,
      inks: [{ k: 'a', n: 'Ink', d: (e) => e.onBlack ? LIGHT : [66, 44, 124] }], p: [sl('det', 'Detail', 1, 10, 5), sl('wt', 'Line weight', 1, 10, 4), seg('sh', 'Shading', [['none', 'None'], ['dots', 'Dots'], ['hatch', 'Hatch']], 'none'), sl('dk', 'Shade level', 10, 90, 40)],
      note: 'Purple is the color of thermal transfer paper. Pick black or any ink for a plain line drawing.',
      run(C, e, P) { const sm = Math.max(1, C.side / 600), r1 = Math.max(0.6, sm * (0.9 + (10 - P.det) * 0.28)), A = blur(C.L, C.w, C.h, r1), B = blur(C.L, C.w, C.h, r1 * 2.4), th = 0.006 + (10 - P.det) * 0.003, n = C.L.length;
        let T = new Float32Array(n); for (let p = 0; p < n; p++) { const d = e.onBlack ? A[p] - B[p] : B[p] - A[p]; T[p] = clamp01((d - th) / 0.01); }
        const rw = sm * P.wt * 0.3; if (rw >= 0.5) { const Tb = blur(T, C.w, C.h, rw); for (let p = 0; p < n; p++) T[p] = clamp01((Tb[p] - 0.12) * 3.5); }
        if (P.sh !== 'none') { const thr = 1 - P.dk / 100, g = Math.max(3, sm * 3.2), sp = Math.max(4, sm * 6);
          for (let y = 0; y < C.h; y++) for (let x = 0; x < C.w; x++) { const p = y * C.w + x, t = e.onBlack ? A[p] : 1 - A[p], k = (t - thr) / (1 - thr); if (k <= 0) continue; let c = 0;
            if (P.sh === 'dots') { const gx = Math.floor(x / g), gy = Math.floor(y / g); if (hash(gx, gy) < k * 1.1) { const cx = (gx + 0.3 + 0.4 * hash(gy, gx)) * g, cy = (gy + 0.3 + 0.4 * hash(gx + 5, gy)) * g; c = clamp01(sm * 0.85 - Math.hypot(x - cx, y - cy) + 0.5); } }
            else { const fv = (x + y) / sp - Math.floor((x + y) / sp) - 0.5; c = clamp01((0.18 * Math.min(1, k * 1.4) - Math.abs(fv)) * sp + 0.5); }
            if (c > T[p]) T[p] = c; } }
        const o = O(C.w, C.h); fillO(o, e.paper); overlay(o, T, e.ink('a')); return { out: o }; } },
    { id: 'xst', g: 'make', n: 'Cross-stitch', sub: 'A chart with a key', chart: 1, text: true, textLabel: 'Copy key',
      p: [sl('st', 'Stitches across', 30, 150, 70), sl('nc', 'Colors', 2, 12, 8), seg('src', 'Colors from', [['own', 'The picture'], ['pal', 'Its palette']], 'own'), seg('sym', 'Symbols', [['on', 'On'], ['off', 'Off']], 'on')],
      note: 'Colors are given as hex. Match them to your own threads.',
      run(C, e, P) { return chartRun(C, e, P, 'x'); } },
    { id: 'knit', g: 'make', n: 'Knitting chart', sub: 'Colorwork by the stitch', chart: 1, text: true, textLabel: 'Copy key',
      p: [sl('st', 'Stitches across', 30, 150, 60), sl('nc', 'Colors', 2, 12, 5), seg('src', 'Colors from', [['own', 'The picture'], ['pal', 'Its palette']], 'own'), seg('sym', 'Symbols', [['on', 'On'], ['off', 'Off']], 'off')],
      note: 'Each cell is one stitch, drawn a little wider than tall, as knit stitches are. Read right to left on knit rows.',
      run(C, e, P) { return chartRun(C, e, P, 'k'); } },
  ];
  const FXM = {}; FX.forEach(f => { FXM[f.id] = f; });
  // Vector is a group here too (12 Dec 2026, Paul: fold Vector into Studio). Its engine stays in js/vector.js; picking the group hands the work over
  const GRPS = [['tone', 'Tone'], ['print', 'Print'], ['make', 'Maker'], ['pixel', 'Pixel'], ['vector', 'Vector']];

  function params(fx) { const o = {}; (fx.p || []).forEach(d => { o[d.k] = d.d; }); const s = S.fp[fx.id] || {}; Object.keys(s).forEach(k => { if (k !== 'inks') o[k] = s[k]; }); return o; }
  function envOf(fx, P) {
    const pk = !fx.paper ? 'cream' : (S.paper === 'black' && !fx.blackOk) ? 'cream' : (PAPERS[S.paper] ? S.paper : 'cream'), paper = PAPERS[pk][1];
    const p = (pal.length ? pal : ['#2B2B2B', '#8A5A3C', '#D9CBB3']).map(rgb), byL = p.slice().sort((a, b) => lum(a) - lum(b)), vivid = p.slice().sort((a, b) => chroma(b) - chroma(a))[0];
    const e = { pk, paper, onBlack: pk === 'black', p, byL, vivid, dark: byL[0], light: byL[byL.length - 1], P };
    const fi = (S.fp[fx.id] || {}).inks || {};
    e.ink = (k) => { const h = fi[k]; if (h && /^#[0-9a-f]{6}$/i.test(h)) return rgb(h); const s = (fx.inks || []).find(x => x.k === k); return s ? s.d(e) : DARKINK; };
    return e;
  }
  function render(maxSide) {
    const fx = FXM[S.fx] || FXM.orig, g = geom(maxSide), C = mkCtx(g), P = params(fx), e = envOf(fx, P), r = fx.run(C, e, P) || {};
    if (A.grain) grainOn(r.out, C.w, C.h, A.grain);
    const cv = document.createElement('canvas'); cv.width = C.w; cv.height = C.h + (r.foot || 0); const x = cv.getContext('2d'); x.putImageData(new ImageData(r.out, C.w, C.h), 0, 0);
    if (r.draw) r.draw(x);
    if (r.foot && r.drawFoot) r.drawFoot(x, C.h, C.w);
    return { cv, r, C, fx, P, e };
  }
  let sT = 0;
  function schedule() { cancelAnimationFrame(sT); sT = requestAnimationFrame(() => { if (M !== 'studio' || !W || !pic || picErr || cmp) return;
    try { const o = render(PREV); lastOut = o; paintPreview(o.cv); } catch (er) { msg.textContent = 'That look didn’t work in this browser.'; } }); }

  function studioPanel() {
    const side = el.querySelector('.pv-dx-side'), st = side.scrollTop, fx = FXM[S.fx] || FXM.orig, P = params(fx), grp = S.grp || fx.g;
    const segH = (attr, list, cur) => `<div class="pv-st-seg">${list.map(([v, n]) => `<button type="button" ${attr}="${v}" class="${String(cur) === String(v) ? 'on' : ''}">${esc(n)}</button>`).join('')}</div>`;
    const pH = (d) => d.t === 'seg' ? `<div class="pv-st-lab">${esc(d.n)}</div><div class="pv-st-seg">${d.o.map(([v, n]) => `<button type="button" data-pseg="${d.k}" data-v="${v}" class="${P[d.k] === v ? 'on' : ''}">${esc(n)}</button>`).join('')}</div>`
      : `<label class="pv-st-sl">${esc(d.n)}<input type="range" min="${d.min}" max="${d.max}" step="1" value="${P[d.k]}" data-p="${d.k}"><output>${P[d.k]}${d.u}</output></label>`;
    const fold = (k, n, inner) => `<details class="pv-st-fold" data-fold="${k}"${S.folds[k] ? ' open' : ''}><summary>${n}</summary>${inner}</details>`;
    // 12 Dec 2026 (Paul: still too many options showing): one setting shows, everything else waits in More
    const ps = fx.p || [], setH = ps.slice(0, 1).map(pH).join(''), setMore = ps.slice(1).map(pH).join('');
    const e = envOf(fx, P), slots = (fx.inks || []).filter(s => !s.on || s.on(P));
    const inkH = slots.length ? `<div class="pv-st-lab">${slots.length > 1 ? 'Inks' : 'Ink'}</div><div class="pv-st-inks">${slots.map(s => `<button type="button" class="pv-st-ink ${pick === s.k ? 'on' : ''}" data-slot="${s.k}"><i style="background:${hexOf(e.ink(s.k))}"></i>${esc(s.n)}</button>`).join('')}</div>` +
      (pick && slots.some(s => s.k === pick) ? `<div class="pv-st-pick">${pal.length ? `<div class="pv-st-lab">From the picture</div><div class="pv-st-sws">${pal.map(h => `<button type="button" data-ink="${h}" style="background:${h}" data-tip="${h}" aria-label="${h}"></button>`).join('')}</div>` : ''}
        <div class="pv-st-lab">Riso drums</div><div class="pv-st-sws">${RISO.map(([n, h]) => `<button type="button" data-ink="${h}" style="background:${h}" data-tip="${esc(n)}" data-tip2="${h}" aria-label="${esc(n)}"></button>`).join('')}</div>
        <div class="pv-st-any"><label>Any color <input type="color" data-inkc value="${hexOf(e.ink(pick)).toLowerCase()}"></label><button type="button" class="pv-dx-quiet" data-ink="">Back to auto</button></div></div>` : '') : '';
    const papH = fx.paper ? `<div class="pv-st-lab">Paper</div>${segH('data-paper', Object.keys(PAPERS).filter(k => k !== 'black' || fx.blackOk).map(k => [k, PAPERS[k][0]]), e.pk)}` : '';
    const adjH = [['bri', 'Brightness', -50, 50, ''], ['con', 'Contrast', 50, 150, '%'], ['sat', 'Saturation', 0, 200, '%'], ['warm', 'Warmth', -50, 50, ''], ['grain', 'Grain', 0, 100, '']]
      .map(([k, n, a, b, u]) => `<label class="pv-st-sl">${n}<input type="range" min="${a}" max="${b}" step="1" value="${A[k]}" data-adj="${k}" data-u="${u}"><output>${A[k]}${u}</output></label>`).join('');
    const frH = `${segH('data-ratio', RATIOS, FR.ratio)}
      <div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-rot="-90">Rotate left</button><button type="button" class="pv-dx-quiet" data-rot="90">Rotate right</button><button type="button" class="pv-dx-quiet ${FR.flip ? 'on' : ''}" data-flip>Flip</button></div>
      ${FR.ratio !== 'orig' ? '<div class="pv-dx-note">Drag the picture to move the crop.</div>' : ''}`;
    const ok = pic && !picErr;
    // one main button and the look's own export; size, JPEG and Copy wait in More
    const own = (fx.plates ? '<button type="button" class="pv-dx-quiet" data-a="szip">Plates (.zip)</button>' : '') + (fx.svg ? '<button type="button" class="pv-dx-quiet" data-a="ssvg">SVG</button>' : '') + (fx.text ? '<button type="button" class="pv-dx-quiet" data-a="stxt">' + esc(fx.textLabel || 'Copy as text') + '</button>' : '');
    const acts = `<button type="button" class="pv-dx-main" data-a="spng">Download</button><div class="pv-st-row">${own}<button type="button" class="pv-dx-quiet" data-cmp>Hold to compare</button></div>`;
    const saveH = `<div class="pv-dx-h">Save</div><select class="pv-st-sel" data-oszsel aria-label="Size">${Object.keys(OUTS).map(k => `<option value="${k}"${S.osz === k ? ' selected' : ''}>${OUTS[k][0]}, ${OUTS[k][1]} px</option>`).join('')}</select>` +
      '<div class="pv-st-row pv-st-acts2"><button type="button" class="pv-dx-quiet" data-a="sjpg">JPEG</button><button type="button" class="pv-dx-quiet" data-a="scopy">Copy</button><button type="button" class="pv-dx-quiet" data-a="sreset">Reset</button></div>';
    body.innerHTML = `${segH('data-grp', GRPS, grp)}
      <div class="pv-st-seg pv-st-looks">${FX.filter(f => f.g === grp).map(f => `<button type="button" data-fx="${f.id}" class="${f.id === fx.id ? 'on' : ''}" data-tip="${esc(f.sub)}">${esc(f.n)}</button>`).join('')}</div>
      ${setH}
      <div class="pv-dx-acts">${acts}</div>
      ${fold('more', 'More', `${setMore}${inkH}${papH}<div class="pv-dx-h">Adjust</div>${adjH}<div class="pv-dx-h">Crop and turn</div>${frH}${saveH}`)}
      <div class="pv-dx-note">${esc(credit(W))}${fx.note ? ' ' + esc(fx.note) : ''}${fx.plates ? ' ' + esc(PLATENOTE) : ''}</div>`;
    body.querySelectorAll('.pv-dx-acts button:not([data-cmp]), .pv-st-acts2 button:not([data-a="sreset"])').forEach(b => { b.disabled = !ok; });
    side.scrollTop = st;
    el.querySelector('.pv-dx-pv').classList.toggle('pv-st-grab', FR.ratio !== 'orig' && ok);
    if (picErr) { msg.textContent = "This museum's server won't let the picture be redrawn here. The picture itself is still free to download from its page."; pvc.width = 10; pvc.height = 10; return; }
    if (!pic) { msg.textContent = 'Loading the picture…'; return; }
    msg.textContent = ''; schedule();
  }
  // a store-only zip, for the plates
  function crc32(u) { let t = crc32.t; if (!t) { t = crc32.t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } }
    let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = t[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
  function zipOf(files) {
    const enc = new TextEncoder(), parts = [], cen = []; let off = 0;
    files.forEach(f => { const nm = enc.encode(f.name), crc = crc32(f.data), hd = new DataView(new ArrayBuffer(30)), L = f.data.length;
      hd.setUint32(0, 0x04034b50, true); hd.setUint16(4, 20, true); hd.setUint16(12, 0x21, true); hd.setUint32(14, crc, true); hd.setUint32(18, L, true); hd.setUint32(22, L, true); hd.setUint16(26, nm.length, true);
      parts.push(hd.buffer, nm, f.data);
      const c = new DataView(new ArrayBuffer(46)); c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(14, 0x21, true); c.setUint32(16, crc, true); c.setUint32(20, L, true); c.setUint32(24, L, true); c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
      cen.push(c.buffer, nm); off += 30 + nm.length + L; });
    const cs = cen.reduce((s, b) => s + b.byteLength, 0), en = new DataView(new ArrayBuffer(22));
    en.setUint32(0, 0x06054b50, true); en.setUint16(8, files.length, true); en.setUint16(10, files.length, true); en.setUint32(12, cs, true); en.setUint32(16, off, true);
    return new Blob([...parts, ...cen, en.buffer], { type: 'application/zip' });
  }
  async function platesZip(o) {
    const files = [], { C } = o, lines = ['Plates for ' + W.title + (W.artist ? ' — ' + W.artist : '') + ', ' + o.fx.n + ' look, from The Open Artchive.', 'Black is where the ink goes. Print each plate in its ink, in the order listed.', ''];
    for (let k = 0; k < o.r.plates.length; k++) { const pl = o.r.plates[k], c = document.createElement('canvas'); c.width = C.w; c.height = C.h; const x = c.getContext('2d'), im = x.createImageData(C.w, C.h);
      for (let p = 0, i = 0; p < pl.T.length; p++, i += 4) { const v = 255 * (1 - pl.T[p]); im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
      x.putImageData(im, 0, 0); const name = (k + 1) + ' ' + clean(pl.name) + '.png'; files.push({ name, data: new Uint8Array(await (await toBlob(c, 'image/png')).arrayBuffer()) });
      lines.push(name + ': ' + hexOf(pl.ink)); }
    if (o.fx.id === 'riso') lines.push('', RISONOTE);
    files.push({ name: 'inks.txt', data: new TextEncoder().encode(lines.join('\n') + '\n') });
    return zipOf(files);
  }

  // ================= Poster =================
  const LAYS = { flush: ['Flush', 'Big, left, upright'], centre: ['Centered', 'Italic, on the middle'] };
  function ncNote(w) {
    if (w.nc) return 'This line is free for non-commercial use only. Print it for your own wall; don’t sell it.';
    if (w.audit === 'quoted') return 'This line is quoted from a book still in copyright. Print it for your own wall; don’t sell it.';
    return '';
  }
  // the size picker Print and the poster share: four common sizes, the rest in a dropdown
  const MAINSZ = ['8x10', '11x14', '16x20', 'a3'];
  function sizePick(port) {
    const sub = (id) => port ? (PSIZES[id].u === 'in' ? PSIZES[id].w + ' × ' + PSIZES[id].h + ' in' : PSIZES[id].mm.map(v => v / (PSIZES[id].u === 'cm' ? 10 : 1)).join(' × ') + ' ' + PSIZES[id].u) : psub(id);
    const other = !MAINSZ.includes(S.psz);
    return `<div class="pv-dx-h">Size</div><div class="pv-dx-g">${MAINSZ.map(id => `<button type="button" data-psz="${id}" class="${S.psz === id ? 'on' : ''}">${PSIZES[id].n}<span>${esc(sub(id))}</span></button>`).join('')}</div>
      <select class="pv-st-sel" data-pszsel aria-label="Other sizes"><option value=""${other ? '' : ' selected'}>Other sizes…</option>${Object.keys(PSIZES).filter(id => !MAINSZ.includes(id)).map(id => `<option value="${id}"${S.psz === id ? ' selected' : ''}>${PSIZES[id].n} (${esc(sub(id))})</option>`).join('')}</select>`;
  }
  const pF = () => { const F = PSIZES[S.psz] || PSIZES['8x10']; return { n: F.n, wIn: F.w, hIn: F.h }; };
  function posterPanel() {
    const grp = (k, obj, cur) => Object.keys(obj).map(id => { const o = obj[id], n = Array.isArray(o) ? o[0] : o.n, sub = Array.isArray(o) ? o[1] : o.sub;
      return `<button type="button" data-${k}="${id}" class="${cur === id ? 'on' : ''}">${n}<span>${esc(sub)}</span></button>`; }).join('');
    const nc = ncNote(W);
    body.innerHTML = `${sizePick(true)}
      <div class="pv-dx-h">Layout</div><div class="pv-dx-g">${grp('lay', LAYS, S.lay)}</div>
      <div class="pv-dx-h">Look</div><div class="pv-dx-g">${grp('plook', { paper: ['Paper', 'Black on cream'], dark: ['Dark', 'Light on black'] }, S.plook)}</div>
      ${window.pvMarkHtml ? window.pvMarkHtml() : ''}
      <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="pdf">Download print PDF</button><div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-a="pjpg">JPEG</button></div></div>
      <div class="pv-dx-note">${esc(dpiNote())}${nc ? '<br><br>' + esc(nc) : ''}</div>`;
    const F = pF(), pw = touch ? 900 : 1200; setAr(F.wIn / F.hIn);
    fonts().then(() => { if (M !== 'poster' || !W) return; const c = document.createElement('canvas'); c.width = pw; c.height = Math.round(pw * F.hIn / F.wIn); drawPoster(c.getContext('2d'), c.width, c.height); paintPreview(c); });
  }
  function dpiOf() { const F = pF(), max = touch ? 16e6 : 40e6; return Math.min(300, Math.floor(Math.sqrt(max / (F.wIn * F.hIn)))); }
  function dpiNote() { const F = pF(), d = dpiOf(); return `Trim size ${F.n}${PSIZES[S.psz] && PSIZES[S.psz].u === 'in' ? ' in' : ''}, no bleed, ${d} dpi (${Math.round(F.wIn * d)} × ${Math.round(F.hIn * d)} px).`; }
  function drawPoster(x, PW, PH) {
    const w = W, K = LOOK[S.plook], text = String(w.hook || w.quote || '').trim(), m = PW * 0.085, centre = S.lay === 'centre';
    x.fillStyle = K.bg; x.fillRect(0, 0, PW, PH); x.textBaseline = 'alphabetic';
    const face = centre ? (px) => `italic 400 ${px}px "Cormorant Garamond", Georgia, serif` : (px) => `500 ${px}px "Cormorant Garamond", Georgia, serif`;
    const lead = centre ? 1.22 : 1.06, boxW = centre ? PW * 0.74 : PW - 2 * m, boxH = centre ? PH * 0.52 : PH * 0.66;
    let fit = null;
    for (let px = PW * (centre ? 0.1 : 0.15); px >= PW * 0.028; px *= 0.96) { x.font = face(px); const lines = wrap(x, text, boxW); if (lines.length * px * lead <= boxH && Math.max(...lines.map(t => x.measureText(t).width)) <= boxW) { fit = { px, lines }; break; } }
    if (!fit) { const px = PW * 0.028; x.font = face(px); fit = { px, lines: wrap(x, text, boxW) }; }
    x.font = face(fit.px); x.fillStyle = K.fg;
    const by = (w.artist || '').toUpperCase(), tl = [w.title, yearOf(w)].filter(Boolean).join(', '), tr = w.translator ? 'Translated by ' + w.translator : '';
    const fA = PW * 0.017, fT = PW * 0.024, fS = PW * 0.0125;
    if (!centre) {
      fit.lines.forEach((ln, i) => x.fillText(ln, m - fit.px * 0.03, m + fit.px * 0.82 + i * fit.px * lead));
      const yb = PH - m; let y = yb;
      if (!window.pvMark || window.pvMark()) { x.fillStyle = K.mute; x.font = `500 ${fS * 1.3}px "Cormorant Garamond", Georgia, serif`; tracked(x, 'THE OPEN ARTCHIVE', PW - m, yb, fS * 1.3 * 0.3, 'right'); }
      x.fillStyle = K.mute; x.font = `400 ${fS}px Inter, sans-serif`;
      if (tr) { x.fillText(ellipsize(x, tr, PW * 0.6), m, y); y -= fS * 2.1; }
      x.fillStyle = K.fg; x.font = `italic 400 ${fT}px "Cormorant Garamond", Georgia, serif`; x.fillText(ellipsize(x, tl, PW * 0.62), m, y); y -= fT * 1.35;
      x.font = `500 ${fA}px Inter, sans-serif`; tracked(x, by, m, y, fA * 0.18); y -= fA * 2.2;
      x.fillStyle = K.rule; x.fillRect(m, y, PW - 2 * m, Math.max(1, PW * 0.0009));
    } else {
      const qh = fit.lines.length * fit.px * lead, top = PH * 0.45 - qh / 2;
      x.textAlign = 'center'; fit.lines.forEach((ln, i) => x.fillText(ln, PW / 2, top + fit.px * 0.82 + i * fit.px * lead));
      let y = top + qh + fit.px * 0.55; x.fillStyle = K.rule; x.fillRect(PW / 2 - PW * 0.03, y, PW * 0.06, Math.max(1, PW * 0.0009)); y += fA * 3;
      x.fillStyle = K.fg; x.font = `500 ${fA}px Inter, sans-serif`; x.textAlign = 'left'; tracked(x, by, PW / 2, y, fA * 0.18, 'center'); y += fT * 1.45;
      x.textAlign = 'center'; x.font = `italic 400 ${fT}px "Cormorant Garamond", Georgia, serif`; x.fillText(ellipsize(x, tl, PW * 0.7), PW / 2, y);
      if (tr) { y += fS * 2.2; x.fillStyle = K.mute; x.font = `400 ${fS}px Inter, sans-serif`; x.fillText(ellipsize(x, tr, PW * 0.7), PW / 2, y); }
      x.textAlign = 'left'; if (!window.pvMark || window.pvMark()) { x.fillStyle = K.mute; x.font = `500 ${fS * 1.3}px "Cormorant Garamond", Georgia, serif`; tracked(x, 'THE OPEN ARTCHIVE', PW / 2, PH - m, fS * 1.3 * 0.3, 'center'); }
    }
    x.textAlign = 'left';
  }
  async function posterCanvas() {
    await fonts(); const F = pF(), d = dpiOf(), c = document.createElement('canvas');
    c.width = Math.round(F.wIn * d); c.height = Math.round(F.hIn * d); drawPoster(c.getContext('2d'), c.width, c.height); return c;
  }
  // a one-page PDF at trim size holding the JPEG (DCT) at full resolution
  async function pdfOf(jpeg, pw, ph, iw, ih, title) {
    const enc = new TextEncoder(), chunks = [], offs = []; let len = 0;
    const put = (b) => { const u = typeof b === 'string' ? enc.encode(b) : b; chunks.push(u); len += u.length; };
    const obj = (n, s) => { offs[n] = len; put(`${n} 0 obj\n${s}\nendobj\n`); };
    const asc = (s) => String(s).normalize('NFKD').replace(/[^\x20-\x7e]/g, '').replace(/[()\\]/g, '');
    put('%PDF-1.4\n'); put(new Uint8Array([37, 226, 227, 207, 211, 10]));
    obj(1, '<< /Type /Catalog /Pages 2 0 R >>');
    obj(2, '<< /Type /Pages /Kids [3 0 R] /Count 1 >>');
    obj(3, `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pw.toFixed(2)} ${ph.toFixed(2)}] /TrimBox [0 0 ${pw.toFixed(2)} ${ph.toFixed(2)}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>`);
    offs[4] = len; put(`4 0 obj\n<< /Type /XObject /Subtype /Image /Width ${iw} /Height ${ih} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${jpeg.length} >>\nstream\n`); put(jpeg); put('\nendstream\nendobj\n');
    const cs = `q ${pw.toFixed(2)} 0 0 ${ph.toFixed(2)} 0 0 cm /Im0 Do Q`; obj(5, `<< /Length ${cs.length} >>\nstream\n${cs}\nendstream`);
    obj(6, `<< /Title (${asc(title)}) /Producer (The Open Artchive) >>`);
    const xref = len; put(`xref\n0 7\n0000000000 65535 f \n` + offs.slice(1).map(o => String(o).padStart(10, '0') + ' 00000 n \n').join(''));
    put(`trailer\n<< /Size 7 /Root 1 0 R /Info 6 0 R >>\nstartxref\n${xref}\n%%EOF\n`);
    return new Blob(chunks, { type: 'application/pdf' });
  }

  // ================= Print (art): frame sizes, a mat, a caption, a frame-ready PDF (11 Dec 2026) =================
  const PSIZES = {
    '5x7': { n: '5 × 7', w: 5, h: 7, u: 'in' }, '8x10': { n: '8 × 10', w: 8, h: 10, u: 'in' }, '11x14': { n: '11 × 14', w: 11, h: 14, u: 'in' },
    '12x16': { n: '12 × 16', w: 12, h: 16, u: 'in' }, '16x20': { n: '16 × 20', w: 16, h: 20, u: 'in' }, '18x24': { n: '18 × 24', w: 18, h: 24, u: 'in' },
    a4: { n: 'A4', w: 210 / 25.4, h: 297 / 25.4, u: 'mm', mm: [210, 297] }, a3: { n: 'A3', w: 297 / 25.4, h: 420 / 25.4, u: 'mm', mm: [297, 420] },
    a2: { n: 'A2', w: 420 / 25.4, h: 594 / 25.4, u: 'mm', mm: [420, 594] }, c5070: { n: '50 × 70', w: 500 / 25.4, h: 700 / 25.4, u: 'cm', mm: [500, 700] } };
  const MATS = { none: ['No mat', 'Edge to edge, cropped to fit'], thin: ['Thin mat', 'A narrow border'], wide: ['Wide mat', 'A gallery border'] };
  const MATC = { white: { n: 'White', bg: '#fbfaf7', fg: '#1a1a1a', mute: '#6b665e' }, cream: { n: 'Cream', bg: '#f1ece3', fg: '#1a1a1a', mute: '#6b665e' }, black: { n: 'Black', bg: '#141414', fg: '#e9e4da', mute: '#9a958c' } };
  const landOf = () => { const a = pic ? pic.naturalWidth / pic.naturalHeight : (+W.ar || 0.8); return a > 1.05; };
  function pdims(id) { const F = PSIZES[id || S.psz] || PSIZES['8x10'], l = landOf(); return { F, wIn: l ? F.h : F.w, hIn: l ? F.w : F.h, land: l }; }
  function psub(id) { const F = PSIZES[id], l = landOf(); if (F.u === 'in') return (l ? F.h + ' × ' + F.w : F.w + ' × ' + F.h) + ' in';
    const [a, b] = F.mm, d = F.u === 'cm' ? 10 : 1; return (l ? b / d + ' × ' + a / d : a / d + ' × ' + b / d) + ' ' + F.u; }
  // where the picture and the caption sit on the sheet, in pixels
  function playout(PW, PH) {
    const sh = Math.min(PW, PH), mat = S.mat !== 'none', cap = mat && S.cap === 'on';
    if (!mat) return { x: 0, y: 0, w: PW, h: PH, cover: true, sh, cap: false };
    const m = sh * (S.mat === 'wide' ? 0.14 : 0.06), capH = cap ? sh * 0.085 : 0;
    const ax = m, ay = m, aw = PW - 2 * m, ah = PH - m - m * 1.35 - capH;
    let dw = aw, dh = ah; if (pic) { const s = Math.min(aw / pic.naturalWidth, ah / pic.naturalHeight); dw = pic.naturalWidth * s; dh = pic.naturalHeight * s; }
    else { const a = +W.ar || 0.8; if (aw / ah > a) dw = ah * a; else dh = aw / a; }
    return { x: ax + (aw - dw) / 2, y: ay + (ah - dh) / 2, w: dw, h: dh, cover: false, sh, cap };
  }
  function drawPrint(x, PW, PH) {
    const w = W, C = MATC[S.matc] || MATC.white, L = playout(PW, PH);
    x.fillStyle = C.bg; x.fillRect(0, 0, PW, PH); x.textBaseline = 'alphabetic';
    if (pic && !picErr) {
      if (L.cover) { const s = Math.max(PW / pic.naturalWidth, PH / pic.naturalHeight), dw = pic.naturalWidth * s, dh = pic.naturalHeight * s;
        x.imageSmoothingQuality = 'high'; x.drawImage(pic, (PW - dw) / 2, (PH - dh) / 2, dw, dh); }
      else { x.imageSmoothingQuality = 'high'; x.drawImage(pic, L.x, L.y, L.w, L.h); }
    } else { x.fillStyle = S.matc === 'black' ? '#2a2a2a' : '#d9d4cb'; x.fillRect(L.x, L.y, L.w, L.h); }
    if (!L.cap) return;
    const fT = L.sh * 0.021, fS = L.sh * 0.0105, cw = Math.max(L.w, PW * 0.3), X0 = L.x;
    let y = L.y + L.h + L.sh * 0.02 + fT;
    const wm = 0;   // 19 Dec 2026 (Paul): nothing of ours on a print; the caption is the work's own label
    x.fillStyle = C.fg; x.font = `italic 400 ${fT}px "Cormorant Garamond", Georgia, serif`; x.fillText(ellipsize(x, w.title || '', Math.max(cw - wm - fS * 3, cw * 0.4)), X0, y);
    y += fS * 1.9; x.font = `400 ${fS}px Inter, sans-serif`; x.fillText(ellipsize(x, [w.artist, yearOf(w)].filter(Boolean).join(', '), cw), X0, y);
    const l3 = [w.museum, w.photoCredit ? 'Photo: ' + w.photoCredit : ''].filter(Boolean).join(' · ');
    if (l3) { y += fS * 1.8; x.fillStyle = C.mute; x.fillText(ellipsize(x, l3, cw), X0, y); }
  }
  function pdpiOf() { const { wIn, hIn } = pdims(), max = touch ? 16e6 : 40e6; return Math.min(300, Math.floor(Math.sqrt(max / (wIn * hIn)))); }
  function sharpNote() {
    if (!pic || picErr) return '';
    const { wIn, hIn } = pdims(), PW = 1000, PH = PW * hIn / wIn, L = playout(PW, PH);
    const s = L.cover ? Math.max(PW / pic.naturalWidth, PH / pic.naturalHeight) : L.w / pic.naturalWidth, d = Math.round(PW / wIn / s);
    if (d >= 250) return `The picture prints at about ${d} dpi here: sharp.`;
    if (d >= 150) return `The picture prints at about ${d} dpi here: fine at arm’s length.`;
    return `The picture prints at about ${d} dpi here, so it will look soft. Try a smaller size.`;
  }
  function printPanel() {
    const btns = (k, ids, cur, nm, sub) => ids.map(id => `<button type="button" data-${k}="${id}" class="${cur === id ? 'on' : ''}">${nm(id)}<span>${esc(sub(id))}</span></button>`).join('');
    const ready = !!pic && !picErr, { F, wIn, hIn } = pdims(), d = pdpiOf();
    const capRow = S.mat === 'none' ? '' : `<div class="pv-dx-h">Caption</div><div class="pv-dx-g">${btns('cap', ['on', 'off'], S.cap, id => id === 'on' ? 'Caption' : 'No caption', id => id === 'on' ? 'Title, maker, holder' : 'Just the picture')}</div>`;
    const credNote = (w => (S.mat === 'none' || S.cap === 'off') && w.photoCredit ? `<br><br>The photograph asks for a credit: Photo: ${esc(w.photoCredit)}. Keep the caption on, or credit it beside the frame.` : '')(W);
    body.innerHTML = `${sizePick(false)}
      <div class="pv-dx-h">Mat</div><div class="pv-dx-g">${btns('mat', Object.keys(MATS), S.mat, id => MATS[id][0], id => MATS[id][1])}</div>
      ${S.mat === 'none' ? '' : `<div class="pv-dx-h">Mat color</div><div class="pv-dx-g">${btns('matc', Object.keys(MATC), S.matc, id => MATC[id].n, id => id === 'black' ? 'Light caption' : 'Dark caption')}</div>`}
      ${capRow}
      <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="rpdf">Download print PDF</button><div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-a="rjpg">JPEG</button></div></div>
      <div class="pv-dx-note">${picErr ? 'This holder won’t let the picture be redrawn in the browser, so it can’t be set as a print here. The Download card in the open work hands over the full file.' : !pic ? 'Loading the picture…' : esc(`Trim size ${psub(S.psz)}, no bleed, ${d} dpi (${Math.round(wIn * d)} × ${Math.round(hIn * d)} px). ` + sharpNote())}${credNote}</div>`;
    body.querySelectorAll('.pv-dx-acts button').forEach(b => { b.disabled = !ready; });
    const pw = touch ? 800 : 1100; setAr(wIn / hIn);
    fonts().then(() => { if (M !== 'print' || !W) return; const c = document.createElement('canvas'); c.width = pw; c.height = Math.round(pw * hIn / wIn); drawPrint(c.getContext('2d'), c.width, c.height); paintPreview(c); });
  }
  async function printCanvas() {
    await fonts(); const { wIn, hIn } = pdims(), d = pdpiOf(), c = document.createElement('canvas');
    c.width = Math.round(wIn * d); c.height = Math.round(hIn * d); drawPrint(c.getContext('2d'), c.width, c.height); return c;
  }
  // in Print, ask for the holder's larger file behind the screen one and swap it in if the browser may read it
  function biggerPic(w, t) {
    let src = null; try { src = window.pvBigSrc ? window.pvBigSrc(w, 2) : null; } catch (e) {}
    if (!src || (pic && pic.src === src)) return;
    Promise.race([loadImg(src), new Promise((_, r) => setTimeout(() => r(new Error('slow')), 12000))]).then(i => {
      if (t !== tok || M !== 'print') return; if (readable(i) && (!pic || picErr || i.naturalWidth > pic.naturalWidth)) { pic = i; picErr = false; printPanel(); } }, () => {});
  }

  // ---- events ----
  const fxNow = () => FXM[S.fx] || FXM.orig;
  const fpOf = (id) => (S.fp[id] = S.fp[id] || {});
  let kT = 0; const keepSoon = () => { clearTimeout(kT); kT = setTimeout(keep, 300); };
  el.addEventListener('click', async (e) => {
    if (e.target.closest('.pv-dip-x')) { close(); return; }
    const hx = e.target.closest('[data-hex]'); if (hx) { copyText(hx.dataset.hex, hx.querySelector('b')); return; }
    const lk = e.target.closest('[data-look]'); if (lk) { S.look = lk.dataset.look; keep(); palettePanel(); return; }
    for (const k of ['lay', 'plook', 'psz', 'mat', 'matc', 'cap']) { const b = e.target.closest(`[data-${k}]`); if (b) { S[k] = b.dataset[k]; keep(); drawTab(); return; } }
    if (M === 'studio') {
      const fx = fxNow(); let t;
      if ((t = e.target.closest('[data-grp]'))) { const g = t.dataset.grp;
        if (g === 'vector') { const w = W; busy(1); window.pvLoad('vector').then(() => { busy(0); if (el.hidden || W !== w) return; close(); window.pvVector.open(w); }).catch(() => busy(0)); return; }
        S.grp = g; const first = FX.find(f => f.g === g); S.fx = (S.gfx[g] && FXM[S.gfx[g]]) ? S.gfx[g] : first.id; pick = ''; keep(); studioPanel(); return; }
      if ((t = e.target.closest('[data-fx]'))) { S.fx = t.dataset.fx; S.grp = FXM[S.fx].g; S.gfx[S.grp] = S.fx; pick = ''; keep(); studioPanel(); return; }
      if ((t = e.target.closest('[data-pseg]'))) { fpOf(fx.id)[t.dataset.pseg] = t.dataset.v; keep(); studioPanel(); return; }
      if ((t = e.target.closest('[data-slot]'))) { pick = pick === t.dataset.slot ? '' : t.dataset.slot; studioPanel(); return; }
      if ((t = e.target.closest('[data-ink]'))) { const f = fpOf(fx.id), inks = f.inks = f.inks || {}; if (t.dataset.ink) inks[pick] = t.dataset.ink; else delete inks[pick]; keep(); studioPanel(); return; }
      if ((t = e.target.closest('[data-paper]'))) { S.paper = t.dataset.paper; keep(); studioPanel(); return; }
      if ((t = e.target.closest('[data-ratio]'))) { FR.ratio = t.dataset.ratio; FR.cx = FR.cy = 0.5; gCache = null; studioPanel(); return; }
      if ((t = e.target.closest('[data-rot]'))) { FR.rot = (FR.rot + +t.dataset.rot + 360) % 360; FR.cx = FR.cy = 0.5; gCache = null; studioPanel(); return; }
      if (e.target.closest('[data-flip]')) { FR.flip = !FR.flip; gCache = null; studioPanel(); return; }
      if ((t = e.target.closest('[data-osz]'))) { S.osz = t.dataset.osz; keep(); studioPanel(); return; }
    }
    const ac = e.target.closest('[data-a]'); if (!ac || ac.disabled || !W) return;
    const w = W, a = ac.dataset.a;
    try {
      if (a === 'hexall') copyText(pal.join(' '), ac);
      else if (a === 'find') { const p = pal.slice(), t = w.title; close(); if (typeof closeLightbox === 'function') closeLightbox(); if (window.pvPalette && p.length) window.pvPalette(p, 'From ' + t); }
      else if (a === 'card') { busy(1); const c = await renderCard(); busy(0); if (c) download(await toBlob(c, 'image/png'), fname(w, 'palette', 'png')); }
      else if (a === 'ase') download(ase([w.title, w.artist].filter(Boolean).join(' — ').slice(0, 100), pal), fname(w, 'palette', 'ase'));
      else if (a === 'css') download(new Blob([css(w, pal)], { type: 'text/css' }), fname(w, 'palette', 'css'));
      else if (a === 'sreset') { A = Object.assign({}, A0); FR = Object.assign({}, FR0); gCache = null; delete S.fp[fxNow().id]; pick = ''; keep(); studioPanel(); }
      else if (/^s(png|jpg|copy|zip|svg|txt)$/.test(a)) {
        busy(1); flash(ac, 'Working…'); await new Promise(r => setTimeout(r, 30));
        const big = a !== 'stxt' && a !== 'ssvg', o = render(big ? OUTS[S.osz][1] : PREV), tag = o.fx.n.toLowerCase();
        if (a === 'spng') download(await toBlob(o.cv, 'image/png'), fname(w, tag, 'png'));
        else if (a === 'sjpg') download(await toBlob(o.cv, 'image/jpeg', 0.92), fname(w, tag, 'jpg'));
        else if (a === 'scopy') { busy(0); await copyCanvas(o.cv, ac); return; }
        else if (a === 'szip') download(await platesZip(o), fname(w, tag + ' plates', 'zip'));
        else if (a === 'ssvg') download(new Blob([o.fx.svgOf(o.C, o.e, o.P)], { type: 'image/svg+xml' }), fname(w, tag, 'svg'));
        else if (a === 'stxt') { busy(0); await copyText(o.r.text || '', ac); return; }
        busy(0); flash(ac, 'Saved');
      }
      else if (a === 'pdf' || a === 'pjpg') { busy(1); flash(ac, 'Setting the type…'); await new Promise(r => setTimeout(r, 30));
        const c = await posterCanvas(), blob = await toBlob(c, 'image/jpeg', 0.94), F = pF(), tag = F.n.replace(/\s/g, '') + ' poster';
        if (a === 'pjpg') download(blob, fname(w, tag, 'jpg'));
        else download(await pdfOf(new Uint8Array(await blob.arrayBuffer()), F.wIn * 72, F.hIn * 72, c.width, c.height, w.title + (w.artist ? ' - ' + w.artist : '')), fname(w, tag, 'pdf'));
        busy(0); flash(ac, 'Saved'); }
      else if (a === 'rpdf' || a === 'rjpg') { busy(1); flash(ac, 'Making the print…'); await new Promise(r => setTimeout(r, 30));
        const c = await printCanvas(), blob = await toBlob(c, 'image/jpeg', 0.94), { F, wIn, hIn } = pdims(), tag = F.n.replace(/\s/g, '') + ' print';
        if (a === 'rjpg') download(blob, fname(w, tag, 'jpg'));
        else download(await pdfOf(new Uint8Array(await blob.arrayBuffer()), wIn * 72, hIn * 72, c.width, c.height, w.title + (w.artist ? ' - ' + w.artist : '')), fname(w, tag, 'pdf'));
        busy(0); flash(ac, 'Saved'); }
    } catch (er) { busy(0); msg.textContent = 'That didn’t work in this browser.'; }
  });
  el.addEventListener('input', (e) => {
    if (M !== 'studio') return;
    const t = e.target, fx = fxNow();
    if (t.dataset.p) { const k = t.dataset.p, d = (fx.p || []).find(q => q.k === k); fpOf(fx.id)[k] = +t.value; t.nextElementSibling.textContent = t.value + ((d && d.u) || ''); keepSoon();
      if (k === 'n' && fx.id === 'scr') { studioPanel(); return; } schedule(); return; }
    if (t.dataset.adj) { A[t.dataset.adj] = +t.value; t.nextElementSibling.textContent = t.value + (t.dataset.u || ''); schedule(); return; }
    if (t.hasAttribute('data-inkc') && pick) { const f = fpOf(fx.id); (f.inks = f.inks || {})[pick] = t.value.toUpperCase(); keepSoon(); schedule(); }
  });
  el.addEventListener('change', (e) => { const t = e.target;
    if (t.hasAttribute('data-pszsel')) { if (t.value) { S.psz = t.value; keep(); drawTab(); } return; }
    if (t.hasAttribute('data-oszsel')) { S.osz = t.value; keep(); return; }
    if (M === 'studio' && t.hasAttribute('data-inkc')) studioPanel(); });
  el.addEventListener('toggle', (e) => { const d = e.target; if (d && d.dataset && d.dataset.fold) { S.folds[d.dataset.fold] = d.open; keep(); } }, true);
  // hold to compare: the picture as it came, cropped the same way
  const cmpOff = () => { if (!cmp) return; cmp = false; schedule(); };
  el.addEventListener('pointerdown', (e) => { if (M !== 'studio' || !pic || picErr || !e.target.closest('[data-cmp]')) return; e.preventDefault(); cmp = true; try { paintPreview(geom(PREV).canvas); } catch (er) {} });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => el.addEventListener(ev, (e) => { if (ev !== 'pointerleave' || e.target.closest && e.target.closest('[data-cmp]')) cmpOff(); }, true));
  // drag the preview to move a crop
  const pv = el.querySelector('.pv-dx-pv'); let drag = null;
  pv.addEventListener('pointerdown', (e) => { if (M !== 'studio' || FR.ratio === 'orig' || !pic || picErr) return; drag = { x: e.clientX, y: e.clientY }; pv.setPointerCapture(e.pointerId); e.preventDefault(); });
  pv.addEventListener('pointermove', (e) => { if (!drag || !gInfo) return; const r = pvc.getBoundingClientRect(), g = gInfo, dX = e.clientX - drag.x, dY = e.clientY - drag.y; drag = { x: e.clientX, y: e.clientY };
    if (g.sw > g.cw + 0.5) FR.cx = clamp01(FR.cx - dX / r.width * g.cw / (g.sw - g.cw));
    if (g.sh > g.ch + 0.5) FR.cy = clamp01(FR.cy - dY / r.height * g.ch / (g.sh - g.ch));
    gCache = null; schedule(); });
  const dragEnd = () => { drag = null; }; pv.addEventListener('pointerup', dragEnd); pv.addEventListener('pointercancel', dragEnd);
  document.addEventListener('keydown', (e) => {
    if (el.hidden) return;
    if (e.target.closest && e.target.closest('input')) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); } return; }
    if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); }
    else if (['ArrowLeft', 'ArrowRight', ' ', 'j', 'k', 's', 'd', '/', '?'].includes(e.key)) e.stopImmediatePropagation();
  }, true);

  if (typeof closeLightbox === 'function') { const c = closeLightbox; closeLightbox = function () { if (!el.hidden) close(); return c.apply(this, arguments); }; }
  // the Studio room's "Put on the table": the look as it stands, about 1,400 px on its long side (20 Dec 2026)
  function result() { if (M !== 'studio' || !W || !pic || picErr) return null; try { const o = render(1400); return o && o.cv ? { cv: o.cv, tag: o.fx.n } : null; } catch (e) { return null; } }
  window.pvStudio = { open, close, result, state: S, renderCard, render, posterCanvas, printCanvas, pdfOf, ase, css, LOOKS: FX, get palette() { return pal; } };
})();
