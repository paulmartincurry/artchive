# The Te Papa round (23 Dec 2026): 252 works from the Museum of New Zealand Te Papa Tongarewa, Wellington. Only works whose image
# Te Papa marks "No Known Copyright Restrictions" are here (each image's own licence is what we rely on; nothing CC BY-NC-ND).
# Picked by eye from about 2,200 candidates. records.json holds the basic label facts only (title, maker, dates, place, medium,
# size, credit, image id), not the API's text; notes keep the one sentence each fact rests on, in w/src/.
# Entries are in I/*.py:
#   E(n, title, tags, note, evidence, **overrides)
# The first sentence of a note says what is in the picture, from looking at it. Every other fact needs evidence: T(text) is an exact
# string from the work's own page at Te Papa (T51(text): from the page of work 51), L(text) an exact string from its label facts,
# W(article, text) an exact string from an English Wikipedia article. The build refuses to apply if any string is missing.
# The full page texts and articles live outside the repo (WORK below); once w/src/ is written the build can check against that instead.
# Run: python3 tools/round/tepapa1/build.py [--apply | --update]
import json, re, sys, os, html, urllib.parse
from PIL import Image
APPLY = '--apply' in sys.argv; UPDATE = '--update' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
WORK = '/tmp/tp'; VIS = '/home/claude/visv'; DAY = '23 Dec 2026'; GROW = 'tepapa1'
MUSEUM = 'Museum of New Zealand Te Papa Tongarewa, Wellington'
P = ROOT + '/data/works.js'; s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
FULL = d
if not APPLY and any(w.get('grow') == GROW for w in d): d = [w for w in d if w.get('grow') != GROW]; s = json.dumps(d, ensure_ascii=False)
sq = lambda t: re.sub(r'\s+', ' ', t).strip()
plain = lambda t: sq(t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('ʻ', "'"))
SUBJ = {'MG': 'Mirrors & Gardens', 'GD': 'Gods & Cosmos', 'DB': 'Demons & Beasts', 'SS': 'Sea & Storms', 'RW': 'Rebellion & War', 'BD': 'Blades & Duels', 'SD': 'Skulls & Death'}
REC = json.load(open(HERE + '/records.json')); CROPS = json.load(open(HERE + '/crops.json')); LEFT = json.load(open(HERE + '/left.json'))
def wclean(t):
    t = re.sub(r'<ref[^>]*/>|<ref.*?</ref>', '', t, flags=re.S)
    for _ in range(3): t = re.sub(r'\{\{(?:lang|transl?|nihongo)\|(?:[^{}|]*\|)?([^{}|]*)\}\}', r'\1', t); t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'\[\[(?:File|Category|Image)[^\]]*\]\]', '', t)
    t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t).replace('&nbsp;', ' ')
    return sq(re.sub(r"''+", '', t))
_w = {}
def wiki(k):
    if k not in _w:
        raw = open(f'{WORK}/src/en_{k}.txt', encoding='utf8').read(); _w[k] = (wclean(raw), sq(raw))
    return _w[k]
_page = {str(r['n']): sq(html.unescape(re.sub(r'<[^>]+>', '', r.get('desc') or '')).replace('\xa0', ' ')) for r in json.load(open(WORK + '/round.json'))} if os.path.exists(WORK + '/round.json') else {}
def T(t): return ('T', None, t)
def L(t): return ('L', None, t)
def W(k, t): return ('W', k, t)
for _n in REC: globals()['T' + _n] = (lambda n: lambda t: ('T', n, t))(_n)
I = []; D = {}
def E(n, title, tags, note, evs, **ov):
    o = dict(D); o.update(ov); I.append(dict(n=str(n), title=title, tags=tags, note=sq(note), evs=evs, o=o))
G = globals()
for f in sorted(os.listdir(HERE + '/I')):
    if f.endswith('.py'): D.clear(); exec(compile(open(f'{HERE}/I/{f}', encoding='utf8').read(), f, 'exec'), G)
I.sort(key=lambda e: int(e['n']))
# --- labels
def when(x):
    x = sq(x); x = re.sub(r'\s*[–—-]\s*', '–', x); x = re.sub(r'^(?:circa|c\.)\s*', 'ca. ', x).replace(' ?', '')
    x = re.sub(r'^(\d+ \w+ )(\d{4})$', r'\2', x); x = re.sub(r'(\d{4})–(\d\d)$', lambda m: m[1] + '–' + m[1][:2] + m[2], x)
    ys = re.findall(r'\d{4}', x); return x, int(ys[0]) if ys else 0
def era(y): return 'Ancient & Medieval' if y < 1400 else '1400–1650' if y < 1650 else '1650–1800' if y < 1800 else '1800–1920' if y <= 1920 else '1920–Now'
MED = {'colour woodcut': 'Color woodcut', 'oban woodblock print': 'Color woodblock print', 'colour woodblock print': 'Color woodblock print', 'surimono woodblock print': 'Color woodblock print (surimono)', 'surimono chuban': 'Color woodblock print (surimono)',
       'uchiwa-e (fan print)': 'Color woodblock print (fan print)', 'monochrome photograph, cyanotype print': 'Cyanotype', 'colour photograph, autochrome': 'Autochrome', 'black and white gelatin glass negative': 'Gelatin glass negative',
       'colour lithograph on paper mounted on cardboard': 'Color lithograph', 'colour lithograph on paper': 'Color lithograph', 'pen and brown ink and coloured chalks mounted on cardboard': 'Pen, brown ink, and colored chalks on cardboard',
       'pen and ink, and wash': 'Pen, ink, and wash', 'eyelet and cross-stitch woollen embroidery on linen': 'Wool embroidery on linen', 'lithograph on paper, mounted on wood pulp board and varnished': 'Lithograph',
       'black and white photograph, albumen silver print': 'Albumen silver print', 'photograph, albumen silver print': 'Albumen silver print', 'pen, ink and watercolour on paper': 'Pen, ink, and watercolor on paper', 'sepia wash drawing & watercolour': 'Sepia wash and watercolor'}
def medium(r):
    m = sq(r['medium']); k = m.lower()
    if k in MED: return MED[k]
    if not m:
        t = r['type']
        if 'cyanotypes' in t: return 'Cyanotype'
        if 'chromolithographs' in t: return 'Chromolithograph'
        if 'colour woodcuts' in t: return 'Color woodcut'
        if 'colour lithographs' in t or 'political posters' in t: return 'Color lithograph'
        if 'lithographs' in t: return 'Hand-colored lithograph' if 'scientific illustrations' in t else 'Lithograph'
        if 'watercolours' in t: return 'Watercolor on paper'
        if 'albumen prints' in t: return 'Albumen silver print'
        if 'black-and-white prints' in t: return 'Photograph'
        return ''
    m = re.sub(r'\s+', ' ', m).replace('colour', 'color').replace('Colour', 'Color')
    return m[0].upper() + m[1:]
def size(r, pw, ph):
    best = None
    for x in r['size']:
        w, h, kind = x[0], x[1], x[2] or ''
        if not w or not h: continue
        q = (h / w) / (ph / pw)
        if .88 < q < 1.14:
            c = (abs(q - 1), kind)
            if best is None or c[0] < best[0]: best = (c[0], h, w)
    f = lambda v: ('%.1f' % (v / 10)).rstrip('0').rstrip('.')
    return f'{f(best[1])} × {f(best[2])} cm' if best else ''
nk = lambda t, a_: re.sub(r'[^\w]', '', re.sub(r'\(.*?\)', '', t).lower()) + '|' + re.sub(r'[^\w]', '', a_.lower())
KEYS = {nk(w['title'], w.get('artist') or '') for w in d}
IDS = {w['id'] for w in d}
nid = max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT')) + 1
BADW = r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]es|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|\bfamous\b|colour|centre|\btheatre\b|\bgrey\b|\bmetres?\b|quiet reminder|speaks to|passed away'
assert len({e['n'] for e in I}) == len(I), [e['n'] for e in I if sum(x['n'] == e['n'] for x in I) > 1]
miss = [k for k in REC if k not in LEFT and k not in {e['n'] for e in I}]
if miss: print('NOT YET WRITTEN', len(miss), *miss[:12])
dup = [e['n'] for e in I if e['n'] in LEFT]
if dup: print('WRITTEN BUT LEFT OUT', *dup)
out = []; bad = 0
os.makedirs(HERE + '/w/src', exist_ok=True)
def B(*x):
    global bad
    bad += 1; print(*x)
def wurl(k): return 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(k.replace(' ', '_'))
def sentence(txt, q, n):   # the sentence the phrase sits in, not the page
    l = max(txt.rfind(x, 0, q) for x in ('. ', '? ', '! ')); l = 0 if l < 0 else l + 2
    r_ = re.search(r'[.!?](?:\s|$)', txt[q + n:]); return txt[max(l, q - 300):q + n + min(r_.end() if r_ else 0, 200)].strip()
for e in I:
    k = e['n']; o = e['o']; note = e['note']; r = REC[k]; vid = f'VAULT-{nid}'; nid += 1; aud = []
    url = f"https://collections.tepapa.govt.nz/object/{r['id']}"; orig = f"https://media.tepapa.govt.nz/collection/{r['image']}/full"
    if r['rights'] != 'No Known Copyright Restrictions': B('RIGHTS', k, r['rights'])
    label = plain(json.dumps(r, ensure_ascii=False).replace('\\"', '"'))
    maker = o.get('artist') or (r['maker'][0] if r['maker'] else 'Maker unknown'); maker = 'Maker unknown' if maker in ('Unknown', 'unknown') else maker
    med = o.get('med') or medium(r)
    if not med: B('NO MEDIUM', k, r['type'])
    dl, y = when(o.get('date') or r['date']); dl = dl or 'Undated'; y = o.get('year', y)
    if not y: B('NO DATE', k, dl)
    (pw, ph), (fw, fh) = CROPS[k][1], CROPS[k][2]; dims = size(r, pw, ph)
    t = e['title']; tl = nk(t, maker)
    if tl in KEYS: B('TITLE CLASH', k, t)
    KEYS.add(tl)
    if r['image'] and f"/collection/{r['image']}/" in s or f"tepapa.govt.nz/object/{r['id']}\"" in s: B('ALREADY ON SITE', k)
    keep = []; ev = []; ws = []; page = False
    for typ, src, phrase in e['evs']:
        q = plain(phrase)
        if typ == 'L':
            if q not in label: B('EV-L MISSING', k, phrase[:80]); continue
            ev.append(('Te Papa, label', phrase))
        elif typ == 'T':
            txt = _page.get(src or k, ''); x = plain(txt).find(q)
            if x < 0: B('EV-T MISSING', k, src or '', phrase[:90]); continue
            page = page or not src
            u = f"https://collections.tepapa.govt.nz/object/{REC[src or k]['id']}"; ev.append((u, sentence(plain(txt), x, len(q)))); ws += [u] if src else []
        else:
            try: texts = wiki(src)
            except FileNotFoundError: B('NO SOURCE', k, src); continue
            for txt in texts:
                x = plain(txt).find(q)
                if x >= 0: break
            else: B('EV-W MISSING', k, src, '|', phrase[:90]); continue
            ws.append(wurl(src)); ev.append((wurl(src), sentence(plain(txt), x, len(q))))
    ss = [x for x in re.split(r'(?<=[.!?])["”]?\s(?=["“A-ZÀ-ÞĀ-Ž0-9])', re.sub(r'\b(Mr|Dr|St|No|Nos|ca|Mrs|[A-Z])\.', r'\1', note)) if x]
    if len(note.split()) > 68: B('LONG', k, len(note.split()))
    if not 2 <= len(ss) <= 5: B('SENTS', k, len(ss))
    if not ev: B('NO EVIDENCE', k)
    for sn in ss:
        if len(sn.split()) > 27: B('SENT', k, len(sn.split()), sn[:60])
    m = re.search(BADW, note, re.I)
    if m: B('WORD', k, m[0])
    base = f'https://files.openartchive.com/images/crops/{GROW}-{k}'; mg = o.get('mg', 'Painting'); reg = o['region']
    mr = o.get('mr') or ('East & Inner Asia' if re.match('Japan', reg) else 'Americas' if re.match('United States|Canada', reg) else 'Africa, Oceania & Indigenous Americas' if re.match('New Zealand|Australia|Samoa|Fiji|Niue|Tonga|Hawai|Vanuatu|Nauru|Cook|Microne', reg) else 'Europe')
    if re.match('England|Scotland|Netherlands|France|Germany|Italy|Switz|Spain|Belgium', reg): mr = 'Europe'
    if re.match('New Zealand|Australia|Samoa|Fiji|Niue|Tonga|Hawai|Vanuatu|Nauru|Cook|Microne', reg): mr = 'Africa, Oceania & Indigenous Americas'
    if re.match('United States|Canada', reg): mr = 'Americas'
    mm = o.get('mm') or {'Painting': 'Painting', 'Print': 'Print & Woodcut', 'Drawing & Watercolour': 'Drawing & Watercolour', 'Textile': 'Craft & Object', 'Photograph': 'Photograph & Film', 'Poster & Graphic': 'Letterform, Score & Ephemera', 'Craft & Object': 'Craft & Object', 'Map & Chart': 'Craft & Object'}[mg]
    w = {'id': vid, 'itemType': 'art', 'title': t, 'artist': maker, 'dateLabel': dl, 'yearNum': y, 'eraBucket': era(y), 'graphicForm': o.get('form', 'Full-Bleed Color'), 'craftSpec': '',
         'region': reg, 'medium': med, 'subjectShort': SUBJ[o['sj']], 'emotionShort': o['emo'], 'macroRegion': mr, 'macroMedium': mm,
         'imageUrl': base + '.jpg', 'highResUrl': base + '-full.jpg', 'sourceUrl': url, 'museum': MUSEUM, 'iconicScore': o.get('score', 210),
         'searchTags': (f"{e['tags']}, {o.get('kind', 'Te Papa')}, " + t.lower())[:400], 'isSeed': True, 'audit': 'verified', 'grow': GROW, 'mgHint': mg,
         'rights': 'Public domain. Te Papa marks this image No Known Copyright Restrictions: free to use, commercially too.', 'rightsTier': 'free', 'seeText': ss[0], 'ar': round(pw / ph, 3), 'note': note, 'noteRev': 4,
         'noteSource': url if page or not ws or not any(x[0] == 'W' for x in e['evs']) else next(x for x in ws if 'wikipedia' in x),
         'rawImageUrl': orig, 'rawHighResUrl': orig, 'crop': [round(v, 4) for v in CROPS[k][0]]}
    if dims: w['dimensions'] = dims
    ho = o.get('hold') or r['title']
    if plain(ho).lower().rstrip('.') != plain(t).lower(): w['titleOriginal'] = sq(ho)
    if o.get('shelf'): w['designShelf'] = list(o['shelf'])
    if o.get('eu'):
        w['euFree'] = o['eu']; aud.append(f"Free in the US (made before 1931); in Europe the maker's copyright runs until the end of {o['eu'] - 1}.")
    if o.get('aud'): aud.append(o['aud'])
    if dl == 'Undated': aud.append('The record gives no date; yearNum is a rough place in time from the maker’s life, for sorting only.')
    trimmed = CROPS[k][0] != [0, 0, 100, 100]
    w['auditNote'] = sq(f"The Te Papa round, {DAY}: chosen by eye. Label facts (title, maker, date, medium, size) from Te Papa's own record, reg. no. {r['reg']}, read {DAY}; credit line: {r['credit'] or 'none given'}. "
        + "The note's first sentence describes the picture from looking at it; its other facts are from " + ' and '.join(x for x in ("Te Papa's page" if page else 'the record' if any(x[0] == 'L' for x in e['evs']) else '', ', '.join(dict.fromkeys(ws))) if x) + '. '
        + ("Te Papa's title is kept in titleOriginal. " if 'titleOriginal' in w else '')
        + (f"Trimmed from the museum's photograph and hosted" if trimmed else 'Hosted') + f" here at up to {fw:,} × {fh:,} px; the museum's file is rawImageUrl. " + ' '.join(aud))
    out.append(w)
    open(f'{HERE}/w/src/{k}.txt', 'w', encoding='utf8').write(f'{t}\n{url} (read {DAY})\n\nWhat the note rests on:\n' + '\n'.join(f'- {x}\n  {u}' for u, x in ev) + '\n')
json.dump(out, open(HERE + '/dry.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), out[0]['id'], out[-1]['id'], 'bad', bad)
if UPDATE:   # after landing: write changed label and note fields onto the records already in works.js
    assert not bad and not miss and not dup
    raw = open(P, encoding='utf8').read(); byurl = {w['sourceUrl']: w for w in FULL if w.get('grow') == GROW}; n = 0
    for w in out:
        t = byurl[w['sourceUrl']]
        for f, v in w.items():
            if f not in ('id', 'searchTags') and t.get(f) != v: t[f] = v; n += 1; print('updated', t['id'], f)
    open(P, 'w', encoding='utf8').write(raw[:a] + json.dumps(FULL, ensure_ascii=False, separators=(',', ':')) + raw[b:]); print(n, 'fields')
if APPLY:
    assert not bad and not miss and not dup and not any(w.get('grow') == GROW for w in d)
    os.makedirs(VIS + '/img', exist_ok=True); os.makedirs(VIS + '/desc', exist_ok=True)
    for e, w in zip(I, out):
        im = Image.open(f"{WORK}/cr/{e['n']}.jpg").convert('RGB'); im.thumbnail((500, 500)); im.save(f"{VIS}/img/{w['id']}.jpg", quality=88)
    d += out; open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:])
    with open(f'{VIS}/desc/{GROW}.jsonl', 'w') as f:
        for w in out: f.write(json.dumps({'id': w['id'], 'd': w['seeText']}, ensure_ascii=False) + '\n')
    print('applied')
