// Build data/vec.bin (meaning vectors, int8, one row per work in the order of data/similar.json ids)
// and data/similar.json ("More like this": picture neighbours for art, meaning neighbours for writing).
// Needs @huggingface/transformers (npm i in this folder; node_modules is not committed) and the picture
// embeddings in <vis>/emb.json from embed.mjs.   Run: node tools/search/vectors.mjs [/home/claude/vis] [--new]
// --new keeps the meaning vectors already in data/vec.bin and only reads the text of works that have none (minutes
// saved after a small round); run it without the flag after notes or tags have changed across the library.
import { pipeline, env } from '@huggingface/transformers';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const NEW = process.argv.includes('--new');
const VIS = process.argv.slice(2).find(x => !x.startsWith('--')) || '/home/claude/vis';
env.cacheDir = path.join(VIS, 'models');
const raw = fs.readFileSync(path.join(ROOT, 'data/works.js'), 'utf8');
const works = JSON.parse(raw.slice(raw.indexOf('['), raw.lastIndexOf(']') + 1));
const isLit = w => w.itemType === 'literature';
const clean = s => String(s || '').replace(/\s+/g, ' ').trim();
const docText = w => isLit(w)
  ? [w.title, w.aliases, w.artist, w.emotionShort, w.shelf, w.themes, w.hook, w.note, clean(w.fullText).slice(0, 700)].filter(Boolean).join('. ')
  : [w.title, w.aliases, w.artist, w.movements, w.medium || w.macroMedium, w.emotionShort, w.seeText, w.themes, w.note].filter(Boolean).join('. ');
const ex = await pipeline('feature-extraction', 'Xenova/bge-small-en-v1.5', { dtype: 'q8' });
const ids = works.map(w => w.id); const N = ids.length; let D = 384;
const T = new Float32Array(N * D);
const todo = []; let old = null;
if (NEW) {
  const ids0 = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/similar.json'), 'utf8')).ids;
  const buf = fs.readFileSync(path.join(ROOT, 'data/vec.bin'));
  if (buf.length !== ids0.length * D) throw new Error('vec.bin and similar.json do not match: run without --new');
  old = { at: new Map(ids0.map((id, i) => [id, i])), v: new Int8Array(buf.buffer, buf.byteOffset, buf.length) };
}
for (let i = 0; i < N; i++) {
  const o = old ? old.at.get(ids[i]) : undefined;
  if (o === undefined) todo.push(i); else for (let k = 0; k < D; k++) T[i * D + k] = old.v[o * D + k] / 127;
}
for (let i = 0; i < todo.length; i += 32) {
  const at = todo.slice(i, i + 32);
  const out = await ex(at.map(j => docText(works[j])), { pooling: 'cls', normalize: true });
  at.forEach((j, r) => T.set(out.data.subarray(r * D, (r + 1) * D), j * D));
  if (i % 640 === 0) console.log('text', i, 'of', todo.length);
}
const q = new Int8Array(N * D); for (let k = 0; k < q.length; k++) q[k] = Math.max(-127, Math.min(127, Math.round(T[k] * 127)));
fs.writeFileSync(path.join(ROOT, 'data/vec.bin'), Buffer.from(q.buffer));
// neighbours
// Picture embeddings: the cache in tools/search/cache (int8, 512 per artwork) is the base; a fresh
// <vis>/emb.json from embed.mjs overrides it for the works it holds. The merged set is written back.
const CACHE = path.join(ROOT, 'tools/search/cache');
const emb = {};
try {
  const ids0 = JSON.parse(fs.readFileSync(path.join(CACHE, 'clip_ids.json'), 'utf8'));
  const q8 = new Int8Array(fs.readFileSync(path.join(CACHE, 'clip.bin')).buffer.slice(0));
  ids0.forEach((id, i) => { emb[id] = Array.from(q8.subarray(i * 512, i * 512 + 512), v => v / 127); });
} catch (e) { console.log('no picture cache yet'); }
try { Object.assign(emb, JSON.parse(fs.readFileSync(path.join(VIS, 'emb.json'), 'utf8'))); } catch (e) {}
for (const k in emb) { const v = emb[k]; const n = Math.hypot(...v) || 1; emb[k] = v.map(x => x / n); }
{
  const live = new Set(works.map(w => w.id)); const ids1 = Object.keys(emb).filter(id => live.has(id));
  const q = new Int8Array(ids1.length * 512);
  ids1.forEach((id, i) => emb[id].forEach((x, d) => { q[i * 512 + d] = Math.max(-127, Math.min(127, Math.round(x * 127))); }));
  fs.mkdirSync(CACHE, { recursive: true });
  fs.writeFileSync(path.join(CACHE, 'clip.bin'), Buffer.from(q.buffer)); fs.writeFileSync(path.join(CACHE, 'clip_ids.json'), JSON.stringify(ids1));
}
const dot = (A, ao, B, bo, d) => { let s = 0; for (let k = 0; k < d; k++) s += A[ao + k] * B[bo + k]; return s; };
const artIdx = [], litIdx = []; works.forEach((w, i) => (isLit(w) ? litIdx : artIdx).push(i));
const C = new Float32Array(N * 512); const hasC = new Uint8Array(N);
works.forEach((w, i) => { const e = emb[w.id]; if (e) { C.set(e, i * 512); hasC[i] = 1; } });
const pick = (i, pool, score, k, perArtist) => {
  const cand = []; for (const j of pool) if (j !== i) cand.push([j, score(j)]);
  cand.sort((a, b) => b[1] - a[1]);
  const out = [], count = {};
  for (const [j, s] of cand) {
    if (s > 0.985) continue;                         // the same image twice
    const a = works[j].artist || ''; if ((count[a] || 0) >= perArtist) continue;
    count[a] = (count[a] || 0) + 1; out.push(j); if (out.length >= k) break;
  }
  return out;
};
const nb = new Array(N);
for (const i of artIdx) {
  nb[i] = hasC[i]
    ? pick(i, artIdx.filter(j => hasC[j]), j => dot(C, i * 512, C, j * 512, 512), 8, 2)
    : pick(i, artIdx, j => dot(T, i * D, T, j * D, D), 8, 2);
}
for (const i of litIdx) nb[i] = pick(i, litIdx, j => dot(T, i * D, T, j * D, D), 6, 1);
fs.writeFileSync(path.join(ROOT, 'data/similar.json'), JSON.stringify({ ids, nb }));
console.log('done', N, 'with pictures', hasC.reduce((a, b) => a + b, 0));
