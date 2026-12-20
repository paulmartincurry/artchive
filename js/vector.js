/* Vector: loaded on demand by window.pvLoad('vector') from pvDoors in index.html. */
/* Vector (12 Dec 2026), shown as Studio's Vector group since the same evening: trace any artwork in the browser as a clean SVG. Line art, Ink, Shapes, Outline.
   Prints and engravings trace close; paintings come out as a look you pick. Nothing is precomputed. */
(function vector() {
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const isLit = (w) => w && w.itemType === 'literature';
  const yearOf = (w) => { const d = String(w.dateLabel || w.date || ''); if (/uncertain/i.test(d)) return ''; return d.split(/[;(]/)[0].replace(/^(Printed|Translated)\s+/i, '').replace(/^By\b/, 'by').trim(); };
  const clean = (s) => String(s || '').replace(/×/g, 'x').normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[–—]/g, '-').replace(/[‘’]/g, "'").replace(/[^\x20-\x7e]/g, '').replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim();
  const fname = (w, tag, ext) => [clean(w.title), /^maker unknown$/i.test(w.artist || '') ? '' : clean(w.artist), clean(w.dateLabel)].filter(Boolean).join(', ').slice(0, 110) + (tag ? ' (' + clean(tag) + ')' : '') + '.' + ext;   // 19 Dec 2026 (Paul): a file is named like the work's label, Title, Maker, Date, then what it is; nothing of ours
  const touch = window.matchMedia && matchMedia('(pointer: coarse)').matches;
  const DRAWN_CDN = 'https://pub-ecd3ddd4547349ea9d59c8a3195c5701.r2.dev/drawn/';
  function loadImg(src) { return new Promise((res, rej) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => res(i); i.onerror = rej; i.src = window.pvCors ? window.pvCors(src) : src; }); }
  function getPic(w) { let big = null; try { big = window.pvBigSrc ? window.pvBigSrc(w, 1) : null; } catch (e) {}
    if (big && !/(\/1920px-|\/2400,\/|\/jpg\/2000\/)/.test(big)) big = null;
    const timed = (p, ms) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(new Error('slow')), ms))]);
    return big ? timed(loadImg(big), 7000).catch(() => loadImg(w.imageUrl)) : loadImg(w.imageUrl); }
  function readable(img) { try { const c = document.createElement('canvas'); c.width = c.height = 2; const x = c.getContext('2d'); x.drawImage(img, 0, 0, 2, 2); x.getImageData(0, 0, 1, 1); return true; } catch (e) { return false; } }
  function download(blob, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); }
  const toBlob = (c, type, q) => new Promise(r => c.toBlob(r, type, q));
  function flash(b, t) { const o = b.dataset.o || b.textContent; b.dataset.o = o; b.textContent = t; clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = o; }, 1400); }
  async function copyText(t, b) { try { await navigator.clipboard.writeText(t); if (b) flash(b, 'Copied'); } catch (e) { if (b) flash(b, 'Copy blocked'); } }

  // ---- the looks and their settings ----
  const LOOKS = [
    { id: 'line', n: 'Line art', s: 'Edges as strokes, tattoo and flash', d: { detail: 50, weight: 2, abstract: 40, bold: 1, shadows: 0, clean: 30, smooth: 2 },
      p: [['detail', 'Detail', 0, 100, 1], ['abstract', 'Abstract', 0, 100, 1], ['weight', 'Line weight', 1, 5, 1], ['shadows', 'Shadows', 0, 100, 1], ['clean', 'Clean up', 0, 100, 1], ['smooth', 'Smooth', 0, 5, 1]] },
    { id: 'ink', n: 'Ink', s: 'Black and paper, for prints', d: { level: 0, abstract: 20, clean: 15, smooth: 2 },
      p: [['level', 'Level', -40, 40, 1], ['abstract', 'Abstract', 0, 100, 1], ['clean', 'Clean up', 0, 100, 1], ['smooth', 'Smooth', 0, 5, 1]] },
    { id: 'shapes', n: 'Shapes', s: 'Flat color layers', d: { k: 5, abstract: 50, simplify: 2, clean: 25, smooth: 2, tones: 0 },
      p: [['k', 'Colors', 2, 8, 1], ['abstract', 'Abstract', 0, 100, 1], ['simplify', 'Simplify', 0, 4, 1], ['clean', 'Clean up', 0, 100, 1], ['smooth', 'Smooth', 0, 5, 1]] },
    { id: 'outline', n: 'Outline', s: 'Colouring-page lines', d: { k: 5, abstract: 50, weight: 1, simplify: 2, clean: 25, smooth: 2, fill: 0 },
      p: [['k', 'Regions', 2, 8, 1], ['abstract', 'Abstract', 0, 100, 1], ['weight', 'Line weight', 1, 5, 1], ['simplify', 'Simplify', 0, 4, 1], ['clean', 'Clean up', 0, 100, 1], ['smooth', 'Smooth', 0, 5, 1]] }
  ];
  LOOKS.unshift({ id: 'drawn', n: 'Drawn', s: 'Lines by a trained drawing model', d: { weight: 0, clean: 10, smooth: 2 },
      p: [['weight', 'Line weight', 0, 3, 1], ['clean', 'Clean up', 0, 100, 1], ['smooth', 'Smooth', 0, 5, 1]] });
  const LK = {}; LOOKS.forEach(l => { LK[l.id] = l; });
  const GRPS = [['tone', 'Tone'], ['print', 'Print'], ['make', 'Maker'], ['pixel', 'Pixel'], ['vector', 'Vector']];
  // Precomputed drawings (Chan, Durand and Isola's informative-drawings model, run offline): data/drawn.json lists the works that have one
  let drawnP = null; const drawnList = () => drawnP || (drawnP = fetch('data/drawn.json', { cache: 'no-cache' }).then(r => r.ok ? r.json() : {}).catch(() => ({})));
  const PAPERS = { cream: '#f1ece3', white: '#ffffff', none: null };
  // Kept between visits: only true preferences (paper, corners, Standard or Fine, an ink colour picked by hand).
  // The sliders are not kept: every picture gets its own settings, worked out from the picture (auto below).
  let S = { ink: '#161514', paper: 'cream', fine: false, inkMine: false };
  try { const o = JSON.parse(localStorage.getItem('pvVector') || 'null'); if (o && typeof o === 'object') { S = Object.assign(S, o); delete S.s; } } catch (e) {}
  const keep = () => { try { const o = Object.assign({}, S); delete o.s; localStorage.setItem('pvVector', JSON.stringify(o)); } catch (e) {} };
  let P = {}, A = {}, fit = {};
  const prm = (id) => P[id] || (P[id] = Object.assign({}, A[id] || LK[id].d));
  function lookFor(w) { const m = String(w.medium || '') + ' ' + String(w.title || ''); if (/^(Print|Drawing)/.test(String(w.medGroup || '')) || /engrav|etch|woodcut|lithograph|mezzotint|drypoint|\bink\b|drawing|woodblock/i.test(m)) return 'ink'; return 'line'; }

  // ---- image work ----
  function prep(img, L) {
    const nw = img.naturalWidth || img.width, nh = img.naturalHeight || img.height, m = Math.max(nw, nh), sc = Math.min(1, L / m);
    const w = Math.max(8, Math.round(nw * sc)), h = Math.max(8, Math.round(nh * sc));
    const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.drawImage(img, 0, 0, w, h);
    const d = x.getImageData(0, 0, w, h).data, n = w * h, lum = new Float32Array(n), r = new Float32Array(n), g = new Float32Array(n), b = new Float32Array(n);
    for (let i = 0, j = 0; i < n; i++, j += 4) { r[i] = d[j]; g[i] = d[j + 1]; b[i] = d[j + 2]; lum[i] = 0.299 * d[j] + 0.587 * d[j + 1] + 0.114 * d[j + 2]; }
    return { w, h, n, lum, r, g, b, sc: Math.max(w, h) / 1000, blur: {}, km: {} };
  }
  function blur(src, w, h, sigma) { if (sigma < 0.35) return src; const r = Math.max(1, Math.ceil(sigma * 3)), K = new Float32Array(2 * r + 1); let ks = 0;
    for (let i = -r; i <= r; i++) { K[i + r] = Math.exp(-i * i / (2 * sigma * sigma)); ks += K[i + r]; } for (let i = 0; i < K.length; i++) K[i] /= ks;
    const t = new Float32Array(src.length), o = new Float32Array(src.length);
    for (let y = 0; y < h; y++) { const s0 = y * w; for (let x = 0; x < w; x++) { let v = 0; for (let i = -r; i <= r; i++) { const xx = x + i < 0 ? 0 : x + i >= w ? w - 1 : x + i; v += K[i + r] * src[s0 + xx]; } t[s0 + x] = v; } }
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let v = 0; for (let i = -r; i <= r; i++) { const yy = y + i < 0 ? 0 : y + i >= h ? h - 1 : y + i; v += K[i + r] * t[yy * w + x]; } o[y * w + x] = v; }
    return o; }
  function blurC(D, key, src, sigma) { const k = key + ':' + sigma.toFixed(2); return D.blur[k] || (D.blur[k] = blur(src, D.w, D.h, sigma)); }
  // Abstraction before drawing (Winnemöller's video abstraction): an edge-preserving smooth so texture
  // and brushwork drop out while the shapes' edges stay. A guided filter (He et al.) built from box means.
  function boxMean(a, w, h, r) { const t = new Float32Array(a.length), o = new Float32Array(a.length), k = 2 * r + 1;
    for (let y = 0; y < h; y++) { const s0 = y * w; let s = 0; for (let i = -r; i <= r; i++) s += a[s0 + Math.min(w - 1, Math.max(0, i))];
      for (let x = 0; x < w; x++) { t[s0 + x] = s / k; s += a[s0 + Math.min(w - 1, x + r + 1)] - a[s0 + Math.max(0, x - r)]; } }
    for (let x = 0; x < w; x++) { let s = 0; for (let i = -r; i <= r; i++) s += t[Math.min(h - 1, Math.max(0, i)) * w + x];
      for (let y = 0; y < h; y++) { o[y * w + x] = s / k; s += t[Math.min(h - 1, y + r + 1) * w + x] - t[Math.max(0, y - r) * w + x]; } }
    return o; }
  function guided(a, w, h, r, eps) { const n = a.length, aa = new Float32Array(n); for (let i = 0; i < n; i++) aa[i] = a[i] * a[i];
    const m = boxMean(a, w, h, r), m2 = boxMean(aa, w, h, r), A = new Float32Array(n), B = new Float32Array(n);
    for (let i = 0; i < n; i++) { const v = m2[i] - m[i] * m[i], k = v / (v + eps); A[i] = k; B[i] = m[i] - k * m[i]; }
    const mA = boxMean(A, w, h, r), mB = boxMean(B, w, h, r), o = new Float32Array(n); for (let i = 0; i < n; i++) o[i] = mA[i] * a[i] + mB[i]; return o; }
  function abstr(D, key, src, amt) { if (!amt) return src; const k = 'ab:' + key + ':' + amt; if (D.blur[k]) return D.blur[k];
    const r = Math.max(1, Math.round((1 + amt * 0.07) * Math.max(0.7, D.sc))), e = Math.pow((0.015 + amt * 0.0013) * 255, 2);
    let o = guided(src, D.w, D.h, r, e); if (amt > 40) o = guided(o, D.w, D.h, r, e); return (D.blur[k] = o); }
  // Lines that follow the form (Kang's flow-based DoG, simplified): the edge response is averaged along
  // the local edge direction, so broken dashes join into strokes and stray specks fade.
  function tangent(D, L, key) { const k = 'tan:' + key; if (D.blur[k]) return D.blur[k]; const { w, h, n } = D, sm = blur(L, w, h, 1.0 * D.sc);
    const E = new Float32Array(n), F = new Float32Array(n), G = new Float32Array(n);
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x;
      const gx = (sm[i - w + 1] + 2 * sm[i + 1] + sm[i + w + 1]) - (sm[i - w - 1] + 2 * sm[i - 1] + sm[i + w - 1]);
      const gy = (sm[i + w - 1] + 2 * sm[i + w] + sm[i + w + 1]) - (sm[i - w - 1] + 2 * sm[i - w] + sm[i - w + 1]);
      E[i] = gx * gx; F[i] = gx * gy; G[i] = gy * gy; }
    const sg = 2.0 * Math.max(0.7, D.sc), Eb = blur(E, w, h, sg), Fb = blur(F, w, h, sg), Gb = blur(G, w, h, sg), tx = new Float32Array(n), ty = new Float32Array(n);
    for (let i = 0; i < n; i++) { const ph = 0.5 * Math.atan2(2 * Fb[i], Eb[i] - Gb[i]); tx[i] = -Math.sin(ph); ty[i] = Math.cos(ph); }
    return (D.blur[k] = { tx, ty }); }
  function alongFlow(v, T, w, h, S) { if (S < 1) return v; const o = new Float32Array(v.length), sg = Math.max(1, S / 2), wt = [];
    for (let k = 0; k <= S; k++) wt.push(Math.exp(-k * k / (2 * sg * sg)));
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x, dx = T.tx[i], dy = T.ty[i]; let s = v[i] * wt[0], ws = wt[0];
      for (let k = 1; k <= S; k++) { for (const sgn of [1, -1]) { const xx = Math.round(x + sgn * k * dx), yy = Math.round(y + sgn * k * dy);
          if (xx < 0 || yy < 0 || xx >= w || yy >= h) continue; s += v[yy * w + xx] * wt[k]; ws += wt[k]; } }
      o[i] = s / ws; }
    return o; }
  function dogLines(D, L, key, s, t, S) { const g1 = blur(L, D.w, D.h, s), g2 = blur(L, D.w, D.h, 1.6 * s), n = D.n, v = new Float32Array(n);
    for (let i = 0; i < n; i++) v[i] = g1[i] - g2[i]; const f = alongFlow(v, tangent(D, L, key), D.w, D.h, S), m = new Uint8Array(n);
    for (let i = 0; i < n; i++) if (f[i] < -t) m[i] = 1; return { m, g1 }; }
  function otsu(a) { const hist = new Float64Array(256); for (let i = 0; i < a.length; i++) hist[Math.max(0, Math.min(255, a[i] | 0))]++;
    const n = a.length; let sum = 0; for (let i = 0; i < 256; i++) sum += i * hist[i];
    let sB = 0, wB = 0, best = 0, thr = 128; for (let t = 0; t < 256; t++) { wB += hist[t]; if (!wB) continue; const wF = n - wB; if (!wF) break; sB += t * hist[t];
      const mB = sB / wB, mF = (sum - sB) / wF, v = wB * wF * (mB - mF) * (mB - mF); if (v > best) { best = v; thr = t; } } return thr; }
  // connected parts of one value: call fn(list, len, touchesBorder)
  function parts(m, w, h, val, fn) { const n = w * h, seen = new Uint8Array(n), st = new Int32Array(n);
    for (let i = 0; i < n; i++) { if (seen[i] || m[i] !== val) continue; let len = 0, head = 0, bd = false; st[len++] = i; seen[i] = 1;
      while (head < len) { const p = st[head++], x = p % w, y = (p - x) / w; if (x === 0 || y === 0 || x === w - 1 || y === h - 1) bd = true;
        if (x > 0 && !seen[p - 1] && m[p - 1] === val) { seen[p - 1] = 1; st[len++] = p - 1; }
        if (x < w - 1 && !seen[p + 1] && m[p + 1] === val) { seen[p + 1] = 1; st[len++] = p + 1; }
        if (y > 0 && !seen[p - w] && m[p - w] === val) { seen[p - w] = 1; st[len++] = p - w; }
        if (y < h - 1 && !seen[p + w] && m[p + w] === val) { seen[p + w] = 1; st[len++] = p + w; } }
      fn(st, len, bd); } }
  function tidy(m, w, h, minA, holes) { if (minA < 2) return m;
    parts(m, w, h, 1, (l, n) => { if (n < minA) for (let j = 0; j < n; j++) m[l[j]] = 0; });
    if (holes) parts(m, w, h, 0, (l, n, bd) => { if (n < minA && !bd) for (let j = 0; j < n; j++) m[l[j]] = 1; });
    return m; }
  const minArea = (D, c) => Math.round(c * c * D.w * D.h / 4e7);
  // k-means on the picture's colours, kept per k
  function kmeans(D, k, ab) { ab = ab || 0; const kk = k + ':' + ab; if (D.km[kk]) return D.km[kk];
    const R = abstr(D, 'r', blurC(D, 'r', D.r, 0.6 * D.sc), ab), G = abstr(D, 'g', blurC(D, 'g', D.g, 0.6 * D.sc), ab), B = abstr(D, 'b', blurC(D, 'b', D.b, 0.6 * D.sc), ab), n = D.n;
    const step = Math.max(1, Math.floor(n / 20000)), sm = []; for (let i = 0; i < n; i += step) sm.push(i);
    const C = []; let f = sm[Math.floor(sm.length / 2)]; C.push([R[f], G[f], B[f]]);
    const dd = new Float32Array(sm.length).fill(1e12);
    while (C.length < k) { const c = C[C.length - 1]; let bi = 0, bv = -1;
      for (let j = 0; j < sm.length; j++) { const i = sm[j], a = R[i] - c[0], b = G[i] - c[1], e = B[i] - c[2], v = a * a + b * b + e * e; if (v < dd[j]) dd[j] = v; if (dd[j] > bv) { bv = dd[j]; bi = sm[j]; } }
      C.push([R[bi], G[bi], B[bi]]); }
    for (let it = 0; it < 10; it++) { const acc = C.map(() => [0, 0, 0, 0]);
      for (const i of sm) { let bj = 0, bv = 1e12; for (let j = 0; j < k; j++) { const c = C[j], a = R[i] - c[0], b = G[i] - c[1], e = B[i] - c[2], v = a * a + b * b + e * e; if (v < bv) { bv = v; bj = j; } }
        const t = acc[bj]; t[0] += R[i]; t[1] += G[i]; t[2] += B[i]; t[3]++; }
      acc.forEach((t, j) => { if (t[3]) C[j] = [t[0] / t[3], t[1] / t[3], t[2] / t[3]]; }); }
    const lab = new Uint8Array(n); for (let i = 0; i < n; i++) { let bj = 0, bv = 1e12; for (let j = 0; j < k; j++) { const c = C[j], a = R[i] - c[0], b = G[i] - c[1], e = B[i] - c[2], v = a * a + b * b + e * e; if (v < bv) { bv = v; bj = j; } } lab[i] = bj; }
    const ord = C.map((c, j) => [0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2], j]).sort((a, b) => b[0] - a[0]), rank = new Uint8Array(k); ord.forEach((o, r) => { rank[o[1]] = r; });
    for (let i = 0; i < n; i++) lab[i] = rank[lab[i]];
    const cols = ord.map(o => C[o[1]]);
    return (D.km[kk] = { lab, cols }); }
  function simplify(lab, w, h, k, passes, minA) { let a = Uint8Array.from(lab); const cnt = new Uint8Array(8);
    for (let p = 0; p < passes; p++) { const o = Uint8Array.from(a);
      for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { cnt.fill(0); const i = y * w + x;
        for (let dy = -w; dy <= w; dy += w) for (let dx = -1; dx <= 1; dx++) cnt[a[i + dy + dx]]++;
        let bj = a[i], bv = 0; for (let j = 0; j < k; j++) if (cnt[j] > bv) { bv = cnt[j]; bj = j; } if (bv >= 5) o[i] = bj; }
      a = o; }
    if (minA >= 2) { const n = w * h, seen = new Uint8Array(n), st = new Int32Array(n), nb = new Int32Array(8);
      for (let i = 0; i < n; i++) { if (seen[i]) continue; const v = a[i]; let len = 0, head = 0; st[len++] = i; seen[i] = 1; nb.fill(0);
        while (head < len) { const p = st[head++], x = p % w, y = (p - x) / w;
          const q = [x > 0 ? p - 1 : -1, x < w - 1 ? p + 1 : -1, y > 0 ? p - w : -1, y < h - 1 ? p + w : -1];
          for (const r of q) { if (r < 0) continue; if (a[r] === v) { if (!seen[r]) { seen[r] = 1; st[len++] = r; } } else nb[a[r]]++; } }
        if (len < minA) { let bj = -1, bv = 0; for (let j = 0; j < 8; j++) if (nb[j] > bv) { bv = nb[j]; bj = j; } if (bj >= 0) for (let j = 0; j < len; j++) a[st[j]] = bj; } } }
    return a; }

  // ---- trace a mask into closed loops along pixel edges ----
  function loops(m, w, h) { const W1 = w + 1, N = W1 * (h + 1), o1 = new Int32Array(N).fill(-1), o2 = new Int32Array(N).fill(-1);
    const add = (a, b) => { if (o1[a] < 0) o1[a] = b; else o2[a] = b; };
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x; if (!m[i]) continue;
      if (y === 0 || !m[i - w]) add(y * W1 + x, y * W1 + x + 1);
      if (x === w - 1 || !m[i + 1]) add(y * W1 + x + 1, (y + 1) * W1 + x + 1);
      if (y === h - 1 || !m[i + w]) add((y + 1) * W1 + x + 1, (y + 1) * W1 + x);
      if (x === 0 || !m[i - 1]) add((y + 1) * W1 + x, y * W1 + x); }
    const out = [];
    for (let s = 0; s < N; s++) { while (o1[s] >= 0) { const pts = []; let v = s, dx = 0, dy = 0;
        for (let guard = 0; guard < 4 * N; guard++) { let t;
          if (o2[v] >= 0) { const rx = -dy, ry = dx, a = o1[v], ax = (a % W1) - (v % W1), ay = ((a / W1) | 0) - ((v / W1) | 0);
            if (ax === rx && ay === ry) { t = a; o1[v] = o2[v]; o2[v] = -1; } else { t = o2[v]; o2[v] = -1; } }
          else { t = o1[v]; o1[v] = -1; }
          if (t < 0) break; const vx = v % W1, vy = (v / W1) | 0, tx = t % W1, ty = (t / W1) | 0; dx = tx - vx; dy = ty - vy;
          pts.push(vx, vy); v = t; if (v === s) break; }
        if (pts.length >= 6) out.push(pts); } }
    return out; }
  // drop points that sit on straight runs, then soften and thin
  function corners(p) { const n = p.length / 2, o = []; for (let i = 0; i < n; i++) { const a = (i - 1 + n) % n, b = (i + 1) % n;
      if ((p[2 * i] - p[2 * a]) * (p[2 * b + 1] - p[2 * i + 1]) !== (p[2 * i + 1] - p[2 * a + 1]) * (p[2 * b] - p[2 * i])) o.push(p[2 * i], p[2 * i + 1]); } return o.length >= 6 ? o : p; }
  function soften(p, r) { const n = p.length / 2; r = Math.min(r, Math.floor((n - 1) / 2)); if (r < 1) return p; const o = new Array(p.length);
    for (let i = 0; i < n; i++) { let sx = 0, sy = 0; for (let j = -r; j <= r; j++) { const q = (i + j + n) % n; sx += p[2 * q]; sy += p[2 * q + 1]; } o[2 * i] = sx / (2 * r + 1); o[2 * i + 1] = sy / (2 * r + 1); } return o; }
  function rdp(p, a, b, tol, keepIt) { const st = [[a, b]]; while (st.length) { const [i, j] = st.pop(); if (j - i < 2) continue;
      const ax = p[2 * i], ay = p[2 * i + 1], bx = p[2 * (j % (p.length / 2))], by = p[2 * (j % (p.length / 2)) + 1], L = Math.hypot(bx - ax, by - ay) || 1e-9; let bd = -1, bk = -1;
      for (let q = i + 1; q < j; q++) { const d = Math.abs((bx - ax) * (ay - p[2 * q + 1]) - (ax - p[2 * q]) * (by - ay)) / L; if (d > bd) { bd = d; bk = q; } }
      if (bd > tol) { keepIt[bk] = 1; st.push([i, bk], [bk, j]); } } }
  function thin(p, tol) { const n = p.length / 2; if (n < 4) return p; let far = 0, fd = -1; for (let i = 1; i < n; i++) { const d = (p[2 * i] - p[0]) ** 2 + (p[2 * i + 1] - p[1]) ** 2; if (d > fd) { fd = d; far = i; } }
    const k = new Uint8Array(n); k[0] = k[far] = 1; rdp(p, 0, far, tol, k); rdp(p, far, n, tol, k); const o = []; for (let i = 0; i < n; i++) if (k[i]) o.push(p[2 * i], p[2 * i + 1]); return o.length >= 6 ? o : p; }
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  // Sharp corners (as Potrace does): find where the outline turns hard, keep those points fixed, smooth and
  // thin only the runs between them, and draw straight into and out of each corner instead of rounding it.
  function findCorners(p, k, cmax) { const n = p.length / 2, cs = new Float32Array(n).fill(1), out = [];
    if (n < 2 * k + 3) return out;
    for (let i = 0; i < n; i++) { const a = (i - k + n) % n, b = (i + k) % n, ux = p[2 * i] - p[2 * a], uy = p[2 * i + 1] - p[2 * a + 1], vx = p[2 * b] - p[2 * i], vy = p[2 * b + 1] - p[2 * i + 1];
      const l = Math.hypot(ux, uy) * Math.hypot(vx, vy); cs[i] = l ? (ux * vx + uy * vy) / l : 1; }
    for (let i = 0; i < n; i++) { if (cs[i] > cmax) continue; let best = true; for (let j = -k; j <= k; j++) { const q = (i + j + n) % n; if (cs[q] < cs[i] || (cs[q] === cs[i] && j < 0)) { best = false; break; } } if (best) out.push(i); }
    return out; }
  function pathOf(ls, smooth) { let d = '', c = 0; const sharp = S.corners !== 'round';
    for (const raw0 of ls) { let raw = raw0, cn = [];
      if (sharp && smooth) { const n0 = raw.length / 2; cn = findCorners(raw, 3, 0.25);
        if (cn.length) { const r0 = cn[0], rot = []; for (let i = 0; i < n0; i++) { const q = (i + r0) % n0; rot.push(raw[2 * q], raw[2 * q + 1]); } raw = rot; cn = cn.map(x => (x - r0 + n0) % n0).sort((x, y) => x - y); } }
      let p = null, isC = null;
      if (cn.length) { const n0 = raw.length / 2, keep = new Uint8Array(n0), sm = raw.slice(), r = smooth;
        for (let ci = 0; ci < cn.length; ci++) { const s0 = cn[ci], e0 = ci + 1 < cn.length ? cn[ci + 1] : n0;
          for (let i = s0 + 1; i < e0; i++) { const rr = Math.min(r, i - s0, e0 - i); let sx = 0, sy = 0; for (let j = -rr; j <= rr; j++) { const q = (i + j) % n0; sx += raw[2 * q]; sy += raw[2 * q + 1]; } sm[2 * i] = sx / (2 * rr + 1); sm[2 * i + 1] = sy / (2 * rr + 1); }
          keep[s0] = 1; rdp(sm, s0, e0, 0.3 + 0.12 * smooth, keep); }
        p = []; isC = []; const cset = new Set(cn); for (let i = 0; i < n0; i++) if (keep[i]) { p.push(sm[2 * i], sm[2 * i + 1]); isC.push(cset.has(i)); }
        // a sharp trace that has lost the shape (too few points, or the area drifts) falls back to the round one for this loop
        const ar = (a) => { let s = 0; const m = a.length / 2; for (let i = 0; i < m; i++) { const j = (i + 1) % m; s += a[2 * i] * a[2 * j + 1] - a[2 * j] * a[2 * i + 1]; } return s / 2; };
        const a0 = ar(raw), a1 = p.length >= 8 ? ar(p) : 0; if (p.length < 8 || Math.sign(a0) !== Math.sign(a1) || Math.abs(a1 - a0) > 0.2 * Math.abs(a0) + 4) { p = null; isC = null; } }
      if (!p) { p = smooth ? soften(raw, smooth) : corners(raw); p = thin(p, smooth ? 0.3 + 0.12 * smooth : 0.01); isC = null; }
      const n = p.length / 2; if (n < 3) continue; c++;
      if (!smooth) { d += 'M' + f1(p[0]) + ' ' + f1(p[1]); for (let i = 1; i < n; i++) d += 'L' + f1(p[2 * i]) + ' ' + f1(p[2 * i + 1]); d += 'Z'; continue; }
      const mx = (i, j) => f1((p[2 * i] + p[2 * j]) / 2), my = (i, j) => f1((p[2 * i + 1] + p[2 * j + 1]) / 2);
      d += 'M' + mx(n - 1, 0) + ' ' + my(n - 1, 0);
      for (let i = 0; i < n; i++) { const j = (i + 1) % n;
        if (isC && isC[i]) d += 'L' + f1(p[2 * i]) + ' ' + f1(p[2 * i + 1]) + 'L' + mx(i, j) + ' ' + my(i, j);
        else d += 'Q' + f1(p[2 * i]) + ' ' + f1(p[2 * i + 1]) + ' ' + mx(i, j) + ' ' + my(i, j); }
      d += 'Z'; }
    return { d, c }; }

  // ---- settings fitted to each picture ----
  // Measured once per picture: contrast, how busy the surface is (fine texture against the picture's contrast),
  // how much colour it has and how many distinct colours, then each look's sliders are set from those.
  const clamp = (v, a, b) => Math.max(a, Math.min(b, Math.round(v)));
  function measure(D) { const { w, h, n, lum } = D; let s = 0, s2 = 0, ch = 0;
    for (let i = 0; i < n; i++) { const v = lum[i]; s += v; s2 += v * v; const mx = Math.max(D.r[i], D.g[i], D.b[i]), mn = Math.min(D.r[i], D.g[i], D.b[i]); ch += mx - mn; }
    const mu = s / n, sd = Math.sqrt(Math.max(0, s2 / n - mu * mu)), sm = blurC(D, 'l', lum, 1.2 * Math.max(0.7, D.sc));
    let hf = 0, ed = 0; for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x; hf += Math.abs(lum[i] - sm[i]);
      const gx = sm[i + 1] - sm[i - 1], gy = sm[i + w] - sm[i - w]; if (gx * gx + gy * gy > 144) ed++; }
    hf /= n; ed /= n;
    // distinct colours: how many 4-step-per-channel bins hold at least 1% of the picture
    const bins = new Uint32Array(64), step = Math.max(1, Math.floor(n / 40000)); let cnt = 0;
    for (let i = 0; i < n; i += step) { bins[((D.r[i] >> 6) << 4) | ((D.g[i] >> 6) << 2) | (D.b[i] >> 6)]++; cnt++; }
    let nb = 0; for (let i = 0; i < 64; i++) if (bins[i] > cnt * 0.01) nb++;
    return { mu, sd, tex: hf / Math.max(10, sd), hf, ed, chroma: ch / n, nb }; }
  function autoTune(look) { const d = Object.assign({}, LK[look].d);
    if (look === 'drawn') { if (DD) { let k = 0; for (let i = 0; i < DD.n; i++) if (DD.lum[i] < 128) k++; const c = k / DD.n; d.weight = c < 0.025 ? 1 : 0; d.clean = c > 0.12 ? 20 : 10; } return d; }
    if (!D) return d; const M = D.M || (D.M = measure(D)), busy = Math.max(0, Math.min(1, (M.tex - 0.08) / 0.22));
    if (look === 'line') { d.abstract = clamp(25 + busy * 50, 15, 80); d.detail = clamp(62 - busy * 30 + (M.sd < 40 ? 12 : 0), 20, 85); d.clean = clamp(20 + busy * 25, 10, 60); d.bold = 1; d.shadows = 0; d.weight = 2; }
    else if (look === 'ink') { d.abstract = clamp(10 + busy * 35, 5, 55); d.clean = clamp(10 + busy * 25, 5, 50);
      // pick the level so the ink covers a sensible share of the sheet: Otsu's split, nudged when it floods or starves the page
      const g = blur(abstr(D, 'l', D.lum, d.abstract), D.w, D.h, 0.6 * D.sc), t0 = otsu(g), hist = new Float64Array(256); for (let i = 0; i < g.length; i++) hist[Math.max(0, Math.min(255, g[i] | 0))]++;
      const below = (t) => { let k = 0; for (let i = 0; i < Math.max(0, Math.min(256, t)); i++) k += hist[i]; return k / g.length; };
      let lv = 0; const f0 = below(t0);
      if (f0 > 0.38) { while (lv > -40 && below(t0 + lv) > 0.38) lv -= 2; } else if (f0 < 0.06) { while (lv < 40 && below(t0 + lv) < 0.06) lv += 2; }
      d.level = lv; }
    else { const k = M.chroma < 14 ? 3 : M.nb <= 4 ? 4 : M.nb <= 8 ? 5 : M.nb <= 14 ? 6 : 7;
      d.k = look === 'outline' ? Math.min(6, k) : k; d.abstract = clamp(35 + busy * 40, 25, 80); d.simplify = busy > 0.4 ? 3 : 2; d.clean = clamp(20 + busy * 25, 15, 50); }
    return d; }
  // after the first trace of a look, check how much ink it laid down; if it starved or flooded the page, move once and trace again
  function refit(look, G) { if (fit[look]) return false; fit[look] = 1; const q = P[look], c = G.cov; if (c == null || !q) return false;
    if (look === 'line') { if (c < 0.04 && q.detail < 90) { q.detail = Math.min(92, q.detail + 25); q.abstract = Math.max(5, q.abstract - 15); }
      else if (c > 0.16) { q.detail = Math.max(8, q.detail - 25); q.abstract = Math.min(90, q.abstract + 20); q.clean = Math.min(70, q.clean + 15); }
      else return false; }
    else if (look === 'outline') { if (c > 0.22 && q.k > 2) { q.k--; q.simplify = Math.min(4, q.simplify + 1); } else return false; }
    else return false;
    A[look] = Object.assign({}, q); return true; }

  // ---- the looks themselves: geometry only, colours are put on when painting ----
  function geometry(D, look, q) { const { w, h, n } = D, sc = D.sc;
    if (look === 'drawn') { const m = new Uint8Array(n); for (let i = 0; i < n; i++) if (D.lum[i] < 128) m[i] = 1;
      for (let p = 0; p < q.weight; p++) { const o = m.slice(); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x; if (o[i]) continue;
          if ((x > 0 && o[i - 1]) || (x < w - 1 && o[i + 1]) || (y > 0 && o[i - w]) || (y < h - 1 && o[i + w])) m[i] = 1; } }
      tidy(m, w, h, minArea(D, q.clean), true); const P = pathOf(loops(m, w, h), q.smooth); return { layers: [{ d: P.d, c: 'ink' }], count: P.c }; }
    if (look === 'line') { const L = abstr(D, 'l', D.lum, q.abstract), s = (0.6 + 0.5 * q.weight) * sc, t = 8 - q.detail * 0.075, S = Math.round(3 * Math.max(0.7, sc)), sh = q.shadows * 1.1;
      // hierarchy, as artists and tattooers do it: the big contours bold and always kept, the fine lines only where long enough to read
      const fine = dogLines(D, L, q.abstract, s, t, S), m = fine.m;
      const keepLen = Math.round((1 - q.detail / 100) * 140 * Math.max(0.7, sc) * Math.max(0.7, sc)) + 4;
      parts(m, w, h, 1, (l, k) => { if (k < keepLen) for (let j = 0; j < k; j++) m[l[j]] = 0; });
      if (q.bold) { const co = dogLines(D, L, q.abstract, s * 2.4, t * 1.15, Math.round(S * 1.6)).m; for (let i = 0; i < n; i++) if (co[i]) m[i] = 1; }
      if (sh) for (let i = 0; i < n; i++) if (fine.g1[i] < sh) m[i] = 1;
      tidy(m, w, h, minArea(D, q.clean), true); const P = pathOf(loops(m, w, h), q.smooth); return { layers: [{ d: P.d, c: 'ink' }], count: P.c, cov: cover(m) }; }
    if (look === 'ink') { const g = blur(abstr(D, 'l', D.lum, q.abstract), w, h, 0.6 * sc), thr = otsu(g) + q.level, m = new Uint8Array(n);
      for (let i = 0; i < n; i++) if (g[i] < thr) m[i] = 1;
      tidy(m, w, h, minArea(D, q.clean), true); const P = pathOf(loops(m, w, h), q.smooth); return { layers: [{ d: P.d, c: 'ink' }], count: P.c }; }
    const K = kmeans(D, q.k, q.abstract), lab = simplify(K.lab, w, h, q.k, q.simplify, minArea(D, q.clean));
    if (look === 'shapes') { const layers = [{ rect: true, c: 0 }]; let count = 0;
      for (let r = 1; r < q.k; r++) { const m = new Uint8Array(n); for (let i = 0; i < n; i++) if (lab[i] >= r) m[i] = 1; const P = pathOf(loops(m, w, h), q.smooth); count += P.c; if (P.d) layers.push({ d: P.d, c: r }); }
      return { layers, count, cols: K.cols, k: q.k }; }
    const m = new Uint8Array(n), t = Math.max(2, Math.round((q.weight + 0.5) * Math.max(1, sc)));
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x;
      if ((x < w - 1 && lab[i] !== lab[i + 1]) || (y < h - 1 && lab[i] !== lab[i + w])) for (let a = 0; a < t; a++) for (let b = 0; b < t; b++) { const yy = y + a - (t >> 1), xx = x + b - (t >> 1); if (yy >= 0 && yy < h && xx >= 0 && xx < w) m[yy * w + xx] = 1; } }
    if (q.fill) for (let i = 0; i < n; i++) if (lab[i] === q.k - 1) m[i] = 1;
    tidy(m, w, h, minArea(D, q.clean), false); const P = pathOf(loops(m, w, h), q.smooth); return { layers: [{ d: P.d, c: 'ink' }], count: P.c, cov: cover(m) }; }
  const cover = (m) => { let k = 0; for (let i = 0; i < m.length; i++) k += m[i]; return k / m.length; };
  const hex2 = (c) => '#' + c.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
  const rgbOf = (h) => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  function colourOf(G, c) { if (c === 'ink') return S.ink;
    const q = prm('shapes'); if (!q.tones) return hex2(G.cols[c]);
    const a = rgbOf(PAPERS[S.paper] || '#f1ece3'), b = rgbOf(S.ink), t = c / Math.max(1, G.k - 1); return hex2(a.map((v, i) => v + (b[i] - v) * t)); }
  function paperOf(G, look) { if (look === 'shapes') return null; return PAPERS[S.paper]; }

  // ---- the panel ----
  const el = document.createElement('div'); el.className = 'pv-dip pv-studio pv-st-isstudio pv-vec'; el.hidden = true;
  el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Vector');
  el.innerHTML = `<div class="pv-dx"><div class="pv-dx-in"><div class="pv-dx-pv"><canvas></canvas><div class="pv-dx-msg"></div></div>
    <div class="pv-dx-side"><div class="pv-st-title"></div><div class="pv-st-tabs"><span class="pv-st-mode">Vector</span></div><div class="pv-st-body"></div></div></div></div>
    <button type="button" class="pv-dip-x" aria-label="Close">×</button>`;
  document.body.appendChild(el);
  const dx = el.querySelector('.pv-dx'), cv = el.querySelector('.pv-dx-pv canvas'), msg = el.querySelector('.pv-dx-msg'), body = el.querySelector('.pv-st-body'), ttl = el.querySelector('.pv-st-title');
  el.querySelector('.pv-dip-x').addEventListener('click', close);
  let W = null, pic = null, picErr = false, tok = 0, LOOK = 'line', D = null, Dk = '', G = null, Gk = '', pal = [], cmp = false, timer = 0, DD = null, hasDrawn = false;
  const work = () => { const L = S.fine ? (touch ? 1100 : 1600) : (touch ? 720 : 1000); const k = L; if (!D || Dk !== k) { D = prep(pic, L); Dk = k; Gk = ''; } return D; };
  function open(w, opt) { if (!w || isLit(w)) return; W = w; const t = ++tok; pic = null; picErr = false; D = null; G = null; Gk = ''; pal = []; LOOK = lookFor(w); DD = null; hasDrawn = false; P = {}; A = {}; fit = {}; if (!S.inkMine) S.ink = '#161514';
    if (opt && typeof opt === 'object') { if (opt.look && LK[opt.look]) LOOK = opt.look; if (opt.ink && /^#[0-9a-f]{6}$/i.test(opt.ink)) S.ink = opt.ink; if (opt.paper && opt.paper in PAPERS) S.paper = opt.paper; }   // a Studio link's settings (20 Dec 2026)
    ttl.innerHTML = esc(w.title) + '<span>' + esc([w.artist, yearOf(w)].filter(Boolean).join(', ')) + '</span>';
    el.hidden = false; document.documentElement.style.overflow = 'hidden'; msg.textContent = 'Loading the picture…'; cv.style.visibility = 'hidden'; panel();
    const dP = drawnList().then(L => L && L[w.id] ? loadImg(DRAWN_CDN + w.id + '.png').catch(() => loadImg('images/drawn/' + w.id + '.png')).then(i => { if (t === tok) { DD = prep(i, 5000); hasDrawn = true; } }).catch(() => {}) : null);
    const pP = getPic(w).then(i => { pic = i; picErr = !readable(i); }).catch(() => { picErr = true; });
    Promise.all([dP, pP]).then(() => { if (t !== tok) return; if (hasDrawn && (picErr || LOOK === 'line')) LOOK = 'drawn'; after(); }); }
  function after() { if (picErr && !hasDrawn) { msg.textContent = 'This museum’s server won’t let the picture be redrawn here. The picture itself is still free to download from its page.'; panel(); return; }
    msg.textContent = ''; cv.style.visibility = ''; const nw = picErr ? DD.w : (pic.naturalWidth || pic.width), nh = picErr ? DD.h : (pic.naturalHeight || pic.height); el.querySelector('.pv-dx-pv').style.setProperty('--ar', (nw / nh).toFixed(4));
    tuneAll(); if (picErr) { pal = []; panel(); run(); return; }
    try { const K = kmeans(work(), 6); pal = K.cols.map(hex2).filter(h => h !== '#ffffff'); } catch (e) { pal = []; } panel(); run(); }
  function tuneAll() { P = {}; fit = {}; if (!picErr) try { work(); } catch (e) {} LOOKS.forEach(l => { try { A[l.id] = autoTune(l.id); } catch (e) { A[l.id] = Object.assign({}, l.d); } }); }
  function close() { el.hidden = true; tok++; document.documentElement.style.overflow = ''; W = null; pic = null; D = null; G = null; }
  let moreOpen = false;
  function panel() { const L = LK[LOOK], q = prm(LOOK), dis = (LOOK === 'drawn' ? !DD : (!pic || picErr)) ? ' disabled' : '';
    const slH = ([k, lab, mn, mx, st]) => `<label class="pv-st-sl">${lab}<input type="range" min="${mn}" max="${mx}" step="${st}" value="${q[k]}" data-k="${k}"><output>${q[k]}</output></label>`;
    // 12 Dec 2026 (Paul: still too many options showing): one slider shows, everything else waits in More
    const sl = L.p.slice(0, 1).map(slH).join(''), slMore = L.p.slice(1).map(slH).join('');
    const sws = ['#161514'].concat(pal.filter(h => h !== '#161514')).slice(0, 7);
    const inkRow = LOOK === 'shapes' && !q.tones ? '' : `<div class="pv-st-lab">Ink</div><div class="pv-st-sws">${sws.map(h => `<button type="button" data-ink="${h}" class="${h === S.ink ? 'on' : ''}" style="background:${h}" aria-label="Ink ${h}"></button>`).join('')}</div>
      <div class="pv-st-any"><label>Any color <input type="color" data-inkc value="${S.ink}"></label></div>`;
    const extra = LOOK === 'shapes' ? `<div class="pv-st-lab">Colors</div><div class="pv-st-seg"><button type="button" data-tones="0" class="${q.tones ? '' : 'on'}">Picture</button><button type="button" data-tones="1" class="${q.tones ? 'on' : ''}">Ink tones</button></div>`
      : LOOK === 'outline' ? `<div class="pv-st-row"><button type="button" class="pv-dx-quiet${q.fill ? ' on' : ''}" data-fill>Fill the darkest</button></div>`
      : LOOK === 'line' ? `<div class="pv-st-lab">Outline</div><div class="pv-st-seg"><button type="button" data-bold="1" class="${q.bold ? 'on' : ''}">Bold</button><button type="button" data-bold="0" class="${q.bold ? '' : 'on'}">Even</button></div>` : '';
    const paper = LOOK === 'shapes' && !q.tones ? '' : `<div class="pv-st-lab">Paper</div><div class="pv-st-seg">${['cream', 'white', 'none'].map(p => `<button type="button" data-paper="${p}" class="${S.paper === p ? 'on' : ''}">${p === 'none' ? 'None' : p[0].toUpperCase() + p.slice(1)}</button>`).join('')}</div>`;
    // Vector lives in Studio as its last group (12 Dec 2026, Paul): the same row of groups; another group hands the work back to Studio
    body.innerHTML = `<div class="pv-st-seg">${GRPS.map(([v, n]) => `<button type="button" data-grp="${v}" class="${v === 'vector' ? 'on' : ''}">${n}</button>`).join('')}</div>
      <div class="pv-st-seg pv-st-looks">${LOOKS.filter(l => (l.id === 'drawn' ? hasDrawn : !picErr) || l.id === LOOK).map(l => `<button type="button" data-look="${l.id}" class="${l.id === LOOK ? 'on' : ''}" data-tip="${esc(l.s)}">${l.n}</button>`).join('')}</div>
      ${sl}
      <div class="pv-dx-acts"><button type="button" class="pv-dx-main" data-a="svg"${dis}>Download SVG</button><div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-a="png"${dis}>PNG</button><button type="button" class="pv-dx-quiet" data-cmp>Hold to compare</button></div></div>
      <details class="pv-st-fold" data-vfold${moreOpen ? ' open' : ''}><summary>More</summary>${slMore}${extra}${inkRow}${paper}
      <div class="pv-st-lab">Corners</div><div class="pv-st-seg"><button type="button" data-corn="sharp" class="${S.corners !== 'round' ? 'on' : ''}">Sharp</button><button type="button" data-corn="round" class="${S.corners === 'round' ? 'on' : ''}">Round</button></div>
      <div class="pv-st-lab">Detail</div><div class="pv-st-seg"><button type="button" data-fine="0" class="${S.fine ? '' : 'on'}">Standard</button><button type="button" data-fine="1" class="${S.fine ? 'on' : ''}">Fine</button></div>
      <div class="pv-st-row"><button type="button" class="pv-dx-quiet" data-a="copy"${dis}>Copy SVG</button><button type="button" class="pv-dx-quiet" data-a="reset" data-tip="Back to the settings fitted to this picture">Auto</button></div></details>
      <div class="pv-dx-note pv-vec-note">${noteText()}</div>`; }
  function credit() { const w = W; if (!w) return ''; return [[w.title, w.artist, yearOf(w)].filter(Boolean).join(', ') + '.', w.museum ? w.museum + '.' : '', w.photoCredit ? 'Photo: ' + w.photoCredit + '.' : '', 'Traced in The Open Artchive.'].filter(Boolean).join(' '); }
  function noteText() { const s = G ? esc(G.count.toLocaleString() + ' shapes · about ' + Math.max(1, Math.round(svgOf().length / 1024)).toLocaleString() + ' KB') + '<br>' : '';
    return s + (G && G.look === 'drawn' ? 'Lines drawn ahead of time by a trained line-drawing model (Chan, Durand and Isola, 2022), then traced here.<br>' : 'A look you pick, not a copy of the picture. Prints and engravings trace closest.<br>') + esc(credit()); }
  function schedule(ms) { clearTimeout(timer); dx.classList.add('pv-busy'); timer = setTimeout(run, ms == null ? 180 : ms); }
  function run() { const ok = LOOK === 'drawn' ? !!DD : (pic && !picErr); if (!ok || el.hidden) { dx.classList.remove('pv-busy'); return; } dx.classList.add('pv-busy');
    setTimeout(() => { try { const Dd = LOOK === 'drawn' ? DD : work(), q = prm(LOOK), key = LOOK + JSON.stringify(q) + (LOOK === 'drawn' ? 'dd' : Dk) + (S.corners || '');
        if (key !== Gk) { G = geometry(Dd, LOOK, q); G.look = LOOK; G.w = Dd.w; G.h = Dd.h; Gk = key;
          if (refit(LOOK, G)) { G = geometry(Dd, LOOK, q); G.look = LOOK; G.w = Dd.w; G.h = Dd.h; Gk = LOOK + JSON.stringify(q) + (LOOK === 'drawn' ? 'dd' : Dk) + (S.corners || ''); panel(); } }
        paint(); const nt = el.querySelector('.pv-vec-note'); if (nt) nt.innerHTML = noteText(); } catch (e) { msg.textContent = 'That didn’t work in this browser.'; }
      dx.classList.remove('pv-busy'); }, 20); }
  function draw(ctx, sc) { const look = G.look, pap = paperOf(G, look); ctx.save(); ctx.scale(sc, sc);
    for (const L of G.layers) { ctx.fillStyle = colourOf(G, L.c); if (L.rect) { if (look === 'shapes' && prm('shapes').tones && S.paper === 'none') continue; ctx.fillRect(0, 0, G.w, G.h); } else if (L.d) ctx.fill(new Path2D(L.d), 'evenodd'); }
    ctx.restore(); return pap; }
  function bg(ctx, cw, ch, look) { const pap = paperOf(G, look); if (pap) { ctx.fillStyle = pap; ctx.fillRect(0, 0, cw, ch); return; } }
  function checker(ctx, cw, ch) { const s = Math.max(8, Math.round(cw / 60)); for (let y = 0; y < ch; y += s) for (let x = 0; x < cw; x += s) { ctx.fillStyle = ((x / s + y / s) & 1) ? '#e4e1dc' : '#f7f5f2'; ctx.fillRect(x, y, s, s); } }
  function paint() { if (!G) return; cv.width = G.w; cv.height = G.h; const ctx = cv.getContext('2d'); ctx.clearRect(0, 0, G.w, G.h);
    if (cmp) { ctx.drawImage(pic, 0, 0, G.w, G.h); return; }
    if (!paperOf(G, G.look) && !(G.look === 'shapes' && !(prm('shapes').tones && S.paper === 'none'))) checker(ctx, G.w, G.h); else bg(ctx, G.w, G.h, G.look);
    draw(ctx, 1); }
  function svgOf() { if (!G) return ''; const pap = paperOf(G, G.look), cr = credit().replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    let s = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${G.w} ${G.h}" width="${G.w}" height="${G.h}"><title>${esc(W ? W.title : '')}</title><desc>${cr}</desc>`;
    if (pap) s += `<rect width="${G.w}" height="${G.h}" fill="${pap}"/>`;
    for (const L of G.layers) { const c = colourOf(G, L.c); if (L.rect) { if (G.look === 'shapes' && prm('shapes').tones && S.paper === 'none') continue; s += `<rect width="${G.w}" height="${G.h}" fill="${c}"/>`; } else if (L.d) s += `<path fill="${c}" fill-rule="evenodd" d="${L.d}"/>`; }
    return s + '</svg>'; }
  function tag() { return 'vector ' + LK[LOOK].n.toLowerCase(); }
  async function pngBlob() { const k = Math.min(2, 4000 / Math.max(G.w, G.h)), c = document.createElement('canvas'); c.width = Math.round(G.w * k); c.height = Math.round(G.h * k); const x = c.getContext('2d');
    bg(x, c.width, c.height, G.look); draw(x, k); return toBlob(c, 'image/png'); }

  // ---- input ----
  el.addEventListener('click', async (e) => { const b = e.target.closest('button'); if (!b || !el.contains(b)) return;
    if (b.dataset.grp) { if (b.dataset.grp === 'vector') return; const w = W, g = b.dataset.grp; dx.classList.add('pv-busy');
      window.pvLoad('studio').then(() => { dx.classList.remove('pv-busy'); if (el.hidden || W !== w) return; close(); window.pvStudio.open(w, 'studio', { grp: g }); }).catch(() => dx.classList.remove('pv-busy')); return; }
    if (b.dataset.look) { LOOK = b.dataset.look; panel(); schedule(0); return; }
    if (b.dataset.ink) { S.ink = b.dataset.ink; S.inkMine = false; keep(); panel(); paintSoon(); return; }
    if (b.dataset.paper) { S.paper = b.dataset.paper; keep(); panel(); paintSoon(); return; }
    if (b.dataset.tones != null) { prm('shapes').tones = +b.dataset.tones; panel(); paintSoon(); return; }
    if (b.dataset.corn) { S.corners = b.dataset.corn; keep(); Gk = ''; panel(); schedule(0); return; }
    if (b.dataset.bold != null) { fit.line = 1; prm('line').bold = +b.dataset.bold; panel(); schedule(0); return; }
    if (b.hasAttribute('data-fill')) { fit.outline = 1; const q = prm('outline'); q.fill = q.fill ? 0 : 1; panel(); schedule(0); return; }
    if (b.dataset.fine != null) { S.fine = b.dataset.fine === '1'; keep(); panel(); schedule(0); return; }
    const a = b.dataset.a; if (!a) return;
    if (a === 'reset') { P[LOOK] = Object.assign({}, A[LOOK] || LK[LOOK].d); fit[LOOK] = 1; panel(); schedule(0); return; }
    if (!G || (picErr && G.look !== 'drawn')) return;
    if (a === 'svg') { download(new Blob([svgOf()], { type: 'image/svg+xml' }), fname(W, tag(), 'svg')); flash(b, 'Saved'); }
    else if (a === 'png') { flash(b, 'Saving…'); download(await pngBlob(), fname(W, tag(), 'png')); flash(b, 'Saved'); }
    else if (a === 'copy') await copyText(svgOf(), b); });
  function paintSoon() { if (!G) return; paint(); const nt = el.querySelector('.pv-vec-note'); if (nt) nt.innerHTML = noteText(); }
  el.addEventListener('input', (e) => { const t = e.target;
    if (t.dataset.k) { fit[LOOK] = 1; prm(LOOK)[t.dataset.k] = +t.value; t.nextElementSibling.textContent = t.value; schedule(); return; }
    if (t.hasAttribute('data-inkc')) { S.ink = t.value; S.inkMine = true; keep(); paintSoon(); } });
  el.addEventListener('change', (e) => { if (e.target.hasAttribute('data-inkc')) panel(); });
  el.addEventListener('toggle', (e) => { if (e.target && e.target.hasAttribute && e.target.hasAttribute('data-vfold')) moreOpen = e.target.open; }, true);
  el.addEventListener('pointerdown', (e) => { if (!pic || picErr || !G || !e.target.closest('[data-cmp]')) return; e.preventDefault(); cmp = true; paint(); });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => el.addEventListener(ev, (e) => { if (!cmp) return; if (ev !== 'pointerleave' || (e.target.closest && e.target.closest('[data-cmp]'))) { cmp = false; paint(); } }, true));
  document.addEventListener('keydown', (e) => {
    if (el.hidden) return;
    if (e.target.closest && e.target.closest('input')) { if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); } return; }
    if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); close(); }
    else if (['ArrowLeft', 'ArrowRight', ' ', 'j', 'k', 's', 'd', '/', '?', 'c', 'l'].includes(e.key)) e.stopImmediatePropagation();
  }, true);

  // the icon is in pvDoors (index.html); this file loads on the first click
  if (typeof closeLightbox === 'function') { const c = closeLightbox; closeLightbox = function () { if (!el.hidden) close(); return c.apply(this, arguments); }; }
  // the Studio room's "Put on the table": the drawing on its paper, about 1,400 px on its long side (20 Dec 2026)
  async function result() { if (!G || !W) return null; const k = Math.min(2, 1400 / Math.max(G.w, G.h)), c = document.createElement('canvas'); c.width = Math.round(G.w * k); c.height = Math.round(G.h * k); const x = c.getContext('2d'); x.fillStyle = '#f1ece3'; x.fillRect(0, 0, c.width, c.height);
    bg(x, c.width, c.height, G.look); draw(x, k); return { cv: c, tag: 'Vector ' + LK[LOOK].n.toLowerCase() }; }
  window.pvVector = { result, _trace: (m, w, h, sm) => pathOf(loops(m, w, h), sm), open, close, svg: svgOf, get state() { return { look: LOOK, S, G, P, A, M: D && D.M, D: D && { w: D.w, h: D.h } }; }, LOOKS };
})();
