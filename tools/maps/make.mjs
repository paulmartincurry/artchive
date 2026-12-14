import * as d3 from 'd3-geo'; import fs from 'fs';
const P = JSON.parse(fs.readFileSync('proj.json'));
const proj = d3.geoEqualEarth().scale(P.scale).translate(P.translate);
const G = JSON.parse(fs.readFileSync('ours.geojson'));
const by = {};
for (const f of G.features) (by[f.properties.c] = by[f.properties.c] || []).push(f.geometry);
function rings(geom) {   // projected rings, clipped by d3 at the antimeridian
  const out = []; let cur = null;
  d3.geoPath(proj, { moveTo(x, y) { cur = [[x, y]]; out.push(cur); }, lineTo(x, y) { cur.push([x, y]); }, closePath() {}, arc() {} })(geom);
  return out;
}
function rdp(pts, eps) {
  if (pts.length < 4) return pts;
  const keep = new Uint8Array(pts.length); keep[0] = keep[pts.length - 1] = 1; const st = [[0, pts.length - 1]];
  while (st.length) { const [a, b] = st.pop(); const [ax, ay] = pts[a], [bx, by] = pts[b]; const dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy) || 1e-9;
    let mi = -1, md = 0; for (let i = a + 1; i < b; i++) { const d = Math.abs(dy * pts[i][0] - dx * pts[i][1] + bx * ay - by * ax) / L; if (d > md) { md = d; mi = i; } }
    if (md > eps) { keep[mi] = 1; st.push([a, mi], [mi, b]); } }
  return pts.filter((_, i) => keep[i]);
}
const area = r => { let s = 0; for (let i = 0; i < r.length; i++) { const [x1, y1] = r[i], [x2, y2] = r[(i + 1) % r.length]; s += x1 * y2 - x2 * y1; } return Math.abs(s / 2); };
const bbox = r => r.reduce((b, [x, y]) => [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)], [1e9, 1e9, -1e9, -1e9]);
const ALL = new Set(['Indonesia', 'Philippines', 'Japan', 'Greece', 'Malaysia']);   // archipelagos: frame every big island
const out = {}; let pts = 0;
for (const [c, geoms] of Object.entries(by)) {
  const R = geoms.flatMap(rings).filter(r => r.length > 2);
  const bbs = R.map(bbox), ars = R.map(area); const mi = ars.indexOf(Math.max(...ars)); const m = bbs[mi], w = m[2] - m[0], h = m[3] - m[1];
  const ex = [m[0] - w * .4 - .5, m[1] - h * .4 - .5, m[2] + w * .4 + .5, m[3] + h * .4 + .5];
  let box = m.slice();
  if (ALL.has(c)) bbs.forEach((b, i) => { if (Math.max(b[2] - b[0], b[3] - b[1]) > Math.max(w, h) / 12) ex.splice(0, 4, -1e9, -1e9, 1e9, 1e9); });
  bbs.forEach(b => { const cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2; if (cx > ex[0] && cx < ex[2] && cy > ex[1] && cy < ex[3]) box = [Math.min(box[0], b[0]), Math.min(box[1], b[1]), Math.max(box[2], b[2]), Math.max(box[3], b[3])]; });
  const size = Math.max(box[2] - box[0], box[3] - box[1]), eps = Math.max(0.004, size / 450), dig = eps < 0.01 ? 3 : eps < 0.1 ? 2 : 1, f = v => +v.toFixed(dig);
  // drop specks too small to see when the country fills the frame
  const d = R.filter(r => { const b = bbox(r); return Math.max(b[2] - b[0], b[3] - b[1]) > size / 150; }).map(r => { let fi = 0, fd = -1; r.forEach((q, i) => { const dd = Math.hypot(q[0] - r[0][0], q[1] - r[0][1]); if (dd > fd) { fd = dd; fi = i; } }); const s = rdp(r.slice(0, fi + 1), eps).concat(rdp(r.slice(fi).concat([r[0]]), eps).slice(1, -1)); pts += s.length; const q = s.map(p => [Math.round(p[0] * 10 ** dig), Math.round(p[1] * 10 ** dig)]); let o = 'M' + f(q[0][0] / 10 ** dig) + ' ' + f(q[0][1] / 10 ** dig) + 'l';
    const n = v => { const t = String(+(v / 10 ** dig).toFixed(dig)).replace(/^(-?)0\./, '$1.'); return t; };
    for (let i = 1; i < q.length; i++) { const dx = q[i][0] - q[i - 1][0], dy = q[i][1] - q[i - 1][1]; if (!dx && !dy) continue; const a = n(dx), b = n(dy); o += (i > 1 && !a.startsWith('-') ? ' ' : '') + a + (b.startsWith('-') ? '' : ' ') + b; }
    return o + 'z'; }).join('');
  out[c] = { d, b: box.map(v => +v.toFixed(2)) };
  if (box[2] - box[0] > 400) console.log('WIDE', c);
}
// region frames, drawn by hand in longitude and latitude, so a region opens on its land and not on Russia's far east
const RB = { 'Europe': [-25, 34, 45, 71], 'North America': [-140, 14, -52, 72], 'Latin America & Caribbean': [-118, -56, -34, 33],
  'Middle East & North Africa': [-18, 12, 63, 43], 'Africa': [-18, -35, 52, 20], 'South Asia': [60, 5, 98, 37], 'Central Asia': [46, 34, 120, 55],
  'East Asia': [73, 18, 146, 50], 'Southeast Asia': [92, -11, 141, 28], 'Oceania': [112, -48, 180, 0] };
const regions = {};
for (const [r, [x0, y0, x1, y1]] of Object.entries(RB)) { let b = [1e9, 1e9, -1e9, -1e9];
  for (let i = 0; i <= 20; i++) for (let j = 0; j <= 20; j++) { const q = proj([x0 + (x1 - x0) * i / 20, y0 + (y1 - y0) * j / 20]); b = [Math.min(b[0], q[0]), Math.min(b[1], q[1]), Math.max(b[2], q[0]), Math.max(b[3], q[1])]; }
  regions[r] = b.map(v => +v.toFixed(1)); }
fs.writeFileSync('countries.json', JSON.stringify({ regions, countries: out }));
console.log(Object.keys(out).length, pts, fs.statSync('countries.json').size);
