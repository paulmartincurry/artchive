# The design collection, round six (23 Dec 2026): Vienna. Postcards and posters from the Wien Museum (CC0), posters, plates and
# design drawings from the MAK, Museum of Applied Arts, Vienna (only what it marks Public Domain).
# Every pick was chosen by eye from contact sheets. records.json maps a pick number to [source, record as fetched, 23 Dec 2026].
# Entries are in I/*.py:
#   E(n, English title, the museum's title, Wiener Werkstätte card number or None, tags, note, evidence, **overrides)
# The first sentence of a note says what is on the sheet, from looking at it. Every other fact needs evidence: R(text) is an exact
# string from the museum's record, S(source, text) an exact string from a fetched article (cleaned of link and reference markup;
# the passages used are written to w/src/). The build refuses to apply if any string is missing.
# Run: python3 tools/round/vienna1/build.py [--apply]
import json, re, sys, os, urllib.parse
from PIL import Image
APPLY = '--apply' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
WORK = '/home/claude/vi'; VIS = '/home/claude/visv'; DAY = '23 Dec 2026'
P = ROOT + '/data/works.js'; s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
UPDATE = '--update' in sys.argv   # after landing: write changed label and note fields onto the records already in works.js
FULL = d
if not APPLY and any(w.get('grow') == 'vienna1' for w in d): d = [w for w in d if w.get('grow') != 'vienna1']; s = json.dumps(d, ensure_ascii=False)
sq = lambda t: re.sub(r'\s+', ' ', t).strip()
SUBJ = {'MG': 'Mirrors & Gardens', 'GD': 'Gods & Cosmos', 'DB': 'Demons & Beasts', 'SS': 'Sea & Storms', 'RW': 'Rebellion & War', 'BD': 'Blades & Duels', 'SD': 'Skulls & Death'}
SHELVES = {'Type & lettering', 'Ornament', 'Pattern', 'Colour plates', 'Labels & packaging', 'Wallpaper', 'Bookplates'}
# --- sources
def wclean(t):
    t = re.sub(r'<ref[^>]*/>|<ref.*?</ref>', '', t, flags=re.S)
    for _ in range(3): t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'\[\[(?:Datei|File|Bild|Kategorie|Category|Image)[^\]]*\]\]', '', t)
    t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t).replace('&nbsp;', ' ')
    return sq(re.sub(r"''+", '', t))
_src = {}
def src_text(k):
    if k not in _src: _src[k] = wclean(open(f'{WORK}/src/{k}.txt', encoding='utf8').read())
    return _src[k]
SRCURL = {'wm_postkarten': 'https://magazin.wienmuseum.at/die-postkarten-der-wiener-werkstaette'}
def surl(k):
    m = re.match(r'(en|de|fr|it|cs)_(.*)', k)
    return SRCURL.get(k) or f'https://{m[1]}.wikipedia.org/wiki/' + urllib.parse.quote(m[2].replace(' ', '_'))
def S(k, t): return ('S', k, t)
def R(t): return ('R', t)
I = []; D = {}
def E(n, en, de, ww, tags, note, evs, **ov):
    o = dict(D); o.update(ov); I.append(dict(n=str(n), en=en, de=de, ww=ww, tags=tags, note=sq(note), evs=evs, o=o))
G = globals(); exec(open(HERE + '/facts.py', encoding='utf8').read(), G)
for f in sorted(os.listdir(HERE + '/I')):
    if f.endswith('.py'): D.clear(); exec(open(f'{HERE}/I/{f}', encoding='utf8').read(), G)
CROPS = json.load(open(HERE + '/crops.json')); LEFT = json.load(open(HERE + '/left.json')); REC = json.load(open(HERE + '/records.json'))
# --- labels
NAMES = {'Josef (József) von Diveky (Divéky)': 'József Divéky', 'Franz Bernhard Kuhn': 'Franz Kuhn', 'Susi Singer (-Schinnerl)': 'Susi Singer', 'Adolf Boehm (Böhm)': 'Adolf Böhm',
         'Alois (Aloys) Hänisch': 'Alois Hänisch', 'Hans (Johann) Rathausky': 'Hans Rathausky', 'Egge (Eugen) Sturm-Skrla': 'Egge Sturm-Skrla', 'Joseph Maria Olbrich': 'Joseph Maria Olbrich',
         'Privat Antoine Théodore Livemont': 'Henri Privat-Livemont', 'Eugéne Samuel Grasset': 'Eugène Grasset', 'Maurice Realier - Dumas': 'Maurice Réalier-Dumas', 'Georg Müller - Breslau': 'Georg Müller-Breslau',
         'Hans Müller - Dachau': 'Hans Müller-Dachau', 'anonymous': 'Maker unknown'}
NAMES['J. P. Laurens'] = 'Jean-Paul Laurens'
NOTMAKER = re.compile(r'press|institute|Printer|Kunstanstalt|Zeitungs|Ges\.m|Reisser|Verlag|Verein|Wiener Werkst|Weiner|Unknown')
def era(y): return '1800–1920' if y <= 1920 else '1920–Now'
def cm(x): return x.replace(',', '.')
def wien(r):
    F = r['F']; ro = F.get('Role', []); who = [x for x in ro if re.search(r'\(\d{4}—', x) and not NOTMAKER.search(x)] or [x for x in ro if x == 'Alois Zapletal']
    maker = re.sub(r'\s*\(\d{4}—.*', '', who[0]) if who else 'Maker unknown'
    dm = ' '.join(F.get('Dimensions', [])); m = re.search(r'(?:Blattmaß|Bildmaß|Höhe\s*[×xX]\s*Breite):?\s*(?:ca\.\s*)?([\d.,]+)\s*×\s*([\d.,]+)', dm) or re.search(r'Höhe\D*([\d.,]+)\s*cm\D*Breite\D*([\d.,]+)', dm)
    return maker, ' '.join(F.get('Date', [])), (cm(m[1]), cm(m[2])) if m else None, dm
def mak(r):
    t = r['rec']; prod = sq(re.search(r'Production\n(.*?)\n(?:Material|Period|Subject)', t, re.S)[1]); mk = re.search(r'(?:design|illustrator): ([^,]*?)(?: \(\?\))?(?: ,|, |(?= (?:printing plant|client|studio|distribution|author|publisher|production))|$)', prod)
    ys = re.findall(r'(?:about |before |after )?\d{4}(?: - \d{4})?|1st quarter of the 20th century', prod); mm = re.search(r'Technique\n(.*?)\n(?:Measurements|Inventory number)', t, re.S)
    h = re.search(r'height:\s*([\d.]+)\s*cm', t); w = re.search(r'width:\s*([\d.]+)\s*cm', t)
    return (sq(mk[1]) if mk else 'Maker unknown'), (ys[0] if ys else ''), (h[1], w[1]) if h and w else None, sq(mm[1]).replace(' ,', ',') if mm else ''
def when(x):
    x = sq(x); x = re.sub(r'\s*[–—]\s*', '–', x); x = re.sub(r'^(?:um|around|about|circa|c\.|ca\.?)\s*', 'ca. ', x).replace(' - ', '–').replace('—', '–').replace(' (?)', '').rstrip('?').strip()
    if x.startswith('1st quarter'): return 'ca. 1900–1925', 1903
    ys = [int(y) for y in re.findall(r'\d{4}', x)]; return x, ys[0] if ys else 0
def makmed(m, kind):
    q = [x.strip() for x in m.split(',')]; q = ['ink' if x == 'ink / tusche' else x for x in q]
    pr = [x for x in q if 'lithograph' in x or 'planographic' in x or 'block' in x or 'letterpress' in x or 'carbon print' in x]
    if 'paper marbling technique' in q: return 'Marbled paper' + (' collage' if 'collage' in q else '')
    if 'Buchdruck' in m or 'Kombinationsdruck' in m: return 'Collotype and lithograph on paper'
    if 'carbon print' in q: return ('Color lithograph, line block, halftone, and letterpress' if 'color lithography' in q else 'Halftone and letterpress') + ' on paper'   # the MAK's English says carbon print where its German record says Autotypie, halftone
    if 'wrapping paper' in q: return 'Block print on wrapping paper'
    if 'chromolithography' in q: return 'Chromolithograph on paper' + (', embossed' if 'paper embossing' in q else '')
    if 'color lithography' in q: return 'Color lithograph and letterpress on paper'
    if any('lithography' == x for x in pr): return 'Color lithograph on paper' if kind else 'Lithograph on paper'
    if 'planographic print' in q: return 'Planographic print on paper'
    if 'printing block' in q: return 'Relief print on ' + ('cardboard' if 'cardboard' in q else 'paper')
    base = 'tracing paper' if 'tracing paper' in q else 'paper'
    order = [x for x in ('ink', 'gouache', 'watercolor', 'graphite pencil', 'colored pencil', 'opaque white pigment') if x in q]
    order = ['graphite' if x == 'graphite pencil' else 'opaque white' if x == 'opaque white pigment' else x for x in order]
    if not order: return ''
    t = order[0] if len(order) == 1 else ' and '.join(order) if len(order) == 2 else ', '.join(order[:-1]) + ', and ' + order[-1]
    return (t + ' on ' + base)[0].upper() + (t + ' on ' + base)[1:]
nk = lambda t, a_: re.sub(r'[^\w]', '', re.sub(r'\(.*?\)', '', t).lower()) + '|' + re.sub(r'[^\w]', '', a_.lower())
KEYS = {nk(w['title'], w.get('artist') or '') for w in d}
nid = max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT')) + 1
BADW = r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]es|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|\bfamous\b(?! Bird)|colour|centre|\btheatre\b|\bgrey\b|quiet reminder|speaks to'
assert len({e['n'] for e in I}) == len(I)
miss = [k for k in REC if k not in LEFT and k not in {e['n'] for e in I}]
if miss: print('NOT YET WRITTEN', *miss)
dup = [e['n'] for e in I if e['n'] in LEFT]
if dup: print('WRITTEN BUT LEFT OUT', *dup)
out = []; bad = 0
os.makedirs(HERE + '/w/src', exist_ok=True)
def B(*x):
    global bad
    bad += 1; print(*x)
for e in I:
    k = e['n']; o = e['o']; note = e['note']; nid += nid == 24523; vid = f'VAULT-{nid}'; nid += 1   # 24523 was a repeat, taken out
    kind, _, r = REC[k]; aud = []
    if kind == 'W':
        url = f"https://sammlung.wienmuseum.at/en/object/{r['id']}/"; orig = f"https://sammlung.wienmuseum.at/images/objects/{r['id']}/{r['img']}_full.jpg"
        museum = 'Wien Museum, Vienna'; maker, dl, dim, dmraw = wien(r); rsq = sq(json.dumps(r, ensure_ascii=False).replace('\\"', '"'))
        if r['lic'] != 'CC0': B('LICENSE', k, r['lic'])
        rights = 'Public domain. The Wien Museum releases this image under CC0: free to use, commercially too.'
        med = f"Color lithograph postcard, Wiener Werkstätte no. {e['ww']}" if o.get('card') and e['ww'] else 'Color lithograph postcard' if o.get('card') else 'Color lithograph on paper'
        inv = ' '.join(r['F'].get('Inventory number', []))
        if o.get('card') and e['ww'] and not re.search(rf"Nr\.? ?{e['ww']}\b", r['title']): B('CARD NUMBER', k, e['ww'], r['title'][:70])
    else:
        url = r['url']; orig = 'https://mak-media.azureedge.net/l/' + r['img']; museum = 'MAK, Museum of Applied Arts, Vienna'; maker, dl, dim, mm = mak(r); rsq = sq(r['rec'])
        rights = 'Public domain. The MAK marks this image Public Domain: free to use, commercially too.'; med = makmed(mm, 'poster' in o.get('kind', '') or 'Ströhl' in maker)
        inv = sq((re.search(r'Inventory number\n(.*?)\n(?:Acquisition|Department)', r['rec'], re.S) or [0, ''])[1])
    maker = NAMES.get(maker, maker); maker = 'Maker unknown' if o.get('unknown') else o.get('artist', maker)
    med = o.get('medium_card') or o.get('medium_full') or med
    dl, y = when(o.get('date', dl)); y = o.get('year', y)
    if not y: B('NO DATE', k, dl)
    if not med: B('NO MEDIUM', k)
    crop = CROPS[k]; ph, pw = crop[5], crop[4]
    dims = ''
    if dim:
        h, w_ = dim; fh, fw = float(h), float(w_)
        if o.get('card') and (fh > fw) != (ph > pw): h, w_ = w_, h; aud.append('The museum lists height and width the other way round; they are swapped here to match the card.')
        dims = f'{h} × {w_} cm'
        q = (float(h) / float(w_)) / (ph / pw)
        if k != '173' and not .8 < q < 1.25:   # 173 is trimmed to the printed block, inside the card
            if .8 < (float(w_) / float(h)) / (ph / pw) < 1.25: dims = f'{w_} × {h} cm'; aud.append('The museum lists height and width the other way round; they are swapped here to match the sheet.')
            else: print('SIZE LEFT OFF', k, dims, pw, ph); dims = ''; aud.append(f'The size in the record ({h} × {w_} cm) does not match the sheet in the photograph, so it is left off.')
    else: print('NO DIMS', k, dmraw if kind == 'W' else '')
    de = re.sub(r'\s*[(\[]([^()\[\]]*)[)\]]\s*', r', \1, ', e['de']).strip(' ,').replace(',,', ','); de = re.sub(r'\s+,', ',', de)
    t = e['en'] if (o.get('nohold') or de.lower() == e['en'].lower()) else f"{e['en']} ({de})"
    if nk(t, maker) in KEYS: B('TITLE CLASH', k, t)
    KEYS.add(nk(t, maker))
    if orig in s or f"/object/{r['id']}" in s or (kind == 'M' and r['id'] in s and f"_{r['id']}" in s): B('ALREADY ON SITE', k)
    src = [f'Museum record ({url}), fetched {DAY}:\n' + (json.dumps({x: r[x] for x in ('title', 'F')}, ensure_ascii=False, indent=1) if kind == 'W' else r['rec'])]; ev = []; ws = []
    for x in e['evs']:
        if x[0] == 'R':
            if sq(x[1]) not in rsq: B('EV-R MISSING', k, x[1][:80])
            ev.append(sq(x[1]))
        else:
            try: txt = src_text(x[1])
            except Exception: B('NO SOURCE', k, x[1]); continue
            q = txt.find(sq(x[2]))
            if q < 0: txt = sq(open(f'{WORK}/src/{x[1]}.txt', encoding='utf8').read()); q = txt.find(sq(x[2]))   # inside a template: match the raw page
            if q < 0: B('EV-S MISSING', k, x[1], '|', x[2][:80]); continue
            ws.append(x[1]); ev.append(sq(x[2])); src.append(f'From {surl(x[1])} (fetched {DAY}):\n' + txt[max(0, q - 200):q + len(sq(x[2])) + 200])
    ss = [x for x in re.split(r'(?<=[.!?])["”]?\s(?=["“A-ZÄÖÜ0-9])', re.sub(r'\b(Mr|Dr|St|No|Nos|ca|Mrs)\.', r'\1', note)) if x]
    if len(note.split()) > 68: B('LONG', k, len(note.split()))
    if not 2 <= len(ss) <= 5: print('SENTS', k, len(ss))
    if not ev: B('NO EVIDENCE', k)
    for sn in ss:
        if len(sn.split()) > 27: B('SENT', k, len(sn.split()), sn[:60])
    m = re.search(BADW, note, re.I)
    if m: B('WORD', k, m[0])
    if o.get('shelf') and not set(o['shelf']) <= SHELVES: B('SHELF', k)
    base = f'https://files.openartchive.com/images/crops/vienna1-{k}'
    w = {'id': vid, 'itemType': 'art', 'title': t, 'artist': maker, 'dateLabel': dl, 'yearNum': y, 'eraBucket': era(y), 'graphicForm': 'Full-Bleed Color', 'craftSpec': '',
         'region': o.get('region', 'Austria (Vienna)'), 'medium': med, 'subjectShort': SUBJ[o.get('sj', 'MG')], 'emotionShort': o.get('emo', 'Whimsy'), 'macroRegion': 'Americas' if 'United States' in o.get('region', '') else 'Europe', 'macroMedium': 'Letterform, Score & Ephemera',
         'imageUrl': base + '.jpg', 'highResUrl': base + '-full.jpg', 'sourceUrl': url, 'museum': museum, 'iconicScore': o.get('score', 210),
         'searchTags': (f"{e['tags']}, {o.get('kind', 'poster, graphic design')}, " + t.lower())[:400], 'isSeed': True, 'audit': 'verified', 'grow': 'vienna1', 'mgHint': 'Poster & Graphic',
         'rights': rights, 'rightsTier': 'free', 'seeText': ss[0], 'ar': round(pw / ph, 3), 'note': note, 'noteRev': 4, 'noteSource': url if any(x[0] == 'R' for x in e['evs']) or not ws else surl(ws[0]),
         'rawImageUrl': orig, 'rawHighResUrl': orig, 'crop': [round(v, 4) for v in crop[:4]]}
    if dims: w['dimensions'] = dims
    if t != e['en']: w['titleOriginal'] = e['de']
    if o.get('shelf'): w['designShelf'] = list(o['shelf'])
    if o.get('eu'):
        w['euFree'] = o['eu']; aud.append(f"Free in the US (published before 1931); in Europe the maker's copyright runs until the end of {o['eu'] - 1}, though the museum already marks the image Public Domain.")
    if o.get('aud'): aud.append(o['aud'])
    w['auditNote'] = sq(f"Design collection, round six (Vienna), {DAY}: chosen by eye from contact sheets of the museum's open images. Label details from the holder's own record ({museum}, inv. {inv}), read {DAY}. "
        + "The note's first sentence describes the sheet from looking at it; its other facts are from " + ('the record' if any(x[0] == 'R' for x in e['evs']) else '') + (' and ' if ws and any(x[0] == 'R' for x in e['evs']) else '') + (', '.join(dict.fromkeys(surl(x) for x in ws)) if ws else '') + '. '
        + (f"The museum's title is {e['de']}; the English is Claude's. " if t != e['en'] else 'The museum gives no title of its own; this one says what is shown. ' if o.get('nohold') else '')
        + f"Trimmed to the sheet from the museum's photograph and hosted here at up to {crop[6]:,} × {crop[7]:,} px; the museum's file is kept as rawImageUrl, the box in crop. " + ' '.join(aud))
    out.append(w)
    open(f'{HERE}/w/src/{k}.txt', 'w', encoding='utf8').write('\n\n'.join(src) + '\n\nEvidence strings:\n' + '\n'.join(ev))
json.dump(out, open(HERE + '/dry.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), out[0]['id'], out[-1]['id'], 'bad', bad)
if UPDATE:
    assert not bad and not miss and not dup
    raw = open(P, encoding='utf8').read(); new = {w['id']: w for w in out}; n = 0
    for w in FULL:
        for f, v in new.get(w['id'], {}).items():
            if w.get(f) != v: w[f] = v; n += 1; print('updated', w['id'], f)
    open(P, 'w', encoding='utf8').write(raw[:a] + json.dumps(FULL, ensure_ascii=False, separators=(',', ':')) + raw[b:]); print(n, 'fields')
if APPLY:
    assert not bad and not miss and not dup
    os.makedirs(VIS + '/img', exist_ok=True); os.makedirs(VIS + '/desc', exist_ok=True)
    for e, w in zip(I, out):
        im = Image.open(f"{WORK}/cr/{e['n']}.jpg").convert('RGB'); im.thumbnail((500, 500)); im.save(f"{VIS}/img/{w['id']}.jpg", quality=88)
    d += out; open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:])
    with open(VIS + '/desc/vienna1.jsonl', 'w') as f:
        for w in out: f.write(json.dumps({'id': w['id'], 'd': w['seeText']}, ensure_ascii=False) + '\n')
    print('applied')
