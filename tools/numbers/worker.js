// The Open Artchive's own visit counter (31 Dec 2026; Paul: "as much analytics as we can build natively, for free").
// A Cloudflare Worker on openartchive.com/_n/*, with a D1 database. How it all fits: tools/numbers/README.md.
//   POST /_n/c        one page's story so far, sent by numbers.js. Sent again as it grows; the same id replaces itself.
//   GET  /_n/rows     the stored visits for a span of days, for the back office (needs the key)
//   GET  /_n/extra    what tools/numbers/robots.js and the Saturday desk left here (needs the key)
//   POST /_n/extra    save one of those (needs the key)
// Never stored: the IP address, the full browser string, anything that lasts past midnight. `who` is a hash of the
// address, browser and a random salt that is thrown away the next day, so one day's visits can be joined and two days' never.
const DAYS_KEPT = 395;
const DAY = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' });
const chi = t => DAY.format(t);

// Server farms: a "visitor" on one of these is a program. Relays people really browse through (iCloud Private Relay on
// Cloudflare, Akamai and Fastly) are left out on purpose.
const FARM = /amazon|aws|google(?! fiber)|microsoft|azure|digitalocean|digital ocean|hetzner|ovh|linode|vultr|choopa|constant company|oracle|alibaba|aliyun|tencent|huawei cloud|contabo|leaseweb|scaleway|online s\.?a\.?s|hostinger|ionos|godaddy|colocrossing|colocation|hosting|datacenter|data center|data centre|dedicated|server|m247|datacamp|psychz|quadranet|zenlayer|ucloud|bytedance|byteplus|anthropic|openai|facebook|meta platforms/i;
const BOT = /bot\b|bot\/|crawl|spider|slurp|headless|phantom|puppeteer|playwright|selenium|lighthouse|pagespeed|python|curl|wget|okhttp|go-http|java\/|preview|scrap|monitor|externalagent|facebookexternalhit|chatgpt|gptbot|claude|perplexity|bytespider/i;

const s = (v, n) => typeof v === 'string' ? v.replace(/[\u0000-\u001f\u007f]/g, ' ').slice(0, n) : '';
const n = (v, hi) => Number.isFinite(+v) ? Math.max(0, Math.min(hi, Math.round(+v))) : 0;
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const sha = async t => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)));

export function agent(ua) {
  const br = /Instagram/.test(ua) ? 'Instagram app' : /musical_ly|TikTok|BytedanceWebview/i.test(ua) ? 'TikTok app' : /Pinterest/.test(ua) ? 'Pinterest app'
    : /FBAN|FBAV/.test(ua) ? 'Facebook app' : /Edg/.test(ua) ? 'Edge' : /OPR\/|Opera/.test(ua) ? 'Opera' : /SamsungBrowser/.test(ua) ? 'Samsung'
    : /Firefox|FxiOS/.test(ua) ? 'Firefox' : /Chrome|CriOS/.test(ua) ? 'Chrome' : /Safari/.test(ua) ? 'Safari' : 'Other';
  const os = /iPhone|iPad|iPod/.test(ua) ? 'iOS' : /Android/.test(ua) ? 'Android' : /Mac OS X/.test(ua) ? 'Mac' : /Windows/.test(ua) ? 'Windows' : /CrOS/.test(ua) ? 'ChromeOS' : /Linux/.test(ua) ? 'Linux' : 'Other';
  return [br, os];
}
// 0 a person, 1 can't tell (the page opened and nobody touched it), 2 a robot, 3 ours (a browser that has opened the back office)
export function kind(b, ua, org) {
  if (b.mine) return 3;
  if (b.wd || !ua || BOT.test(ua) || FARM.test(org || '')) return 2;
  return b.h ? 0 : 1;
}
// Words typed in the search box are kept, but never an address or a long number someone pasted by mistake.
const words = q => /@|\d{6,}/.test(q) ? '(left out)' : q;
export function clean(b) {
  const ev = (Array.isArray(b.ev) ? b.ev : []).slice(0, 150).filter(e => Array.isArray(e) && typeof e[1] === 'string').map(e => {
    const k = s(e[1], 3), out = [n(e[0], 86400), k];
    for (const v of e.slice(2, 6)) out.push(typeof v === 'number' ? n(v, 1e6) : s(v == null ? '' : String(v), 160));
    if (k === 's') out[2] = words(out[2]);
    return out;
  });
  const p = {}; for (const k of ['lcp', 'cls', 'inp', 'ttfb', 'load']) if (b.pf && Number.isFinite(+b.pf[k])) p[k] = n(b.pf[k], 120000);
  return { ev, p };
}

let SALT = {}; const seen = new Map();
async function salt(env, d) {
  if (SALT[d]) return SALT[d];
  await env.DB.prepare('INSERT OR IGNORE INTO salt(d,s) VALUES(?,?)').bind(d, hex(crypto.getRandomValues(new Uint8Array(16)))).run();
  const r = await env.DB.prepare('SELECT s FROM salt WHERE d=?').bind(d).first();
  SALT = { [d]: r.s }; seen.clear(); return r.s;
}
const NO = { 'cache-control': 'no-store', 'x-robots-tag': 'noindex' };
const out = (t, c = 200, type = 'application/json') => new Response(c === 204 ? null : t, { status: c, headers: { ...NO, 'content-type': type } });

async function collect(req, env) {
  if (req.headers.get('sec-fetch-site') && req.headers.get('sec-fetch-site') !== 'same-origin') return out('', 204);
  const raw = await req.text(); if (raw.length > 12000) return out('', 413);
  let b; try { b = JSON.parse(raw); } catch (e) { return out('', 400); }
  const now = Date.now(), t = n(b.t, now + 6e4);
  if (!/^[a-z0-9]{10,16}$/.test(b.id || '') || Math.abs(now - t) > 26 * 36e5) return out('', 400);
  const cf = req.cf || {}, ua = req.headers.get('user-agent') || '', ip = req.headers.get('cf-connecting-ip') || '';
  const d = chi(t), today = chi(now), net = ip.includes(':') ? ip.split(':').slice(0, 4).join(':') : ip;
  const who = (await sha((await salt(env, today)) + net + ua)).slice(0, 10);
  const c = (seen.get(who) || 0) + 1; seen.set(who, c); if (c > 600) return out('', 204);      // one browser can't fill the day
  const [br, os] = agent(ua), { ev, p } = clean(b), k = kind(b, ua, cf.asOrganization);
  await env.DB.prepare(`INSERT INTO v(d,id,t,who,k,c,dev,br,os,lang,ref,tag,path,act,dep,ev,pf) VALUES(?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17)
    ON CONFLICT(d,id) DO UPDATE SET k=?5, act=?14, dep=?15, ev=?16, pf=?17 WHERE excluded.act >= act`)
    .bind(d, b.id, Math.floor(t / 1000), who, k, s(cf.country || '', 2), /^[dpt]$/.test(b.dev) ? b.dev : 'd', br, os, s(b.lang, 3), s(b.ref, 80), s(b.tag, 40), s(b.path, 160),
      n(b.act, 86400), n(b.dep, 9999), JSON.stringify(ev), JSON.stringify(p)).run();
  return out('', 204);
}

async function rows(url, env) {
  const f = url.searchParams.get('from') || '', t = url.searchParams.get('to') || '', off = n(url.searchParams.get('off'), 1e7), all = url.searchParams.get('all') === '1';
  if (!/^\d{4}-\d\d-\d\d$/.test(f) || !/^\d{4}-\d\d-\d\d$/.test(t)) return out('{}', 400);
  // D1 writes the JSON itself, so a big answer costs this Worker almost nothing. Robots come as counts unless asked for.
  const q = `SELECT group_concat(j, ',') AS x, count(*) AS n FROM (SELECT json_array(d,id,t,who,k,c,dev,br,os,lang,ref,tag,path,act,dep,json(ev),json(pf)) AS j FROM v WHERE d>=? AND d<=? ${all ? '' : 'AND k<2'} ORDER BY d DESC, id LIMIT 1000 OFFSET ?)`;
  const r = await env.DB.prepare(q).bind(f, t, off).first();
  const by = off ? [] : (await env.DB.prepare('SELECT d, k, count(*) AS n FROM v WHERE d>=? AND d<=? GROUP BY d, k').bind(f, t).all()).results;
  return out(`{"rows":[${r.x || ''}],"n":${r.n},"by":${JSON.stringify(by)}}`);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url), p = url.pathname;
    try {
      if (p === '/_n/c' && req.method === 'POST') return await collect(req, env);
      const key = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
      if (!key || await sha(key) !== env.KEY_HASH) return out('{"error":"key"}', 401);
      if (p === '/_n/rows') return await rows(url, env);
      if (p === '/_n/extra' && req.method === 'GET') return out(JSON.stringify(Object.fromEntries((await env.DB.prepare('SELECT k, v FROM extra').all()).results.map(r => [r.k, JSON.parse(r.v)]))));
      if (p === '/_n/extra' && req.method === 'POST') {
        const b = await req.json(); if (!/^[a-z]{2,20}$/.test(b.k || '')) return out('{}', 400);
        await env.DB.prepare('INSERT OR REPLACE INTO extra(k,v) VALUES(?,?)').bind(b.k, JSON.stringify(b.v).slice(0, 400000)).run(); return out('{"ok":1}');
      }
      return out('{}', 404);
    } catch (e) { return out(JSON.stringify({ error: String(e && e.message || e).slice(0, 200) }), 500); }
  },
  async scheduled(ev, env) {
    const today = chi(Date.now());
    await env.DB.prepare('DELETE FROM salt WHERE d<?').bind(today).run();
    await env.DB.prepare('DELETE FROM v WHERE d<?').bind(chi(Date.now() - DAYS_KEPT * 864e5)).run();
  }
};
