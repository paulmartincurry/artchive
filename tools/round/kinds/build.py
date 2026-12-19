# New kinds of work (Paul, 19 Dec 2026: add all eighteen kinds from the explore, then trim what doesn't meet the bar).
# One engine for every round: python3 build.py <round> [--apply]
# <round>/picks.json maps a key to its source: C a Wikimedia Commons file, L a Library of Congress P&P item, M a Met Open Access object.
# <round>/raw/<key>.txt is the record as fetched (fetch.py); <round>/ii.json the addresses and sizes; <round>/wk/ fetched Wikipedia articles.
# Entries are in <round>/I/*.py:  E(key, title, maker, date label, year, medium, tags, note, evidence, **overrides)
# A note's first sentence says what is in the picture, from looking at it; every other fact needs evidence:
#   R(text) an exact string in the record, RX(regex) a pattern matched in the record, W(article, text) an exact string in a fetched article.
import json, re, sys, os, shutil, urllib.parse
from PIL import Image
R_ = sys.argv[1]; APPLY = '--apply' in sys.argv
KIT = os.path.dirname(os.path.abspath(__file__)); HERE = f'{KIT}/{R_}'; ROOT = os.path.abspath(KIT + '/../../..')
WORK = f'/home/user/kw/{R_}'; VIS = '/home/user/kw/vis'
P = ROOT + '/data/works.js'; s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
sq = lambda t: re.sub(r'\s+', ' ', t).strip()
LE, DI, PR, DW, PH, PA = 'Letterform, Score & Ephemera', 'Diagram, Cyanotype & Textile', 'Print & Woodcut', 'Drawing & Watercolour', 'Photograph & Film', 'Painting'
EU, AM, EA, SA, AF, OC = 'Europe', 'Americas', 'East & Inner Asia', 'Near East & South Asia', 'Africa', 'Oceania'
SUBJ = {'MG': 'Mirrors & Gardens', 'GD': 'Gods & Cosmos', 'DB': 'Demons & Beasts', 'SS': 'Sea & Storms', 'RW': 'Rebellion & War', 'BD': 'Blades & Duels', 'SD': 'Skulls & Death'}
ROUND = json.load(open(HERE + '/round.json'))   # {"grow":..., "label":..., "date":...}
def wurl(n):
    lang, n2 = (n[:2], n[3:]) if n[2:3] == ':' else ('en', n)
    return f'https://{lang}.wikipedia.org/wiki/' + urllib.parse.quote(n2.replace(' ', '_'))
def wclean(t):
    t = re.sub(r'<ref[^>]*?/>', '', t); t = re.sub(r'<ref.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'\{\{(?:lang|langx)\|[a-z-]+\|(?:link=no\|)?([^{}|]*)[^{}]*\}\}', r'\1', t)
    t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t); t = re.sub(r"'{2,}", '', t).replace('&nbsp;', ' ').replace('&ndash;', '–')
    return sq(t)
_wk = {}
def wk(n):
    if n not in _wk: _wk[n] = wclean(open(f'{HERE}/wk/{n}.txt', encoding='utf8').read())
    return _wk[n]
def W(n, t): return ('W', n, t)
def R(t): return ('R', t)
def RX(t): return ('X', t)
def RAW(k): return open(f'{HERE}/raw/{k}.txt', encoding='utf8').read()
I = []; D = {}
def E(k, title, artist, dl, year, medium, tags, note, evs, **ov):
    o = dict(D); o.update(ov); I.append(dict(k=str(k), t=title, artist=artist, dl=dl, y=year, medium=medium, tags=tags, note=note, evs=evs, o=o))
G = globals()
for f in sorted(os.listdir(HERE + '/I')):
    if f.endswith('.py'): D.clear(); exec(open(f'{HERE}/I/{f}', encoding='utf8').read(), G)
picks = json.load(open(HERE + '/picks.json')); ii = json.load(open(HERE + '/ii.json'))
LEFT = json.load(open(HERE + '/left.json')) if os.path.exists(HERE + '/left.json') else {}
CROPS = json.load(open(HERE + '/crops.json')) if os.path.exists(HERE + '/crops.json') else {}
assert len({e['k'] for e in I}) == len(I), 'duplicate key'
miss = [k for k in picks if k not in {e['k'] for e in I} and k not in LEFT]
if miss: print('NOT YET WRITTEN', len(miss), ' '.join(miss))
def era(y): return 'Ancient & Medieval' if y < 1400 else '1400–1650' if y < 1650 else '1650–1800' if y < 1800 else '1800–1920' if y <= 1920 else '1920–Now'
nid = max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT')) + 1
nk = lambda t, a_: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', t).lower()) + '|' + re.sub(r'[^a-z0-9]', '', a_.lower())
KEYS = {nk(w['title'], w.get('artist') or '') for w in d}
LICRE = r'\{\{\s*((?:PD|Pd|pd|CC|Cc|cc-|Flickr-no known|NoC|Licensed-PD|self\|cc|Licence ouverte|No known|Wellcome)[^}\n]*)'
BADW = r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]es|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|famous|colour|centre|theatre\b|grey|honour|favour'
SHELVES = {'Type & lettering', 'Ornament', 'Pattern', 'Colour plates', 'Labels & packaging', 'Wallpaper', 'Bookplates'}
out = []; desc = []; bad = 0
os.makedirs(HERE + '/w', exist_ok=True)
for e in I:
    k = e['k']; o = e['o']; t = e['t']; artist = e['artist']; y = e['y']; note = sq(e['note']); p = picks[k]; src = p['src']
    if k in LEFT: continue
    vid = f'VAULT-{nid}'; nid += 1; raw = RAW(k); inf = ii.get(k, {}); tf = f'{WORK}/big/{k}.jpg'
    if src == 'C':
        name = p['f']; url = 'https://commons.wikimedia.org/wiki/' + urllib.parse.quote(('File:' + name).replace(' ', '_'), safe=':/(),\'!*')
        orig = inf['url']; img = inf['thumb']; wh = (inf['w'], inf['h'])
        lic = sorted({sq(x) for x in re.findall(LICRE, raw)})
        if not lic: print('NO LICENCE TAG', k); bad += 1
        if re.search(r'\bnc\b|\bnd\b|non-?commercial|fair use', ' '.join(lic), re.I): print('NC/ND', k, lic); bad += 1
        if re.search(r'davidrumsey', raw, re.I): print('RUMSEY SOURCE', k); bad += 1
        rights = o['rights'].replace('{lic}', '; '.join(lic)[:110])
        how = f"its Wikimedia Commons file ({name}; {wh[0]:,} × {wh[1]:,} px), whose page and license tags were read." + (" The picture is Commons' 960 px rendering and the full-size link is the original file." if wh[0] > 960 else " The file is used whole.")
        museum = o.get('museum', '')
    elif src == 'L':
        if 'No known restrictions' not in raw: print('LOC RIGHTS', k); bad += 1
        url = 'https://www.loc.gov/pictures/item/%s/' % p['id']
        img = inf['v'].replace('cdn.loc.gov/', 'tile.loc.gov/storage-services/'); svc = re.search(r'/service/pnp/(\w+)/(\d+)/(\w+?)v\.jpg', inf['v'])
        orig = f"https://tile.loc.gov/image-services/iiif/service:pnp:{svc.group(1)}:{svc.group(3)}/full/pct:50/0/default.jpg" if o.get('iiif') else img
        wh = Image.open(tf).size; rights = o.get('rights', 'No known restrictions on publication (Library of Congress). Free to use.')
        how = f"the Library of Congress record ({url}), rights statement No known restrictions on publication."; museum = o.get('museum', 'Library of Congress, Prints and Photographs Division')
    else:
        j = json.load(open(f"/home/user/kw/met/{p['id']}.json")); assert j['isPublicDomain'], k
        url = j['objectURL']; img = j['primaryImageSmall'].replace(' ', '%20'); orig = j['primaryImage'].replace(' ', '%20'); wh = Image.open(tf).size
        rights = 'Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.'; museum = 'The Metropolitan Museum of Art, New York'
        how = f"the Met's own record ({url})."
        if '/original/' in orig: o['small_ok'] = True   # the local file is the Met's web-large rendition; the original is full size
        if j.get('dimensions') and not o.get('dims'): o['dims'] = j['dimensions'].split('\r\n')[0]
    if min(wh) < 590 and not o.get('small_ok'): print('SMALL', k, wh); bad += 1
    if url in s or orig in s: print('ALREADY ON SITE', k); bad += 1
    if nk(t, artist) in KEYS: print('TITLE CLASH', k, t); bad += 1
    KEYS.add(nk(t, artist))
    rsq = sq(raw); srcs = [f'Record ({url}), fetched {ROUND["date"]}:\n{raw[:6000]}']; ev = []; wsrc = None
    for x in e['evs']:
        if x[0] == 'X':
            m = re.search(x[1], rsq, flags=re.I)
            if not m: print('EV-X MISSING', k, x[1][:70]); bad += 1
            else: ev.append(m.group(0))
        elif x[0] == 'R':
            if sq(x[1]) not in rsq: print('EV-R MISSING', k, x[1][:70]); bad += 1
            ev.append(sq(x[1]))
        else:
            try: txt = wk(x[1])
            except Exception: print('NO ARTICLE', k, x[1]); bad += 1; continue
            q = txt.find(sq(x[2]))
            if q < 0: print('EV-W MISSING', k, x[1], '|', x[2][:70]); bad += 1; continue
            wsrc = wsrc or wurl(x[1]); srcs.append(f'From {wurl(x[1])} (fetched {ROUND["date"]}):\n' + txt[max(0, q - 300):q + len(sq(x[2])) + 300]); ev.append(sq(x[2]))
    ss = [x for x in re.split(r'(?<=[.!?])\s', note) if x]
    if not note: print('NO NOTE', k); bad += 1
    if len(note.split()) > 66: print('LONG', k, len(note.split()))
    if len(ss) > 5 or len(ss) < 2: print('SENTS', k, len(ss))
    if len(ss) > 1 and not ev: print('NOTE WITHOUT EVIDENCE', k); bad += 1
    for sn in ss:
        if len(sn.split()) > 26: print('SENT', k, len(sn.split()), sn[:50])
    mw = re.search(BADW, note, re.I)
    if mw: print('WORD', k, mw.group(0))
    assert '{' not in rights, (k, rights)
    crop = CROPS.get(k); rawimg, raworig = img, orig
    if crop: img = orig = f'images/crops/{R_}-{k}.jpg'; wh = (crop[4], crop[5])
    w = {'id': vid, 'itemType': 'art', 'title': t, 'artist': artist, 'dateLabel': e['dl'], 'yearNum': y, 'eraBucket': era(y), 'graphicForm': o.get('gf', 'Full-Bleed Color'), 'craftSpec': '',
         'region': o['region'], 'medium': e['medium'], 'subjectShort': SUBJ[o.get('sj', 'MG')], 'emotionShort': o.get('emo', 'Sublime'), 'macroRegion': o['mr'], 'macroMedium': o.get('mm', DI),
         'imageUrl': img, 'highResUrl': orig, 'sourceUrl': url, 'museum': museum, 'iconicScore': o.get('score', 215),
         'searchTags': (f"{e['tags']}, {o.get('kind', '')}, " + t.lower())[:400], 'isSeed': True, 'audit': 'verified', 'grow': ROUND['grow'],
         'mgHint': o.get('mg', ''), 'rights': rights, 'rightsTier': 'free', 'seeText': ss[0] if ss else '', 'ar': round(wh[0] / wh[1], 3),
         'note': note, 'noteRev': 4, 'noteSource': wsrc if (wsrc and not any(x[0] in 'RX' for x in e['evs'])) else url}
    if not w['mgHint']: del w['mgHint']
    if o.get('dims'): w['dimensions'] = o['dims']
    if crop: w['rawImageUrl'] = rawimg; w['rawHighResUrl'] = raworig; w['crop'] = crop[:4]
    if o.get('orig'): w['titleOriginal'] = o['orig']
    if o.get('shelf'): assert set(o['shelf']) <= SHELVES, k; w['designShelf'] = list(o['shelf'])
    if o.get('euFree'): w['euFree'] = o['euFree']
    w['auditNote'] = (f"{ROUND['label']}, {ROUND['date']}: chosen by eye from contact sheets. Label details from " + how
        + " The note's first sentence describes the picture from looking at it; its other facts are from the record" + (f" and the Wikipedia article {', '.join(sorted({x[1] for x in e['evs'] if x[0] == 'W'}))}" if wsrc else '') + '.'
        + (f" Cut from the scan's surround and hosted here at {crop[4]:,} × {crop[5]:,} px; the holder's files are kept as rawImageUrl and rawHighResUrl, the box in crop." if crop else '')
        + (f" The title in the original is {o['orig']}; the English is Claude's." if o.get('orig') else '')
        + (f" {o['an']}" if o.get('an') else '')
        + (f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] else ''))
    out.append(w); desc.append({'id': vid, 'd': w['seeText']})
    open(f'{HERE}/w/{k}.txt', 'w', encoding='utf8').write('\n\n'.join(srcs) + '\n\nEvidence strings:\n' + '\n'.join(ev))
    if APPLY:
        os.makedirs(VIS + '/img', exist_ok=True)
        if crop: shutil.copy(f'{WORK}/crop/{k}.jpg', f'{ROOT}/images/crops/{R_}-{k}.jpg'); tf = f'{WORK}/crop/{k}.jpg'
        t5 = Image.open(tf).convert('RGB'); t5.thumbnail((500, 500)); t5.save(f'{VIS}/img/{vid}.jpg', quality=88)
json.dump(out, open(HERE + '/dry.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), out[0]['id'] if out else '', out[-1]['id'] if out else '', 'bad', bad)
if APPLY:
    assert not bad and not miss
    d += out; open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:])
    os.makedirs(VIS + '/desc', exist_ok=True)
    with open(f'{VIS}/desc/{R_}.jsonl', 'w') as f:
        for x in desc: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print('applied')
