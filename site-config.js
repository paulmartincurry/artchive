// The Artchive, site settings (10 Dec 2026). Loaded by index.html, every w/ page and office.html.
// Only public values go here: this file is in a public repo. Keys and the subscriber list never do.
//   goatcounter: the code from your GoatCounter address (for https://artchive.goatcounter.com, write 'artchive').
//   buttondown:  your Buttondown username (for https://buttondown.com/artchive, write 'artchive').
// Leave a value empty and that part stays off: no counting, no signup form.
window.ARTCHIVE = {
  goatcounter: 'artchive',
  buttondown: 'artchive'
};

(function () {
  var c = window.ARTCHIVE;
  var off = false; try { off = localStorage.getItem('artchiveNoCount') === '1'; } catch (e) {}
  if (!c.goatcounter || off || !/paulmartincurry\.com$/.test(location.hostname)) return;
  var s = document.createElement('script');
  s.async = true; s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://' + c.goatcounter + '.goatcounter.com/count');
  document.head.appendChild(s);
  // On the wall, an opened work only changes the address after #, which GoatCounter does not see. Count those opens too.
  window.addEventListener('hashchange', function () {
    var m = /^#w\/([A-Z]+-\d+)/.exec(location.hash);
    if (m && window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: '/artchive/#w/' + m[1], title: document.title });
  });
})();
