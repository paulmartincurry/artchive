// Loaded on demand by window.pvLoad('cutout'), from the Canvas (js/cut.js).
/* Cut it out (21 Dec 2026, Paul: "auto press a button and we try and cut it out and let them adjust how close and how fuzzy the border is").
   Finds the outline of a thing in a picture. Two sources, the same model behind both:
   - files.openartchive.com/cut/<id>.json: outlines worked out ahead of time by tools/cutouts/masks.py, so most cuts are instant;
   - otherwise SAM 2.1 tiny (Apache 2.0) in this browser, in a worker so the page never freezes. Its files are ours, on the bucket
     (models/sam2.1-tiny/, 51 MB, kept by the browser after the first time). Nothing is sent anywhere.
   A mask is a 256 x 256 score map over a region of the picture: above 0 is the thing, 0 is its edge. The edge is moved and softened
   by distance from that line, at the full size of the piece, so it stays clean at any setting. */
(function () {
  if (window.pvCutout) return;
  const N = 256, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const FILES = window.pvFiles || 'https://files.openartchive.com/';

  // ---- outlines worked out ahead of time ----
  const pre = new Map();
  function ready(id) {   // { name: { c: region, q: score, m: base64 WebP } }, or null
    if (!/^VAULT-\d+$/.test(id || '')) return Promise.resolve(null);
    if (!pre.has(id)) pre.set(id, fetch(FILES + 'cut/' + id + '.json').then(r => r.ok ? r.json() : null).catch(() => null));
    return pre.get(id);
  }

  // ---- the model, in a worker ----
  const SRC = `
    let T, model, proc, dev, emb = null, key = '', files = {};
    const say = (o, t) => postMessage(o, t || []);
    async function load(host, gpu) {
      T = T || await import('https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1');
      T.env.allowLocalModels = false; T.env.remoteHost = host; T.env.remotePathTemplate = 'models/{model}/';
      const progress_callback = (p) => { if (p.status === 'progress' && p.total) { files[p.file] = p.loaded; say({ k: 'load', n: Object.values(files).reduce((a, b) => a + b, 0) }); } };
      dev = 'wasm'; if (gpu && self.navigator.gpu) { try { if (await navigator.gpu.requestAdapter()) dev = 'webgpu'; } catch (e) {} }
      try { model = await T.Sam2Model.from_pretrained('sam2.1-tiny', { dtype: 'q4', device: dev, progress_callback }); }
      catch (e) { if (dev === 'wasm') throw e; dev = 'wasm'; model = await T.Sam2Model.from_pretrained('sam2.1-tiny', { dtype: 'q4', device: dev, progress_callback }); }
      proc = proc || await T.AutoProcessor.from_pretrained('sam2.1-tiny');
    }
    async function run(d) {
      if (!model) await load(d.host, d.gpu);
      if (key !== d.key || !emb) { say({ k: 'work' }); emb = await model.get_image_embeddings(await proc(new T.RawImage(d.px, d.w, d.h, 4).rgb())); key = d.key; }
      const q = { ...emb };
      if (d.box) q.input_boxes = new T.Tensor('float32', d.box.map(v => v * 1024), [1, 1, 4]);
      else { q.input_points = new T.Tensor('float32', d.pt.map(v => v * 1024), [1, 1, 1, 2]); q.input_labels = new T.Tensor('int64', [1n], [1, 1, 1]); }
      const r = await model(q), iou = [...r.iou_scores.data], i = iou.indexOf(Math.max(...iou)), m = r.pred_masks.data.slice(i * ${N * N}, (i + 1) * ${N * N});
      let on = 0, bad = !(iou[i] >= 0); for (const v of m) { if (v > 0) on++; if (v !== v) { bad = true; break; } }
      return { m: Float32Array.from(m), q: iou[i], on, bad };
    }
    onmessage = async (e) => { const d = e.data;
      try {
        let r = await run(d);
        if (r.bad && dev === 'webgpu') { model = null; emb = null; d.gpu = false; r = await run(d); }   // a graphics driver that gets it wrong: do it again the slow way
        if (r.bad) throw new Error('no outline');
        say({ k: 'done', id: d.id, m: r.m, q: r.q }, [r.m.buffer]);
      } catch (er) { emb = null; say({ k: 'fail', id: d.id, why: String(er && er.message || er) }); } };`;
  let W = null, wid = 0; const wait = new Map(); let tell = null;
  function worker() {
    if (W) return W;
    W = new Worker(URL.createObjectURL(new Blob([SRC], { type: 'text/javascript' })), { type: 'module' });
    W.onmessage = (e) => { const d = e.data; if (d.k === 'load') { if (tell) tell('load', d.n); return; } if (d.k === 'work') { if (tell) tell('work'); return; }
      const p = wait.get(d.id); wait.delete(d.id); if (p) d.k === 'done' ? p.res({ m: d.m, q: d.q }) : p.rej(new Error(d.why)); };
    W.onerror = (e) => { wait.forEach(p => p.rej(new Error(e.message || 'worker'))); wait.clear(); W = null; };
    return W;
  }
  // src: a canvas; c: the region of it to look at; ask: { box } or { pt }, both as fractions of src
  function live(src, name, c, ask, onTell) {
    const sx = c[0] * src.width, sy = c[1] * src.height, sw = (c[2] - c[0]) * src.width, sh = (c[3] - c[1]) * src.height, k = Math.min(1, 1024 / Math.max(sw, sh));
    const t = document.createElement('canvas'); t.width = Math.max(8, Math.round(sw * k)); t.height = Math.max(8, Math.round(sh * k));
    const x = t.getContext('2d'); x.fillStyle = '#808080'; x.fillRect(0, 0, t.width, t.height); x.drawImage(src, sx, sy, sw, sh, 0, 0, t.width, t.height);
    const px = x.getImageData(0, 0, t.width, t.height).data, u = (v) => (v - c[0]) / (c[2] - c[0]), v = (y) => (y - c[1]) / (c[3] - c[1]);
    const id = ++wid; tell = onTell || null;
    return new Promise((res, rej) => { wait.set(id, { res, rej });
      worker().postMessage({ id, key: name + c.map(n => n.toFixed(4)), px, w: t.width, h: t.height, host: FILES, gpu: true,
        box: ask.box ? [u(ask.box[0]), v(ask.box[1]), u(ask.box[2]), v(ask.box[3])] : null, pt: ask.pt ? [u(ask.pt[0]), v(ask.pt[1])] : null }, [px.buffer]); });
  }

  // ---- masks: score maps, and the pictures of them that are kept ----
  const maps = new Map();
  const tag = (s) => { let h = 5381; for (let i = 0; i < s.length; i += 3) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h.toString(36) + s.length; };
  async function open(m) {   // data address to scores
    const k = tag(m); if (maps.has(k)) return maps.get(k);
    const i = new Image(); i.src = m; await i.decode();
    const c = document.createElement('canvas'); c.width = c.height = N; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0, N, N);
    const d = x.getImageData(0, 0, N, N).data, o = new Float32Array(N * N); for (let j = 0; j < o.length; j++) o[j] = (d[j * 4] - 128) / 16;
    if (maps.size > 40) maps.delete(maps.keys().next().value); maps.set(k, o); return o;
  }
  function pack(o, n) {   // scores to a small picture; n: a smaller one, for a link
    const c = document.createElement('canvas'); c.width = c.height = N; const x = c.getContext('2d'), im = x.createImageData(N, N);
    for (let j = 0; j < o.length; j++) { const v = clamp(Math.round(o[j] * 8) * 2 + 128, 0, 255); im.data[j * 4] = im.data[j * 4 + 1] = im.data[j * 4 + 2] = v; im.data[j * 4 + 3] = 255; }
    x.putImageData(im, 0, 0); let t = c;
    if (n) { t = document.createElement('canvas'); t.width = t.height = n; const y = t.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(c, 0, 0, n, n); }
    const w = t.toDataURL('image/webp', n ? .35 : .6); return /^data:image\/webp/.test(w) ? w : t.toDataURL('image/png');
  }
  const at = (o, u, v) => {   // the score at a point of the map, 0 to 1 each way
    const x = clamp(u * N - .5, 0, N - 1.001), y = clamp(v * N - .5, 0, N - 1.001), i = x | 0, j = y | 0, a = x - i, b = y - j, k = j * N + i;
    return (o[k] * (1 - a) + o[k + 1] * a) * (1 - b) + (o[k + N] * (1 - a) + o[k + N + 1] * a) * b; };
  // loose specks go and pinholes close: only the parts that matter are kept
  function tidy(o, was) {   // was: how much was kept before a part was taken away, so its scraps count as specks
    const lab = new Int32Array(N * N), st = new Int32Array(N * N);
    const pass = (want, keep, set) => { lab.fill(0); let n = 0; const size = [0];
      for (let s = 0; s < lab.length; s++) { if (lab[s] || (o[s] > 0) !== want) continue; n++; let c = 0, h = 0; st[h++] = s; lab[s] = n;
        while (h) { const q = st[--h], x = q % N; c++; for (const r of [x ? q - 1 : -1, x < N - 1 ? q + 1 : -1, q - N, q + N]) if (r >= 0 && r < lab.length && !lab[r] && (o[r] > 0) === want) { lab[r] = n; st[h++] = r; } } size.push(c); }
      const big = Math.max(...size); for (let s = 0; s < lab.length; s++) if (lab[s] && size[lab[s]] < keep(big)) o[s] = set; };
    pass(true, (b) => Math.max(b, was || 0) * .04, -4); pass(false, () => 60, 4); return o;
  }
  // put two maps on one region: keep both, or take the second away
  function join(a, ca, b, cb, less) {
    const c = less ? ca : [Math.min(ca[0], cb[0]), Math.min(ca[1], cb[1]), Math.max(ca[2], cb[2]), Math.max(ca[3], cb[3])], o = new Float32Array(N * N);
    const read = (m, r, u, v) => { const x = (u - r[0]) / (r[2] - r[0]), y = (v - r[1]) / (r[3] - r[1]); return x < 0 || y < 0 || x > 1 || y > 1 ? -8 : at(m, x, y); };
    for (let j = 0, k = 0; j < N; j++) for (let i = 0; i < N; i++, k++) { const u = c[0] + (i + .5) / N * (c[2] - c[0]), v = c[1] + (j + .5) / N * (c[3] - c[1]), p = read(a, ca, u, v), q = read(b, cb, u, v); o[k] = less ? Math.min(p, -q) : Math.max(p, q); }
    if (!less) return { o: tidy(o), c };
    let n = 0, left = 0; for (const v of a) if (v > 0) n++; tidy(o, n); for (const v of o) if (v > 0) left++; return left ? { o, c } : null;
  }
  // the part of the region that holds the thing, with room for a looser edge, as fractions of the region
  function bounds(o) {
    let x0 = N, y0 = N, x1 = -1, y1 = -1; for (let j = 0, k = 0; j < N; j++) for (let i = 0; i < N; i++, k++) if (o[k] > 0) { if (i < x0) x0 = i; if (i > x1) x1 = i; if (j < y0) y0 = j; if (j > y1) y1 = j; }
    if (x1 < 0) return null; const p = 14; return [Math.max(0, x0 - p) / N, Math.max(0, y0 - p) / N, Math.min(N, x1 + 1 + p) / N, Math.min(N, y1 + 1 + p) / N];
  }
  /* distance from the edge, inside counted up: the exact Euclidean transform (Felzenszwalb and Huttenlocher), once each way,
     with the edge placed between cells by the scores. hx, hy: how big a cell is, so a tall thin region measures true */
  const BIG = 1e12;
  function edt(g, hx, hy) {
    const f = new Float64Array(N), v = new Int32Array(N), z = new Float64Array(N + 1);
    const line = (off, step, h) => { for (let q = 0; q < N; q++) f[q] = g[off + q * step]; const h2 = h * h; let k = 0; v[0] = 0; z[0] = -BIG; z[1] = BIG;
      for (let q = 1; q < N; q++) { let s; do { const r = v[k]; s = ((f[q] + h2 * q * q) - (f[r] + h2 * r * r)) / (2 * h2 * (q - r)); } while (s <= z[k] && --k > -1); k++; v[k] = q; z[k] = s; z[k + 1] = BIG; }
      for (let q = 0, i = 0; q < N; q++) { while (z[i + 1] < q) i++; const r = v[i]; g[off + q * step] = f[r] + h2 * (q - r) * (q - r); } };
    for (let x = 0; x < N; x++) line(x, N, hy); for (let y = 0; y < N; y++) line(y * N, 1, hx); return g;
  }
  const fields = new Map();
  function field(o, ar, key) {   // ar: the region's width over its height, in pixels. In 256ths of its long side
    const k = key + ar.toFixed(3); if (fields.has(k)) return fields.get(k);
    const hx = ar >= 1 ? 1 : ar, hy = ar >= 1 ? 1 / ar : 1, out = new Float64Array(N * N).fill(BIG), inn = new Float64Array(N * N).fill(BIG);
    for (let j = 0, q = 0; j < N; j++) for (let i = 0; i < N; i++, q++) {
      const s = o[q], gx = ((i < N - 1 ? o[q + 1] : s) - (i ? o[q - 1] : s)) / 2 / hx, gy = ((j < N - 1 ? o[q + N] : s) - (j ? o[q - N] : s)) / 2 / hy, g = Math.hypot(gx, gy), d = g > .05 ? s / g : s > 0 ? 9 : -9;
      if (s > 0) out[q] = 0; else inn[q] = 0;
      if (Math.abs(d) < 1) { if (d > 0) { inn[q] = d * d; } else out[q] = d * d; }
    }
    edt(out, hx, hy); edt(inn, hx, hy); const r = new Float32Array(N * N); for (let q = 0; q < r.length; q++) r[q] = Math.sqrt(inn[q]) - Math.sqrt(out[q]);
    if (fields.size > 24) fields.delete(fields.keys().next().value); fields.set(k, r); return r;
  }
  /* the cut itself. src: the picture; k: { m: map, c: its region, b: the piece's own box, e: how close, f: how soft }, regions as fractions of src */
  async function cut(src, k) {
    const o = await open(k.m), rw = (k.c[2] - k.c[0]) * src.width, rh = (k.c[3] - k.c[1]) * src.height, d = field(o, rw / rh, tag(k.m)), unit = Math.max(rw, rh) / N;
    const X = Math.round(k.b[0] * src.width), Y = Math.round(k.b[1] * src.height), w = Math.max(1, Math.round((k.b[2] - k.b[0]) * src.width)), h = Math.max(1, Math.round((k.b[3] - k.b[1]) * src.height));
    const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.drawImage(src, -X, -Y);
    const im = x.getImageData(0, 0, w, h), p = im.data, wide = Math.max(1.1 / unit, k.f || 0), e = k.e || 0;
    for (let j = 0, q = 3; j < h; j++) { const v = (Y + j + .5 - k.c[1] * src.height) / rh; for (let i = 0; i < w; i++, q += 4) { const u = (X + i + .5 - k.c[0] * src.width) / rw;
      let a = u < 0 || v < 0 || u > 1 || v > 1 ? 0 : clamp((at(d, u, v) - e) / wide + .5, 0, 1); if (a < 1) { a = a * a * (3 - 2 * a); p[q] = p[q] * a; } } }
    x.putImageData(im, 0, 0); return c;
  }
  window.pvCutout = { N, ready, live, open, pack, at, tidy, join, bounds, cut, tag };
})();
