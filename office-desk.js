// The Saturday desk (19 Dec 2026, launch plan). A scheduled task fills desk.json on the `desk` branch every Saturday
// morning: two suggested letters, the week's posts, a Pinterest file, and a short report (searches that came up short,
// the curator inbox, the Public Domain calendar, the guard). This draws it on Today. Nothing is added or sent from
// here: Load puts the candidates in front of Paul and he clicks what goes in. Each Saturday replaces the last, so an
// unused week simply goes away (Paul: "they just reset").
(function () {
  const O = window.OFF; if (!O) return;
  const $ = id => document.getElementById(id), esc = O.esc;
  const RAW = 'https://raw.githubusercontent.com/paulmartincurry/artchive/desk/';
  const KIND = { colour: 'Color of the Week', theme: 'Theme', nation: 'Nation', year: 'Year' };
  const t = (w) => w ? `${esc(w.title)}, ${esc(w.artist)}` : '';
  const page = id => O.byId[id] ? O.page(O.byId[id]) : '#';
  let D = null;
  function draw() {
    const el = $('desk'); if (!D || !O.W.length) return;
    const age = (Date.now() - Date.parse(D.made)) / 864e5;
    if (!(age < 9)) { el.hidden = true; return; }          // a missed Saturday: show nothing rather than last week's
    const L = (D.letters || []).map((l, i) => `<div><p class="cap">${esc(KIND[l.kind] || l.kind)}</p><h3>${esc(l.kind === 'colour' ? (l.name || l.hex) : l.subject || '')}</h3>
      <p>${esc(l.why || '')}</p><p>${(l.ids || []).length} candidates, unsent first.</p><button class="quiet" data-dl="${i}">Load in Letters</button></div>`).join('');
    const P = D.posts || {}, parts = [];
    if (P.colour) parts.push(`<li>Color reel: ${esc(P.colour.name || P.colour.hex)} <button class="quiet" data-dp="colour">Load</button></li>`);
    if (P.lookcloser) parts.push(`<li>Look closer: ${t(O.byId[P.lookcloser.id])}${P.lookcloser.why ? '. ' + esc(P.lookcloser.why) : ''} <button class="quiet" data-dp="lc">Load</button></li>`);
    (P.deepcut || []).forEach(id => parts.push(`<li>Deep cut: <a href="${esc(page(id))}" target="_blank" rel="noopener">${t(O.byId[id])}</a></li>`));
    (P.pair || []).forEach(([a, l]) => parts.push(`<li>Pair: <a href="${esc(page(a))}" target="_blank" rel="noopener">${t(O.byId[a])}</a> with ${t(O.byId[l])}</li>`));
    const pins = D.pins && D.pins.count ? `<div><p class="cap">Pinterest</p><h3>${D.pins.count} pins</h3><p>Scheduled across the coming week, on ${(D.pins.boards || []).length} boards. Upload under Settings, Bulk create Pins.</p><button class="quiet" id="dkPins">Download pins.csv</button></div>` : '';
    const R = (D.report || []).map(r => `<div><p class="cap">${esc(r.h)}</p><ul>${(r.items || []).map(x => `<li>${esc(x)}</li>`).join('') || '<li>Nothing this week.</li>'}</ul></div>`).join('');
    el.innerHTML = `<span class="cap">This week's desk · made ${new Date(D.made).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' })}</span>${D.plan && D.plan.file ? ` <a class="cap" href="https://github.com/paulmartincurry/artchive/blob/desk/${esc(D.plan.file)}" target="_blank" rel="noopener">This month's plan</a>` : ''}
      <div class="dk">${L}<div><p class="cap">Posts</p><ul>${parts.join('') || '<li>None this week.</li>'}</ul></div>${pins}</div><div class="dk">${R}</div>`;
    el.hidden = false;
    el.querySelectorAll('[data-dl]').forEach(b => b.onclick = () => O.deskLoad(D.letters[+b.dataset.dl]));
    el.querySelectorAll('[data-dp]').forEach(b => b.onclick = () => b.dataset.dp === 'colour' ? O.cwLoad(P.colour.hex, P.colour.ids, P.colour.name) : O.lcLoad(P.lookcloser.id));
    const pb = $('dkPins'); if (pb) pb.onclick = () => fetch(RAW + 'pins.csv?t=' + Date.now()).then(r => r.blob()).then(b => {
      const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'artchive-pins-' + D.week + '.csv'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); });
  }
  fetch(RAW + 'desk.json?t=' + Date.now()).then(r => r.ok ? r.json() : null).then(j => { D = j; draw(); }).catch(() => {});
  (function wait() { if (O.W.length) draw(); else setTimeout(wait, 500); })();
})();
