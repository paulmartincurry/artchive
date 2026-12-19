# The design collection, round four (19 Dec 2026): Cooper Hewitt, Smithsonian Design Museum, through the Smithsonian Open Access API.
# Every pick was chosen by eye from contact sheets. picks.json maps a pick number to its Smithsonian record (record id, image id,
# pixel size, record link); raw/<n>.txt is the record's text as the API returned it (CC0 media only).
# Entries are in I/*.py:  E(n, title, maker, date label, year, medium, tags, note, evidence, **overrides)
# The first sentence of a note says what is on the sheet, from the record's description and from looking. Every other fact needs
# evidence: R(text) an exact string from the record, RX(regex) matched against it, W(article, text) an exact string from a fetched
# Wikipedia article in wk/. The build refuses to apply if any string is missing.
# Run: python3 tools/round/design4/build.py [--apply]
import json, re, sys, os, hashlib, shutil, urllib.parse
from PIL import Image
APPLY = '--apply' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
WORK = '/home/claude/d4'; VIS = '/home/claude/vis4'
P = ROOT + '/data/works.js'; s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
sq = lambda t: re.sub(r'\s+', ' ', t).strip()
LE = 'Letterform, Score & Ephemera'
EU, AM = 'Europe', 'Americas'
SUBJ = {'MG': 'Mirrors & Gardens', 'GD': 'Gods & Cosmos', 'DB': 'Demons & Beasts', 'SS': 'Sea & Storms', 'RW': 'Rebellion & War', 'BD': 'Blades & Duels', 'SD': 'Skulls & Death'}
def wurl(n):
    lang, n2 = (n[:2], n[3:]) if n[2:3] == ':' else ('en', n)
    return f'https://{lang}.wikipedia.org/wiki/' + urllib.parse.quote(n2.replace(' ', '_'))
def wclean(t):
    t = re.sub(r'<ref[^>]*?/>', '', t); t = re.sub(r'<ref.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'\{\{(?:lang|langx)\|[a-z-]+\|(?:link=no\|)?([^{}|]*)[^{}]*\}\}', r'\1', t)
    t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t); t = re.sub(r"'{2,}", '', t).replace('&nbsp;', ' ')
    return sq(t)
_wk = {}
def wk(n):
    if n not in _wk:
        f = f'{HERE}/wk/{n}.txt'
        if not os.path.exists(f): f = f'{WORK}/wp/{n}.txt'
        _wk[n] = wclean(open(f, encoding='utf8').read())
    return _wk[n]
def W(n, t): return ('W', n, t)
def R(t): return ('R', t)
def RX(t): return ('X', t)   # regex, matched against the squeezed Commons text; the match is the evidence
def pd(why): return f"Public domain: {why} (Wikimedia Commons: {{lic}}). Free to use."
def photo(why, who, lic): return f"The poster is public domain: {why}. The photograph is by {who}, {lic}: credit the photographer" + (" and share changed versions under the same license." if 'SA' in lic else ".")
I = []; D = {}
def E(n, title, artist, dl, year, medium, tags, note, evs, **ov):
    o = dict(D); o.update(ov); I.append(dict(n=str(n), t=title, artist=artist, dl=dl, y=year, medium=medium, tags=tags, note=note, evs=evs, o=o))
G = globals()
for f in sorted(os.listdir(HERE + '/I')):
    if f.endswith('.py'): D.clear(); exec(open(f'{HERE}/I/{f}', encoding='utf8').read(), G)

LEFT = json.load(open(HERE + '/left.json'))
picks = {k: v for k, v in json.load(open(HERE + '/picks.json')).items() if k not in LEFT}
I = [e for e in I if e['n'] not in LEFT]
assert len({e['n'] for e in I}) == len(I)
miss = [k for k in picks if k not in {e['n'] for e in I}]
if miss: print('NOT YET WRITTEN', len(miss), ' '.join(miss))
def era(y): return '1650–1800' if y < 1800 else '1800–1920' if y <= 1920 else '1920–Now'
nid = max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT')) + 1
nk = lambda t, a_: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', t).lower()) + '|' + re.sub(r'[^a-z0-9]', '', a_.lower())
KEYS = {nk(w['title'], w.get('artist') or '') for w in d}
SHELVES = {'Type & lettering', 'Ornament', 'Pattern', 'Colour plates', 'Labels & packaging', 'Wallpaper', 'Bookplates'}
BADW = r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]es|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|famous|colour|centre|theatre\b|grey'
out = []; desc = []; bad = 0
for e in I:
    k = e['n']; o = e['o']; t = e['t']; artist = e['artist']; y = e['y']; note = sq(e['note'])
    vid = f'VAULT-{nid}'; nid += 1
    p = picks[k]; raw = open(f'{HERE}/raw/{k}.txt', encoding='utf8').read(); url = p['link']
    assert p['rights'] == 'CC0' and url.startswith('https://collection.cooperhewitt.org/'), k
    if min(p['w'], p['h']) < 600: print('SMALL', k); bad += 1
    base = 'https://ids.si.edu/ids/deliveryService?id=' + p['ids']
    if url in s or p['ids'] in s: print('ALREADY ON SITE', k); bad += 1
    if nk(t, artist) in KEYS: print('TITLE CLASH', k, t); bad += 1
    KEYS.add(nk(t, artist))
    rsq = sq(raw); src = [f'Smithsonian Open Access record {p["rid"]} ({url}), fetched 19 Dec 2026:\n{raw}']; ev = []; wsrc = None
    for x in e['evs']:
        if x[0] == 'X':
            m = re.search(x[1], rsq, flags=re.I)
            if not m: print('EV-X MISSING', k, x[1][:70]); bad += 1
            else: ev.append(m.group(0))
        elif x[0] == 'R':
            if sq(x[1]) not in rsq: print('EV-R MISSING', k, x[1][:70]); bad += 1
            ev.append(sq(x[1]))
        else:
            txt = wk(x[1]); q = txt.find(sq(x[2]))
            if q < 0: print('EV-W MISSING', k, x[1], '|', x[2][:70]); bad += 1; continue
            wsrc = wsrc or wurl(x[1]); src.append(f'From {wurl(x[1])} (fetched 19 Dec 2026):\n' + txt[max(0, q - 300):q + len(sq(x[2])) + 300]); ev.append(sq(x[2]))
    if len(note.split()) > 66: print('LONG', k, len(note.split()))
    ss = [x for x in re.split(r'(?<=[.!?])\s', note) if x]
    if len(ss) > 5 or len(ss) < 2: print('SENTS', k, len(ss))
    if not ev: print('NOTE WITHOUT EVIDENCE', k); bad += 1
    for sn in ss:
        if len(sn.split()) > 26: print('SENT', k, len(sn.split()), sn[:50])
    m = re.search(BADW, note, re.I)
    if m: print('WORD', k, m.group(0)); bad += 1
    if str(y) not in e['dl'] and not o.get('yr'): pass
    w = {'id': vid, 'itemType': 'art', 'title': t, 'artist': artist, 'dateLabel': e['dl'], 'yearNum': y, 'eraBucket': era(y), 'graphicForm': 'Full-Bleed Color', 'craftSpec': '',
         'region': o['region'], 'medium': e['medium'], 'subjectShort': SUBJ[o.get('sj', 'MG')], 'emotionShort': o.get('emo', 'Whimsy'), 'macroRegion': o['mr'], 'macroMedium': o.get('mm', 'Drawing & Watercolour'),
         'imageUrl': base + '&max=960', 'highResUrl': base, 'sourceUrl': url, 'museum': 'Cooper Hewitt, Smithsonian Design Museum, New York', 'iconicScore': o.get('score', 200),
         'searchTags': (f"{e['tags']}, {o.get('kind', 'pattern, design, textile design, decorative art')}, " + t.lower() + ', cooper hewitt, smithsonian design museum')[:400], 'isSeed': True, 'audit': 'verified', 'grow': 'design4',
         'mgHint': o.get('mg', 'Drawing & Watercolour'), 'rights': 'Public domain (Smithsonian Open Access, CC0). Free to use.', 'rightsTier': 'free', 'seeText': ss[0] if ss else '', 'ar': round(p['w'] / p['h'], 3),
         'note': note, 'noteRev': 4, 'noteSource': url}
    if p['dims'] and re.search(r'\d\s*[x×]\s*\d.*cm', p['dims']): w['dimensions'] = re.sub(r'^(Sheet|Overall|H x W( x D)?( \([^)]*\))?|L x W|a\))\s*:?\s*', '', p['dims']).strip()
    if t != p['title']: w['titleOriginal'] = p['title']
    assert set(o['shelf']) <= SHELVES, k; w['designShelf'] = list(o['shelf'])
    w['auditNote'] = ("Design collection, round four (Cooper Hewitt), 19 Dec 2026: chosen by eye from contact sheets of the museum's open-access records. Label details from the Smithsonian Open Access record "
        + f"{p['rid']} (image {p['ids']}, {p['w']:,} × {p['h']:,} px, marked CC0), read through the Smithsonian's API. The picture is the Smithsonian's 960 px rendering and the full-size link is the whole file."
        + " The note's first sentence follows the record's description and the picture; its other facts are from the record" + (f" and the Wikipedia article {', '.join(sorted({x[1] for x in e['evs'] if x[0] == 'W'}))}" if wsrc else '') + '.'
        + (f" The museum's title is {p['title']}; the title here is descriptive, to tell it from others with the same title." if t != p['title'] else '')
        + (f" {o['an']}" if o.get('an') else '')
        + (f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] else ''))
    out.append(w); desc.append({'id': vid, 'd': w['seeText']})
    open(f'{HERE}/w/src/{k}.txt', 'w', encoding='utf8').write('\n\n'.join(src) + '\n\nEvidence strings:\n' + '\n'.join(ev))
    if APPLY:
        os.makedirs(VIS + '/img', exist_ok=True)
        t5 = Image.open(f'{WORK}/th5/{k}.jpg').convert('RGB'); t5.thumbnail((500, 500)); t5.save(f'{VIS}/img/{vid}.jpg', quality=88)
json.dump(out, open(HERE + '/dry.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), out[0]['id'] if out else '', out[-1]['id'] if out else '', 'bad', bad)
if APPLY:
    assert not bad and not miss
    d += out; open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:])
    os.makedirs(VIS + '/desc', exist_ok=True)
    with open(VIS + '/desc/design4.jsonl', 'w') as f:
        for x in desc: f.write(json.dumps(x, ensure_ascii=False) + '\n')
