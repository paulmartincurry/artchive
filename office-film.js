// Videos for posts on the Calendar (Paul, 23 Dec 2026: "add video and anything and everything else it needs"). A post with
// `kind: 'video'` is one 1080 x 1920 film, drawn on a canvas from the same works, words and end card as its slides, so the
// preview in the office is the file that goes out. Encoding happens in this browser (H.264 and AAC, WebCodecs) and
// office-mp4.js puts the .mp4 together; nothing is sent anywhere until the post is locked.
// Fields on the post, all optional:
//   say   {id: words}   on screen from that work until the next words
//   secs  {id: seconds} how long that work holds
//   move  {id: 'across'} the camera travels across the picture; without it the whole work is shown with a slow push
//   boxes               Look closer: the camera goes from the whole work into each detail
//   fold  {open, end}   the name folds shut (the open art archives, THE OPEN ARTCHIVE) as the first or the last shot
//   end                 a line on the last shot, `solo` no last shot, `cov` the work whose frame is the cover
// The networks lay their buttons over the top 200 and bottom 400 pixels, so words and labels keep clear of both.
(function () {
  const O = window.OFF; if (!O || !O.kit) return;
  const K = O.kit, W = 1080, H = 1920, FPS = 30, INK = '#eceae4', SOFT = '#9e9a92', BG = '#0b0b0c';
  const TOP = 220, LOW = 1450, SERIF = (n, w) => `${w || 500} ${n}px "Cormorant Garamond"`;
  const ease = t => t <= 0 ? 0 : t >= 1 ? 1 : t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const black = x => { x.globalAlpha = 1; x.fillStyle = BG; x.fillRect(0, 0, W, H); };

  // ---- shots: each has its seconds and draws itself at u seconds in ----
  // the camera is a window on the picture: its middle, and how many picture pixels fit across the 1080
  function views(im, a, how, boxes) { const iw = im.naturalWidth, ih = im.naturalHeight, r = W / a.h, fit = Math.max(iw * W / (W - 120), ih * r), fill = Math.min(iw, ih * r);
    const whole = { x: iw / 2, y: ih / 2, w: fit };
    // wide pictures left to right, the rest foot to head, then back to the whole
    if (how === 'across') { const w = fill * 0.62, h = w / r; return iw / ih > 1.25 ? [{ x: w / 2, y: ih / 2, w }, { x: iw - w / 2, y: ih / 2, w }, whole] : [{ x: iw / 2, y: ih - h / 2, w }, { x: iw / 2, y: h / 2, w }, whole]; }
    if (boxes && boxes.length) return [whole].concat(boxes.map(b => { const w = Math.min(fill, Math.max(b[2] * iw, b[3] * ih * r) * 1.08), h = w / r;
      return { x: Math.max(w / 2, Math.min(iw - w / 2, (b[0] + b[2] / 2) * iw)), y: Math.max(h / 2, Math.min(ih - h / 2, (b[1] + b[3] / 2) * ih)), w }; }));
    return [whole, { x: iw / 2, y: ih / 2, w: fit * 0.96 }]; }
  function look(x, im, a, v) { const k = W / v.w; x.save(); x.beginPath(); x.rect(0, a.y, W, a.h); x.clip(); x.imageSmoothingQuality = 'high';
    x.drawImage(im, W / 2 - v.x * k, a.y + a.h / 2 - v.y * k, im.naturalWidth * k, im.naturalHeight * k); x.restore(); }
  const mix = (a, b, t) => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, w: a.w * Math.pow(b.w / a.w, t) });
  function lines(x, t, size, max) { let fs = size, ls; do { x.font = SERIF(fs); ls = K.wrap(x, t, W - 180); fs -= 4; } while (ls.length > max && fs > 34); return [ls, fs + 4]; }
  function artShot(w, im, secs, say, how, boxes) { return { secs, draw(x, u) { black(x); let top = TOP;
      if (say) { const [ls, fs] = lines(x, say, 76, 3); x.fillStyle = INK; ls.forEach((l, i) => x.fillText(l, 60, TOP + 60 + i * fs * 1.12)); top = TOP + 60 + (ls.length - 1) * fs * 1.12 + 54; }
      const a = { y: top, h: LOW - top }, V = views(im, a, how, boxes); let v;
      if (boxes && boxes.length) { const step = secs / V.length, i = Math.min(V.length - 1, Math.floor(u / step)), go = Math.min(1.1, step * 0.45); v = i ? mix(V[i - 1], V[i], ease((u - i * step) / go)) : V[0]; }
      else if (how === 'across') { const c = secs * 0.68; v = u < c ? mix(V[0], V[1], 0.5 - Math.cos(Math.PI * u / c) / 2) : mix(V[1], V[2], ease((u - c) / (secs * 0.22))); }
      else v = mix(V[0], V[1], u / secs);
      look(x, im, a, v);
      x.fillStyle = INK; x.font = SERIF(42); let t = K.wrap(x, w.title, W - 180); if (t.length > 1) t = K.wrap(x, w.title.replace(/ \(.*$/, ''), W - 180); x.fillText(t.length > 1 ? t[0].replace(/[\s,;:(—–-]+$/, '') + '…' : t[0], 60, LOW + 62);
      x.fillStyle = SOFT; x.font = '400 26px Inter'; x.fillText(K.wrap(x, [w.artist, w.dateLabel].filter(Boolean).join(' · '), W - 180)[0], 60, LOW + 104); } }; }
  function wordShot(t, secs) { return { secs, draw(x) { black(x); const [ls, fs] = lines(x, t, 112, 6); x.fillStyle = INK; const y = (TOP + LOW) / 2 - ls.length * fs * 1.12 / 2 + fs * 0.8; ls.forEach((l, i) => x.fillText(l, 72, y + i * fs * 1.12)); } }; }
  function lineShot(w, secs) { const d = O.det(w), tr = w.translator || d.translator, t = String(w.hook || '').trim().replace(/\s*--\s*/g, '—');
    return { secs, draw(x) { black(x); const [ls, fs] = lines(x, t, 82, 11), h = ls.length * fs * 1.26; x.fillStyle = INK; let y = (TOP + LOW - h) / 2 + fs * 0.8; ls.forEach(l => { x.fillText(l, 72, y); y += fs * 1.26; });
      x.fillStyle = SOFT; x.font = '400 28px Inter'; y += 24; [[w.artist, w.title].filter(Boolean).join(' · '), tr ? 'Translated by ' + tr : ''].filter(Boolean).forEach(s => { x.fillText(K.wrap(x, s, W - 200)[0], 72, y); y += 42; }); } }; }
  function fieldShot(p, secs) { const [r, g, b] = O.rgb(p.hex), ink = (0.299 * r + 0.587 * g + 0.114 * b) / 255 > 0.55 ? '#161514' : '#f1ece3';
    return { secs, draw(x, u) { x.fillStyle = p.hex; x.fillRect(0, 0, W, H); x.fillStyle = ink; const [ls, fs] = lines(x, p.title, 190, 3); const y = 960 - (ls.length - 1) * fs; ls.forEach((l, i) => x.fillText(l, 66, y + i * fs));
      if (u >= secs * 0.35) { x.font = '500 46px Inter'; x.fillText(p.hex.toUpperCase(), 74, 960 + 96); } } }; }
  // THE OPEN ART ARCHIVES closes up into THE OPEN ARTCHIVE, letter by letter widths, always centered
  const NAME = [...'THE OPEN ART ARCHIVES'], GONE = i => (i >= 12 && i <= 14) || i === 20;
  function name(x, y, fs, t) { x.font = SERIF(fs); const sp = fs * 0.3, q = ease(t), ws = NAME.map((c, i) => (x.measureText(c).width + sp) * (GONE(i) ? 1 - q : 1)); let cx = (W - ws.reduce((a, b) => a + b, 0) + sp) / 2; x.fillStyle = INK;
    NAME.forEach((c, i) => { x.globalAlpha = GONE(i) ? Math.max(0, 1 - q * 1.7) : 1; x.fillText(c, cx, y); cx += ws[i]; }); x.globalAlpha = 1; }
  function foldShot(secs) { return { secs, draw(x, u) { black(x); const z = 1 + 0.05 * ease(u / secs); x.save(); x.translate(W / 2, 900); x.scale(z, z); x.translate(-W / 2, -900); name(x, 915, 46, (u - 0.7) / 0.8); x.restore(); } }; }
  function foldEnd(line, arch, secs) { return { secs, draw(x, u) { black(x); const y = 960;
      if (line) { const [ls, fs] = lines(x, line, 76, 2); x.fillStyle = INK; x.textAlign = 'center'; ls.forEach((l, i) => x.fillText(l, W / 2, y - 300 + i * fs * 1.12)); x.textAlign = 'left'; }
      if (u >= 0.45) name(x, y + 92, 46, (u - 1.0) / 0.7);
      if (arch && u > 1.7) { x.globalAlpha = Math.min(1, (u - 1.7) / 0.3); x.drawImage(arch, W / 2 - 80, y - 160, 160, 160); x.globalAlpha = 1; } } }; }
  const still = (c, secs) => ({ secs, draw(x, u) { black(x); x.globalAlpha = Math.min(1, 0.001 + u / 0.25); x.drawImage(c, 0, 0); x.globalAlpha = 1; } });

  // ---- the film of a post ----
  // `ws` [{id, w}] in order, `pic(w, big)` loads a picture, `lit(w)`. Seconds nobody set come from what the shot has to say.
  const read = t => Math.min(9, 1.2 + String(t || '').split(/\s+/).length / 3.2);
  function secsOf(p, id, w, i, n) { const s = p.secs && +p.secs[id]; if (s > 0) return Math.min(20, s); if (w.card) return Math.max(1.4, read(w.card)); if (O.isLit(w)) return read(w.hook);
    if (p.series === 'lookcloser' && !i) return 2.4 * (1 + (p.boxes || []).length); if (n === 1) return 6; if (p.series === 'colour') return i ? 1 : 4.5; return n > 6 ? 1.4 : 2; }
  async function make(p, ws, pic) { await K.fontsReady(); await Promise.all(['500 40px "Cormorant Garamond"', '500 40px Inter'].map(f => document.fonts.load(f).catch(() => 0)));
    const S = [], n = ws.length; let say = '', bad = 0; const add = (s, id) => { s.id = id; S.push(s); };
    if (p.fold && p.fold.open) add(foldShot(2.4)); if (p.series === 'colour' && p.hex) add(fieldShot(p, 1.8));
    const ims = await Promise.all(ws.map(({ id, w }, i) => w.card || (O.isLit(w) && !w.own) ? null : pic(w, !w.own && ((p.move || {})[id] || (!i && p.series === 'lookcloser'))).catch(() => null)));
    ws.forEach(({ id, w }, i) => { const secs = secsOf(p, id, w, i, n); if (w.card) { say = ''; return add(wordShot(w.card, secs), id); } if (!w.own && O.isLit(w)) { say = ''; return add(lineShot(w, secs), id); }
      if (p.say && p.say[id]) say = p.say[id]; if (!ims[i]) return bad++; add(artShot(w, ims[i], secs, say, (p.move || {})[id], !i && p.series === 'lookcloser' ? p.boxes : null), id); });
    if (S.length && !p.solo) { if (p.fold && p.fold.end) add(foldEnd(p.end, await K.loadImg('favicon.svg').catch(() => null), 3.4)); else add(still(await K.endCard(W, H, p.end), 2.2)); }
    let t = 0; S.forEach(s => { s.at = t; t += s.secs; });
    const pick = S.find(s => s.id && s.id === p.cov) || S.find(s => { const e = ws.find(z => z.id === s.id); return e && !e.w.card; }) || S[0];
    return { secs: t, bad, shots: S, cover: pick ? pick.at + Math.min(pick.secs / 2, 1) : 0,
      draw(x, u) { x.textBaseline = 'alphabetic'; x.textAlign = 'left'; let s = S[0]; for (const q of S) if (q.at <= u + 1e-6) s = q; if (s) s.draw(x, Math.min(s.secs, Math.max(0, u - s.at))); } }; }

  // ---- the file ----
  let lib = null; const muxer = () => window.Mp4Muxer ? Promise.resolve() : lib || (lib = new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'office-mp4.js'; s.onload = ok; s.onerror = () => { lib = null; no('The video maker did not load'); }; document.head.appendChild(s); }));
  const V = { codec: 'avc1.640028', width: W, height: H, bitrate: 9e6, framerate: FPS }, A = { codec: 'mp4a.40.2', sampleRate: 48000, numberOfChannels: 2, bitrate: 128000 };
  const can = async () => !!window.VideoEncoder && (await VideoEncoder.isConfigSupported(V).catch(() => ({}))).supported === true;
  // the sound cut to the film with a short fade at the end; silence when there is none, because some players and networks want a track
  async function pcm(file, secs) { const c = new OfflineAudioContext(2, Math.ceil(secs * A.sampleRate), A.sampleRate); if (file) { let b; try { b = await c.decodeAudioData(await file.arrayBuffer()); } catch (e) { throw 'That sound file could not be read'; }
      const s = c.createBufferSource(), g = c.createGain(); s.buffer = b; s.connect(g); g.connect(c.destination); g.gain.setValueAtTime(1, Math.max(0, secs - 0.8)); g.gain.linearRampToValueAtTime(0, secs); s.start(); } return c.startRendering(); }
  async function encode(film, sound, tick) { if (!await can()) throw 'This browser can’t make a video. Open the office in Chrome'; await muxer();
    const sings = !!window.AudioEncoder && (await AudioEncoder.isConfigSupported(A).catch(() => ({}))).supported === true; if (sound && !sings) throw 'This browser can’t add sound. Open the office in Chrome';
    const target = new Mp4Muxer.ArrayBufferTarget(), mux = new Mp4Muxer.Muxer({ target, fastStart: 'in-memory', video: { codec: 'avc', width: W, height: H, frameRate: FPS }, audio: sings ? { codec: 'aac', numberOfChannels: 2, sampleRate: A.sampleRate } : undefined });
    let err = null; const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d', { alpha: false }), n = Math.round(film.secs * FPS);
    const ve = new VideoEncoder({ output: (c, m) => mux.addVideoChunk(c, m), error: e => err = e }); ve.configure(V);
    try { for (let i = 0; i < n; i++) { if (err) throw err; film.draw(x, i / FPS); const f = new VideoFrame(cv, { timestamp: Math.round(i * 1e6 / FPS), duration: Math.round(1e6 / FPS) }); ve.encode(f, { keyFrame: i % (FPS * 2) === 0 }); f.close();
        while (ve.encodeQueueSize > 6 && !err) await new Promise(r => { ve.addEventListener('dequeue', r, { once: true }); setTimeout(r, 500); }); if (tick && i % 15 === 0) { tick(i / n); await new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); }); } }
      await ve.flush();
      if (sings) { const b = await pcm(sound, n / FPS), L = b.getChannelData(0), R = b.getChannelData(b.numberOfChannels > 1 ? 1 : 0), ae = new AudioEncoder({ output: (c, m) => mux.addAudioChunk(c, m), error: e => err = e }); ae.configure(A);
        for (let i = 0; i < b.length; i += 4800) { const k = Math.min(4800, b.length - i), d = new Float32Array(k * 2); d.set(L.subarray(i, i + k)); d.set(R.subarray(i, i + k), k); const a = new AudioData({ format: 'f32-planar', sampleRate: A.sampleRate, numberOfFrames: k, numberOfChannels: 2, timestamp: Math.round(i * 1e6 / A.sampleRate), data: d }); ae.encode(a); a.close(); }
        await ae.flush(); ae.close(); }
      if (err) throw err; } catch (e) { throw typeof e === 'string' ? e : 'The video could not be made'; } finally { if (ve.state !== 'closed') ve.close(); }
    mux.finalize(); return new Blob([target.buffer], { type: 'video/mp4' }); }

  // ---- files of his own (a video, a sound) wait in this browser until the post goes up ----
  const db = () => new Promise((ok, no) => { const r = indexedDB.open('officeFilm', 1); r.onupgradeneeded = () => r.result.createObjectStore('f'); r.onsuccess = () => ok(r.result); r.onerror = () => no('This browser would not keep the file'); });
  const tx = async (mode, f) => { const d = await db(); return new Promise((ok, no) => { const t = d.transaction('f', mode), r = f(t.objectStore('f')); t.oncomplete = () => { ok(r && r.result); d.close(); }; t.onabort = t.onerror = () => { no('This browser would not keep the file'); d.close(); }; }); };
  const keep = (k, file) => tx('readwrite', s => s.put(file, k)), get = k => tx('readonly', s => s.get(k)).catch(() => null), forget = k => tx('readwrite', s => s.delete(k)).catch(() => {});

  // ---- the player in the editor: the film itself, drawn live ----
  function player(el, film, sound) { const c = document.createElement('canvas'); c.width = W / 2; c.height = H / 2; const x = c.getContext('2d'); let t = film.cover, on = false, from = 0, au = null; const url = sound ? URL.createObjectURL(sound) : null; if (url) au = new Audio(url);
    const bar = document.createElement('div'); bar.className = 'row pl'; bar.innerHTML = `<button class="quiet" type="button">Play</button><input type="range" min="0" max="${film.secs.toFixed(2)}" step="0.01" aria-label="Where in the video"><span class="cap"></span>`;
    const [b, r, s] = bar.children, show = () => { x.setTransform(0.5, 0, 0, 0.5, 0, 0); film.draw(x, t); r.value = t; s.textContent = t.toFixed(1) + ' of ' + film.secs.toFixed(1) + ' s'; };
    const stop = () => { on = false; b.textContent = 'Play'; if (au) au.pause(); }, step = now => { if (!on) return; if (!c.isConnected) { stop(); if (url) URL.revokeObjectURL(url); return; } t = (now - from) / 1000; if (t >= film.secs) { t = film.secs - 0.01; stop(); } show(); requestAnimationFrame(step); };
    const play = () => { if (on) return stop(); on = true; if (t >= film.secs - 0.05 || t === film.cover) t = 0; from = performance.now() - t * 1000; b.textContent = 'Pause'; if (au) { au.currentTime = t; au.play().catch(() => {}); } requestAnimationFrame(step); };
    b.onclick = e => { e.stopPropagation(); play(); }; c.onclick = play; r.oninput = () => { stop(); t = +r.value; show(); }; el.append(c, bar); show(); }

  O.film = { make, encode, can, player, keep, get, forget, secsOf };
})();
