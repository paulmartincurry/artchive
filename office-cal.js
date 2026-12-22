// The Calendar (Paul, 19 Dec 2026: "sit and load up a calendar, then monitor and do it again later").
// One month at a time. On each day: letters scheduled or sent (read from Buttondown, so a letter scheduled in Letters
// marks itself), letters still to schedule (the desk's month prep in desk/month-YYYY-MM.json, plus anything planned
// here by hand), and the day's special dates from desk/dates-YYYY.json (holidays worldwide, national days, the fun
// ones, maker anniversaries; tools/desk/dates.py), each with the letter it suggests. A click on one starts that
// letter in Letters, filled, with the day set for Schedule. The end of each week row says how many of the week's two
// letters are in, and holds a Posts mark. Hand plans and Posts marks are kept in this browser and in the Buttondown
// newsletter's metadata (officeCal), where the Saturday desk reads them: it leaves alone whatever is already done.
(function () {
  const O = window.OFF; if (!O) return;
  const $ = id => document.getElementById(id), esc = O.esc, store = O.store;
  const API = 'https://api.buttondown.com/v1/';
  const pad = n => String(n).padStart(2, '0'), iso = d => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  const day = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const weekOf = s => { const d = day(s); d.setDate(d.getDate() - d.getDay()); return iso(d); };      // weeks run Sunday to Saturday
  const norm = t => O.norm(t).replace(/[^a-z0-9]+/g, ' ').trim();
  const KIND = { colour: 'Color', theme: 'Theme', nation: 'Nation', year: 'Year' }, PER_WEEK = 2, AT = 'T09:00';
  const MN = 'January February March April May June July August September October November December'.split(' ');
  const today = () => iso(new Date());
  let view = new Date(); view = new Date(view.getFullYear(), view.getMonth(), 1);
  let sel = today(), MAIL = null, mailErr = '', NEWS = null, DRAFTS = [];
  const DATES = {}, MONTH = {};
  let CAL = store.get('officeCal', null) || { v: 1, at: 0, plans: {}, posts: {} };

  // ---- what is where ----
  const get = (u) => fetch(u + (u.includes('?') ? '&' : '?') + 't=' + Math.floor(Date.now() / 6e5)).then(r => r.ok ? r.json() : null).catch(() => null);
  function need() {
    const jobs = [], ys = new Set([view.getFullYear()]), ms = [];
    for (let i = -1; i <= 1; i++) { const d = new Date(view.getFullYear(), view.getMonth() + i, 1); ys.add(d.getFullYear()); ms.push(d.getFullYear() + '-' + pad(d.getMonth() + 1)); }
    ys.forEach(y => { if (!(y in DATES)) { DATES[y] = {}; jobs.push(get('desk/dates-' + y + '.json').then(j => { DATES[y] = (j && j.days) || {}; })); } });
    if (O.social) O.social.need(ms, jobs, get);
    ms.forEach(m => { if (!(m in MONTH)) { MONTH[m] = []; jobs.push(get('desk/month-' + m + '.json').then(j => { MONTH[m] = (j && j.letters) || []; })); } });
    if (jobs.length) Promise.all(jobs).then(draw);
  }
  const bd = (path, method, body) => fetch(API + path, { method: method || 'GET', headers: { Authorization: 'Token ' + O.key(), 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined })
    .then(r => r.ok ? r.json() : Promise.reject('Buttondown answered ' + r.status), () => Promise.reject('Buttondown did not answer'));
  function loadMail() {
    if (!O.key()) { MAIL = null; mailErr = 'key'; draw(); return; }
    Promise.all(['scheduled', 'sent', 'draft'].map(st => bd('emails?status=' + st + '&page_size=100&ordering=-publish_date')))
      .then(([a, b, c]) => { mailErr = ''; MAIL = (a.results || []).concat(b.results || []).filter(e => e.publish_date).map(e => ({ id: e.id, subject: e.subject || '',
        at: new Date(e.publish_date), date: iso(new Date(e.publish_date)), sent: e.status !== 'scheduled', kind: (e.metadata || {}).office_kind || '', q: (e.metadata || {}).office_subject || '' }));
        // drafts saved from Letters carry the day they are meant for (20 Dec 2026): shown on that day, not counted as in
        DRAFTS = (c.results || []).filter(e => /^\d{4}-\d\d-\d\d/.test((e.metadata || {}).office_when || '')).map(e => ({ id: e.id, subject: e.subject || '', raw: e,
          date: e.metadata.office_when.slice(0, 10), kind: e.metadata.office_kind || '', q: e.metadata.office_subject || '' })); draw(); },
        e => { mailErr = String(e); draw(); });
    // hand plans and Posts marks travel with the newsletter, so another browser and the Saturday desk see them
    bd('newsletters').then(j => { NEWS = (j.results || [])[0] || null; const r = NEWS && NEWS.metadata && NEWS.metadata.officeCal;
      if (r && (r.at || 0) > (CAL.at || 0)) { CAL = r; CAL.social = CAL.social || {}; CAL.plans = CAL.plans || {}; CAL.posts = CAL.posts || {}; store.set('officeCal', CAL); draw(); }
      else if ((CAL.at || 0) > ((r && r.at) || 0)) push(); if (O.social) O.social.sync(); }).catch(() => {});
  }
  let pt = 0;
  function push() { clearTimeout(pt); pt = setTimeout(() => { if (!NEWS || !O.key()) return;
    bd('newsletters/' + NEWS.id, 'PATCH', { metadata: Object.assign({}, NEWS.metadata || {}, { officeCal: CAL }) }).then(j => { NEWS = j; }).catch(() => {}); }, 900); }
  function keep() { CAL.at = Date.now(); store.set('officeCal', CAL); push(); draw(); }
  // letters known for a day: Buttondown's, plus ones scheduled from this browser that Buttondown has not shown yet
  function mailOn(d) {
    const m = (MAIL || []).filter(e => e.date === d);
    if (!MAIL) store.get('officeLog', []).forEach(l => { if (l.when && (l.via === 'scheduled' || l.via === 'sent') && iso(new Date(l.when)) === d)
      m.push({ subject: l.subject, at: new Date(l.when), date: d, sent: new Date(l.when) < Date.now(), kind: l.kind, q: '' }); });
    return m.sort((a, b) => a.at - b.at);
  }
  const mailInWeek = w => { const out = []; for (let i = 0; i < 7; i++) { const d = day(w); d.setDate(d.getDate() + i); out.push(...mailOn(iso(d))); } return out; };
  const label = s => s.kind === 'note' ? s.q : KIND[s.kind] + (s.kind === 'colour' ? ': ' + (s.name || s.q || s.hex || '') : s.kind === 'year' && s.span ? ': ' + (s.span[0] === s.span[1] ? s.span[0] : s.span.join('–')) : ': ' + (s.subject || s.q || ''));
  const subj = s => norm(s.kind === 'colour' ? (s.name || s.q || '') : s.kind === 'year' && s.span ? String(s.span[0]) : (s.subject || s.q || ''));
  // a slot is done when a letter with its subject is scheduled or sent that week
  function done(s, d) { const k = subj(s); if (!k) return false;
    return mailInWeek(weekOf(d)).some(e => norm(e.q) === k || (' ' + norm(e.subject) + ' ').includes(' ' + k + ' ')); }
  const draftsOn = d => DRAFTS.filter(e => e.date === d);
  // a slot with a draft for it that week shows the draft instead of Build it
  const drafted = (s, d) => { const k = subj(s); return !!k && DRAFTS.some(e => weekOf(e.date) === weekOf(d) && (norm(e.q) === k || (' ' + norm(e.subject) + ' ').includes(' ' + k + ' '))); };
  function slotsOn(d) {
    const out = [].concat(...Object.values(MONTH)).filter(s => s.date === d).map(s => Object.assign({ src: 'desk' }, s));   // a month's file can start in the last days of the one before
    (CAL.plans[d] || []).forEach((s, i) => out.push(Object.assign({ src: 'hand', i }, s)));
    return out.map(s => Object.assign(s, { done: s.kind !== 'note' && done(s, d), drafted: s.kind !== 'note' && drafted(s, d) }));
  }
  const specials = d => (DATES[+d.slice(0, 4)] || {})[d] || [];

  // ---- draw ----
  function draw() {
    const el = $('cal'); if (!el || $('s-calendar').hidden) return;
    const y = view.getFullYear(), m = view.getMonth(), first = new Date(y, m, 1), start = new Date(y, m, 1 - first.getDay()), t = today();
    let rows = '', open = [];
    for (let w = 0; w < 6; w++) {
      const ws = new Date(start); ws.setDate(start.getDate() + w * 7); if (w && ws.getMonth() !== m) break;
      let cells = ''; const wk = iso(ws), n = mailInWeek(wk).length;
      for (let i = 0; i < 7; i++) { const d = new Date(ws); d.setDate(ws.getDate() + i); const s = iso(d), mail = mailOn(s), sl = slotsOn(s), sp = specials(s);
        sl.forEach(x => { if (!x.done && x.kind !== 'note' && s >= t) open.push([s, x]); });
        cells += `<div class="cd${d.getMonth() !== m ? ' out' : ''}${s === t ? ' now' : ''}${s === sel ? ' sel' : ''}${s < t ? ' past' : ''}" data-d="${s}" tabindex="0"><b>${d.getDate()}</b>`
          + mail.map(e => `<i class="ok${e.sent ? ' sent' : ''}" title="${e.sent ? 'Sent' : 'Scheduled'} · ${esc(e.at.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }))}">${esc(e.subject)}</i>`).join('')
          + draftsOn(s).map(e => `<i class="dr" title="Draft, not scheduled yet">${esc(e.subject)}</i>`).join('')
          + sl.filter(x => !x.done && !x.drafted).map(x => `<i class="${x.kind === 'note' ? 'nt' : 'todo'}" title="${esc(x.why || (x.kind === 'note' ? '' : 'To schedule'))}">${esc(label(x))}</i>`).join('')
          + (O.social ? O.social.cell(s) : '')
          + sp.slice(0, 2).map(x => `<span class="sp c-${esc(x.c)}" title="${esc(x.why || '')}">${esc(x.t)}</span>`).join('') + (sp.length > 2 ? `<span class="sp">+${sp.length - 2}</span>` : '') + '</div>'; }
      const past = iso(new Date(ws.getFullYear(), ws.getMonth(), ws.getDate() + 6)) < t;
      rows += cells + `<div class="cw${past ? ' past' : ''}"><span class="${n >= PER_WEEK ? 'full' : ''}" title="Letters scheduled or sent this week, of ${PER_WEEK}">${n} of ${PER_WEEK}</span>`
        + `<button class="quiet${CAL.posts[wk] ? ' on' : ''}" data-pw="${wk}" title="Mark this week's posts as loaded. The Saturday desk then leaves them alone.">${O.social && O.social.week(wk) || 'Posts'}${CAL.posts[wk] ? ' ✓' : ''}</button></div>`;
    }
    open.sort((a, b) => a[0] < b[0] ? -1 : 1);
    const nx = open[0], fmt = s => day(s).toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });
    const sum = mailErr === 'key' ? '<a href="#settings">Add the Buttondown key</a> to see what is scheduled.' : mailErr ? esc(mailErr) + '.' : MAIL == null ? 'Reading Buttondown…'
      : open.length ? `${open.length} to schedule. Next: <a href="#" data-go="${nx[0]}">${esc(fmt(nx[0]))}, ${esc(label(nx[1]))}</a>` : 'Nothing waiting this month.';
    el.innerHTML = `<div class="row bar ch"><div class="row" style="margin:0"><button class="quiet" data-mv="-1" aria-label="Previous month">‹</button><h3>${MN[m]} ${y}</h3><button class="quiet" data-mv="1" aria-label="Next month">›</button><button class="quiet" data-mv="0">Today</button></div><p class="msg" style="margin:0">${sum}</p></div>`
      + `<div class="cgw"><div class="cg">${['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', ''].map(d => `<div class="cap chd">${d}</div>`).join('')}${rows}</div></div><div id="calDay"></div><div id="calPost"></div>`;
    drawDay(); if (O.social) O.social.draw();
  }
  function drawDay() {
    const el = $('calDay'); if (!el) return; const d = sel, mail = mailOn(d), sl = slotsOn(d), sp = specials(d), past = d < today();
    const head = day(d).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' });
    const li = [];
    mail.forEach(e => li.push(`<li><span class="cap">${e.sent ? 'Sent' : 'Scheduled'} · ${esc(e.at.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }))}</span><div>${esc(e.subject)}</div>${e.id ? O.link('https://buttondown.com/emails/' + e.id, 'Buttondown') : ''}</li>`));
    draftsOn(d).forEach((e, i) => li.push(`<li><span class="cap">Draft</span><div>${esc(e.subject)}<small>Saved, not scheduled yet.</small></div><button data-od="${i}" title="Open it in Letters to finish, test or schedule">Open</button>${O.link('https://buttondown.com/emails/' + e.id, 'Buttondown')}</li>`));
    sl.forEach((x, i) => { if (x.drafted && !x.done) return; li.push(`<li${x.done ? ' class="dn"' : ''}><span class="cap">${x.kind === 'note' ? 'Note' : x.done ? 'Done' : 'To schedule'}</span><div>${esc(label(x))}${x.why ? `<small>${esc(x.why)}</small>` : ''}</div>`
      + (x.kind !== 'note' && !x.done && !past ? `<button data-sl="${i}" title="Opens Letters with this one filled and the day set">Build it</button>` : '') + (x.src === 'hand' ? `<button class="quiet" data-rm="${x.i}">Remove</button>` : '') + '</li>'); });
    sp.forEach((x, i) => li.push(`<li><span class="cap">${esc({ holiday: 'Holiday', nation: 'National day', fun: 'Day', month: 'All month', maker: 'Maker', pd: 'Public domain' }[x.c] || x.c)}</span><div>${esc(x.t)}${x.why || x.n ? `<small>${esc(x.why || '')}${x.n ? (x.why ? ' ' : '') + x.n.toLocaleString() + ' works.' : ''}</small>` : ''}</div>`
      + (x.kind && !past ? `<button class="quiet" data-sp="${i}" title="${esc(KIND[x.kind] + ': ' + x.q)}. Opens Letters with it filled and this day set.">Start a letter</button><button class="quiet" data-pl="${i}" title="Put it on the calendar to build later">Plan it</button>` : '') + '</li>'));
    if (O.social) li.unshift(...O.social.day(d));
    el.innerHTML = `<h3>${esc(head)}</h3><ul class="cl">${li.join('') || '<li class="none"><div>Nothing on this day.</div></li>'}</ul>`
      + (past ? '' : `<div class="row cp"><div class="seg" id="cpK">${['colour', 'theme', 'nation', 'year', 'note'].map((k, i) => `<button data-k="${k}"${i === 1 ? ' class="on"' : ''}>${k === 'note' ? 'Note' : KIND[k]}</button>`).join('')}</div><input id="cpQ" placeholder="Plan a letter here: its subject" aria-label="Subject"><button id="cpGo">Plan it</button><button class="quiet" id="soNew" title="Make a post for this day from scratch">New post</button></div>`);
  }
  const startFrom = (x, fill) => { const L = { kind: x.kind, why: x.why || x.t || '', when: sel + AT, fill, ids: x.ids, intro: x.intro, notes: x.notes };
    if (x.kind === 'colour') { L.name = x.name || x.q || ''; L.hex = x.hex; L.fill = fill && !!x.hex; }
    else if (x.kind === 'year') { const yr = x.span || (/^-?\d{1,4}$/.test(String(x.q || x.subject)) ? [+(x.q || x.subject), +(x.q || x.subject)] : null); L.span = yr; L.fill = fill && !!yr; }
    else L.subject = x.subject || x.q || '';
    O.deskLoad(L); };
  document.addEventListener('click', e => { const el = $('cal'); if (!el || !el.contains(e.target)) return;
    const mv = e.target.closest('[data-mv]'), cd = e.target.closest('.cd'), pw = e.target.closest('[data-pw]'), go = e.target.closest('[data-go]');
    if (mv) { const k = +mv.dataset.mv; view = k ? new Date(view.getFullYear(), view.getMonth() + k, 1) : new Date(new Date().getFullYear(), new Date().getMonth(), 1); sel = k ? (iso(view).slice(0, 7) === today().slice(0, 7) ? today() : iso(view)) : today(); need(); draw(); return; }
    if (go) { e.preventDefault(); sel = go.dataset.go; draw(); $('calDay').scrollIntoView({ block: 'nearest', behavior: 'smooth' }); return; }
    if (pw) { const k = pw.dataset.pw; if (CAL.posts[k]) delete CAL.posts[k]; else CAL.posts[k] = 1; keep(); return; }
    if (cd) { sel = cd.dataset.d; el.querySelectorAll('.cd').forEach(c => c.classList.toggle('sel', c === cd)); drawDay(); return; }
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.k) { b.parentNode.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b)); $('cpQ').placeholder = b.dataset.k === 'note' ? 'A note for this day' : 'Plan a letter here: its subject'; $('cpQ').focus(); return; }
    if (b.dataset.od != null) { const e = draftsOn(sel)[+b.dataset.od]; if (e && !O.openDraft(e.raw)) window.open('https://buttondown.com/emails/' + e.id, '_blank'); return; }
    if (b.dataset.sl != null) return startFrom(slotsOn(sel)[+b.dataset.sl], true);
    if (b.dataset.sp != null) return startFrom(specials(sel)[+b.dataset.sp], true);
    if (b.dataset.pl != null) { const x = specials(sel)[+b.dataset.pl]; (CAL.plans[sel] = CAL.plans[sel] || []).push({ kind: x.kind, q: x.q, why: x.t }); return keep(); }
    if (b.dataset.rm != null) { CAL.plans[sel].splice(+b.dataset.rm, 1); if (!CAL.plans[sel].length) delete CAL.plans[sel]; return keep(); }
    if (b.id === 'cpGo') plan();
  });
  function plan() { const q = $('cpQ').value.trim(), k = ($('cpK').querySelector('.on') || {}).dataset.k; if (!q || !k) { $('cpQ').focus(); return; }
    (CAL.plans[sel] = CAL.plans[sel] || []).push({ kind: k, q }); keep(); }
  document.addEventListener('keydown', e => { if (e.key !== 'Enter') return; if (e.target.id === 'cpQ') plan(); else if (e.target.classList && e.target.classList.contains('cd')) e.target.click(); });
  document.addEventListener('off:section', e => { if (e.detail === 'calendar') { need(); loadMail(); draw(); } });
  document.addEventListener('off:log', () => { if (!$('s-calendar').hidden) setTimeout(loadMail, 1500); });
  O.cal = { get state() { return CAL; }, reload: loadMail, keep, draw, weekOf, letters: () => [].concat(...Object.values(MONTH)), specials, get months() { return Object.keys(MONTH); }, get sel() { return sel; }, get synced() { return !!NEWS || !O.key(); },
    go(d) { sel = d; if (d.slice(0, 7) !== iso(view).slice(0, 7)) view = new Date(+d.slice(0, 4), +d.slice(5, 7) - 1, 1); need(); draw(); } };
  if (!$('s-calendar').hidden) { need(); loadMail(); draw(); }
})();
