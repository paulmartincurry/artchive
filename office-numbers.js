// The Open Artchive back office, Numbers (31 Dec 2026; Paul: "top notch and actionable", for someone who is not from
// that world). Draws our own visit counts: what came of each visit, in plain words first, then the lists. Everything is
// worked out here from the raw visits (GET /_n/rows), so any row can be clicked to look at only those visits.
// How the counting works, what each event means and what it cannot say: tools/numbers/README.md.
(function () {
  const O = window.OFF; if (!O) return;
  const $ = id => document.getElementById(id), esc = O.esc, el = $('numbers');
  try { localStorage.setItem('artchiveMine', '1'); } catch (e) {}      // this browser opened the back office: its visits are ours, kept out of the numbers
  const css = document.createElement('style'); css.textContent = `
  #numbers .nh { display:flex; flex-wrap:wrap; gap:14px 28px; align-items:center; justify-content:space-between; margin-bottom:44px; }
  #numbers .nl { font-family:var(--serif); font-size:clamp(1.7rem,3.4vw,2.7rem); line-height:1.22; max-width:24em; margin:0 0 14px; font-variant-numeric:lining-nums; }
  #numbers .nl2 { color:var(--text-muted); font-size:.9rem; line-height:1.6; max-width:52em; margin:0 0 56px; }
  #numbers h3 { font-family:var(--serif); font-weight:400; font-size:1.6rem; margin:76px 0 4px; }
  #numbers .fi { list-style:none; margin:14px 0 0; padding:0; max-width:60em; } #numbers .fi li { border-top:1px solid var(--border); padding:16px 0; display:flex; gap:10px 28px; align-items:baseline; }
  #numbers .fi li > div { flex:1; font-size:.98rem; line-height:1.5; } #numbers .fi small { display:block; color:var(--text-muted); font-size:.84rem; margin-top:4px; }
  @media (max-width:640px) { #numbers .fi li { flex-direction:column; } }
  #numbers .days { display:flex; align-items:flex-end; gap:2px; height:120px; margin:26px 0 6px; } #numbers .days div { flex:1; height:100%; display:flex; align-items:flex-end; min-width:0; }
  #numbers .days i { display:block; width:100%; max-width:26px; margin:0 auto; background:var(--text-muted); min-height:1px; border-radius:2px 2px 0 0; } #numbers .days div:hover i { background:var(--text); }
  #numbers .ax { display:flex; justify-content:space-between; font-size:.7rem; color:var(--text-faint); }
  #numbers .ng { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:44px 48px; margin-top:22px; } #numbers .ng.two { grid-template-columns:repeat(2,minmax(0,1fr)); }
  @media (max-width:980px) { #numbers .ng, #numbers .ng.two { grid-template-columns:repeat(2,minmax(0,1fr)); } } @media (max-width:640px) { #numbers .ng, #numbers .ng.two { grid-template-columns:minmax(0,1fr); } }
  #numbers .ls { list-style:none; margin:12px 0 0; padding:0; font-size:.86rem; } #numbers .ls li { position:relative; display:flex; gap:12px; align-items:center; padding:9px 0; border-top:1px solid var(--border); color:var(--text); line-height:1.35; }
  #numbers .ls li[data-f] { cursor:pointer; } #numbers .ls li[data-f]:hover .nm, #numbers .ls li[data-f]:focus-visible .nm { text-decoration:underline; text-underline-offset:3px; } #numbers .ls li[data-f] { outline:none; }
  #numbers .ls .nm { flex:1; min-width:0; overflow:hidden; text-overflow:ellipsis; } #numbers .ls .nm small { display:block; color:var(--text-muted); font-size:.76rem; } #numbers .ls .ct { color:var(--text-muted); font-variant-numeric:tabular-nums; white-space:nowrap; }
  #numbers .ls li > b { position:absolute; left:0; bottom:-1px; height:1px; background:var(--text-muted); } #numbers .ls img { width:40px; height:40px; object-fit:cover; flex:none; background:#151413; }
  #numbers .ls .lq { width:40px; height:40px; flex:none; display:flex; align-items:center; justify-content:center; border:1px solid var(--border); font-family:var(--serif); font-size:1.4rem; color:var(--text-muted); } #numbers .ls .none { color:var(--text-faint); }
  #numbers .fu { margin-top:22px; } #numbers .fu div { display:grid; grid-template-columns:minmax(9em,15em) 1fr 7.5em; gap:18px; align-items:center; padding:8px 0; font-size:.9rem; } #numbers .fu i { display:block; height:14px; background:var(--text-muted); border-radius:0 3px 3px 0; min-width:1px; } #numbers .fu span:last-child { color:var(--text-muted); font-variant-numeric:tabular-nums; text-align:right; }
  @media (max-width:640px) { #numbers .fu div { grid-template-columns:1fr 5.5em; } #numbers .fu i { grid-column:1 / 3; grid-row:2; } }
  #numbers .st { list-style:none; margin:14px 0 0; padding:0; font-size:.9rem; line-height:1.55; max-width:60em; } #numbers .st li { border-top:1px solid var(--border); padding:13px 0; } #numbers .st li > .cap { display:block; margin-bottom:4px; } #numbers .st a { text-underline-offset:3px; text-decoration-color:var(--border-rule); }
  #numbers .nt { overflow-x:auto; }
  #numbers .chip { border-color:var(--accent); text-transform:none; letter-spacing:0; font-size:.8rem; }`;
  document.head.appendChild(css);

  // ---------- reading ----------
  const token = () => { try { const v = localStorage.getItem('officeGcKey'); if (!v) return ''; try { return JSON.parse(v); } catch (e) { return v; } } catch (e) { return ''; } };
  const key = async () => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('artchive-numbers:' + token())))].map(x => x.toString(16).padStart(2, '0')).join('');
  const chi = t => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' }).format(t);
  const back = n => chi(Date.now() - n * 864e5);
  let days = 30, ROWS = [], BY = [], EX = {}, F = null, more = 12, state = '', full = false;
  const get = async p => { const r = await fetch('/_n/' + p, { headers: { Authorization: 'Bearer ' + await key() } }); if (!r.ok) throw r.status; return r.json(); };
  async function load() {
    if (!token()) { state = 'token'; return draw(); }
    state = 'wait'; draw(); const span = days, rows = []; let by = [];
    try {
      const q = 'rows?from=' + back(span * 2 - 1) + '&to=' + back(0);
      for (let off = 0; off < 40000; off += 1000) { const j = await get(q + '&off=' + off); rows.push(...j.rows); if (!off) by = j.by; full = j.n === 1000; if (!full) break; }
      EX = await get('extra').catch(() => ({}));
    } catch (e) { state = e === 401 ? 'key' : 'down'; return draw(); }
    if (span !== days) return;
    ROWS = rows; BY = by; state = 'ok'; draw();
  }

  // ---------- from pages to visits ----------
  const HOSTS = [
    ['AI assistants', /(^|\.)(chatgpt\.com|openai\.com|perplexity\.ai|claude\.ai|copilot\.microsoft\.com|meta\.ai|deepseek\.com|grok\.com|you\.com|phind\.com|mistral\.ai)$|^gemini\.google\./],
    ['Email', /^(mail|outlook|webmail)\.|(^|\.)buttondown\.(com|email)$/],
    ['Search engines', /(^|\.)(google|bing|duckduckgo|yahoo|baidu|yandex|ecosia|qwant|kagi|startpage|naver|seznam)\.[a-z.]+$|^search\./],
    ['Social', /(^|\.)(instagram|tiktok|pinterest|facebook|reddit|twitter|threads|bsky|linkedin|youtube|tumblr|mastodon|are)\.[a-z.]+$|^(t\.co|x\.com|lnkd\.in|pin\.it|youtu\.be)$/]];
  const source = v => { if (/^letter/i.test(v.tag)) return ['Letters', v.tag.replace(/^letter-?/i, 'Open Letter ')]; if (v.tag) return ['Tagged links', v.tag];
    if (/ app$/.test(v.br)) return ['Social', v.br]; if (!v.ref) return ['No source given', '']; const h = HOSTS.find(x => x[1].test(v.ref)); return [h ? h[0] : 'Other sites', v.ref]; };
  let slugs = null; const bySlug = s => { if (!slugs && O.D) { slugs = {}; for (const k in O.D) if (O.D[k].slug) slugs[O.D[k].slug] = k; } return (slugs || {})[s] || ''; };
  const workOf = p => { const m = /^\/#w\/([A-Z]+-\d+)/.exec(p); if (m) return m[1]; const s = /^\/w\/(.+)$/.exec(p); return s ? bySlug(s[1]) : ''; };
  const place = p => p === '/' ? 'The wall' : p === '/?q' ? 'A search link' : /^\/rights/.test(p) ? 'Questions page' : /^\/#studio/.test(p) ? 'The Studio' : /^\/#b/.test(p) ? 'A shared board' : p;
  function visits(rows) {
    const by = {}; rows.forEach(r => { (by[r[0] + r[3]] = by[r[0] + r[3]] || []).push(r); });
    const out = [];
    Object.values(by).forEach(rs => { rs.sort((a, b) => a[2] - b[2]); let v = null, end = 0;
      rs.forEach(r => {
        if (!v || r[2] - end > 1800) { v = { d: r[0], t: r[2], k: 1, c: r[5], dev: r[6], br: r[7], os: r[8], lang: r[9], ref: r[10] === 'self' ? '' : r[10], tag: r[11], path: r[12], act: 0, dep: 0, pages: 0, ev: [], pf: [] }; v.land = workOf(r[12]); out.push(v); }
        else if (!v.ref && !v.tag && r[10] !== 'self') { v.ref = r[10]; v.tag = r[11]; }
        if (r[4] === 0) v.k = 0; v.pages++; v.act += r[13]; v.dep = Math.max(v.dep, r[14]); v.pf.push(r[16] || {});
        const w = workOf(r[12]); if (w && r[12].indexOf('/w/') === 0) v.ev.push([0, 'o', w, 'page', r[13]]);
        (r[15] || []).forEach(e => v.ev.push(e));
        end = r[2] + Math.max(r[13], ...(r[15] || []).map(e => e[0]), 0); });
    });
    out.forEach(v => { const E = k => v.ev.filter(e => e[1] === k); const s = source(v); v.ch = s[0]; v.host = s[1];
      v.works = [...new Set(E('o').map(e => e[2]))]; v.saved = [...new Set(E('v').map(e => e[2]))]; v.dl = E('d'); v.sh = E('b').filter(e => e[2] === 'share'); v.pr = E('b').filter(e => e[2] === 'print'); v.tools = [...new Set(E('t').map(e => e[2]))]; v.src = E('b').filter(e => e[2] === 'source');
      v.kept = v.saved.length || v.dl.length || v.sh.length || v.pr.length || v.tools.length ? 1 : 0; v.beyond = v.works.filter(w => w !== v.land).length || E('s').length || v.kept ? 1 : 0;
      let q = null; v.q = []; v.ev.forEach(e => { if (e[1] === 's') v.q.push(q = { q: e[2], n: +e[3] || 0, pl: +e[4] || 0, o: 0 }); else if (e[1] === 'o' && q && e[3] === 'search') q.o++; });
    });
    return out.sort((a, b) => b.t - a.t);
  }
  const tally = (vs, f) => { const c = {}; vs.forEach(v => new Set([].concat(f(v)).filter(Boolean)).forEach(k => { c[k] = (c[k] || 0) + 1; })); return Object.entries(c).sort((a, b) => b[1] - a[1]); };
  const DEV = { p: 'Phone', t: 'Tablet', d: 'Computer' }, TOOL = { studio: 'Studio', looks: 'Looks', vector: 'Vector', details: 'Details', canvas: 'Canvas', collage: 'Canvas', cutout: 'Cut out' };
  const nm = (t, o) => { try { return new Intl.DisplayNames(['en'], { type: t }).of(o) || o; } catch (e) { return o; } };
  const pct = (a, b) => b && a ? (a / b < .005 ? 'under 1%' : Math.round(100 * a / b) + '%') : '0%', num = x => x.toLocaleString(), pl = (n, a, b) => num(n) + ' ' + (n === 1 ? a : b || a + 's');
  const mins = s => s < 90 ? s + ' seconds' : Math.round(s / 60) + ' minutes';
  const p75 = a => { a = a.filter(x => x > 0).sort((x, y) => x - y); return a.length ? a[Math.floor((a.length - 1) * .75)] : 0; }, med = a => { a = a.slice().sort((x, y) => x - y); return a.length ? a[Math.floor(a.length / 2)] : 0; };
  // Bigger than luck: the two counts differ by more than twice the wobble you would expect from chance alone.
  const moved = (a, b) => Math.abs(a - b) > 2 * Math.sqrt(a + b) && Math.max(a, b) >= 10;

  // What the audience goes for, against how much of it the library holds
  let LIB = null; const DIM = { Movement: w => w.movements ? String(w.movements).split(/,\s*/) : [], Country: w => w.country || '', Kind: w => O.isLit(w) ? 'Writing' : w.medGroup || 'Other art', Mood: w => w.emotionShort || '', Era: w => w.eraBucket || '' };
  function library() { if (LIB || !O.W.length) return LIB; LIB = {}; for (const k in DIM) { LIB[k] = {}; O.W.forEach(w => [].concat(DIM[k](w)).filter(Boolean).forEach(x => { LIB[k][x] = (LIB[k][x] || 0) + 1; })); } return LIB; }
  function pulls(P, dim) {
    const L = library(); if (!L) return []; const c = {}; let tot = 0;
    P.forEach(v => { const here = {}; v.works.forEach(id => { const w = O.byId[id]; if (!w) return; [].concat(DIM[dim](w)).filter(Boolean).forEach(x => { (here[x] = here[x] || []).push(id); }); });
      const n = v.works.filter(id => O.byId[id]).length; if (!n) return; tot++; for (const x in here) { const e = c[x] = c[x] || { n: 0, w: 0, ids: {} }; e.n++; e.w += here[x].length / n; here[x].forEach(id => { e.ids[id] = (e.ids[id] || 0) + 1; }); } });
    return Object.entries(c).map(([x, e]) => ({ dim, x, n: e.n, got: e.w / tot, has: L[dim][x] / O.W.length, ids: Object.entries(e.ids).sort((a, b) => b[1] - a[1]).map(i => i[0]) })).map(e => (e.r = e.got / e.has, e)).sort((a, b) => b.got - a.got);
  }

  // ---------- what is worth knowing ----------
  let ACT = [];
  const act = (label, f) => { ACT.push(f); return `<button class="quiet" data-act="${ACT.length - 1}">${esc(label)}</button>`; };
  const letter = (subject, ids) => act('Start a letter', () => { O.deskLoad({ kind: 'theme', subject, ids }); location.hash = '#letters'; });
  function findings(P, B) {
    const out = [], say = (t, s, b) => out.push([t, s || '', b || '']);
    if (P.length < 100) say(`Too early to steer by. ${pl(P.length, 'visit')} so far.`, 'Around 100 visits the lists start to mean something. Until then, read them as stories about single people.');
    if (B.length && moved(P.length, B.length)) say(`Visits are ${P.length > B.length ? 'up' : 'down'}: ${num(P.length)}, from ${num(B.length)} in the ${days} days before.`, (() => { const a = Object.fromEntries(tally(P, v => v.ch)), b = Object.fromEntries(tally(B, v => v.ch)); const x = [...new Set([...Object.keys(a), ...Object.keys(b)])].map(k => [k, (a[k] || 0) - (b[k] || 0)]).sort((m, n) => Math.abs(n[1]) - Math.abs(m[1]))[0]; return x ? `Most of the change is ${x[0].toLowerCase()} (${x[1] > 0 ? '+' : ''}${x[1]}).` : ''; })());
    const Q = queries(P);
    Q.filter(q => q.v > 1 && (q.pl || !q.n)).slice(0, 2).forEach(q => say(`${pl(q.v, 'person', 'people')} searched “${q.q}” and it isn’t here.`, q.pl ? 'They saw the Not in The Open Artchive card.' : 'They got nothing. A round could fill it, if the work is free.'));
    Q.filter(q => q.v > 2 && q.n && !q.pl && !q.o).slice(0, 1).forEach(q => say(`${q.v} people searched “${q.q}”, saw ${num(q.n)} results and opened none.`, 'Search it yourself and see what comes first.', `<a class="btn quiet" href="index.html?q=${encodeURIComponent(q.q)}" target="_blank" rel="noopener">Try it</a>`));
    const hot = tally(P, v => v.works)[0]; if (hot && hot[1] >= 5 && O.byId[hot[0]]) say(`${O.byId[hot[0]].title} is the most opened work: ${hot[1]} visits.`, `${O.byId[hot[0]].artist}. ${pl(P.filter(v => v.land === hot[0]).length, 'visit')} landed on it directly.`);
    const seen = P.filter(v => v.works.length).length;
    ['Kind', 'Movement', 'Country', 'Mood'].map(d => pulls(P, d).filter(e => e.n >= 8 && e.r >= 2 && (e.got - e.has) > 2 * Math.sqrt(e.has * (1 - e.has) / Math.max(1, seen))).sort((a, b) => b.n * Math.log(b.r) - a.n * Math.log(a.r))[0]).filter(Boolean).slice(0, 2)
      .forEach(e => say(`${e.x} pulls more than its share: ${pct(e.got, 1)} of what people open, ${pct(e.has, 1)} of the library.`, `From ${e.n} visits.`, e.ids.length >= 6 && e.dim !== 'Kind' ? letter(e.x, e.ids.slice(0, 20)) : ''));
    const wl = P.filter(v => v.land); if (wl.length >= 20) { const g = wl.filter(v => v.beyond).length; say(`${pct(g, wl.length)} of people who land on a single work go on to something else.`, `${g} of ${wl.length} visits.`); }
    ['p', 'd'].forEach(d => { const a = P.filter(v => v.dev === d).map(v => (v.pf[0] || {}).lcp || 0).filter(Boolean), s = p75(a); if (a.length >= 20 && s > 4000) say(`The first picture is slow on ${d === 'p' ? 'phones' : 'computers'}: ${(s / 1000).toFixed(1)} seconds or more for one visit in four.`, 'Under 2.5 seconds is good.'); });
    const er = tally(P, v => v.ev.filter(e => e[1] === 'e').map(e => e[2])); if (er[0] && er[0][1] > 1) say(`Something broke on ${er[0][1]} visits.`, er[0][0] + '. Tell Claude and it can be traced.');
    return out;
  }
  const queries = P => { const m = {}; P.forEach(v => { const seen = {}; v.q.forEach(q => { const e = m[q.q] = m[q.q] || { q: q.q, v: 0, o: 0, n: 0, pl: 0 }; e.n = q.n; e.pl = q.pl; if (!seen[q.q]) { seen[q.q] = 1; e.v++; if (q.o) e.o++; } }); }); return Object.values(m).sort((a, b) => b.v - a.v || a.q.localeCompare(b.q)); };

  // ---------- drawing ----------
  const FK = { ch: ['', v => v.ch], host: ['', v => v.host], c: ['', v => v.c], dev: ['', v => v.dev], br: ['', v => v.br], lang: ['', v => v.lang], work: ['', v => v.works], land: ['landed on ', v => v.land || v.path], q: ['searched ', v => v.q.map(q => q.q)], tool: ['used ', v => v.tools], kept: ['kept ', v => [...v.saved, ...v.dl.map(e => e[2]), ...v.sh.map(e => e[3])]], filt: ['picked ', v => v.ev.filter(e => e[1] === 'f').map(e => e[3])] };
  const lbl = (k, x) => k === 'c' ? nm('region', x) : k === 'lang' ? nm('language', x) : k === 'dev' ? DEV[x] : k === 'tool' ? TOOL[x] || x : O.byId[x] ? O.byId[x].title : k === 'land' ? place(x) : x || 'No source given';
  function list(title, items, k, o = {}) {
    const mx = Math.max(1, ...items.map(i => i[1])), n = o.n || 8;
    return `<div><span class="cap"${o.tip ? ` title="${esc(o.tip)}"` : ''}>${esc(title)}</span><ul class="ls">${items.slice(0, n).map(([x, c, sub, right]) => { const w = O.byId[x];
      return `<li${k ? ` data-f="${esc(k)}" data-v="${esc(x)}" tabindex="0" title="Only these visits"` : ''}>${w ? (O.isLit(w) ? '<span class="lq">“</span>' : `<img loading="lazy" src="${esc(O.img(w))}" alt="">`) : ''}<span class="nm">${esc(k ? lbl(k, x) : x)}${sub || w ? `<small>${esc(sub || w.artist)}</small>` : ''}</span><span class="ct">${right != null ? esc(right) : num(c)}</span><b style="width:${100 * c / mx}%"></b></li>`; }).join('') || `<li class="none">${esc(o.none || 'Nothing yet')}</li>`}</ul></div>`; }
  function story(v) {
    const a = id => O.byId[id] ? `<a href="${esc(O.page(O.byId[id]))}" target="_blank" rel="noopener">${esc(O.byId[id].title)}</a>` : 'a work', b = [];
    b.push(v.land ? 'Landed on ' + a(v.land) : 'Started at ' + esc(place(v.path).replace(/^The /, 'the ').replace(/^A /, 'a ').replace(/^Questions/, 'the Questions')));
    v.q.slice(0, 5).forEach(q => b.push(`searched “${esc(q.q)}”${q.pl ? ' (not here)' : !q.n ? ' (nothing came up)' : q.o ? '' : ' and opened none of it'}`));
    const others = v.works.filter(w => w !== v.land); if (others.length) b.push('opened ' + others.slice(0, 3).map(a).join(', ') + (others.length > 3 ? ` and ${others.length - 3} more` : ''));
    if (v.saved.length) b.push('saved ' + v.saved.slice(0, 3).map(a).join(', ') + (v.saved.length > 3 ? ` and ${v.saved.length - 3} more` : ''));
    if (v.dl.length) b.push('downloaded ' + pl(v.dl.length, 'file')); if (v.tools.length) b.push('used ' + v.tools.map(t => TOOL[t] || t).join(', ')); if (v.sh.length) b.push('shared a link'); if (v.pr.length) b.push('opened Print'); if (v.ev.some(e => e[1] === 'n')) b.push('signed up for letters');
    const when = new Date(v.t * 1000).toLocaleString('en-US', { timeZone: 'America/Chicago', weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric' });
    return `<li><span class="cap">${esc(when)} · ${esc(v.c ? nm('region', v.c) : 'Somewhere')} · ${DEV[v.dev]} · ${esc(v.host || v.ch)}</span>${b.join(', ')}. ${v.act ? mins(v.act) + '.' : ''}</li>`; }

  function draw() {
    if (!el || $('s-numbers').hidden) return; ACT = [];
    const seg = `<div class="nh"><span class="seg">${[7, 30, 90, 365].map(d => `<button data-days="${d}" class="${d === days ? 'on' : ''}">${d === 365 ? 'Year' : d + ' days'}</button>`).join('')}</span><span>${F ? `<button class="chip" data-clear title="Show everyone again">Only: ${esc(FK[F[0]][0] + lbl(F[0], F[1]))} ×</button>` : ''}</span></div>`;
    const msg = { token: 'These open with the GoatCounter token. <a href="#settings">Add it in Settings</a>.', key: 'The token in Settings doesn’t open these numbers. <a href="#settings">Check it</a>.', down: 'The counter did not answer. <a href="#" data-re>Try again</a>.', wait: 'Reading…' }[state];
    if (msg) { el.innerHTML = seg + `<p class="nl2">${msg}</p>`; return; }
    const cut = back(days - 1), all = visits(ROWS), hit = v => !F || [].concat(FK[F[0]][1](v)).includes(F[1]);
    const now = all.filter(v => v.d >= cut && hit(v)), P = now.filter(v => v.k === 0), B = all.filter(v => v.d < cut && v.k === 0 && hit(v)), maybe = now.length - P.length;
    const by = k => BY.filter(b => b.d >= cut && b.k === k).reduce((a, b) => a + b.n, 0), E = k => v => v.ev.filter(e => e[1] === k), has = f => P.filter(f).length;
    const looked = has(v => v.works.length), kept = has(v => v.kept);
    let h = seg + `<p class="nl">${pl(P.length, 'visit')} from people in ${days === 365 ? 'the last year' : 'the last ' + days + ' days'}. ${looked ? `${num(looked)} opened a work${kept ? `, and ${num(kept)} kept or made something` : ''}.` : 'Nobody has opened a work yet.'}</p>
      <p class="nl2" title="A person touched the page: a finger, a mouse, a key. The rest opened it and did nothing, or came from a server farm.">${num(maybe)} more opened a page and never touched it, so they could be anyone. ${F ? '' : `${pl(by(2), 'robot visit')} and ${num(by(3))} of our own are left out.`} ${P.length ? `The middle visit lasts ${mins(med(P.map(v => v.act)))}.` : ''}${full ? ' Only the latest 40,000 pages are shown.' : ''}</p>`;
    const rd = EX.readout; if (rd && !F && Date.now() - Date.parse(rd.at) < 9 * 864e5) h += `<span class="cap">Saturday’s read</span><ul class="fi">${(rd.items || []).map(x => `<li><div>${esc(x)}</div></li>`).join('')}</ul><div style="height:48px"></div>`;
    const fi = findings(P, B); if (fi.length) h += `<span class="cap">Worth knowing</span><ul class="fi">${fi.map(f => `<li><div>${esc(f[0])}${f[1] ? `<small>${esc(f[1])}</small>` : ''}</div>${f[2]}</li>`).join('')}</ul>`;
    // day by day
    const D = []; for (let i = days - 1; i >= 0; i--) D.push([back(i), 0]); const ix = Object.fromEntries(D.map((d, i) => [d[0], i])); P.forEach(v => { if (ix[v.d] != null) D[ix[v.d]][1]++; });
    const G = days > 90 ? D.reduce((a, d, i) => { if (i % 7 === 0) a.push([d[0], 0]); a[a.length - 1][1] += d[1]; return a; }, []) : D, mx = Math.max(1, ...G.map(d => d[1])), nice = d => new Date(d + 'T12:00:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    h += `<h3>${days > 90 ? 'Week by week' : 'Day by day'}</h3><div class="days" role="img" aria-label="Visits, most in one: ${mx}">${G.map(d => `<div title="${esc(nice(d[0]))}: ${pl(d[1], 'visit')}"><i style="height:${d[1] ? Math.max(2, 100 * d[1] / mx) : 0}%"></i></div>`).join('')}</div><div class="ax"><span>${nice(G[0][0])}</span><span>most: ${mx}</span><span>${nice(G[G.length - 1][0])}</span></div>`;
    const step = (t, n, tip) => `<div title="${esc(tip)}"><span>${t}</span><i style="width:${P.length ? 100 * n / P.length : 0}%"></i><span>${num(n)} · ${pct(n, P.length)}</span></div>`;
    h += `<h3>How far they get</h3><div class="fu">${step('Came', P.length, 'Every visit by a person')}${step('Opened a work', looked, 'Including the one they landed on')}${step('Went on to something else', has(v => v.beyond), 'Another work, a search, or a tool')}${step('Opened five or more', has(v => v.works.length > 4), 'Really looking')}${step('Kept or made something', kept, 'Saved, downloaded, shared, printed or opened the Studio')}${step('Signed up for letters', has(v => E('n')(v).length), 'Sent the form on the welcome card')}</div>`;
    h += `<h3>Where they come from</h3><div class="ng">${list('Source', tally(P, v => v.ch), 'ch', { tip: 'No source given: typed in, a bookmark, an app that hides it' })}${list('Site or app', tally(P, v => v.host), 'host')}${list('Country', tally(P, v => v.c), 'c')}${list('Device', tally(P, v => v.dev), 'dev')}${list('Browser', tally(P, v => v.br), 'br', { n: 5 })}${list('Their language', tally(P, v => v.lang), 'lang', { n: 5 })}</div>`;
    const op = tally(P, v => v.works), long = (() => { const m = {}; P.forEach(v => E('o')(v).forEach(e => { if (+e[4] > 2) (m[e[2]] = m[e[2]] || []).push(+e[4]); })); return Object.entries(m).filter(x => x[1].length > 1).map(([k, a]) => [k, med(a), pl(a.length, 'look'), mins(med(a))]).sort((a, b) => b[1] - a[1]); })();
    const keepT = tally(P, FK.kept[1]).filter(x => O.byId[x[0]]);
    h += `<h3>What they look at</h3><div class="ng">${list('Landed on first', tally(P, v => v.land || v.path), 'land')}${list('Opened most', op, 'work')}${list('Saved, downloaded, shared', keepT, 'kept')}${list('Held them longest', long, 'work', { tip: 'Works opened at least twice, by the middle time they stayed open', none: 'Needs works opened more than once' })}${list('Left for the museum', tally(P, v => v.ev.filter(e => e[1] === 'x').map(e => e[2])), '', { tip: 'Links out of the site' })}${op.length > 5 ? `<div><span class="cap">Use it</span><p class="nl2" style="margin:14px 0 6px">The ones people opened most, set out as a letter.</p>${letter('What you opened', op.map(x => x[0]).filter(x => O.byId[x]).slice(0, 14))}</div>` : ''}</div>`;
    const Q = queries(P), pu = d => pulls(P, d).filter(e => e.n > 1).slice(0, 8).map(e => [e.x, e.got, `${pct(e.has, 1)} of the library`, pct(e.got, 1)]);
    h += `<h3>What they search for</h3><div class="ng">${list('Searches', Q.map(q => [q.q, q.v, q.pl ? 'Not here' : !q.n ? 'Nothing came up' : `${num(q.n)} results, ${q.o ? pct(q.o, q.v) + ' opened one' : 'none opened'}`]), 'q', { n: 14 })}${list('Came up short', Q.filter(q => q.pl || q.n < 6).map(q => [q.q, q.v, q.pl ? 'Not here' : pl(q.n, 'result')]), 'q', { n: 14, none: 'None' })}${list('Filters picked', tally(P, FK.filt[1]), 'filt', { n: 14 })}</div>`;
    h += `<h3>What pulls</h3><div class="ng">${['Kind', 'Movement', 'Country', 'Mood', 'Era'].map(d => list(d, pu(d), '', { tip: 'Share of what people open, against its share of the library', none: 'Needs a few more visits' })).join('')}</div>`;
    const hrs = Array(24).fill(0); P.forEach(v => { hrs[+new Date(v.t * 1000).toLocaleString('en-US', { timeZone: 'America/Chicago', hour: 'numeric', hourCycle: 'h23' })]++; }); const hm = Math.max(1, ...hrs), hh = i => (i % 12 || 12) + (i < 12 ? ' am' : ' pm');
    h += `<h3>What they use</h3><div class="ng">${list('Rooms and tools', tally(P, v => v.tools), 'tool')}${list('Buttons', [['Save', has(v => v.saved.length)], ['Download', has(v => v.dl.length)], ['Share', has(v => v.sh.length)], ['Print', has(v => v.pr.length)], ['Source record', has(v => v.src.length)]].filter(x => x[1]).sort((a, b) => b[1] - a[1]), '')}<div><span class="cap">Hour they arrive · Chicago</span><div class="days" style="height:90px">${hrs.map((n, i) => `<div title="${hh(i)}: ${pl(n, 'visit')}"><i style="height:${n ? Math.max(3, 100 * n / hm) : 0}%"></i></div>`).join('')}</div><div class="ax"><span>12 am</span><span>noon</span><span>11 pm</span></div></div></div>`;
    // is it working
    const sp = d => { const vs = P.filter(v => !d || v.dev === d), a = k => p75(vs.map(v => (v.pf[0] || {})[k] || 0)); return { n: vs.filter(v => (v.pf[0] || {}).lcp).length, lcp: a('lcp'), inp: a('inp'), cls: a('cls') / 1000 }; };
    const w = (x, g, b, t) => !x ? '<td class="wait">–</td>' : `<td class="${x <= g ? 'ok' : x > b ? 'bad' : ''}">${t} · ${x <= g ? 'good' : x > b ? 'slow' : 'so-so'}</td>`;
    h += `<h3>Is it working</h3><div class="nt"><table class="tbl"><tr><th>Three visits in four, or better</th><th title="Until the biggest thing on the screen has loaded">First picture</th><th title="From a tap to something changing">Answers a tap</th><th title="How much the page moves while it loads">Holds still</th><th>Visits</th></tr>${[['p', 'Phones'], ['t', 'Tablets'], ['d', 'Computers']].map(([d, t]) => { const s = sp(d); return `<tr><td>${t}</td>${w(s.lcp, 2500, 4000, (s.lcp / 1000).toFixed(1) + ' s')}${w(s.inp, 200, 500, Math.round(s.inp) + ' ms')}${s.n ? `<td class="${s.cls <= .1 ? 'ok' : s.cls > .25 ? 'bad' : ''}">${s.cls <= .1 ? 'good' : s.cls > .25 ? 'jumpy' : 'so-so'}</td>` : '<td class="wait">–</td>'}<td class="n">${s.n}</td></tr>`; }).join('')}</table>
      <div class="ng two" style="margin-top:44px">${list('Errors', tally(P, v => E('e')(v).map(e => e[2] + ' (' + e[3] + ')')), '', { none: 'None' })}${list('Pictures a museum didn’t send', tally(P, v => E('i')(v).map(e => e[2])), '', { tip: 'By visits. Our own copy usually steps in', none: 'None' })}</div>`;
    const R = EX.robots; if (R && !F) { const KIND = { 'AI Assistant': 'Fetching for someone who asked', 'AI Crawler': 'Reading to train or index', 'AI Search': 'AI search', 'Search Engine Crawler': 'Search', 'Search Engine Optimization': 'SEO tool', 'Page Preview': 'Link preview' }, rb = f => (R.names || []).filter(f).map(x => [x[0], x[2], KIND[x[1]] || x[1]]);
      h += `<h3>Robots</h3><p class="nl2" style="margin:6px 0 0">Cloudflare’s count, ${nice(R.from)} to ${nice(R.to)}. Google read ${num(R.google || 0)} different work pages.</p><div class="ng">${list('AI assistants, on request', rb(x => /^AI (Assistant|Search)$/.test(x[1])), '')}${list('Works they looked up', (R.ai || []).map(x => [bySlug(x[0]) || x[0], x[1]]), '', { tip: 'Pages an assistant opened because someone asked it something' }).replace(/<span class="nm">((?:VAULT|LIT)-\d+)/g, (m, id) => '<span class="nm">' + esc((O.byId[id] || { title: id }).title))}${list('Crawlers', rb(x => !/^AI (Assistant|Search)$/.test(x[1])), '')}</div>${(R.lost || []).length ? `<div class="ng" style="margin-top:44px">${list('Asked for, not found', R.lost, '')}</div>` : ''}`; }
    h += `<h3>Visit by visit</h3><ul class="st">${P.slice(0, more).map(story).join('') || '<li>None yet.</li>'}</ul>${P.length > more ? '<button class="quiet" data-more>More</button>' : ''}<div class="row" style="margin-top:44px"><button data-csv>Download as a spreadsheet</button><a class="btn" href="https://github.com/paulmartincurry/artchive/blob/main/tools/numbers/README.md" target="_blank" rel="noopener">How it counts</a></div>`;
    el.innerHTML = h; el._P = P;
  }
  function csv() {
    const q = x => '"' + String(x == null ? '' : x).replace(/"/g, '""').replace(/^([=+\-@])/, "'$1") + '"', t = id => O.byId[id] ? O.byId[id].title : id;
    const L = [['When (Chicago)', 'Country', 'Device', 'Browser', 'Source', 'Site', 'Landed on', 'Works opened', 'Saved', 'Searches', 'Downloads', 'Tools', 'Seconds']].concat((el._P || []).map(v => [new Date(v.t * 1000).toLocaleString('en-US', { timeZone: 'America/Chicago' }), v.c, DEV[v.dev], v.br, v.ch, v.host, v.land ? t(v.land) : v.path, v.works.map(t).join('; '), v.saved.map(t).join('; '), v.q.map(x => x.q).join('; '), v.dl.length, v.tools.join('; '), v.act]));
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + L.map(r => r.map(q).join(',')).join('\r\n')], { type: 'text/csv' })); a.download = 'open-artchive-visits-' + back(0) + '.csv'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }
  el.addEventListener('click', e => {
    const b = e.target.closest('[data-days],[data-clear],[data-f],[data-act],[data-more],[data-csv],[data-re]'); if (!b) return; const d = b.dataset;
    if (d.days) { days = +d.days; more = 12; load(); } else if ('clear' in d) { F = null; draw(); } else if (d.f) { F = [d.f, d.v]; more = 12; draw(); scrollTo(0, 0); }
    else if (d.act) ACT[+d.act](); else if ('more' in d) { more += 40; draw(); } else if ('csv' in d) csv(); else if ('re' in d) { e.preventDefault(); load(); } });
  el.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.dataset.f) e.target.click(); });
  let at = 0; const go = () => { if ($('s-numbers').hidden) return; if (Date.now() - at > 3e5 || state === 'token' || state === 'key') { at = Date.now(); load(); } else draw(); };
  document.addEventListener('off:section', e => { if (e.detail === 'numbers') go(); });
  document.addEventListener('off:works', () => { LIB = null; if (state === 'ok') draw(); }); document.addEventListener('off:detail', () => { slugs = null; if (state === 'ok') draw(); });
  go();
})();
