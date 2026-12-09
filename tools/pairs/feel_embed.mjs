// Embeds anchor phrases (CLIP text, two templates; bge) and writing pull quotes (CLIP text).
// node feel_embed.mjs   (run with NODE_USE_ENV_PROXY=1 the first time, to download models)
import fs from 'fs';
import { AutoTokenizer, CLIPTextModelWithProjection, pipeline, env } from '@huggingface/transformers';
env.cacheDir = new URL('../search/models', import.meta.url).pathname;
const A = JSON.parse(fs.readFileSync('anchors.json'));
const phrases = [];
for (const [k, ps] of Object.entries(A.feelings)) ps.forEach(p => phrases.push(['f', k, p]));
for (const [k, [pos, neg]] of Object.entries(A.dials)) { pos.forEach(p => phrases.push(['d+', k, p])); neg.forEach(p => phrases.push(['d-', k, p])); }
for (const [k, ps] of Object.entries(A.motifs)) ps.forEach(p => phrases.push(['m', k, p]));
const id = 'Xenova/clip-vit-base-patch16';
const tok = await AutoTokenizer.from_pretrained(id);
const clip = await CLIPTextModelWithProjection.from_pretrained(id, { dtype: 'q8' });
async function ctext(list) {
  const out = [];
  for (let i = 0; i < list.length; i += 32) {
    const o = await clip(tok(list.slice(i, i + 32), { padding: true, truncation: true }));
    const d = o.text_embeds.dims[1], a = o.text_embeds.data;
    for (let r = 0; r < o.text_embeds.dims[0]; r++) {
      const v = Array.from(a.slice(r * d, (r + 1) * d)); const n = Math.hypot(...v); out.push(v.map(x => +(x / n).toFixed(5)));
    }
  }
  return out;
}
const tpl = (t, p) => t[0] === 'm' ? `an artwork showing ${p}` : `an artwork that feels like ${p}`;
const res = { phrases, clipImg: await ctext(phrases.map(t => tpl(t, t[2]))), clipTxt: await ctext(phrases.map(t => t[0] === 'm' ? `words about ${t[2]}` : `words full of ${t[2]}`)) };
const bge = await pipeline('feature-extraction', 'Xenova/bge-small-en-v1.5', { dtype: 'q8' });
res.bge = [];
for (const t of phrases) { const o = await bge(t[0] === 'm' ? `about ${t[2]}` : `feels like ${t[2]}`, { pooling: 'cls', normalize: true }); res.bge.push(Array.from(o.data).map(x => +x.toFixed(5))); }
fs.writeFileSync('cache/anchors_emb.json', JSON.stringify(res));
// writing pull quotes
const src = fs.readFileSync('../../data/works.js', 'utf8');
const W = JSON.parse(src.slice(src.indexOf('['), src.lastIndexOf(']') + 1)).filter(w => w.shelf);
const ids = W.map(w => w.id), q = await ctext(W.map(w => (w.hook || w.title || '').replace(/\s+/g, ' ').slice(0, 300)));
const buf = new Int8Array(ids.length * 512);
q.forEach((v, i) => v.forEach((x, j) => buf[i * 512 + j] = Math.max(-127, Math.min(127, Math.round(x * 127 / 0.5)))));
fs.writeFileSync('cache/cliptxt.bin', Buffer.from(buf.buffer)); fs.writeFileSync('cache/cliptxt_ids.json', JSON.stringify(ids));
console.log('anchors', phrases.length, 'writing', ids.length);
