// The Open Artchive back office, the ops watch (20 Dec 2026): every limit, quota, bill and renewal the site
// depends on, in one table at the top of Health. The list is tools/ops/limits.json. The nightly GitHub Action
// measures what needs no key (ops.json on the health-log branch), the weekly ops watch measures R2, the keys and
// the scheduled tasks (desk/ops.json), and this page counts subscribers and visitors live with the keys kept in
// this browser. Nothing here is secret, and nothing here changes anything.
(function () {
  const O = window.OFF; if (!O) return;
  const $ = id => document.getElementById(id), esc = O.esc, C = window.ARTCHIVE || {};
  const RAW = 'https://raw.githubusercontent.com/paulmartincurry/artchive/';
  const j = u => fetch(u, { cache: 'no-store' }).then(r => r.ok ? r.json() : null).catch(() => null);
  const gcTok = () => { try { const v = localStorage.getItem('officeGcKey'); if (!v) return ''; try { return JSON.parse(v); } catch (e) { return v; } } catch (e) { return ''; } };
  const num = n => n >= 1e6 ? (n / 1e6).toFixed(n % 1e6 ? 1 : 0) + 'M' : n >= 10000 ? Math.round(n / 1000) + 'k' : n >= 100 ? Math.round(n).toLocaleString() : String(Math.round(n * 10) / 10);
  const grade = (used, row) => used == null ? 'unknown' : !row.limit ? 'ok' : used > row.limit ? 'over' : used >= row.limit * (row.warn || 0.8) ? 'warn' : 'ok';
  const daysAgo = at => Math.floor((Date.now() - new Date(at).getTime()) / 864e5);
  let L = null, res = {}, stale = [];

  function draw() {
    if (!L) return;
    const rows = L.rows.map(r => Object.assign({ row: r }, res[r.id] || { state: 'unknown', note: 'not measured yet' }));
    const rank = { over: 0, warn: 1, unknown: 2, ok: 3 };
    rows.sort((a, b) => rank[a.state] - rank[b.state]);
    const bad = rows.filter(r => r.state === 'over' || r.state === 'warn');
    const isDate = r => /days (notice|left)/.test(r.row.unit || '');
    const cell = r => {
      if (r.used == null || r.row.state) return '';
      if (isDate(r)) return r.used + ' days';
      return num(r.used) + (r.row.limit ? ' of ' + num(r.row.limit) : '') + ' ' + esc((r.row.unit || '').replace(/^(MB|GB)\b/, '$1'));
    };
    const mark = r => r.state === 'ok' ? '<td class="ok">OK</td>' : r.state === 'unknown' ? '<td class="wait">–</td>'
      : `<td class="${r.state === 'over' ? 'bad' : ''}" style="${r.state === 'warn' ? 'color:#c9a25a' : ''}">${r.state === 'over' ? (isDate(r) ? 'Due' : r.row.state ? 'Broken' : 'Over') : (r.used != null && r.row.limit && !isDate(r) ? Math.round(100 * r.used / r.row.limit) + '%' : 'Look')}</td>`;
    $('opsTable').innerHTML = '<tr><th>Limits and bills</th><th></th><th>Now</th><th>Bill</th><th>Notes</th></tr>' + rows.map(r =>
      `<tr title="${esc(r.row.note || '')}"><td>${r.row.src ? `<a href="${esc(r.row.src)}" target="_blank" rel="noopener">${esc(r.row.name)}</a>` : esc(r.row.name)}</td>${mark(r)}<td class="n">${cell(r)}</td><td class="n">${esc(r.row.bill || '')}</td><td class="n">${esc(r.note || '')}</td></tr>`).join('');
    $('opsNote').textContent = (stale.length ? stale.join(' ') + ' ' : '') + 'Warns at about 80%. Measured nightly; R2, keys and scheduled tasks weekly. Not watched: ' + (L.notWatched || []).map(s => s.replace(/ \(.*\)$/, '')).join('; ') + '.';
    const t = $('hOps'); if (t) t.innerHTML = bad.length ? `<a href="#health">${bad.length} limit${bad.length > 1 ? 's' : ''} need${bad.length > 1 ? '' : 's'} a look</a>: ${esc(bad.slice(0, 2).map(r => r.row.name.replace(/^[^:]+: /, '')).join(', '))}${bad.length > 2 ? '…' : ''}` : '';
  }

  async function live() {
    const by = {}; L.rows.forEach(r => by[r.id] = r);
    if (O.key && O.key()) fetch('https://api.buttondown.com/v1/subscribers?page_size=1', { headers: { Authorization: 'Token ' + O.key() } })
      .then(r => r.ok ? r.json() : Promise.reject()).then(d => { res.buttondown = { used: d.count, state: grade(d.count, by.buttondown), note: '' }; draw(); }).catch(() => {});
    if (gcTok() && C.goatcounter) {
      const end = new Date(), start = new Date(Date.now() - 30 * 864e5), iso = d => d.toISOString().slice(0, 10);
      fetch(`https://${C.goatcounter}.goatcounter.com/api/v0/stats/total?start=${iso(start)}T00:00:00Z&end=${iso(end)}T23:59:59Z`, { headers: { Authorization: 'Bearer ' + gcTok() } })
        .then(r => r.ok ? r.json() : Promise.reject()).then(d => {
          const pv = d.total || 0, peak = Math.max(0, ...(d.stats || []).map(s => s.daily || 0)) * 30, worst = Math.max(pv, peak);
          res.goatcounter = { used: pv, state: 'ok', note: 'last 30 days' };
          [['pages_bw', 'perVisitMB', 1000], ['vercel_bw', 'perVisitMB', 1000], ['vercel_req', 'perVisit', 1]].forEach(([id, k, div]) => {
            const est = worst * by[id][k] / div, rd = by[id].reading, age = rd ? daysAgo(rd.at) : null;
            res[id] = rd && age <= 30 ? { used: rd.used, state: grade(Math.max(rd.used, est), by[id]), note: 'read from the Usage page ' + (age < 1 ? 'today' : age + (age === 1 ? ' day ago' : ' days ago')) }
              : { used: Math.round(est * 10) / 10, state: grade(est, by[id]), note: 'estimate from visitors; misses bots and our own tools' + (rd ? '; last real reading ' + age + ' days ago' : '') }; });
          draw(); }).catch(() => {});
    }
  }

  async function load() {
    const [lim, night, week] = await Promise.all([j(RAW + 'main/tools/ops/limits.json'), j(RAW + 'health-log/ops.json'), j('desk/ops.json?h=' + Math.floor(Date.now() / 6e5))]);
    if (!lim) return; L = lim; res = {}; stale = [];
    (week && week.rows || []).forEach(r => res[r.id] = r);
    (night && night.rows || []).forEach(r => res[r.id] = r);
    if (!night) stale.push('The nightly check has not reported yet.'); else if (daysAgo(night.at) >= 2) stale.push('The nightly check last reported ' + daysAgo(night.at) + ' days ago.');
    if (week && daysAgo(week.at) >= 35) stale.push('The weekly ops watch last reported ' + daysAgo(week.at) + ' days ago.');
    draw(); live();
  }
  let at = 0; const go = () => { if (Date.now() - at > 6e5) { at = Date.now(); load(); } };
  document.addEventListener('off:section', e => { if (e.detail === 'health' || e.detail === 'today') go(); });
  go();
})();
