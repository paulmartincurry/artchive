// Posts on the Calendar (Paul, 22 Dec 2026: "a calendar with a built in social media manager ... once it's locked in the
// cal it's done, I never have to open other apps"). Suggested posts for the month come from desk/posts-YYYY-MM.json
// (written by the month prep, tools/desk/README.md); a month without one gets a few drawn from its letters and maker
// days. Click one: its slides and caption are made, to take, change, swap or throw out. "New post" starts from nothing.
// Lock it and it is done: the slides are drawn here, uploaded to Buffer and scheduled on each network (Buffer, free
// plan: Paul's pick, 22 Dec 2026). The free plan holds ten waiting posts a channel, so the rest wait here, locked, and
// go up in date order each time the Calendar opens. Without a Buffer key a locked post just waits.
// What Paul changed or locked is kept with the Calendar's other marks (CAL.social in office-cal.js, which travels in
// the Buttondown newsletter's metadata); untouched suggestions are not stored.
// A post is a set of slides or, with `kind: 'video'`, one film made in the browser (office-film.js, 23 Dec 2026), or a clip
// of Paul's own (`clip`). Instagram gets a film as a reel; a pin stays a picture.
// Buffer's servers refuse calls from other sites' pages, so they go through openartchive.com/_bf/ (two rewrites in
// tools/vercel/openartchive.vercel.json). Times are Chicago's.
(function () {
  const O = window.OFF; if (!O || !O.kit || !O.film) return;
  const $ = id => document.getElementById(id), esc = O.esc, store = O.store, K = O.kit, F = O.film;
  const FILES = 'https://files.openartchive.com/', TZ = 'America/Chicago', DUE = 40, MAX = 10, MAXT = { ig: 2200, sto: 2200, tt: 4000, pin: 500 };
  const SERIES = { hits: 'Greatest hits', lookcloser: 'Look closer', colour: 'Color', deepcut: 'Deep cut', own: 'Post' };
  const NET = { ig: ['Instagram', 'instagram'], sto: ['Instagram story', 'instagram'], tt: ['TikTok', 'tiktok'], pin: ['Pinterest', 'pinterest'] };
  const BOARDS = ['Dark and dramatic art', 'Vintage posters', 'Japanese woodblock prints', 'Botanical and natural history illustration', 'Art Nouveau', 'Pattern and ornament', 'Old maps and charts', 'Storybook illustration', 'Landscape and sea paintings', 'Portraits in art', 'Myths, saints and monsters', 'Art by color', 'Public domain art to print', 'Public Domain Day 2027'];
  // where a suggestion came from, when a day holds more than one kind (Paul, 22 Dec 2026: his launch-week posts beside the desk's)
  const FROM = { launch: ['Launch', 'From your launch doc'], pin: ['Pin', 'From your launch doc, not reviewed yet'], desk: ['Desk', "The desk's earlier suggestion"] };
  const FILE = {}; let open = null, msg = '', busy = false, BUF = null, drawN = 0;
  const saved = () => (O.cal.state.social = O.cal.state.social || {});
  const clone = x => JSON.parse(JSON.stringify(x));
  const today = () => new Intl.DateTimeFormat('en-CA', { timeZone: TZ }).format(new Date());
  const t12 = t => { const [h, m] = t.split(':').map(Number); return ((h + 11) % 12 + 1) + (m ? ':' + String(m).padStart(2, '0') : '') + (h < 12 ? ' am' : ' pm'); };
  // a wall time in Chicago as an instant, whatever clock this browser keeps
  function due(date, time) { const want = Date.parse(date + 'T' + time + ':00Z'); let t = want;
    for (let i = 0; i < 2; i++) { const p = {}; new Intl.DateTimeFormat('en-US', { timeZone: TZ, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' }).formatToParts(new Date(t)).forEach(x => p[x.type] = x.value);
      t += want - Date.parse(`${p.year}-${p.month}-${p.day}T${p.hour}:${p.minute}:00Z`); }
    return new Date(t); }

  // ---- what is suggested ----
  function need(ms, jobs, get) { ms.forEach(m => { if (!(m in FILE)) { FILE[m] = null; jobs.push(get('desk/posts-' + m + '.json').then(j => { FILE[m] = (j && j.posts) || []; })); } }); }
  const art = ids => (ids || []).filter(i => O.byId[i] && !O.isLit(O.byId[i]));
  // no file for the month: the color letters, and up to one maker day a week with enough work to show
  function auto(m) { const out = [], weeks = {};
    O.cal.letters().filter(l => l.date.slice(0, 7) === m && l.kind === 'colour' && l.hex && art(l.ids).length > 3).forEach(l => out.push({ id: l.date + '-colour', date: l.date, at: '18:00', tt: '19:00', series: 'colour', title: l.name, hex: l.hex, ids: art(l.ids).slice(0, 8), board: 'Art by color',
      caption: `The color of the week is ${String(l.name).toLowerCase()}, ${l.hex}.\n\nSee every work in this color at openartchive.com`, why: 'The evening of the letter.' }));
    for (let d = 1; d <= 31; d++) { const s = m + '-' + String(d).padStart(2, '0'), w = O.cal.weekOf(s); if (weeks[w]) continue;
      const x = O.cal.specials(s).find(e => e.c === 'maker' && e.q); if (!x) continue;
      const ids = O.W.filter(a => !O.isLit(a) && !a.isDetail && !a.euFree && !O.det(a).euFree && O.norm(a.artist) === O.norm(x.q)).sort((a, b) => (b.taste || 0) - (a.taste || 0)).slice(0, 6).map(a => a.id); if (ids.length < 4) continue;
      weeks[w] = 1; out.push({ id: s + '-hits', date: s, at: '09:00', tt: '19:00', series: 'hits', title: x.q, ids, caption: x.t + '.\n\nAll of these are free to use, full size, at openartchive.com', why: 'A maker day.' }); }
    return out; }
  function all() { const S = saved(), out = {};
    Object.keys(FILE).forEach(m => { const f = FILE[m]; if (f) (f.length ? f : O.W.length ? auto(m) : []).forEach(p => out[p.id] = p); });
    Object.keys(S).forEach(id => { if (S[id].gone) delete out[id]; else out[id] = S[id]; });
    return Object.values(out); }
  const norm = p => { p = clone(p); p.on = p.on || { ig: 1, tt: 1, pin: 1 }; p.at = p.at || '09:00'; p.sto = p.sto || p.at; p.tt = p.tt || p.at; p.pin = p.pin || p.at; p.ids = p.ids || []; p.board = p.board || BOARDS[BOARDS.length - 1]; return p; };
  // a post may name works that are not on the site yet (`recs`: id → {title, artist, dateLabel, museum, imageUrl}); once a
  // work with that title and maker lands, the site's own record takes over. A rec with `card` is a slide of words alone.
  const landed = {};
  function work(p, i) { const own = O.byId[i], r = (p.recs || {})[i]; if (own || !r || r.card) return own || (r && Object.assign({ id: i, title: r.card, artist: '' }, r));
    const w = landed[i] || O.W.find(w => !O.isLit(w) && w.title === r.title && w.artist === r.artist); if (w) return landed[i] = w; return Object.assign({ id: i, soon: 1 }, r); }
  const thumb = w => w.soon ? w.imageUrl : FILES + 'screen/' + w.id + '.webp';
  const find = id => { const p = all().find(x => x.id === id); return p ? norm(p) : null; };
  const nets = p => Object.keys(NET).filter(n => p.on[n]);
  // idea · locked (waiting) · in (every network has it) · sent · bad
  function state(p) { if (!p.lock) return 'idea'; if (p.err) return 'bad'; const b = p.bf || {}, n = nets(norm(p)).filter(x => b[x] || !BUF || BUF.ch[x]);   // a network that isn't connected doesn't hold it up
    if (n.length && n.every(x => b[x])) return n.every(x => p.st && p.st[x] === 'sent') ? 'sent' : 'in'; return 'locked'; }
  const WORD = { idea: 'Suggested', locked: 'Locked', in: 'Scheduled', sent: 'Posted', bad: 'Needs a look' };
  const on = d => all().filter(p => p.date === d && (p.lock || d >= today())).sort((a, b) => a.at < b.at ? -1 : 1);
  const name = p => SERIES[p.series] + ': ' + (p.title || 'untitled');
  function cell(d) { return on(d).map(p => { const s = state(p); return `<i class="po ${{ idea: '', locked: 'lk', in: 'in', sent: 'in', bad: 'bad' }[s]}" data-po="${esc(p.id)}" title="${esc(WORD[s] + ' · ' + t12(p.at) + ' · ' + name(p))}">${s === 'idea' ? '' : s === 'bad' ? '! ' : '✓ '}${FROM[p.from] ? FROM[p.from][0] + ': ' : ''}${esc(p.title || 'Post')}</i>`; }).join(''); }
  function week(w) { const e = new Date(Date.parse(w) + 6 * 864e5).toISOString().slice(0, 10), a = all().filter(p => p.date >= w && p.date <= e), l = a.filter(p => p.lock).length; return a.length ? `${l}/${a.length} posts` : ''; }
  function day(d) { return on(d).map(p => { const s = state(p); return `<li><span class="cap">${WORD[s]} · ${t12(p.at)}</span><div>${esc(name(p))}<small>${esc([FROM[p.from] ? FROM[p.from][1] + '.' : '', p.err || p.why || ''].filter(Boolean).join(' '))}</small></div><button data-po="${esc(p.id)}"${open && open.id === p.id ? ' class="on"' : ''}>Open</button></li>`; }); }

  // ---- the slides ----
  const W = 1080, H = 1350, cache = {};
  function pic(w, big) { if (w.soon) return cache[w.id] || (cache[w.id] = K.loadImg(w.imageUrl).catch(e => { delete cache[w.id]; throw e; })); const k = w.id + (big ? 'v' : ''); return cache[k] || (cache[k] = (big ? K.loadImg(FILES + 'vault/' + w.id + '.jpg', 40000).catch(() => pic(w)) : K.loadImg(FILES + 'screen/' + w.id + '.webp').catch(() => K.loadImg(O.img(w)))).catch(e => { delete cache[k]; throw e; })); }
  const cv = (w, h, bg) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.fillStyle = bg || '#0b0b0c'; x.fillRect(0, 0, w, h); x.textBaseline = 'alphabetic'; return [c, x]; };
  const inkOn = hex => { const [r, g, b] = O.rgb(hex); return (0.299 * r + 0.587 * g + 0.114 * b) / 255 > 0.55 ? '#161514' : '#f1ece3'; };
  const mark = (x, w, h, col) => { x.fillStyle = col || '#eceae4'; x.font = '500 22px "Cormorant Garamond"'; K.track(x, 'THE OPEN ARTCHIVE', w - 60, h - 58, 6, 'right'); };
  // brand book, 12: the work whole, matted on black, its label under it at the left, the wordmark at the right
  async function plate(w, w0, h0, hex, say) { const im = await pic(w), [c, x] = cv(w0, h0), foot = 176; let top = 60;
    if (say) { x.fillStyle = '#eceae4'; x.font = '500 58px "Cormorant Garamond"'; K.wrap(x, say, w0 - 120).forEach(l => { x.fillText(l, 60, top + 48); top += 66; }); top += 24; }
    K.contain(x, im, 60, top, w0 - 120, h0 - top - foot - 30);
    let lx = 60; if (hex) { x.fillStyle = hex; x.fillRect(60, h0 - foot + 22, 34, 34); if (inkOn(hex) !== '#161514') { x.strokeStyle = '#6b6760'; x.lineWidth = 1; x.strokeRect(60.5, h0 - foot + 22.5, 33, 33); } lx = 112; }
    x.fillStyle = '#eceae4'; x.font = '500 37px "Cormorant Garamond"'; let tl = K.wrap(x, w.title, w0 - lx - 60); if (tl.length > 1) { let s = tl[0]; while (x.measureText(s + '…').width > w0 - lx - 60) s = s.slice(0, -1); tl = [s.replace(/[\s,;:(—–-]+$/, '') + '…']; }
    x.fillText(tl[0], lx, h0 - foot + 52);
    x.fillStyle = '#9e9a92'; x.font = '400 20px Inter'; const by = K.wrap(x, [w.artist, w.dateLabel].filter(Boolean).join(' · '), w0 - lx - 60)[0]; x.fillText(by, lx, h0 - foot + 86);
    if (w.museum) x.fillText(K.wrap(x, w.museum, w0 - lx - 400)[0].replace(/,$/, ''), lx, h0 - 58);
    mark(x, w0, h0); return c; }
  async function words(w, w0, h0) { const [c, x] = cv(w0, h0); let fs = 66, ls; const text = String(w.hook || '').trim().replace(/\s*--\s*/g, '—');
    do { fs -= 3; x.font = `500 ${fs}px "Cormorant Garamond"`; ls = K.wrap(x, text, w0 - 180); } while (fs > 30 && ls.length * fs * 1.3 > h0 - 520);
    x.fillStyle = '#eceae4'; let y = (h0 - 150 - ls.length * fs * 1.3) / 2 + fs; ls.forEach(l => { x.fillText(l, 90, y); y += fs * 1.3; });
    const d = O.det(w); x.fillStyle = '#9e9a92'; x.font = '400 21px Inter'; y += 26; x.fillText([w.artist, w.title].filter(Boolean).join(' · ').slice(0, 78), 90, y);
    const tr = w.translator || d.translator; if (tr) x.fillText('Translated by ' + tr, 90, y + 32);
    mark(x, w0, h0); return c; }
  async function card(t, w0, h0) { const [c, x] = cv(w0, h0); x.fillStyle = '#eceae4'; x.font = '500 92px "Cormorant Garamond"'; const ls = K.wrap(x, t, w0 - 180); let y = (h0 - ls.length * 108) / 2 + 80; ls.forEach(l => { x.fillText(l, 90, y); y += 108; }); return c; }
  async function fieldCover(p, w0, h0) { const [c, x] = cv(w0, h0, p.hex), ink = inkOn(p.hex); x.fillStyle = ink;
    x.font = '500 22px Inter'; K.track(x, p.hex.toUpperCase() + '  ·  COLOR OF THE WEEK', 70, h0 * 0.62 - 110, 4);
    x.font = '500 104px "Cormorant Garamond"'; K.wrap(x, p.title, w0 - 140).slice(0, 3).forEach((l, i) => x.fillText(l, 70, h0 * 0.62 + i * 108));
    x.font = '500 26px "Cormorant Garamond"'; K.track(x, 'THE OPEN ARTCHIVE', 70, h0 - 70, 7); return c; }
  async function crop(w, b, i, n) { const im = await pic(w, true), iw = im.naturalWidth, ih = im.naturalHeight, [c, x] = cv(W, H), band = 72, r = W / (H - band);
    let sw = b[2] * iw, sh = b[3] * ih; const cx = (b[0] + b[2] / 2) * iw, cy = (b[1] + b[3] / 2) * ih; if (sw / sh > r) sh = sw / r; else sw = sh * r;
    const k = Math.min(1, iw / sw, ih / sh); sw *= k; sh *= k;
    x.imageSmoothingQuality = 'high'; x.drawImage(im, Math.max(0, Math.min(iw - sw, cx - sw / 2)), Math.max(0, Math.min(ih - sh, cy - sh / 2)), sw, sh, 0, 0, W, H - band);
    x.fillStyle = '#9e9a92'; x.font = '400 19px Inter'; x.fillText(K.wrap(x, `${i} of ${n}  ·  ${w.title}`, 580)[0], 50, H - 28);
    x.fillStyle = '#eceae4'; x.font = '500 22px "Cormorant Garamond"'; K.track(x, 'THE OPEN ARTCHIVE', W - 50, H - 28, 6, 'right'); return c; }
  async function own(u, w0, h0) { const im = await (cache[u] || (cache[u] = K.loadImg(u))), [c, x] = cv(w0, h0); K.contain(x, im, 60, 60, w0 - 120, h0 - 200); mark(x, w0, h0); return c; }
  const pairs = p => p.ids.map(id => ({ id, w: work(p, id) })).filter(z => z.w), works = p => pairs(p).map(z => z.w), real = p => works(p).filter(w => !w.card);
  // `say` {id: words over that work's slide}, `end` a line on the end card, `solo` no end card
  // each entry draws one slide; Instagram takes ten through Buffer, so the works give way, never the end card
  function plan(p) { const L = [], ws = pairs(p);
    if (p.series === 'colour' && p.hex) L.push(() => fieldCover(p, W, H));
    (p.pics || []).forEach(u => L.push(() => own(u, W, H)));
    ws.forEach(({ id, w }, k) => { L.push(() => w.card ? card(w.card, W, H) : O.isLit(w) ? words(w, W, H) : plate(w, W, H, p.series === 'colour' ? p.hex : '', p.say && p.say[id]));
      if (p.series === 'lookcloser' && !k) (p.boxes || []).forEach((b, i) => L.push(() => crop(w, b, i + 1, p.boxes.length))); });
    const out = L.slice(0, MAX - 1); if (out.length && !p.solo) out.push(() => K.endCard(W, H, p.end)); return out; }
  // ---- the video ----
  const isV = p => p.kind === 'video', films = p => pairs(p).concat((p.pics || []).map(u => ({ id: u, w: { own: u, title: '', artist: '' } })));
  const film = p => F.make(p, films(p), (w, big) => w.own ? cache[w.own] || (cache[w.own] = K.loadImg(w.own).catch(e => { delete cache[w.own]; throw e; })) : pic(w, big));
  const VK = p => p.id + ':clip', SK = p => p.id + ':sound', full = p => isV(p) ? !!p.clip || films(p).length > 0 || !!(p.fold && p.fold.open) : plan(p).length > 0;
  // the file a video post goes out as, and the millisecond its cover sits at
  async function reel(p, tick) { if (p.clip) { const f = await F.get(VK(p)); if (!f) throw 'the video file is in the browser it was added from'; return { file: f, ext: (p.clip.name.match(/\.\w+$/) || ['.mp4'])[0].toLowerCase(), cover: null }; }
    const f = await film(p); if (f.bad) throw 'a picture would not load'; const snd = p.sound ? await F.get(SK(p)) : null; if (p.sound && !snd) throw 'the sound file is in the browser it was added from';
    return { file: await F.encode(f, snd, tick), ext: '.mp4', cover: Math.round(f.cover * 1000) }; }
  // files of his own live in one browser; a post that needs one waits until that browser opens the Calendar
  const here = async p => !isV(p) || !!(p.clip ? await F.get(VK(p)) : p.sound ? await F.get(SK(p)) : 1);
  async function storyCard(p) { const w = real(p)[0]; await K.fontsReady(); return p.series === 'colour' && p.hex ? fieldCover(p, 1080, 1920) : p.pics && p.pics.length ? own(p.pics[0], 1080, 1920) : !w ? card(works(p)[0].card, 1080, 1920) : O.isLit(w) ? words(w, 1080, 1920) : plate(w, 1080, 1920); }
  async function pinCard(p) { await K.fontsReady(); if (p.series === 'colour' && p.hex) { const [c, x] = cv(1000, 1500), good = [];
      for (const w of works(p).filter(w => !O.isLit(w)).slice(0, 6)) { const im = await pic(w).catch(() => null); if (im) good.push(im); }
      x.fillStyle = p.hex; x.fillRect(60, 60, 110, 110); x.fillStyle = '#eceae4'; x.font = '500 64px "Cormorant Garamond"'; x.fillText(p.title, 200, 122); x.fillStyle = '#9e9a92'; x.font = '400 20px Inter'; K.track(x, p.hex.toUpperCase() + '  ·  COLOR OF THE WEEK', 200, 162, 3);
      const cols = 2, rows = Math.max(1, Math.ceil(good.length / cols)), g = 24, tw = (880 - g) / cols, th = (1500 - 220 - 110 - (rows - 1) * g) / rows;
      good.forEach((im, i) => K.contain(x, im, 60 + (i % cols) * (tw + g), 220 + Math.floor(i / cols) * (th + g), tw, th)); mark(x, 1000, 1500); return c; }
    if (p.pics && p.pics.length) return own(p.pics[0], 1000, 1500);
    const w = real(p)[0]; return O.isLit(w) ? words(w, 1000, 1500) : plate(w, 1000, 1500); }
  // credits a licence asks for always go out with the words, whatever the caption says
  const credits = p => [...new Set(works(p).map(w => { const c = O.det(w).photoCredit || w.photoCredit; return c ? 'Photo: ' + c : ''; }).filter(Boolean))].join('\n');
  const text = (p, max) => { const c = credits(p), room = max - (c ? c.length + 2 : 0), s = String(p.caption || '').trim(); return (s.length > room ? s.slice(0, room - 1).replace(/\s+\S*$/, '') + '…' : s) + (c ? '\n\n' + c : ''); };
  // a pin is one card, so a post about several works sends the first one with its label, never a caption that says "swipe"
  const lone = p => p.series !== 'colour' && real(p).length > 1 && !(p.pics && p.pics.length);
  const pinTitle = p => (lone(p) ? real(p)[0].title : p.title || '').slice(0, 100);
  const label = w => [w.title, w.artist, w.dateLabel, w.museum].filter(Boolean).join(', ') + '.';
  const words4 = (p, n) => n === 'pin' && lone(p) ? text({ ids: [real(p)[0].id], recs: p.recs, caption: label(real(p)[0]) + '\n\nFree to use, full size, at openartchive.com' }, MAXT.pin) : text(p, MAXT[n]);
  const linkOf = p => { const w = real(p)[0]; return p.link ? p.link : p.series === 'colour' && p.hex ? O.SITE + '#c=' + p.hex.slice(1) : w ? O.page(w) : O.SITE; };

  // ---- Buffer ----
  const bfKey = () => store.get('officeBfKey', '') || '';
  const BF = '/_bf/';
  async function gql(query, variables) { let r; try { r = await fetch(BF + 'api', { method: 'POST', headers: { Authorization: 'Bearer ' + bfKey(), 'Content-Type': 'application/json' }, body: JSON.stringify({ query, variables }) }); } catch (e) { throw 'Buffer did not answer'; }
    const j = await r.json().catch(() => null); if (r.status === 401 || (j && j.errors && /UNAUTH/.test(JSON.stringify(j.errors)))) throw 'Buffer said no to the key';
    if (r.status === 429) throw 'Buffer asks for a pause; try again in a while'; if (!r.ok || !j || j.errors) throw (j && j.errors && j.errors[0].message) || 'Buffer answered ' + r.status; return j.data; }
  async function connect() { const org = (await gql('{ account { organizations { id limits { scheduledPosts } } } }')).account.organizations[0]; if (!org) throw 'Buffer has no organization on this key';
    const list = (await gql('query($o: OrganizationId!) { channels(input: { organizationId: $o }) { id name service type isDisconnected isLocked metadata { ... on PinterestMetadata { boards { serviceId name } } } } }', { o: org.id })).channels, ch = {};
    Object.keys(NET).forEach(n => { ch[n] = list.find(c => c.service === NET[n][1] && !c.isDisconnected && !c.isLocked) || null; });
    BUF = { org: org.id, cap: (org.limits && org.limits.scheduledPosts) || 10, ch, posts: {} }; return BUF; }
  async function readPosts() { BUF.posts = {}; BUF.wait = {}; let after = null, n = 0;
    do { const r = (await gql('query($i: PostsInput!, $a: String) { posts(first: 50, after: $a, input: $i) { edges { node { id status dueAt channelId text error { message } } } pageInfo { hasNextPage endCursor } } }',
      { a: after, i: { organizationId: BUF.org, filter: { startDate: new Date(Date.now() - DUE * 864e5).toISOString() } } })).posts;
      r.edges.forEach(({ node }) => { BUF.posts[node.id] = node; if (node.status === 'scheduled') BUF.wait[node.channelId] = (BUF.wait[node.channelId] || 0) + 1; });
      after = r.pageInfo.hasNextPage ? r.pageInfo.endCursor : null; } while (after && ++n < 10); }
  const b64 = s => btoa(unescape(encodeURIComponent(s)));
  async function upload(what, file) { const b = what instanceof Blob ? what : await K.blobOf(what, 'image/jpeg', 0.92);
    const r = await fetch(BF + 'up/uploads', { method: 'POST', headers: { Authorization: 'Bearer ' + bfKey(), 'Tus-Resumable': '1.0.0', 'Content-Type': 'application/offset+octet-stream', 'Upload-Length': String(b.size), 'Upload-Metadata': `filename ${b64(file)},organizationId ${b64(BUF.org)}` }, body: b }).catch(() => null);
    const j = r && await r.json().catch(() => null); if (!r || !r.ok || !j || !j.id) throw r && r.status === 403 ? 'The Buffer key needs permission to upload media' : r && r.status === 422 ? 'Buffer could not read the file' : (what instanceof Blob ? 'The video' : 'A slide') + ' did not upload' + (r ? ' (' + r.status + ')' : ''); return j.id; }
  // the board by its name; Pinterest gets it made the first time a pin needs it
  async function boardOf(c, name) { c.metadata = c.metadata || {}; const same = B => (B || []).find(x => x.name.trim().toLowerCase() === name.toLowerCase());
    let b = same(c.metadata.boards); if (b) return b;
    const r = (await gql('mutation($i: CreatePinterestBoardInput!) { createPinterestBoard(input: $i) { __typename ... on CreatePinterestBoardSuccess { board { serviceId name } } ... on MutationError { message } } }', { i: { channelId: c.id, name } })).createPinterestBoard;
    if (r.board) { c.metadata.boards = (c.metadata.boards || []).concat(r.board); return r.board; }
    // made on Pinterest itself since Buffer last looked
    const f = (await gql('mutation($i: RefreshPinterestBoardsInput!) { refreshPinterestBoards(input: $i) { __typename ... on RefreshPinterestBoardsSuccess { boards { serviceId name } } ... on MutationError { message } } }', { i: { channelId: c.id } })).refreshPinterestBoards;
    if (f.boards) c.metadata.boards = f.boards; b = same(f.boards); if (b) return b; throw 'the board ' + name + ' could not be made. ' + (r.message || ''); }
  async function place(p, n) { const c = BUF.ch[n], file = K.ascii(p.title || p.id).replace(/[.-]+$/, ''), alt = w => [w.title, w.artist, w.dateLabel].filter(Boolean).join(', ').slice(0, 480);
    if ((n === 'ig' || n === 'sto') && c.type === 'profile') throw 'Instagram is a personal account. Switch it to business or creator.';
    const board = n === 'pin' ? await boardOf(c, p.board) : null; let assets;
    if (n === 'pin') assets = [{ image: { id: await upload(await pinCard(p), file + '-pin.jpg'), metadata: { altText: real(p)[0] ? alt(real(p)[0]) : p.title || 'The Open Artchive' } } }];
    else if (isV(p)) { if (!p._vid) { const v = await reel(p, k => say(`Making the video, ${Math.round(k * 100)}%…`)); say('Sending the video…'); p._vid = { id: await upload(v.file, file + v.ext), cover: v.cover }; }
      assets = [{ video: Object.assign({ id: p._vid.id }, p._vid.cover == null || n === 'sto' ? {} : { metadata: { thumbnailOffset: p._vid.cover } }) }]; }
    else if (n === 'sto') assets = [{ image: { id: await upload(await storyCard(p), file + '-story.jpg'), metadata: { altText: p.title || 'The Open Artchive' } } }];
    else { if (!p._up) { const L = plan(p); p._up = []; for (let i = 0; i < L.length; i++) p._up.push(await upload(await L[i](), file + '-' + (i + 1) + '.jpg')); }
      assets = p._up.map((id, i) => ({ image: { id, metadata: { altText: `${p.title || 'The Open Artchive'}, picture ${i + 1} of ${p._up.length}` } } })); }
    const metadata = {};
    if (n === 'ig') metadata.instagram = { type: isV(p) ? 'reel' : 'post', shouldShareToFeed: true };
    if (n === 'sto') metadata.instagram = { type: 'story', shouldShareToFeed: false };
    if (n === 'tt') { metadata.tiktok = { title: String(p.title || '').slice(0, 90) }; }
    if (n === 'pin') { metadata.pinterest = { boardServiceId: board.serviceId, title: pinTitle(p), url: linkOf(p) }; }
    const r = (await gql('mutation($i: CreatePostInput!) { createPost(input: $i) { __typename ... on PostActionSuccess { post { id status } } ... on MutationError { message } } }',
      { i: { channelId: c.id, text: words4(p, n), schedulingType: 'automatic', mode: 'customScheduled', dueAt: due(p.date, n === 'ig' ? p.at : p[n]).toISOString(), assets, metadata } })).createPost;
    if (!r.post) throw r.__typename === 'LimitReachedError' ? 'full' : r.message || 'Buffer refused the post'; return r.post.id; }
  const put = p => { const q = clone(p); delete q._up; delete q._vid; saved()[p.id] = q; };
  // read what went out, then send up locked posts in date order while there is room
  let again = false;
  async function sync() { if (!bfKey() || !O.W.length || !O.D || !O.cal.synced) return; if (busy) { again = true; return; } busy = true; say('Reading Buffer…');
    try { await connect(); await readPosts(); const S = saved(); let ch = false, left = 0, away = 0;
      Object.values(S).forEach(p => { if (!p.bf) return; Object.keys(p.bf).forEach(n => { const b = BUF.posts[p.bf[n]]; if (!b) return; p.st = p.st || {}; if (p.st[n] !== b.status) { p.st[n] = b.status; ch = true; }
        const e = b.status === 'error' ? NET[n][0] + ': ' + ((b.error && b.error.message) || 'did not go out') : ''; if (e && p.err !== e) { p.err = e; ch = true; } }); });
      if (ch) O.cal.keep();
      const q = Object.values(S).filter(p => p.lock && !p.gone && !p.err).sort((a, b) => a.date < b.date ? -1 : 1);
      for (const raw of q) { const p = norm(raw); if (!await here(p)) { away++; continue; }
        for (const n of nets(p)) { if (p.bf && p.bf[n]) continue; const c = BUF.ch[n]; if (!c) continue;
          if (due(p.date, n === 'ig' ? p.at : p[n]) < Date.now() + 3e5) { p.err = NET[n][0] + ': its time passed before it went up. Pick another day.'; put(p); O.cal.keep(); break; }
          if ((BUF.wait[c.id] || 0) >= BUF.cap) { left++; continue; }
          say(`Sending ${p.title || 'a post'} to ${NET[n][0]}…`);
          // already there (another tab, or a page closed halfway): take that one, never post twice
          const at = due(p.date, n === 'ig' ? p.at : p[n]).getTime(), used = new Set([].concat(...Object.values(S).map(x => Object.values(x.bf || {})))), twin = Object.values(BUF.posts).find(b => b.channelId === c.id && !used.has(b.id) && Math.abs(Date.parse(b.dueAt) - at) < 6e4 && b.text === words4(p, n));
          try { const id = twin ? twin.id : await place(p, n); p.bf = Object.assign({}, p.bf, { [n]: id }); BUF.wait[c.id] = (BUF.wait[c.id] || 0) + 1; }
          catch (e) { if (e === 'full') { BUF.wait[c.id] = BUF.cap; left++; continue; } p.err = NET[n][0] + ': ' + (typeof e === 'string' ? e : 'the pictures could not be made'); }
          // unlocked or changed while it was going up: take it back out
          const now = saved()[p.id]; if (!now || !now.lock) { if (p.bf && p.bf[n]) await drop({ [n]: p.bf[n] }).catch(() => {}); break; }
          put(p); O.cal.keep(); if (p.err) break; } }
      const now = open && saved()[open.id]; if (now && now.lock && now.err) { open.err = now.err; say(now.err); } else {
      const off = Object.keys(NET).filter(n => !BUF.ch[n]).map(n => NET[n][0]);
      say((off.length ? off.join(' and ') + (off.length > 1 ? ' are' : ' is') + ' not connected in Buffer. ' : '') + (away ? 'A locked video is waiting for the browser its file was added from. ' : '') + (left ? 'Buffer is full for now. The other locked posts go up by themselves when this page is open.' : '')); }
    } catch (e) { say(typeof e === 'string' ? e + '.' : 'Buffer could not be read.'); }
    busy = false; if (again) { again = false; sync(); } }
  async function drop(bf) { for (const n of Object.keys(bf)) { const r = (await gql('mutation($i: DeletePostInput!) { deletePost(input: $i) { __typename ... on MutationError { message } } }', { i: { id: bf[n] } })).deletePost;
    if (r && r.message && r.__typename !== 'NotFoundError') throw r.message; } }
  function say(t) { msg = t; const m = $('soMsg'); if (m) m.textContent = t; }

  // ---- the editor, under the day ----
  function draw() { const el = $('calPost'); if (!el) return; if (!open) { el.innerHTML = ''; return; }
    const p = open, s = state(p), ro = !!p.lock, dis = ro ? ' disabled' : '', v = isV(p), P = pairs(p);
    el.innerHTML = `<div class="row bar"><h3>${esc(name(p))}</h3><button class="quiet" id="soX">Close</button></div>${p.why || FROM[p.from] ? `<p class="note" style="margin:0">${esc([FROM[p.from] ? FROM[p.from][1] + '.' : '', p.why].filter(Boolean).join(' '))}</p>` : ''}
      <div class="so"><div><div class="row kd"><button class="quiet${v ? '' : ' on'}" data-kind="slides"${dis}>Slides</button><button class="quiet${v ? ' on' : ''}" data-kind="video"${dis}>Video</button></div>
        <div class="shots" id="soShots"></div><div class="msg" id="soPic">${v ? 'Setting up the video…' : 'Making the slides…'}</div>
        <div class="items">${v && p.clip ? '' : P.map(({ id, w }, i) => `<div class="item">${O.isLit(w) || w.card ? '<div class="qq">“</div>' : `<img src="${esc(thumb(w))}" alt="">`}<div class="tx">${w.card != null && !O.byId[id] ? `<input data-card="${esc(id)}" value="${esc(w.card)}" aria-label="The words"${dis}>` : esc(w.title) + `<div>${esc(w.artist + (w.soon ? ' · not on the site yet' : ''))}</div>` + (O.isLit(w) ? '' : `<input data-say="${esc(id)}" value="${esc((p.say || {})[id] || '')}" placeholder="${v ? 'Words over it, until the next words' : 'Words over it'}" aria-label="Words over it"${dis}>`)}${v ? `<div class="vo"><label><input type="number" data-secs="${esc(id)}" min="0.4" max="20" step="0.1" value="${+F.secsOf(p, id, w, i, P.length).toFixed(1)}"${dis}> seconds</label>${w.card || O.isLit(w) ? '' : `<label><input type="checkbox" data-move="${esc(id)}"${(p.move || {})[id] ? ' checked' : ''}${dis}> Travel across it</label><label><input type="radio" name="soCov" data-cov="${esc(id)}"${p.cov === id ? ' checked' : ''}${dis}> Cover</label>`}</div>` : ''}</div>${ro ? '' : `<button data-up="${i}" aria-label="Earlier" title="Earlier"${i ? '' : ' disabled'}>↑</button><button data-x="${i}" aria-label="Take out" title="Take out">×</button>`}</div>`).join('')}${v && p.clip ? `<div class="item"><div class="qq">▶</div><div class="tx">${esc(p.clip.name)}<div>Your video. The file stays in this browser until it goes up.</div></div>${ro ? '' : '<button id="soClipX" aria-label="Take out" title="Take out">×</button>'}</div>` : (p.pics || []).map((u, i) => `<div class="item"><img src="${esc(u)}" alt=""><div class="tx">Your picture</div>${ro ? '' : `<button data-px="${i}" aria-label="Take out">×</button>`}</div>`).join('')}</div>
        ${v && !p.clip ? `<div class="vo end"><label><input type="checkbox" id="soFoldA"${p.fold && p.fold.open ? ' checked' : ''}${dis}> Open on the name folding shut</label><label><input type="checkbox" id="soFoldB"${p.fold && p.fold.end ? ' checked' : ''}${dis}> End on it</label></div>` : ''}${v && p.clip ? '' : `<div class="row"><input id="soEnd" style="flex:1;min-width:180px" value="${esc(p.end || '')}" placeholder="A line on the last ${v ? 'shot' : 'slide'}" aria-label="A line on the last ${v ? 'shot' : 'slide'}"${dis}></div>`}
        ${v && !p.clip && p.sound ? `<div class="item"><div class="qq">♪</div><div class="tx">${esc(p.sound)}<div>Your sound. The file stays in this browser until it goes up.</div></div>${ro ? '' : '<button id="soSoundX" aria-label="Take out" title="Take out">×</button>'}</div>` : ''}
        ${ro || (v && p.clip) ? '' : `<div class="row"><input id="soFind" style="flex:1;min-width:180px" placeholder="Add a work or a line" aria-label="Add a work or a line"><button class="quiet" id="soWords" title="A ${v ? 'shot' : 'slide'} of words alone">Words</button><button class="quiet" id="soUp" title="Use a picture of your own">Picture</button>${v ? '<button class="quiet" id="soClip" title="Post a video of your own instead">Video</button><button class="quiet" id="soSound" title="A sound file under the video. Only music you have the right to use.">Sound</button>' : ''}<input id="soFile" type="file" accept="image/png,image/jpeg,image/webp" hidden><input id="soClipF" type="file" accept="video/mp4,video/quicktime,.mp4,.mov,.m4v" hidden><input id="soSoundF" type="file" accept="audio/*" hidden></div><div class="results" id="soRes"></div>`}</div>
      <div><label class="cap" for="soTitle">Title</label><input id="soTitle" value="${esc(p.title || '')}"${dis}>
        <label class="cap" for="soCap">Caption</label><textarea id="soCap"${dis}>${esc(p.caption || '')}</textarea>${credits(p) ? `<p class="note">Added when it goes out: ${esc(credits(p))}</p>` : ''}
        <label class="cap" for="soDate">Day</label><input id="soDate" type="date" style="color-scheme:dark;width:auto" value="${p.date}"${dis}>
        <label class="cap">Where, and when (Chicago)</label>${Object.keys(NET).map(n => { const k = n === 'ig' ? 'at' : n; return `<div class="ch3"><input type="checkbox" id="so_${n}" data-n="${n}"${p.on[n] ? ' checked' : ''}${dis}><span><label for="so_${n}">${NET[n][0]}</label></span><input type="time" data-t="${k}" value="${p[k]}" aria-label="${NET[n][0]} time"${dis}></div>`; }).join('')}
        <label class="cap" for="soBoard">Pinterest board</label><select id="soBoard"${dis}>${(BOARDS.includes(p.board) ? BOARDS : [p.board, ...BOARDS]).map(b => `<option${b === p.board ? ' selected' : ''}>${esc(b)}</option>`).join('')}</select>
        <div class="row send">${ro ? (s === 'sent' ? '' : `<button id="soUnlock" title="Takes it back out of Buffer so you can change it">Unlock</button>`) : `<button id="soLock" class="primary" title="Done: it goes out by itself">Lock it</button><button id="soKeep" class="quiet" title="Keep the changes without locking">Save</button><button id="soGone" class="quiet">Drop it</button>`}<button id="soZip" class="quiet" title="${v ? 'The video, the pin' : 'The slides'} and caption as a .zip">Download</button></div>
        <div class="msg" id="soMsg">${p.err ? esc(p.err) : esc(msg) || (ro && !bfKey() ? 'Locked. <a href="#settings">Add the Buffer key</a> and it goes out by itself.' : '')}</div></div></div>`;
    shots(); }
  async function shots() { const n = ++drawN, el = $('soShots'), p = open; if (!el || !p) return;
    if (!O.W.length || !O.D) { setTimeout(() => { if (n === drawN) draw(); }, 600); return; }
    await K.fontsReady(); if (n !== drawN) return; if (isV(p)) return vshots(p, n, el); const P0 = plan(p), L = nets(p).join() === 'pin' && P0.length ? [] : P0; let bad = 0; if (n !== drawN) return;
    if (!P0.length) { $('soPic').textContent = 'Add a work, a line or a picture of your own.'; return; }
    for (let i = 0; i < L.length; i++) { const c = await L[i]().catch(() => null); if (n !== drawN) return; if (c) el.appendChild(c); else bad++; }
    const pin = p.on.pin && await pinCard(p).catch(() => null); if (n !== drawN) return; if (pin) { pin.title = 'The pin'; el.appendChild(pin); }
    const over = works(p).length + (p.pics || []).length + (p.boxes || []).length + (p.series === 'colour' ? 1 : 0) + 1 - MAX;
    if (!L.length) { $('soPic').textContent = pin ? 'The pin.' : 'The picture would not load. Try again.'; return; }
    $('soPic').textContent = L.length - bad + ' slides' + (pin ? ', then the pin.' : '.') + (bad ? ' ' + bad + ' would not load; take it out or try again.' : '') + (over > 0 ? ' Ten is the most a post can hold, so the last ' + over + ' stay off.' : ''); }
  async function vshots(p, n, el) { const at = $('soPic'); if (!full(p)) { at.textContent = 'Add a work, words or a video of your own.'; return; } let note;
    if (p.clip) { const f = await F.get(VK(p)); if (n !== drawN) return; if (f) { const m = document.createElement('video'); m.controls = true; m.playsInline = true; m.src = URL.createObjectURL(f); el.appendChild(m); note = 'Your video.'; } else note = 'The video file is in the browser it was added from.'; }
    else { const f = await film(p).catch(() => null), snd = p.sound ? await F.get(SK(p)) : null; if (n !== drawN) return; if (!f || !f.shots.length) { at.textContent = 'The pictures would not load. Try again.'; return; }
      const box = document.createElement('div'); box.className = 'vp'; el.appendChild(box); F.player(box, f, snd); note = f.secs.toFixed(1) + ' seconds.' + (f.bad ? ' ' + f.bad + (f.bad > 1 ? ' pictures' : ' picture') + ' would not load; take it out or try again.' : '') + (f.secs < 3 ? ' Instagram wants at least three seconds.' : '') + (await F.can() ? '' : ' This browser can’t make the file; lock it from Chrome.'); }
    at.textContent = note; const pin = p.on.pin && real(p).length + (p.pics || []).length && await pinCard(p).catch(() => null); if (n !== drawN) return; if (pin) { pin.title = 'The pin'; el.appendChild(pin); at.textContent = note + ' The pin is a picture.'; } }
  const show = id => { open = find(id); msg = ''; if (!open) return; O.cal.go(open.date); const e = $('calPost'); if (e) e.scrollIntoView({ block: 'start', behavior: 'smooth' }); };
  function read() { const p = open, each = (k, f) => document.querySelectorAll('#calPost [data-' + k + ']').forEach(e => f(e, e.dataset[k])), put1 = (k, id, v) => { p[k] = p[k] || {}; if (v) p[k][id] = v; else delete p[k][id]; };
    each('say', (e, id) => put1('say', id, e.value.trim())); each('card', (e, id) => { if (p.recs && p.recs[id]) p.recs[id].card = e.value.trim() || ' '; }); if ($('soEnd')) p.end = $('soEnd').value.trim() || undefined;
    each('secs', (e, id) => { if (e.value !== e.defaultValue) put1('secs', id, +e.value); }); each('move', (e, id) => put1('move', id, e.checked ? 'across' : 0)); each('cov', (e, id) => { if (e.checked) p.cov = id; }); if ($('soFoldA')) p.fold = { open: $('soFoldA').checked ? 1 : 0, end: $('soFoldB').checked ? 1 : 0 };
    p.title = $('soTitle').value.trim(); p.caption = $('soCap').value; p.date = $('soDate').value || p.date; p.board = $('soBoard').value;
    document.querySelectorAll('#calPost [data-n]').forEach(c => p.on[c.dataset.n] = c.checked ? 1 : 0); document.querySelectorAll('#calPost [data-t]').forEach(c => { if (c.value) p[c.dataset.t] = c.value; }); return p; }
  // a line still in copyright, or free for non-commercial use only, never goes out as a picture (same lock as the poster)
  const mayGo = w => !O.isLit(w) || !/^(q|nc)$/.test(O.det(w).wr || '');
  let ft = 0;
  function search() { const q = O.norm($('soFind').value.trim()), el = $('soRes'); if (!q) { el.innerHTML = ''; return; } const ws = q.split(/\s+/);
    const hit = O.W.filter(w => !w.isDetail && mayGo(w) && ws.every(x => O.norm([w.title, w.artist, w.aliases, w.movements, O.isLit(w) ? w.hook : ''].join(' ')).includes(x))).sort((a, b) => (b.taste || b.fame || 0) - (a.taste || a.fame || 0)).slice(0, 24);
    el.innerHTML = hit.map(w => `<div class="res" data-add="${w.id}">${O.isLit(w) ? `<div class="q">${esc(String(w.hook || '').slice(0, 120))}</div>` : `<img loading="lazy" src="${FILES}screen/${w.id}.webp" alt="">`}<div class="t">${esc(w.title)}, ${esc(w.artist)}</div></div>`).join('') || '<div class="msg">Nothing found.</div>'; }
  document.addEventListener('input', e => { if (e.target.id === 'soFind') { clearTimeout(ft); ft = setTimeout(search, 250); } });
  // a change to the film shows at once
  document.addEventListener('change', e => { const t = e.target; if (!open || open.lock || !t.closest || !t.closest('#calPost')) return; if (['say', 'card', 'secs', 'move', 'cov'].some(k => t.dataset[k] != null) || /^(soFoldA|soFoldB|soEnd)$/.test(t.id)) { read(); setTimeout(draw, 0); } });
  document.addEventListener('change', async e => { const t = e.target, f = t.files && t.files[0]; if (!f || !/^so(Clip|Sound)F$/.test(t.id)) return; read(); const p = open, clip = t.id === 'soClipF'; if (f.size > 100 * 1048576) return say('That file is over 100 MB, the most Buffer takes at once.');
    try { await F.keep(clip ? VK(p) : SK(p), f); } catch (x) { return say(x + '.'); } if (clip) p.clip = { name: f.name }; else p.sound = f.name; msg = ''; if (open === p) draw(); });
  document.addEventListener('change', e => { if (e.target.id !== 'soFile' || !e.target.files[0]) return; const fd = new FormData(); fd.append('image', e.target.files[0]); read(); const p = open; say('Uploading…');
    fetch('https://api.buttondown.com/v1/images', { method: 'POST', headers: { Authorization: 'Token ' + O.key() }, body: fd }).then(r => r.ok ? r.json() : Promise.reject()).then(j => { msg = ''; (p.pics = p.pics || []).push(j.image); if (open === p) draw(); }, () => say('That picture did not upload. The Buttondown key is needed for it.')); });
  document.addEventListener('click', async e => { const cal = $('cal'); if (!cal || !cal.contains(e.target)) return;
    const po = e.target.closest('[data-po]'); if (po) { e.stopPropagation(); show(po.dataset.po); return; }
    const b = e.target.closest('button'), ad = e.target.closest('[data-add]');
    if (b && b.id === 'soNew') { const d = O.cal.sel; open = norm({ id: d + '-own-' + Date.now().toString(36), date: d, at: '09:00', tt: '19:00', series: 'own', title: '', ids: [], caption: '' }); msg = ''; draw(); $('calPost').scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
    if (!open) return; const p = open;
    if (ad) { read(); if (!p.ids.includes(ad.dataset.add)) p.ids.push(ad.dataset.add); draw(); return; }
    if (!b || !$('calPost').contains(b)) return;
    if (b.dataset.up != null) { read(); const i = +b.dataset.up; p.ids.splice(i - 1, 0, p.ids.splice(i, 1)[0]); if (i === 1) delete p.boxes; return draw(); }
    if (b.dataset.x != null) { read(); const i = +b.dataset.x; p.ids.splice(i, 1); if (!i) delete p.boxes; return draw(); }      // the details belong to the first work
    if (b.dataset.px != null) { read(); p.pics.splice(+b.dataset.px, 1); return draw(); }
    if (b.dataset.kind) { read(); if (b.dataset.kind === 'video') p.kind = 'video'; else delete p.kind; return draw(); }
    if (b.id === 'soWords') { read(); const id = 'card:' + Date.now().toString(36); (p.recs = p.recs || {})[id] = { card: 'Your words' }; p.ids.push(id); draw(); const i = document.querySelector(`#calPost [data-card="${id}"]`); if (i) { i.focus(); i.select(); } return; }
    if (b.id === 'soClip') return $('soClipF').click(); if (b.id === 'soSound') return $('soSoundF').click();
    if (b.id === 'soClipX') { read(); delete p.clip; F.forget(VK(p)); return draw(); } if (b.id === 'soSoundX') { read(); delete p.sound; F.forget(SK(p)); return draw(); }
    if (b.id === 'soX') { open = null; return O.cal.draw(); }
    if (b.id === 'soUp') { if (!O.key()) return say('Uploading needs the Buttondown key, in Settings.'); return $('soFile').click(); }
    if (b.id === 'soKeep') { read(); msg = 'Saved.'; put(p); O.cal.keep(); return O.cal.go(p.date); }
    if (b.id === 'soGone') { F.forget(VK(p)); F.forget(SK(p)); saved()[p.id] = { gone: 1, date: p.date }; open = null; return O.cal.keep(); }
    if (b.id === 'soLock') { read(); if (!nets(p).length) return say('Pick at least one place for it.'); if (!full(p)) return say(isV(p) ? 'It has nothing to show yet.' : 'It has no pictures yet.'); if (p.on.pin && !real(p).length && !(p.pics || []).length) return say('A pin needs a picture. Add a work, or untick Pinterest.');
      if (p.on.pin && !p.link && real(p)[0] && real(p)[0].soon) return say('A pin links to the work’s page, and that page isn’t on the site yet. Lock this one after the January 1 works land.');
      if (nets(p).some(n => due(p.date, n === 'ig' ? p.at : p[n]) < Date.now() + 6e5)) return say('That time has passed. Pick a later one.');
      p.lock = 1; delete p.err; delete p.bf; delete p.st; msg = ''; put(p); O.cal.keep(); O.cal.go(p.date); return sync(); }
    if (b.id === 'soUnlock') { const cur = saved()[p.id] || p; if (cur.bf && Object.keys(cur.bf).length) { if (!bfKey()) return say('Unlocking takes it out of Buffer, which needs the key.'); b.disabled = true; say('Taking it out of Buffer…');
        const live = {}; Object.keys(cur.bf).forEach(n => { if (!(cur.st && cur.st[n] === 'sent')) live[n] = cur.bf[n]; });
        try { await drop(live); } catch (x) { b.disabled = false; return say((typeof x === 'string' ? x : 'Buffer did not answer') + '. It is still scheduled.'); } }
      // a network that already has it stays off, so locking again never posts it twice
      Object.keys(cur.st || {}).forEach(n => { if (cur.st[n] === 'sent') p.on[n] = 0; });
      delete p.lock; delete p.bf; delete p.st; delete p.err; msg = ''; put(p); O.cal.keep(); return; }
    if (b.id === 'soZip') { if (!p.lock) read(); say('Making the .zip…'); try { await K.fontsReady(); if (isV(p)) { const r = await reel(p, k => say(`Making the video, ${Math.round(k * 100)}%…`)), out = [{ name: 'video' + r.ext, data: await K.bytes(r.file) }]; if (p.on.pin && real(p).length) out.push({ name: 'pinterest.jpg', data: await K.bytes(await K.blobOf(await pinCard(p))) });
          out.push({ name: 'caption.txt', data: new TextEncoder().encode(text(p, 4000) + '\n') }); K.save(K.zip(out), 'post-' + p.date + '-' + K.ascii(p.title || 'post') + '.zip'); return say('The video and the caption.'); }
        const L = plan(p), files = []; for (let i = 0; i < L.length; i++) files.push({ name: String(i + 1).padStart(2, '0') + '.jpg', data: await K.bytes(await K.blobOf(await L[i]())) });
        files.push({ name: 'pinterest.jpg', data: await K.bytes(await K.blobOf(await pinCard(p))) }, { name: 'caption.txt', data: new TextEncoder().encode(text(p, 4000) + '\n') }); K.save(K.zip(files), 'post-' + p.date + '-' + K.ascii(p.title || 'post') + '.zip'); say(files.length - 2 + ' slides, a pin and the caption.'); } catch (x) { say(typeof x === 'string' ? x[0].toUpperCase() + x.slice(1) + '.' : 'A picture would not load.'); } }
  }, true);
  // old posts fall out of what is kept once they are well past
  function tidy() { const S = saved(), cut = new Date(Date.now() - DUE * 864e5).toISOString().slice(0, 10); Object.keys(S).forEach(k => { if ((S[k].date || k) < cut) delete S[k]; }); }

  // ---- the key ----
  if ($('bfSave')) { $('bfKey').value = bfKey();
    $('bfSave').onclick = async () => { const v = $('bfKey').value.trim(); if (!v) return; store.set('officeBfKey', v); $('bMsg').textContent = 'Checking…';
      try { await connect(); const yes = Object.keys(NET).filter(n => BUF.ch[n]).map(n => NET[n][0]); $('bMsg').textContent = 'It works. Connected: ' + (yes.join(', ') || 'nothing yet') + '.' + (BUF.ch.ig && BUF.ch.ig.type === 'profile' ? ' Instagram is a personal account; switch it to business or creator.' : ''); } catch (x) { $('bMsg').textContent = (typeof x === 'string' ? x : 'Buffer did not answer') + '.'; } };
    $('bfForget').onclick = () => { try { localStorage.removeItem('officeBfKey'); } catch (e) {} $('bfKey').value = ''; $('bMsg').textContent = 'Forgotten.'; }; }
  ['off:works', 'off:detail'].forEach(k => document.addEventListener(k, () => { if (O.cal && !$('s-calendar').hidden) { O.cal.draw(); sync(); } }));
  O.social = { need, cell, day, week, draw, sync() { tidy(); return sync(); }, show, plan, film, reel, find, due, all };
})();
