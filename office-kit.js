// The Open Artchive back office, the kit (10 Dec 2026): clock, visitors, letters and site cards, the past letters,
// Used marks, the post kit (Colour of the Week, Look closer), the health check and the GoatCounter token.
// Reads window.OFF from office.html. Keys and tokens stay in this browser's storage; nothing here is secret.
(function () {
  const O = window.OFF; if (!O) return;
  const $ = id => document.getElementById(id), esc = O.esc, store = O.store, link = O.link;
  const C = window.ARTCHIVE || {};
  const pad = n => String(n).padStart(2, '0');
  const ago = t => { const s = (Date.now() - t) / 1000; if (s < 90) return 'just now'; if (s < 5400) return Math.round(s / 60) + ' minutes ago';
    if (s < 129600) return Math.round(s / 3600) + ' hours ago'; return Math.round(s / 86400) + ' days ago'; };
  const day = d => d.toISOString().slice(0, 10);
  const timeout = (p, ms) => Promise.race([p, new Promise((_, no) => setTimeout(() => no('timeout'), ms))]);

  // ---------- the clock ----------
  const CHI = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' });
  function untilSweep(now) {
    const p = {}; CHI.formatToParts(now).forEach(x => p[x.type] = x.value);
    const wd = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday), mins = (+p.hour) * 60 + (+p.minute), at = 23 * 60 + 37;
    let d = (7 - wd) % 7; if (d === 0 && mins >= at) d = 7;
    if (d === 0) return mins >= at - 60 ? 'The weekly sweep runs within the hour.' : 'The weekly sweep runs tonight, 11:37 pm Chicago time.';
    return 'The weekly sweep runs ' + (d === 1 ? 'tomorrow' : 'Sunday') + ', 11:37 pm Chicago time.';
  }
  function tick() {
    const n = new Date();
    const t = pad(n.getHours()) + ':' + pad(n.getMinutes()); if ($('clkT').textContent !== t) $('clkT').textContent = t;
    $('clkD').textContent = n.toLocaleDateString('en-US', { weekday: 'long', day: 'numeric', month: 'long' });
    if (n.getSeconds() === 0 || !$('clkN').textContent) $('clkN').textContent = untilSweep(n);
  }
  tick(); setInterval(tick, 1000);

  // ---------- visitors (GoatCounter) ----------
  const gc = () => { try { const v = localStorage.getItem('officeGcKey'); if (!v) return ''; try { return JSON.parse(v); } catch (e) { return v; } } catch (e) { return ''; } };
  const gcBase = () => 'https://' + C.goatcounter + '.goatcounter.com/api/v0/';
  // GoatCounter allows a few calls a second; a 429 waits and tries again instead of showing as a failure.
  const gcGet = (path, tok, tries = 3) => fetch(gcBase() + path, { headers: { Authorization: 'Bearer ' + (tok || gc()) } })
    .then(r => r.ok ? r.json() : r.status === 429 && tries > 1 ? new Promise(ok => setTimeout(ok, 1500)).then(() => gcGet(path, tok, tries - 1)) : Promise.reject(r.status),
          e => tries > 1 ? new Promise(ok => setTimeout(ok, 1500)).then(() => gcGet(path, tok, tries - 1)) : Promise.reject('no answer'));
  function spark(vals) {
    if (!vals.length) return ''; const mx = Math.max(1, ...vals), w = 300, h = 44, st = w / Math.max(1, vals.length - 1);
    const pts = vals.map((v, i) => (i * st).toFixed(1) + ',' + (h - 4 - (v / mx) * (h - 10)).toFixed(1)).join(' ');
    return `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><polyline points="${pts}" fill="none" stroke="#8a2a2b" stroke-width="1.6" vector-effect="non-scaling-stroke"/></svg>`;
  }
  function workFromPath(p) {
    let m = /w\/((?:VAULT|LIT)-\d+)/i.exec(p); if (m && O.byId[m[1].toUpperCase()]) return O.byId[m[1].toUpperCase()];
    m = /w\/([a-z0-9-]+)\.html/.exec(p); if (m && O.D) { const id = slugIndex()[m[1]]; if (id && O.byId[id]) return O.byId[id]; }
    return null;
  }
  let slugs = null; const slugIndex = () => { if (!slugs && O.D) { slugs = {}; for (const k in O.D) if (O.D[k].slug) slugs[O.D[k].slug] = k; } return slugs || {}; };
  let vBusy = null;
  function visitors(force) {
    if (!C.goatcounter || !gc()) return;
    if (vBusy) return vBusy;
    const cached = (() => { try { const c = JSON.parse(sessionStorage.getItem('officeGcCache') || 'null'); return c && Date.now() - c.at < 600000 ? c : null; } catch (e) { return null; } })();
    const done = c => drawVisitors(c);
    if (cached && !force) return done(cached);
    const end = new Date(), s7 = new Date(Date.now() - 6 * 864e5), s30 = new Date(Date.now() - 29 * 864e5);
    $('vText').textContent = '…';
    vBusy = Promise.all([gcGet('stats/total?start=' + day(s7) + '&end=' + day(end)), gcGet('stats/hits?start=' + day(s30) + '&end=' + day(end) + '&limit=100')])
      .then(([t, h]) => { const c = { at: Date.now(), total: t.total, days: (t.stats || []).map(x => x.daily || 0), hits: (h.hits || []).map(x => ({ p: x.path, t: x.title, n: x.count, e: x.event })) };
        try { sessionStorage.setItem('officeGcCache', JSON.stringify(c)); } catch (e) {} done(c); })
      .catch(e => { $('vText').innerHTML = e === 401 || e === 403 ? 'GoatCounter refused the token. <a href="#settings">Make a new one</a>.' : 'GoatCounter did not answer (' + esc(e) + '). <a href="#" class="vRe">Try again</a>'; })
      .then(() => { vBusy = null; });
    return vBusy;
  }
  function drawVisitors(c) {
    const today = c.days.length ? c.days[c.days.length - 1] : 0;
    $('vBig').textContent = (c.total || 0).toLocaleString();
    $('vSpark').innerHTML = spark(c.days);
    $('vText').textContent = (c.total === 1 ? 'visit' : 'visits') + ', ' + today.toLocaleString() + ' today.';
    const works = [], searches = [];
    c.hits.forEach(h => { if (h.e && /^search\//.test(h.p)) searches.push(h); else { const w = workFromPath(h.p); if (w) works.push([w, h.n]); } });
    const merged = {}; works.forEach(([w, n]) => { merged[w.id] = merged[w.id] ? [w, merged[w.id][1] + n] : [w, n]; });
    const tw = Object.values(merged).sort((a, b) => b[1] - a[1]).slice(0, 5), ts = searches.sort((a, b) => b.n - a.n).slice(0, 5);
    const none = '<li class="none"><span>Nothing yet</span></li>';
    $('vTop').innerHTML = `<div><span class="cap">Most opened · 30 days</span><ol>${tw.length ? tw.map(([w, n]) => `<li><a href="${esc(O.page(w))}" target="_blank" rel="noopener">${esc(w.title)}</a><span>${n}</span></li>`).join('') : none}</ol></div>
      <div><span class="cap">Most searched · 30 days</span><ol>${ts.length ? ts.map(h => `<li><span class="w">${esc(h.p.slice(7))}</span><span>${h.n}</span></li>`).join('') : none}</ol></div>`;
    $('vLinks').innerHTML = link('https://' + C.goatcounter + '.goatcounter.com', 'GoatCounter') + '<a class="cap vRe" href="#" title="Checked ' + esc(ago(c.at)) + '">Refresh</a>';
  }
  document.addEventListener('click', e => { const a = e.target.closest('.vRe'); if (a) { e.preventDefault(); visitors(true); } });
  document.addEventListener('off:detail', () => { slugs = null; try { const c = JSON.parse(sessionStorage.getItem('officeGcCache') || 'null'); if (c) drawVisitors(c); } catch (e) {} });
  document.addEventListener('off:works', () => visitors());
  visitors();
  if (gc()) $('gcKey').value = gc();
  $('gcSave').onclick = () => { const t = $('gcKey').value.trim(); if (!t) return; store.set('officeGcKey', t); $('gMsg').textContent = 'Checking…';
    gcGet('stats/total?start=' + day(new Date(Date.now() - 864e5)) + '&end=' + day(new Date()), t)
      .then(() => { $('gMsg').textContent = 'Kept in this browser. It works.'; try { sessionStorage.removeItem('officeGcCache'); } catch (e) {} visitors(true); })
      .catch(e => { $('gMsg').textContent = 'Kept, but GoatCounter said no (' + e + '). The token needs "Read statistics".'; }); };
  $('gcForget').onclick = () => { try { localStorage.removeItem('officeGcKey'); sessionStorage.removeItem('officeGcCache'); } catch (e) {} $('gcKey').value = ''; $('gMsg').textContent = 'Forgotten.'; };

  // ---------- letters: the card, the past letters, the Used marks ----------
  let bdEmails = null;
  function lettersCard() {
    const log = store.get('officeLog', []), st = O.state, L = O.LAYS;
    const sent = log.filter(e => e.via === 'sent' || e.via === 'scheduled'), last = sent[sent.length - 1];
    const now = O.issueName ? O.issueName() : (L[st.layout] ? L[st.layout][0] + ' No. ' + st.issue : '');
    $('lLast').innerHTML = (now ? '<a href="#letters">' + esc(now) + '</a> on the desk.' : '')
      + (last ? ' Last sent ' + esc(new Date(last.date).toLocaleDateString('en-US', { day: 'numeric', month: 'short' })) + '.' : '');
  }
  function pastLetters() {
    const log = store.get('officeLog', []).slice().reverse();
    if (bdEmails && bdEmails.length) {
      $('past').innerHTML = '<table class="tbl"><tr><th>Subject</th><th>State</th><th>Date</th></tr>' + bdEmails.slice(0, 20).map(e => {
        const d = e.publish_date || e.creation_date, st = e.status || '';
        return `<tr><td>${e.absolute_url && st !== 'draft' ? `<a href="${esc(e.absolute_url)}" target="_blank" rel="noopener">${esc(e.subject || '(no subject)')}</a>` : esc(e.subject || '(no subject)')}</td><td class="n">${esc(st)}</td><td class="n">${d ? esc(new Date(d).toLocaleDateString('en-US', { day: 'numeric', month: 'short', year: 'numeric' })) : ''}</td></tr>`; }).join('') + '</table>';
    } else if (log.length) {
      $('past').innerHTML = '<table class="tbl"><tr><th>Issue</th><th>How</th><th>Date</th><th>Works</th></tr>' + log.slice(0, 20).map(e =>
        `<tr><td>${esc(e.subject || ('No. ' + e.issue))}</td><td class="n">${({ draft: 'Drafted', sent: 'Sent', scheduled: 'Scheduled' })[e.via] || 'Cleared'}</td><td class="n">${esc(new Date(e.date).toLocaleDateString('en-US', { day: 'numeric', month: 'short', year: 'numeric' }))}</td><td class="n">${(e.ids || []).length}</td></tr>`).join('') + '</table>';
    }
  }
  function buildUsed() {
    const U = {}, st = O.state;
    store.get('officeLog', []).forEach(e => { if ((e.via !== 'sent' && e.via !== 'scheduled') || e.issue === st.issue) return; (e.ids || []).forEach(id => { if (!U[id]) U[id] = 'No. ' + e.issue; }); });
    (bdEmails || []).forEach(e => { if (e.status === 'draft') return; const b = String(e.body || ''), tag = String(e.subject || 'a letter').slice(0, 28);
      let m; const r1 = /#w\/((?:VAULT|LIT)-\d+)/g; while ((m = r1.exec(b))) if (!U[m[1]]) U[m[1]] = tag;
      const r2 = /w\/([a-z0-9-]+)\.html/g; const sx = slugIndex(); while ((m = r2.exec(b))) { const id = sx[m[1]]; if (id && !U[id]) U[id] = tag; } });
    window.OFF_USED = U; O.reshow();
  }
  function emails() {
    const k = O.key(); if (!k) { lettersCard(); pastLetters(); buildUsed(); return; }
    fetch('https://api.buttondown.com/v1/emails?ordering=-creation_date&page_size=50', { headers: { Authorization: 'Token ' + k } })
      .then(r => r.ok ? r.json() : Promise.reject(r.status)).then(j => { bdEmails = j.results || []; })
      .catch(() => {}).then(() => { lettersCard(); pastLetters(); buildUsed(); });
  }
  emails();
  document.addEventListener('off:log', () => { lettersCard(); pastLetters(); buildUsed(); });
  document.addEventListener('off:detail', buildUsed);
  document.addEventListener('off:works', () => { lettersCard(); buildUsed(); });

  // ---------- the site card ----------
  fetch('https://api.github.com/repos/paulmartincurry/artchive/commits?per_page=1').then(r => r.ok ? r.json() : Promise.reject())
    .then(a => { const c = a[0]; if (!c) return; const msg = String(c.commit.message).split('\n')[0];
      $('sText').innerHTML = '<a href="' + esc(c.html_url) + '" target="_blank" rel="noopener" title="' + esc(msg) + '">Updated ' + esc(ago(new Date(c.commit.committer.date).getTime())) + '</a>.'; })
    .catch(() => {});

  // ---------- a store-only zip writer ----------
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = b => { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
  function zip(files) {
    const enc = new TextEncoder(), parts = [], cen = []; let off = 0;
    files.forEach(f => { const name = enc.encode(f.name), data = f.data, crc = crc32(data);
      const h = new DataView(new ArrayBuffer(30)); h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(8, 0, true);
      h.setUint32(14, crc, true); h.setUint32(18, data.length, true); h.setUint32(22, data.length, true); h.setUint16(26, name.length, true);
      parts.push(new Uint8Array(h.buffer), name, data);
      const c = new DataView(new ArrayBuffer(46)); c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true);
      c.setUint32(16, crc, true); c.setUint32(20, data.length, true); c.setUint32(24, data.length, true); c.setUint16(28, name.length, true); c.setUint32(42, off, true);
      cen.push(new Uint8Array(c.buffer), name); off += 30 + name.length + data.length; });
    const size = cen.reduce((s, p) => s + p.length, 0), e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, size, true); e.setUint32(16, off, true);
    return new Blob([...parts, ...cen, new Uint8Array(e.buffer)], { type: 'application/zip' });
  }
  const blobOf = (cv, type, q) => new Promise(ok => cv.toBlob(ok, type || 'image/jpeg', q || 0.92));
  const bytes = async b => new Uint8Array(await b.arrayBuffer());
  const save = (blob, name) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); };
  const ascii = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^\w .-]+/g, '').trim().replace(/\s+/g, '-').slice(0, 60) || 'artchive';
  const loadImg = (src, ms) => timeout(new Promise((ok, no) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.decoding = 'async';
    i.onload = () => ok(i); i.onerror = () => no('error'); i.src = src; }), ms || 20000);
  const fontsReady = () => Promise.all(['400 40px "Cormorant Garamond"', 'italic 400 40px "Cormorant Garamond"', '400 20px Inter', '500 20px Inter'].map(f => document.fonts.load(f).catch(() => {})));
  const LOOK = { dark: { bg: '#0b0b0c', ink: '#eceae4', soft: '#b9b5ad', faint: '#86827a', rule: '#2a2927' }, paper: { bg: '#f1ece3', ink: '#161514', soft: '#4a4741', faint: '#8a857b', rule: '#d8d1c4' } };
  function wrap(ctx, text, maxW) { const out = []; String(text || '').split(/\n/).forEach(par => { let line = ''; par.split(/\s+/).forEach(w => { const t = line ? line + ' ' + w : w;
    if (ctx.measureText(t).width > maxW && line) { out.push(line); line = w; } else line = t; }); out.push(line); }); return out; }
  function track(ctx, text, x, y, sp, align) { // letter-spaced caps
    const chars = [...String(text)], w = chars.reduce((s, ch) => s + ctx.measureText(ch).width + sp, -sp);
    let cx = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x; const a = ctx.textAlign; ctx.textAlign = 'left';
    chars.forEach(ch => { ctx.fillText(ch, cx, y); cx += ctx.measureText(ch).width + sp; }); ctx.textAlign = a; }
  function cover(ctx, im, x, y, w, h) { const r = Math.max(w / im.naturalWidth, h / im.naturalHeight), sw = w / r, sh = h / r;
    ctx.drawImage(im, (im.naturalWidth - sw) / 2, (im.naturalHeight - sh) / 2, sw, sh, x, y, w, h); }
  function contain(ctx, im, x, y, w, h) { const r = Math.min(w / im.naturalWidth, h / im.naturalHeight), dw = im.naturalWidth * r, dh = im.naturalHeight * r;
    ctx.drawImage(im, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh); return [x + (w - dw) / 2, y + (h - dh) / 2, dw, dh]; }

  // shared with the Calendar's posts (office-social.js, 22 Dec 2026)
  O.kit = { zip, blobOf, bytes, save, ascii, loadImg, fontsReady, LOOK, wrap, track, contain, endCard: (w, h, line) => endCard(w, h, line) };

  // ---------- post kit: tabs ----------
  document.querySelectorAll('[data-pk]').forEach(b => b.onclick = () => { document.querySelectorAll('[data-pk]').forEach(x => x.classList.toggle('on', x === b));
    $('pk-colour').hidden = b.dataset.pk !== 'colour'; $('pk-look').hidden = b.dataset.pk !== 'look'; if (b.dataset.pk === 'look') drawStage(); });
  document.querySelector('[data-pk="colour"]').classList.add('on');

  // The end card (Paul, 19 Dec 2026, design explore pick 11): the last frame of every set and reel is the arch, then the wordmark.
  let archP = null;
  // `line` (posts on the Calendar): a line that names the site stands in for the wordmark; any other sits above the arch and the wordmark finishes it.
  async function endCard(Wd, Ht, line) {
    await fontsReady(); try { await document.fonts.load('500 40px "Cormorant Garamond"'); } catch (e) {}
    const cv = document.createElement('canvas'), ctx = cv.getContext('2d'); cv.width = Wd; cv.height = Ht; ctx.fillStyle = '#0b0b0c'; ctx.fillRect(0, 0, Wd, Ht);
    const a = Math.round(Wd * 0.13), im = await (archP || (archP = loadImg('favicon.svg').catch(() => null)));
    if (im) ctx.drawImage(im, (Wd - a) / 2, Ht / 2 - a, a, a);
    ctx.fillStyle = '#eceae4'; ctx.textBaseline = 'alphabetic';
    if (line) { ctx.font = `500 ${Math.round(Wd * 0.054)}px "Cormorant Garamond"`; ctx.textAlign = 'center'; const named = /the open artchive/i.test(line); ctx.fillText(line, Wd / 2, named ? Ht / 2 + Math.round(Wd * 0.1) : Ht / 2 - a - Math.round(Wd * 0.06)); ctx.textAlign = 'left'; if (named) return cv; }
    const fs = Math.round(Wd * 0.03); ctx.font = `500 ${fs}px "Cormorant Garamond"`; track(ctx, 'THE OPEN ARTCHIVE', Wd / 2, Ht / 2 + Math.round(Wd * 0.085), fs * 0.3, 'center');
    return cv;
  }
  // ---------- Colour of the Week ----------
  const lin = c => { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  function oklab(hex) { const [r, g, b] = O.rgb(hex).map(lin);
    const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s]; }
  const palOf = w => { const d = O.det(w).palette; let p = Array.isArray(d) ? d : (typeof d === 'string' ? d.match(/#[0-9A-Fa-f]{6}/g) : null); return p && p.length ? p : (w.palette || []); };
  const cw = { hex: '#b33a2c', list: [], sel: [], fmt: store.get('officeCwFmt', 'post'), look: store.get('officeCwLook', 'dark'), imgs: {} };
  const FMT = { story: [1080, 1920], post: [1080, 1350], pin: [1000, 1500] };
  const hexOk = h => /^#[0-9a-f]{6}$/i.test(h);
  function setHex(h, from) { if (!hexOk(h)) return; cw.hex = h.toLowerCase(); if (from !== 'pick') $('cwHex').value = cw.hex; if (from !== 'text') $('cwHexT').value = cw.hex; drawCw(); }
  $('cwHex').oninput = () => setHex($('cwHex').value, 'pick');
  $('cwHexT').oninput = () => { let v = $('cwHexT').value.trim(); if (!v.startsWith('#')) v = '#' + v; setHex(v, 'text'); };
  $('cwHexT').value = cw.hex;
  ['cwName', 'cwCap'].forEach(id => $(id).oninput = () => drawCw());
  function cwFind() {
    if (!O.W.length) { $('cwMsg').textContent = 'The archive is still loading.'; return; }
    const t = oklab(cw.hex), dist = p => { const q = oklab(p); return Math.hypot(q[0] - t[0], q[1] - t[1], q[2] - t[2]); };
    const sc = O.W.filter(w => !O.isLit(w) && !w.isDetail && w.imageUrl).map(w => { const p = palOf(w); if (!p.length) return null;
      let best = 9; p.slice(0, 5).forEach((h, i) => { const d = dist(h) + 0.012 * i; if (d < best) best = d; });
      return [best - 0.03 * ((w.taste || 0) / 100), w]; }).filter(Boolean).sort((a, b) => a[0] - b[0]);
    cw.list = sc.slice(0, 60).map(x => x[1]); autoPick();
    $('cwMsg').textContent = cw.list.length ? 'The 60 closest, nine picked. Click to add or drop.' : 'Nothing close. Try another color.';
  }
  function autoPick(shuffle) { const seen = new Set(), out = [], src = shuffle ? cw.list.slice().sort(() => Math.random() - 0.5) : cw.list;
    src.forEach(w => { const m = (w.artist || '').toLowerCase(); if (out.length < 9 && !seen.has(m)) { seen.add(m); out.push(w.id); } });
    cw.sel = out; tilesCw(); drawCw(); }
  function tilesCw() { $('cwTiles').innerHTML = cw.list.map(w => `<div class="res${cw.sel.includes(w.id) ? ' sel' : ''}" data-id="${w.id}" title="${esc(w.title)}"><img loading="lazy" src="${esc(O.img(w))}" alt=""><div class="t">${esc(w.title)}, ${esc(w.artist)}</div></div>`).join(''); }
  $('cwTiles').onclick = e => { const r = e.target.closest('.res'); if (!r) return; const id = r.dataset.id, i = cw.sel.indexOf(id);
    if (i >= 0) cw.sel.splice(i, 1); else if (cw.sel.length < 12) cw.sel.push(id); else { $('cwMsg').textContent = 'Twelve at most.'; return; }
    tilesCw(); drawCw(); };
  // The Saturday desk: load this week's suggested colour and works (office-desk.js).
  O.cwLoad = (hex, ids, name) => { if (hexOk(hex)) setHex(hex); if (name) $('cwName').value = name;
    cw.list = (ids || []).map(i => O.byId[i]).filter(Boolean); cw.sel = cw.list.slice(0, 9).map(w => w.id); tilesCw(); drawCw();
    $('cwMsg').textContent = "This week's desk. Click to add or drop."; location.hash = 'posts'; };
  $('cwFind').onclick = cwFind; $('cwAuto').onclick = () => { if (!cw.list.length) cwFind(); else autoPick(true); };
  const onBtns = (attr, val) => document.querySelectorAll('[' + attr + ']').forEach(b => b.classList.toggle('on', b.getAttribute(attr) === val));
  document.querySelectorAll('[data-cf]').forEach(b => b.onclick = () => { cw.fmt = b.dataset.cf; store.set('officeCwFmt', cw.fmt); onBtns('data-cf', cw.fmt); drawCw(); });
  document.querySelectorAll('[data-cl]').forEach(b => b.onclick = () => { cw.look = b.dataset.cl; store.set('officeCwLook', cw.look); onBtns('data-cl', cw.look); drawCw(); });
  onBtns('data-cf', cw.fmt); onBtns('data-cl', cw.look);
  function cwImg(w) { if (!cw.imgs[w.id]) cw.imgs[w.id] = loadImg(O.img(w)).catch(() => null); return cw.imgs[w.id]; }
  let cwDrawN = 0;
  async function drawCw() {
    const n = ++cwDrawN, [Wd, Ht] = FMT[cw.fmt], L = LOOK[cw.look], cv = $('cwCanvas'), ctx = cv.getContext('2d');
    await fontsReady();
    const works = cw.sel.map(id => O.byId[id]).filter(Boolean), ims = await Promise.all(works.map(cwImg)); if (n !== cwDrawN) return;
    cv.width = Wd; cv.height = Ht; ctx.fillStyle = L.bg; ctx.fillRect(0, 0, Wd, Ht);
    const m = Math.round(Wd * 0.065), good = works.map((w, i) => [w, ims[i]]).filter(x => x[1]);
    // head: a swatch, the name, the hex
    const sw = Math.round(Wd * 0.11); ctx.fillStyle = cw.hex; ctx.fillRect(m, m, sw, sw);
    ctx.fillStyle = L.ink; ctx.textBaseline = 'alphabetic'; ctx.font = `400 ${Math.round(Wd * 0.058)}px "Cormorant Garamond"`;
    const name = $('cwName').value.trim() || 'Color of the Week'; ctx.fillText(name, m + sw + Math.round(Wd * 0.03), m + sw * 0.58);
    ctx.fillStyle = L.faint; ctx.font = `400 ${Math.round(Wd * 0.018)}px Inter`; track(ctx, cw.hex.toUpperCase() + (($('cwName').value.trim()) ? '  ·  COLOR OF THE WEEK' : ''), m + sw + Math.round(Wd * 0.03), m + sw * 0.92, 3);
    let top = m + sw + Math.round(Wd * 0.05);
    const cap = $('cwCap').value.trim(); let capLines = [];
    ctx.font = `italic 400 ${Math.round(Wd * 0.032)}px "Cormorant Garamond"`; if (cap) capLines = wrap(ctx, cap, Wd - 2 * m).slice(0, 3);
    const foot = Math.round(Wd * 0.09), capH = capLines.length * Math.round(Wd * 0.042), bottom = Ht - m - foot - (capH ? capH + Math.round(Wd * 0.02) : 0);
    // the grid
    const k = good.length, g = Math.round(Wd * 0.014);
    if (k) { const cols = k === 1 ? 1 : k <= 4 ? 2 : 3, rows = Math.ceil(k / cols), aw = Wd - 2 * m, ah = bottom - top;
      let cwid = (aw - (cols - 1) * g) / cols, ch = Math.min(cwid * 1.25, (ah - (rows - 1) * g) / rows);
      const gh = rows * ch + (rows - 1) * g; let y = top + (ah - gh) / 2;
      for (let r = 0; r < rows; r++) { const inRow = good.slice(r * cols, r * cols + cols), rw = inRow.length * cwid + (inRow.length - 1) * g; let x = m + (aw - rw) / 2;
        inRow.forEach(([, im]) => { cover(ctx, im, x, y, cwid, ch); x += cwid + g; }); y += ch + g; }
    } else { ctx.fillStyle = L.faint; ctx.font = `400 ${Math.round(Wd * 0.02)}px Inter`; ctx.fillText('Pick a color and find works.', m, top + 60); }
    if (capLines.length) { ctx.fillStyle = L.soft; ctx.font = `italic 400 ${Math.round(Wd * 0.032)}px "Cormorant Garamond"`;
      capLines.forEach((l, i) => ctx.fillText(l, m, bottom + Math.round(Wd * 0.05) + i * Math.round(Wd * 0.042))); }
    ctx.fillStyle = L.rule; ctx.fillRect(m, Ht - m - foot + Math.round(Wd * 0.02), Wd - 2 * m, 1);
    ctx.fillStyle = L.ink; ctx.font = `400 ${Math.round(Wd * 0.026)}px "Cormorant Garamond"`; track(ctx, 'THE OPEN ARTCHIVE', m, Ht - m - Math.round(Wd * 0.01), 5);
    ctx.fillStyle = L.faint; ctx.font = `400 ${Math.round(Wd * 0.016)}px Inter`; ctx.textAlign = 'right'; ctx.fillText('openartchive.com', Wd - m, Ht - m - Math.round(Wd * 0.012)); ctx.textAlign = 'left';
    const miss = works.length - good.length;
    $('cwOut').textContent = works.length ? good.length + ' on the card.' + (miss ? ' ' + miss + ' left off: their holder won\'t let the browser use the file. Pick others.' : '') : '';
    cw.good = good;
  }
  $('cwDl').onclick = async () => { await drawCw(); try { save(await blobOf($('cwCanvas'), 'image/png'), 'color-of-the-week-' + cw.hex.slice(1) + '-' + cw.fmt + '.png'); }
    catch (e) { $('cwOut').textContent = 'The card could not be saved: a picture blocked it. Drop the last one added.'; } };
  $('cwLink').onclick = () => { const u = O.SITE + '#c=' + cw.hex.slice(1); (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => { $('cwOut').textContent = 'Copied: ' + u; }, () => { $('cwOut').textContent = u; }); };
  $('cwZip').onclick = async () => {
    await drawCw(); const good = cw.good || []; if (!good.length) { $('cwOut').textContent = 'Pick some works first.'; return; }
    $('cwOut').textContent = 'Making the slides…';
    const [Wd, Ht] = FMT[cw.fmt], L = LOOK[cw.look], files = [], cred = ['Color of the Week: ' + ($('cwName').value.trim() || cw.hex) + ' (' + cw.hex + ')', O.SITE + '#c=' + cw.hex.slice(1), ''];
    try {
      files.push({ name: '00-collage.png', data: await bytes(await blobOf($('cwCanvas'), 'image/png')) });
      const cv = document.createElement('canvas'), ctx = cv.getContext('2d'); cv.width = Wd; cv.height = Ht; const m = Math.round(Wd * 0.065);
      // cover: the colour itself
      ctx.fillStyle = cw.hex; ctx.fillRect(0, 0, Wd, Ht);
      const lum = (() => { const [r, g, b] = O.rgb(cw.hex); return (0.299 * r + 0.587 * g + 0.114 * b) / 255; })(), ink = lum > 0.55 ? '#161514' : '#f1ece3';
      ctx.fillStyle = ink; ctx.font = `400 ${Math.round(Wd * 0.085)}px "Cormorant Garamond"`; wrap(ctx, $('cwName').value.trim() || 'Color of the Week', Wd - 2 * m).forEach((l, i) => ctx.fillText(l, m, Ht * 0.62 + i * Wd * 0.095));
      ctx.font = `400 ${Math.round(Wd * 0.02)}px Inter`; track(ctx, cw.hex.toUpperCase() + '  ·  COLOR OF THE WEEK', m, Ht * 0.62 - Wd * 0.1, 4);
      ctx.font = `400 ${Math.round(Wd * 0.026)}px "Cormorant Garamond"`; track(ctx, 'THE OPEN ARTCHIVE', m, Ht - m, 5);
      files.push({ name: '01-cover.jpg', data: await bytes(await blobOf(cv)) });
      for (let i = 0; i < good.length; i++) { const [w, im] = good[i];
        ctx.fillStyle = L.bg; ctx.fillRect(0, 0, Wd, Ht); const textH = Math.round(Wd * 0.2);
        contain(ctx, im, m, m, Wd - 2 * m, Ht - 2 * m - textH);
        ctx.fillStyle = cw.hex; ctx.fillRect(m, Ht - m - textH + Math.round(Wd * 0.04), Math.round(Wd * 0.05), Math.round(Wd * 0.05));
        const tx = m + Math.round(Wd * 0.075); ctx.fillStyle = L.ink; ctx.font = `400 ${Math.round(Wd * 0.036)}px "Cormorant Garamond"`;
        const tl = wrap(ctx, w.title, Wd - tx - m).slice(0, 2); tl.forEach((l, j) => ctx.fillText(l, tx, Ht - m - textH + Math.round(Wd * 0.075) + j * Wd * 0.042));
        ctx.fillStyle = L.faint; ctx.font = `400 ${Math.round(Wd * 0.018)}px Inter`;
        ctx.fillText([w.artist, w.dateLabel].filter(Boolean).join(' · '), tx, Ht - m - textH + Math.round(Wd * 0.085) + tl.length * Wd * 0.042);
        if (w.museum && tl.length < 2) ctx.fillText(w.museum, tx, Ht - m - textH + Math.round(Wd * 0.085) + tl.length * Wd * 0.042 + Math.round(Wd * 0.028));   // the holder, as on the wall label (19 Dec 2026)
        ctx.fillStyle = L.ink; ctx.font = `400 ${Math.round(Wd * 0.022)}px "Cormorant Garamond"`; track(ctx, 'THE OPEN ARTCHIVE', Wd - m, Ht - m, 4, 'right');
        files.push({ name: pad(i + 2) + '-' + ascii(w.title) + '.jpg', data: await bytes(await blobOf(cv)) });
        const d = O.det(w); cred.push(pad(i + 2) + '. ' + w.title + ' — ' + (w.artist || '') + (w.dateLabel ? ', ' + w.dateLabel : '') + (w.museum ? '. ' + w.museum : '') + (d.photoCredit ? '. Photo: ' + d.photoCredit : '') + '. ' + O.page(w)); }
      files.push({ name: pad(good.length + 2) + '-end.jpg', data: await bytes(await blobOf(await endCard(Wd, Ht))) });
      files.push({ name: 'credits.txt', data: new TextEncoder().encode(cred.join('\n') + '\n') });
      save(zip(files), 'color-of-the-week-' + cw.hex.slice(1) + '.zip'); $('cwOut').textContent = files.length - 2 + ' slides and the collage, with credits.txt.';
    } catch (e) { $('cwOut').textContent = 'The slides could not be made: a picture blocked it.'; }
  };

  // ---------- Look closer ----------
  const lc = { w: null, im: null, ratio: store.get('officeLcRatio', 0.8), boxes: [], drag: null };
  function bigSrc(w) { const d = O.det(w), u = O.img(w);
    if (/upload\.wikimedia\.org/.test(u) && /\/\d+px-[^/]+$/.test(u)) return u.replace(/\/(?:lossy-page1-)?\d+px-([^/]+)$/, (s, f) => s.replace(/\d+px-/, '1920px-'));
    if (/artic\.edu\/iiif/.test(u)) return u.replace(/\/full\/[^/]+\/0\//, '/full/1686,/0/');
    if (/\/iiif\//.test(u) && /\/full\/[^/]+\/0\/default/.test(u)) return u.replace(/\/full\/[^/]+\/0\//, '/full/!2400,2400/0/');
    return u; }
  let tl = 0; $('lcFind').oninput = () => { clearTimeout(tl); tl = setTimeout(() => { const q = O.norm($('lcFind').value.trim()); if (!q) { $('lcRes').innerHTML = ''; return; }
    const ws = q.split(/\s+/), hits = O.W.filter(w => !O.isLit(w) && ws.every(x => O.norm([w.title, w.artist, w.aliases, w.movements].join(' ')).includes(x)))
      .sort((a, b) => (b.taste || 0) - (a.taste || 0)).slice(0, 30);
    $('lcRes').innerHTML = hits.map(w => `<div class="res" data-id="${w.id}"><img loading="lazy" src="${esc(O.img(w))}" alt=""><div class="t">${esc(w.title)}, ${esc(w.artist)}</div></div>`).join('') || '<div class="msg">Nothing found.</div>'; }, 250); };
  $('lcRes').onclick = async e => { const r = e.target.closest('.res'); if (!r) return; const w = O.byId[r.dataset.id]; lc.w = w; lc.boxes = []; lc.im = null; drawBoxes();
    $('lcMsg').textContent = 'Loading the largest file…';
    let im = await loadImg(bigSrc(w), 25000).catch(() => null); if (!im) im = await loadImg(O.img(w), 20000).catch(() => null);
    if (lc.w !== w) return;
    if (!im) { $('lcMsg').textContent = 'This holder blocks the file here. Try another work.'; drawStage(); return; }
    lc.im = im; $('lcMsg').textContent = im.naturalWidth + ' × ' + im.naturalHeight + ' px. Drag boxes; each one is a slide.'; drawStage(); };
  O.lcLoad = id => { const w = O.byId[id]; if (!w) return; location.hash = 'posts';
    $('lcRes').innerHTML = `<div class="res" data-id="${w.id}"><img loading="lazy" src="${esc(O.img(w))}" alt=""><div class="t">${esc(w.title)}, ${esc(w.artist)}</div></div>`;
    $('lcRes').querySelector('.res').click(); };
  document.querySelectorAll('[data-lr]').forEach(b => b.onclick = () => { lc.ratio = +b.dataset.lr; store.set('officeLcRatio', lc.ratio); onBtns('data-lr', String(lc.ratio)); drawStage(); });
  onBtns('data-lr', String(lc.ratio));
  function drawStage() { const cv = $('lcStage'), ctx = cv.getContext('2d');
    if (!lc.im) { cv.width = 800; cv.height = 500; ctx.fillStyle = '#151413'; ctx.fillRect(0, 0, 800, 500); ctx.fillStyle = '#86827a'; ctx.font = '400 16px Inter'; ctx.fillText(lc.w ? '' : 'Pick a work on the left.', 30, 50); return; }
    const s = Math.min(1, 2400 / Math.max(lc.im.naturalWidth, lc.im.naturalHeight)); cv.width = Math.round(lc.im.naturalWidth * s); cv.height = Math.round(lc.im.naturalHeight * s); lc.s = s;
    ctx.drawImage(lc.im, 0, 0, cv.width, cv.height);
    const all = lc.drag ? lc.boxes.concat([lc.drag]) : lc.boxes, lw = Math.max(2, cv.width / 400);
    ctx.fillStyle = 'rgba(0,0,0,.35)'; if (all.length) { ctx.save(); ctx.beginPath(); ctx.rect(0, 0, cv.width, cv.height); all.forEach(b => ctx.rect(b.x * s + b.w * s, b.y * s, -b.w * s, b.h * s)); ctx.fill('evenodd'); ctx.restore(); }
    all.forEach((b, i) => { ctx.strokeStyle = '#e3c9a0'; ctx.lineWidth = lw; ctx.strokeRect(b.x * s, b.y * s, b.w * s, b.h * s);
      if (b !== lc.drag) { ctx.fillStyle = '#e3c9a0'; ctx.font = `500 ${Math.round(lw * 9)}px Inter`; ctx.fillText(String(i + 1), b.x * s + lw * 4, b.y * s + lw * 12); } }); }
  function toImg(e) { const cv = $('lcStage'), r = cv.getBoundingClientRect(), sc = Math.min(r.width / cv.width, r.height / cv.height),
    ox = r.left + (r.width - cv.width * sc) / 2, oy = r.top + (r.height - cv.height * sc) / 2;
    return [((e.clientX - ox) / sc) / lc.s, ((e.clientY - oy) / sc) / lc.s]; }
  function boxFrom(a, b) { const iw = lc.im.naturalWidth, ih = lc.im.naturalHeight, r = lc.ratio;
    let w = Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1]) * r), h = w / r;
    if (w > iw) { w = iw; h = w / r; } if (h > ih) { h = ih; w = h * r; }
    let x = b[0] < a[0] ? a[0] - w : a[0], y = b[1] < a[1] ? a[1] - h : a[1];
    x = Math.max(0, Math.min(iw - w, x)); y = Math.max(0, Math.min(ih - h, y)); return { x, y, w, h }; }
  const stage = $('lcStage');
  stage.addEventListener('pointerdown', e => { if (!lc.im) return; lc.a = toImg(e); lc.drag = null; stage.setPointerCapture(e.pointerId); });
  stage.addEventListener('pointermove', e => { if (!lc.a) return; lc.drag = boxFrom(lc.a, toImg(e)); drawStage(); });
  stage.addEventListener('pointerup', () => { if (lc.drag && lc.drag.w > 20) { lc.boxes.push(lc.drag); drawBoxes(); } lc.a = null; lc.drag = null; drawStage(); });
  function drawBoxes() { $('lcBoxes').innerHTML = lc.boxes.map((b, i) => `<div class="item" data-i="${i}"><div class="tx">Slide ${i + 2}<div>${Math.round(b.w)} × ${Math.round(b.h)} px from the file${b.w < 540 ? ' · small: it will look soft on a phone' : ''}</div></div><button data-a="x" aria-label="Remove">×</button></div>`).join(''); }
  $('lcBoxes').onclick = e => { const b = e.target.closest('[data-a]'); if (!b) return; lc.boxes.splice(+b.closest('.item').dataset.i, 1); drawBoxes(); drawStage(); };
  $('lcClear').onclick = () => { lc.boxes = []; drawBoxes(); drawStage(); };
  $('lcZip').onclick = async () => {
    if (!lc.im) { $('lcOut').textContent = 'Pick a work first.'; return; } const w = lc.w, d = O.det(w), files = [];
    $('lcOut').textContent = 'Making the slides…'; await fontsReady();
    try {
      const cv = document.createElement('canvas'), ctx = cv.getContext('2d'), SW = 1080, SH = Math.round(1080 / lc.ratio);
      // 1: the whole picture on the slide
      cv.width = SW; cv.height = SH; ctx.fillStyle = '#0b0b0c'; ctx.fillRect(0, 0, SW, SH); contain(ctx, lc.im, 50, 50, SW - 100, SH - 170);
      ctx.fillStyle = '#eceae4'; ctx.font = '400 34px "Cormorant Garamond"'; ctx.fillText(wrap(ctx, w.title, SW - 100)[0], 50, SH - 70);
      ctx.fillStyle = '#86827a'; ctx.font = '400 18px Inter'; ctx.fillText(wrap(ctx, [w.artist, w.dateLabel, w.museum].filter(Boolean).join(' · '), SW - 500)[0], 50, SH - 40);
      ctx.fillStyle = '#eceae4'; ctx.font = '400 24px "Cormorant Garamond"'; track(ctx, 'THE OPEN ARTCHIVE', SW - 50, SH - 40, 5, 'right');   // credit and wordmark on every frame (Paul, 19 Dec 2026)
      files.push({ name: '01-the-whole.jpg', data: await bytes(await blobOf(cv)) });
      // the crops, full bleed
      for (let i = 0; i < lc.boxes.length; i++) { const b = lc.boxes[i]; ctx.drawImage(lc.im, b.x, b.y, b.w, b.h, 0, 0, SW, SH);
        ctx.fillStyle = '#0b0b0c'; ctx.fillRect(0, SH - 64, SW, 64); ctx.fillStyle = '#9e9a92'; ctx.font = '400 18px Inter'; ctx.fillText(wrap(ctx, (i + 1) + ' of ' + lc.boxes.length + '  ·  ' + w.title, SW - 480)[0], 50, SH - 24);
        ctx.fillStyle = '#eceae4'; ctx.font = '400 24px "Cormorant Garamond"'; track(ctx, 'THE OPEN ARTCHIVE', SW - 50, SH - 22, 5, 'right');
        files.push({ name: pad(i + 2) + '-detail.jpg', data: await bytes(await blobOf(cv)) }); }
      // the card: note and link
      ctx.fillStyle = '#0b0b0c'; ctx.fillRect(0, 0, SW, SH); let y = 140;
      ctx.fillStyle = '#eceae4'; ctx.font = '400 54px "Cormorant Garamond"'; wrap(ctx, w.title, SW - 160).slice(0, 3).forEach(l => { ctx.fillText(l, 80, y); y += 62; });
      ctx.fillStyle = '#9e9a92'; ctx.font = '400 20px Inter'; y += 10; ctx.fillText([w.artist, w.dateLabel].filter(Boolean).join(' · '), 80, y); y += 30;
      if (w.museum) { ctx.fillText(w.museum, 80, y); y += 30; }
      ctx.fillStyle = '#d8d5ce'; ctx.font = '400 32px "Cormorant Garamond"'; y += 30;
      wrap(ctx, d.note || '', SW - 160).forEach(l => { if (y < SH - 140) { ctx.fillText(l, 80, y); y += 44; } });
      ctx.fillStyle = '#86827a'; ctx.font = '400 18px Inter'; ctx.fillText(O.page(w).replace(/^https:\/\/(www\.)?/, ''), 80, SH - 70);
      ctx.fillStyle = '#eceae4'; ctx.font = '400 24px "Cormorant Garamond"'; track(ctx, 'THE OPEN ARTCHIVE', SW - 80, SH - 70, 5, 'right');
      files.push({ name: pad(lc.boxes.length + 2) + '-card.jpg', data: await bytes(await blobOf(cv)) });
      files.push({ name: pad(lc.boxes.length + 3) + '-end.jpg', data: await bytes(await blobOf(await endCard(SW, SH))) });
      files.push({ name: 'credits.txt', data: new TextEncoder().encode([w.title, w.artist, w.dateLabel, w.museum, d.photoCredit ? 'Photo: ' + d.photoCredit : '', O.page(w)].filter(Boolean).join('\n') + '\n') });
      save(zip(files), 'look-closer-' + ascii(w.title) + '.zip'); $('lcOut').textContent = (files.length - 1) + ' slides, with credits.txt.' + (lc.boxes.some(b => b.w < 540) ? ' Some details are small in the file and will look soft.' : '');
    } catch (e) { $('lcOut').textContent = 'The slides could not be made: the holder blocked the file.'; }
  };

  // ---------- health ----------
  const hostOf = u => { if (!u) return '(none)'; if (!/^https?:/.test(u)) return 'openartchive.com (hosted here)'; try { return new URL(u).hostname; } catch (e) { return '(bad address)'; } };
  const KNOWN_DOWN = ['iiifod.npm.gov.tw'];
  function drawHealth(h) {
    if (!h) return; const bad = h.rows.filter(r => r.ok === false), hosts = h.rows.filter(r => r.host);
    const badHosts = hosts.filter(r => r.ok === false);
    $('hBig').textContent = bad.length ? bad.length + ' down' : 'All well';
    $('hText').textContent = (bad.length ? bad.slice(0, 3).map(r => r.name.replace(/^www\./, '')).join(', ') + (bad.length > 3 ? ' and ' + (bad.length - 3) + ' more' : '') + '. '
      : (hosts.length - badHosts.length) + ' of ' + hosts.length + ' image hosts answering. ') + 'Checked ' + ago(h.at) + '.';
    const st = (nightly && nightly.streak) || {}, N = (nightly && nightly.streakToAct) || 3;
    const nightCell = r => { const e = r.host && st[r.name]; if (!e || e.state === 'up') return '';
      return e.state === 'down' ? `<span class="${e.nights >= N ? 'bad' : 'wait'}">down ${e.nights} night${e.nights > 1 ? 's' : ''}</span>` : e.state === 'partial' ? 'patchy' : ''; };
    $('hTable').innerHTML = `<tr><th>What</th><th></th><th>Works</th><th title="The nightly check (3:17 am Chicago). The Sunday sweep only acts on a host down ${N} nights in a row.">Nightly</th><th>Notes</th></tr>` + h.rows.map(r =>
      `<tr><td>${esc(r.name)}</td><td class="${r.ok == null ? 'wait' : r.ok ? 'ok' : 'bad'}">${r.ok == null ? '…' : r.ok ? 'OK' : 'Down'}</td><td class="n">${r.n != null ? r.n.toLocaleString() : ''}</td><td class="n">${nightCell(r)}</td><td class="n">${esc(r.note || '')}</td></tr>`).join('');
    $('hMsg').textContent = 'Checked ' + ago(h.at) + '.';
  }
  // The nightly host log, kept on the health-log branch by .github/workflows/nightly-hosts.yml.
  let nightly = null;
  fetch('https://raw.githubusercontent.com/paulmartincurry/artchive/health-log/log.json', { cache: 'no-store' })
    .then(r => r.ok ? r.json() : null).then(j => { nightly = j; const p = store.get('officeHealth', null); if (p) drawHealth(p); }).catch(() => {});
  let running = false;
  async function runHealth() {
    if (running || !(window.SEED_WORKS || []).length) return; running = true; $('hMsg').textContent = 'Checking…'; $('hRun').disabled = true;
    const rows = [], S = window.SEED_WORKS, h = { at: Date.now(), rows }, push = r => { rows.push(r); drawHealth(h); return r; };
    const art = S.filter(w => !/^LIT-/.test(w.id)), lit = S.length - art.length, noted = O.D ? art.filter(w => (O.D[w.id] || {}).note).length : null;
    push({ name: 'The archive', ok: true, n: S.length, note: art.length.toLocaleString() + ' art, ' + lit.toLocaleString() + ' words' + (noted != null ? ', ' + Math.round(noted / art.length * 1000) / 10 + '% of art with a note' : '') });
    const pageRow = (name, url) => fetch(url, { cache: 'no-store' }).then(r => push({ name, ok: r.ok, note: r.ok ? '' : 'answered ' + r.status })).catch(() => push({ name, ok: false, note: 'no answer' }));
    await Promise.all([pageRow('The wall (index.html)', 'index.html?h=' + Date.now()), pageRow('Sitemap', 'sitemap.xml?h=' + Date.now()), pageRow('Search and notes (detail.json)', (O.DATA || '') + 'data/detail.json?h=' + Math.floor(Date.now() / 600000))]);
    await fetch('https://api.github.com/repos/paulmartincurry/artchive/commits?per_page=1').then(r => r.ok ? r.json() : Promise.reject(r.status))
      .then(a => push({ name: 'GitHub (the repository)', ok: true, note: a[0] ? 'last change ' + ago(new Date(a[0].commit.committer.date).getTime()) : '' }))
      .catch(e => push({ name: 'GitHub (the repository)', ok: e === 403 ? null : false, note: e === 403 ? 'rate-limited, try later' : 'no answer' }));
    if (O.key()) await fetch('https://api.buttondown.com/v1/subscribers?page_size=1', { headers: { Authorization: 'Token ' + O.key() } })
      .then(r => push({ name: 'Buttondown', ok: r.ok, note: r.ok ? '' : 'answered ' + r.status })).catch(() => push({ name: 'Buttondown', ok: false, note: 'no answer' }));
    if (gc()) await gcGet('stats/total?start=' + day(new Date()) + '&end=' + day(new Date())).then(() => push({ name: 'GoatCounter', ok: true })).catch(e => push({ name: 'GoatCounter', ok: false, note: 'answered ' + e }));
    const groups = {}; S.forEach(w => { if (/^LIT-/.test(w.id)) return; const k = hostOf(w.imageUrl); (groups[k] = groups[k] || { n: 0, broken: 0, sample: null }).n++;
      if (w._broken) groups[k].broken++; else if (!groups[k].sample) groups[k].sample = w; else if (!groups[k].sample2 && Math.random() < 0.02) groups[k].sample2 = w; });
    const hosts = Object.entries(groups).sort((a, b) => b[1].n - a[1].n).map(([k, g]) => push({ name: k, host: true, n: g.n, ok: null,
      note: g.broken ? g.broken + ' hidden on the wall' + (KNOWN_DOWN.includes(k) ? ' (on the down list)' : '') : '', g }));
    let i = 0; const worker = async () => { while (i < hosts.length) { const r = hosts[i++], w = r.g.sample;
      if (!w) { r.ok = false; r.note = (r.note ? r.note + '; ' : '') + 'every work hidden'; drawHealth(h); continue; }
      const t0 = performance.now(), load = x => timeout(new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(true); im.onerror = () => no(); im.src = O.img(x); }), 15000).then(() => true, () => false);
      r.ok = await load(w); if (!r.ok && r.g.sample2) r.ok = await load(r.g.sample2);
      if (r.ok) r.note = (r.note ? r.note + '; ' : '') + Math.round(performance.now() - t0) + ' ms'; else r.note = (r.note ? r.note + '; ' : '') + 'two pictures did not load';
      delete r.g; drawHealth(h); } };
    await Promise.all([1, 2, 3, 4, 5, 6].map(worker));
    hosts.forEach(r => delete r.g);
    try { localStorage.setItem('officeHealth', JSON.stringify(h)); } catch (e) {}
    drawHealth(h); running = false; $('hRun').disabled = false;
  }
  $('hRun').onclick = runHealth;
  const prev = store.get('officeHealth', null); if (prev) drawHealth(prev);
  const stale = () => { const p = store.get('officeHealth', null); return !p || Date.now() - p.at > 1800000; };
  document.addEventListener('off:section', e => { if (e.detail === 'health' && stale()) runHealth(); if (e.detail === 'posts') drawCw(); });
  document.addEventListener('off:works', () => { if (stale() && (location.hash === '#health' || location.hash === '' || location.hash === '#today')) setTimeout(runHealth, 2500); });
  drawCw(); drawStage();
})();
