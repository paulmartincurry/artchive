// Runs the Worker against a throwaway SQLite file: node tools/numbers/test_worker.mjs
import { DatabaseSync } from 'node:sqlite'; import fs from 'node:fs'; import { createHash } from 'node:crypto'; import assert from 'node:assert';
const here = new URL('.', import.meta.url).pathname; fs.copyFileSync(here + 'worker.js', '/tmp/numbers-worker.mjs');
const { default: W, kind, agent } = await import('/tmp/numbers-worker.mjs');
export const db = new DatabaseSync(':memory:'); db.exec(fs.readFileSync(here + 'schema.sql', 'utf8'));
const named = q => q.replace(/\?(\d+)/g, '?$1');
export const DB = { prepare: q => { const st = db.prepare(named(q)); let a = []; const o = { bind: (...x) => (a = x, o), run: async () => st.run(...a), first: async () => st.get(...a) || null, all: async () => ({ results: st.all(...a) }) }; return o; } };
const sha = t => createHash('sha256').update(t).digest('hex'), env = { DB, KEY_HASH: sha('k') };
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36';
const post = (b, ip = '1.2.3.4', ua = UA, org = 'Comcast', h = {}) => { const r = new Request('https://openartchive.com/_n/c', { method: 'POST', body: typeof b === 'string' ? b : JSON.stringify(b), headers: { 'user-agent': ua, 'cf-connecting-ip': ip, ...h } }); Object.defineProperty(r, 'cf', { value: { country: 'US', asOrganization: org } }); return W.fetch(r, env); };
const get = (p, k = 'k') => W.fetch(new Request('https://openartchive.com' + p, { headers: { authorization: 'Bearer ' + k } }), env);
const base = (id, x = {}) => ({ id: id.padEnd(12, '0'), t: Date.now(), h: 1, dev: 'd', lang: 'en', ref: 'google.com', path: '/w/x', act: 5, dep: 2, ev: [[1, 'o', 'VAULT-1', 'wall', 4], [3, 's', 'me@x.com', 9, 0]], pf: { lcp: 1200 }, ...x });
assert.equal((await post(base('a'))).status, 204); await post(base('a', { act: 20 })); await post(base('a', { act: 3 }));       // grows, never shrinks
await post(base('b', { h: 0 })); await post(base('c', { wd: 1 })); await post(base('d', { mine: 1 })); await post(base('e'), '9.9.9.9', UA, 'Amazon.com, Inc.');
assert.equal((await post('nope')).status, 400); assert.equal((await post(base('f', { t: 5 }))).status, 400); assert.equal((await post('x'.repeat(13000))).status, 413);
await post(base('g'), '1.2.3.4', UA, 'x', { 'sec-fetch-site': 'cross-site' });
assert.equal((await get('/_n/rows?from=2020-01-01&to=2099-01-01', 'bad')).status, 401);
const j = JSON.parse(await (await get('/_n/rows?from=2020-01-01&to=2099-01-01')).text());
assert.equal(j.n, 2); const a = j.rows.find(r => r[1].startsWith('a')); assert.equal(a[13], 20); assert.equal(a[15][1][2], '(left out)'); assert.equal(a[16].lcp, 1200); assert.equal(a[5], 'US');
assert.deepEqual(j.by.map(x => [x.k, x.n]).sort(), [[0, 1], [1, 1], [2, 2], [3, 1]]);
assert.equal(new Set(j.rows.map(r => r[3])).size, 1); assert(!JSON.stringify(j).includes('1.2.3.4'));
await W.fetch(new Request('https://openartchive.com/_n/extra', { method: 'POST', body: '{"k":"robots","v":{"a":1}}', headers: { authorization: 'Bearer k' } }), env);
assert.deepEqual(JSON.parse(await (await get('/_n/extra')).text()), { robots: { a: 1 } });
db.exec("INSERT INTO v(d,id) VALUES('2020-01-01','old')"); db.exec("INSERT INTO salt VALUES('2020-01-01','x')"); await W.scheduled({}, env);
assert.equal(db.prepare("SELECT count(*) n FROM v WHERE id='old'").get().n, 0); assert.equal(db.prepare('SELECT count(*) n FROM salt').get().n, 1);
assert.equal(kind({ h: 1 }, UA, 'Google Fiber Inc.'), 0); assert.equal(kind({ h: 1 }, UA, 'Google LLC'), 2); assert.equal(kind({ h: 1 }, UA, 'Cloudflare, Inc.'), 0);
assert.deepEqual(agent('Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 400.0'), ['Instagram app', 'iOS']);
console.log('Worker: all good.');
