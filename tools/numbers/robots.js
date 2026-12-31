// The Robots part of the Numbers page (31 Dec 2026). Cloudflare counts every request, robots included, but keeps the
// detail for about eight days, so the Saturday desk runs this each week. There is no key for it: paste the whole of it
// into the Cloudflare connector's `execute` tool. It reads the last seven full days and writes one row, extra.robots,
// in the artchive-numbers database, with what our own counter used of its free plan (the ops watch reads that).
async () => {
  const ZONE = '55ab4195849a5d34ef81b3fb99fdc584', DB = 'a4311326-ae68-4f4e-9290-f6770a3be983';
  const day = n => new Date(Date.now() - n * 864e5).toISOString().slice(0, 10), days = [7, 6, 5, 4, 3, 2, 1].map(day);
  const gql = async q => { const r = await cloudflare.request({ method: 'POST', path: '/graphql', body: { query: q } }); if (r.errors) throw new Error(JSON.stringify(r.errors)); return r.data.viewer; };
  // one day per question: the free plan allows a day at a time
  const ask = async (dims, filter, limit) => { const m = {};
    for (const d of days) { const v = await gql(`{viewer{zones(filter:{zoneTag:"${ZONE}"}){g:httpRequestsAdaptiveGroups(limit:${limit},orderBy:[count_DESC],filter:{date:"${d}",requestSource:"eyeball"${filter}}){count ${dims ? `dimensions{${dims}}` : ''}}}}}`);
      for (const x of v.zones[0].g) { const k = dims ? dims.split(' ').map(n => x.dimensions[n]).join('\t') : 'all'; m[k] = (m[k] || 0) + x.count; } }
    return Object.entries(m).sort((a, b) => b[1] - a[1]); };
  const NAMES = [[/ChatGPT-User/i, 'ChatGPT, for a person'], [/OAI-SearchBot/i, 'ChatGPT search'], [/GPTBot/i, 'OpenAI'], [/Claude-User/i, 'Claude, for a person'], [/Claude|anthropic/i, 'Claude'], [/Perplexity-User/i, 'Perplexity, for a person'], [/Perplexity/i, 'Perplexity'],
    [/DuckAssist/i, 'DuckDuckGo answers'], [/DuckDuck/i, 'DuckDuckGo'], [/ExaUser|Exa-User/i, 'Exa, for a person'], [/\bexa/i, 'Exa'], [/meta-external|meta-webindexer/i, 'Meta'], [/facebookexternalhit/i, 'Facebook previews'], [/Amazonbot|Amzn/i, 'Amazon'], [/AdsBot-Google/i, 'Google ads check'], [/Googlebot/i, 'Google'],
    [/Google/i, 'Google, other'], [/bingbot/i, 'Bing'], [/Applebot/i, 'Apple'], [/Baidu/i, 'Baidu'], [/Yandex/i, 'Yandex'], [/Pinterest/i, 'Pinterest'], [/archive\.org/i, 'Internet Archive']];
  const name = ua => { const n = NAMES.find(x => x[0].test(ua)); if (n) return n[1]; const m = /([A-Z][\w-]*(?:bot|spider|crawler|search)[\w-]*)/i.exec(ua); return m ? m[1] : 'Unnamed'; };
  const [bots, asked, google, lost, all] = await Promise.all([ask('verifiedBotCategory userAgent', ',verifiedBotCategory_neq:""', 500), ask('clientRequestPath', ',verifiedBotCategory:"AI Assistant",clientRequestPath_like:"/w/%"', 500),
    ask('clientRequestPath', ',userAgent_like:"%Googlebot/%",clientRequestPath_like:"/w/%"', 1000), ask('clientRequestPath', ',edgeResponseStatus:404,clientRequestPath_like:"/w/%.html"', 100), ask('', '', 1)]);
  const names = {}; for (const [k, n] of bots) { const [cat, ua] = k.split('\t'), id = name(ua) + '\t' + cat; names[id] = (names[id] || 0) + n; }
  const slug = p => decodeURIComponent(p).replace(/^\/w\//, '').replace(/\.html$/, '');
  const u = (await gql(`{viewer{accounts(filter:{accountTag:"${accountId}"}){w:workersInvocationsAdaptive(limit:20,filter:{scriptName:"artchive-numbers",date_geq:"${days[0]}"}){sum{requests} dimensions{date}} d:d1AnalyticsAdaptiveGroups(limit:20,filter:{databaseId:"${DB}",date_geq:"${days[0]}"}){sum{rowsRead rowsWritten} dimensions{date}}}}}`)).accounts[0];
  const top = (a, f) => Math.max(0, ...a.map(x => x.sum[f])), size = (await cloudflare.request({ method: 'GET', path: `/accounts/${accountId}/d1/database/${DB}` })).result.file_size;
  const out = { at: new Date().toISOString(), from: days[0], to: days[6], total: all.length ? all[0][1] : 0, names: Object.entries(names).map(([k, n]) => [...k.split('\t'), n]).sort((a, b) => b[2] - a[2]).slice(0, 40),
    ai: asked.map(([p, n]) => [slug(p), n]).slice(0, 40), google: google.length, lost: lost.filter(x => /^\/w\/[a-z0-9-]+\.html$/.test(x[0])).slice(0, 25), used: { requests: top(u.w, 'requests'), read: top(u.d, 'rowsRead'), written: top(u.d, 'rowsWritten'), mb: Math.round(size / 1e4) / 100 } };
  await cloudflare.request({ method: 'POST', path: `/accounts/${accountId}/d1/database/${DB}/query`, body: { sql: "INSERT OR REPLACE INTO extra(k,v) VALUES('robots',?)", params: [JSON.stringify(out)] } });
  return { total: out.total, names: out.names.slice(0, 12), ai: out.ai.slice(0, 5), google: out.google, lost: out.lost, used: out.used };
}
