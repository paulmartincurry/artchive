// The Open Artchive, site settings (10 Dec 2026). Loaded by index.html, every w/ page and office.html.
// Only public values go here: this file is in a public repo. Keys and the subscriber list never do.
//   goatcounter: the code from your GoatCounter address (for https://artchive.goatcounter.com, write 'artchive').
//   buttondown:  your Buttondown username (for https://buttondown.com/artchive, write 'artchive').
// Leave a value empty and that part stays off: no counting, no signup form.
window.ARTCHIVE = {
  goatcounter: 'artchive',
  buttondown: 'artchive'
};

// Counted only on openartchive.com (19 Dec 2026; before that www.paulmartincurry.com/artchive, whose paths start /artchive).
(function () {
  var c = window.ARTCHIVE;
  var off = false; try { off = localStorage.getItem('artchiveNoCount') === '1' || window.top !== window; } catch (e) { off = true; }   // framed (the back office's search): never counted
  if (!c.goatcounter || off || !/(^|\.)openartchive\.com$/.test(location.hostname)) return;
  var s = document.createElement('script');
  s.async = true; s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://' + c.goatcounter + '.goatcounter.com/count');
  document.head.appendChild(s);
  // Which tools get used (Paul, 31 Dec 2026): events use/studio, use/canvas, use/download and use/save, each at most once a
  // page load. Only the name of the tool goes, never the work. The pages call window.pvCount(); where counting is off it is not defined.
  var used = {}, wait = [];
  s.addEventListener('load', function () { wait.splice(0).forEach(gc); });
  window.pvCount = function (k) {
    if (used[k]) return; used[k] = 1;
    var o = { path: 'use/' + k, title: k, event: true };
    if (window.goatcounter && window.goatcounter.count) gc(o); else wait.push(o);
  };
  // Every file the site hands over leaves through a link with a download name, clicked by a person or by the code.
  if (!/\/office/.test(location.pathname)) document.addEventListener('click', function (e) {
    if (e.target && e.target.closest && e.target.closest('a[download]')) window.pvCount('download');
  }, true);
  // On the wall an opened work or a search only changes the address after # or ?q=, which GoatCounter does not see.
  // Count each opened work once, and each search (2+ letters) once it settles, as an event named search/<words>.
  var seenW = {}, seenQ = {}, qt = 0;
  function gc(o) { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count(o); }
  function look() {
    var m = /^#w\/([A-Z]+-\d+)/.exec(location.hash);
    if (m && !seenW[m[1]]) { seenW[m[1]] = 1; gc({ path: '/#w/' + m[1], title: document.title }); }
    clearTimeout(qt);
    qt = setTimeout(function () {
      var q = ''; try { q = (new URLSearchParams(location.search).get('q') || '').trim().toLowerCase(); } catch (e) {}
      if (q.length >= 2 && !seenQ[q]) { seenQ[q] = 1; gc({ path: 'search/' + q.slice(0, 80), title: q.slice(0, 80), event: true }); }
    }, 2500);
  }
  ['pushState', 'replaceState'].forEach(function (k) {
    var f = history[k]; history[k] = function () { var r = f.apply(this, arguments); try { look(); } catch (e) {} return r; };
  });
  window.addEventListener('hashchange', look); window.addEventListener('popstate', look);
  window.addEventListener('load', function () { setTimeout(look, 1500); });
})();

// Our own counter (31 Dec 2026): numbers.js notes what a visit does and sends it to openartchive.com/_n/. No cookie, nothing
// written to the visitor's device. The back office shows it under Numbers; tools/numbers/README.md says how it works.
(function () {
  var off = false; try { off = localStorage.getItem('artchiveNoCount') === '1' || window.top !== window; } catch (e) { off = true; }
  if (off || location.hostname !== 'openartchive.com' || /\/office/.test(location.pathname)) return;
  var s = document.createElement('script'); s.async = true; s.src = 'https://paulmartincurry.github.io/artchive/numbers.js?v=1';
  document.head.appendChild(s);
})();
