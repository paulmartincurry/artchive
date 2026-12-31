// The Open Artchive's own counter, the page's side (31 Dec 2026). Loaded by site-config.js, only on openartchive.com.
// It keeps no cookie and writes nothing to the visitor's device. It notes what happens on this page (works opened,
// searches, filters, saves, downloads, tools, speed, errors) and sends it to our own address, openartchive.com/_n/c.
// It only watches: nothing here changes what the page does. A browser that asks not to be tracked is never counted.
// The other half, and what each event means: tools/numbers/README.md.
(function () {
  if (window.pvNum || navigator.globalPrivacyControl || navigator.doNotTrack === '1') return;
  var N = window.pvNum = {}, D = document, t0 = Date.now(), ev = [], pf = {}, act = 0, dep = 0, h = 0, last = 0, sent = '', imgs = {}, errs = 0;
  var id = ''; try { crypto.getRandomValues(new Uint8Array(12)).forEach(function (x) { id += (x % 36).toString(36); }); } catch (e) { return; }
  var ls = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
  var sec = function () { return Math.round((Date.now() - t0) / 1000); };
  var app = function () { try { return typeof state === 'object' && state && state.currentList ? state : null; } catch (e) { return null; } };
  function add() { if (ev.length < 150) { var a = [sec()].concat([].slice.call(arguments)); ev.push(a); return a; } }

  // where from, and on what
  var host = ''; try { var r = new URL(D.referrer); host = r.hostname === location.hostname ? 'self' : r.hostname.replace(/^www\./, ''); } catch (e) {}
  var qs = new URLSearchParams(location.search), tag = (/[#&]from=([\w.-]+)/.exec(location.hash) || [])[1] || qs.get('from') || [qs.get('utm_source'), qs.get('utm_campaign')].filter(Boolean).join('-') || '';
  var path = location.pathname.replace(/index\.html$/, ''); if (/^\/w\//.test(path)) path = path.replace(/\.html$/, '');
  var first = /^#(w\/[A-Z]+-\d+|b=|cut|d=|studio)/.exec(location.hash); if (first && path === '/') path = '/#' + first[1].replace('=', '');
  if (path === '/' && qs.get('q')) path = '/?q';
  var small = Math.min(screen.width, screen.height), touch = window.matchMedia && matchMedia('(pointer: coarse)').matches;

  function send(end) {
    if (end && open && open.a) open.a[4] = open.s;
    var body = JSON.stringify({ id: id, t: t0, h: h, wd: navigator.webdriver ? 1 : 0, mine: ls('artchiveMine') === '1' ? 1 : 0, dev: touch ? (small < 600 ? 'p' : 't') : 'd',
      lang: (navigator.language || '').slice(0, 2).toLowerCase(), ref: host, tag: tag, path: path, act: act, dep: dep, ev: ev, pf: pf });
    if (body === sent) return; sent = body;
    try { if (!navigator.sendBeacon || !navigator.sendBeacon('/_n/c', body)) fetch('/_n/c', { method: 'POST', body: body, keepalive: true }); } catch (e) {}
  }
  N.send = send; N.peek = function () { return { ev: ev, pf: pf, act: act, dep: dep, h: h, path: path, ref: host, tag: tag }; };

  // a person is here: a real pointer, finger, wheel or key
  function human(e) { if (!e.isTrusted) return; last = Date.now(); if (!h) { h = 1; setTimeout(function () { send(); }, 1500); } }
  ['pointerdown', 'pointermove', 'touchstart', 'wheel', 'keydown'].forEach(function (k) { addEventListener(k, human, { passive: true, capture: true }); });

  // every second: time really spent (the tab in front, someone moving in the last 30 seconds), how far down, what is open
  var open = null, saved = null, filt = null, tool = '', q = '', qAt = 0, qT = 0, qN = 0, qDone = {};
  var FILT = ['emotion', 'subject', 'region', 'medium', 'form', 'era', 'tone', 'museum', 'pigmentHex'];
  var val = function (v) { v = v instanceof Set ? Array.from(v).join(', ') : Array.isArray(v) ? v.join(', ') : v; return v && v !== 'ALL' ? String(v).slice(0, 60) : ''; };
  function closeWork() { if (open && open.a) open.a[4] = open.s; }
  function curId() { var S = app(); if (!S || !(S.activeWorkIndex >= 0)) return ''; var w = S.currentList[S.activeWorkIndex]; return w && w.id && D.querySelector('.lightbox.open') ? w.id : ''; }
  function tick() {
    if (D.visibilityState !== 'visible') return;
    var live = Date.now() - last < 30000; if (live) act++;
    dep = Math.max(dep, Math.floor((window.scrollY + innerHeight) / innerHeight));
    var S = app(); if (!S) return;
    // a search, once it has settled (its results have held still for 2.5 seconds, the whole library is in, or a work is
    // opened from it): the words, how many came up, and whether it met a "not here" card
    var w = curId(), now = (S.query || '').trim().toLowerCase(), cnt = (S.currentList || []).length;
    if (now !== q) { q = now; qT = qAt = Date.now(); qN = cnt; }
    else if (cnt !== qN || !window.__pvRestReady && Date.now() - qT < 20000) { qN = cnt; qAt = Date.now(); }
    if (q.length > 1 && !qDone[q] && (w && !open || Date.now() - qAt > 2500)) {
      qDone[q] = 1; var pl = 0; try { pl = window.pvPlacardFor && window.pvPlacardFor(q) ? 1 : 0; } catch (e) {}
      add('s', q.slice(0, 80), cnt, pl);
    }
    // the work that is open
    if (w !== (open ? open.id : '')) {
      closeWork(); open = null;
      if (w) { var via = sec() < 5 && location.hash.indexOf('#w/') === 0 && !ev.length ? 'link' : S.query ? 'search' : S.onlySaved ? 'saved' : 'wall'; open = { id: w, s: 0, a: add('o', w, via, 0) }; }
    }
    if (open && live) { open.s++; if (open.a) open.a[4] = open.s; }
    // saves and un-saves
    var ids = S.savedIds; if (ids && ids.forEach) {
      if (saved) { ids.forEach(function (x) { if (!saved.has(x)) add('v', String(x)); }); }
      saved = new Set(ids);
    }
    // filters
    var f = {}; FILT.forEach(function (k) { f[k] = val(S[k]); if (filt && f[k] && f[k] !== filt[k]) add('f', k, f[k]); }); filt = f;
    // rooms: #studio/<work>/<tool>
    var m = /^#studio(?:\/([^/]*)\/([a-z]+))?/.exec(location.hash), tl = m ? m[2] || 'studio' : '';
    if (tl !== tool) { tool = tl; if (tl) add('t', tl); }
  }
  setInterval(function () { try { tick(); } catch (e) {} }, 1000);

  // downloads and rooms report through pvCount (GoatCounter's four counts, once a page; here every time)
  var before = window.pvCount;
  window.pvCount = function (k) { if (before) before(k); if (k === 'download') add('d', curId() || (open && open.id) || ''); };
  // buttons and links worth knowing about
  var BTN = { lbShareBtn: 'share', lbPrintOut: 'print', lbPrintBtn: 'print', lbSourceLink: 'source', lbHighResLink: 'fullsize' };
  D.addEventListener('click', function (e) {
    var t = e.target && e.target.closest && e.target.closest('a[href], button'); if (!t || !e.isTrusted) return;
    var k = BTN[t.id]; if (k) { add('b', k, curId()); return; }
    if (t.tagName === 'A' && /^https?:/.test(t.href) && t.hostname !== location.hostname && !t.hasAttribute('download')) add('x', t.hostname.replace(/^www\./, ''));
  }, true);
  D.addEventListener('submit', function (e) { var f = e.target; if (f && f.classList && f.classList.contains('pv-letters')) setTimeout(function () { if (f.classList.contains('done')) add('n'); }, 4000); }, true);

  // what broke
  addEventListener('error', function (e) {
    var t = e.target;
    if (t && t.tagName === 'IMG') { var u = ''; try { u = new URL(t.currentSrc || t.src).hostname; } catch (x) {} if (u && u !== location.hostname) { if (imgs[u]) imgs[u][3]++; else if (Object.keys(imgs).length < 8) imgs[u] = add('i', u, 1); } return; }
    if (e.message && errs++ < 3) add('e', String(e.message).slice(0, 120), String(e.filename || '').split('/').pop().split('?')[0] + ':' + (e.lineno || 0));
  }, true);
  addEventListener('unhandledrejection', function (e) { if (errs++ < 3) add('e', String(e.reason && e.reason.message || e.reason).slice(0, 120), 'promise'); });

  // how fast it felt (the web vitals)
  function watch(type, fn, opt) { try { new PerformanceObserver(function (l) { l.getEntries().forEach(fn); }).observe(Object.assign({ type: type, buffered: true }, opt || {})); } catch (e) {} }
  watch('largest-contentful-paint', function (e) { pf.lcp = Math.round(e.startTime); });
  watch('layout-shift', function (e) { if (!e.hadRecentInput) pf.cls = Math.round(((pf.cls || 0) / 1000 + e.value) * 1000); });
  watch('event', function (e) { if (e.interactionId) pf.inp = Math.max(pf.inp || 0, Math.round(e.duration)); }, { durationThreshold: 40 });
  try { var nv = performance.getEntriesByType('navigation')[0]; if (nv) pf.ttfb = Math.round(nv.responseStart); } catch (e) {}

  setInterval(function () { if (h && D.visibilityState === 'visible' && Date.now() - last < 60000) send(); }, 60000);
  setTimeout(function () { if (!h) send(); }, 5000);                      // opened and never touched: counted as "can't tell"
  D.addEventListener('visibilitychange', function () { if (D.visibilityState === 'hidden') send(1); });
  addEventListener('pagehide', function () { send(1); });
})();
