# The design collection, round five (19 Dec 2026): design from around the world, from Wikimedia Commons
# (Cappiello's posters, Japanese posters and pattern books, Ravi Varma Press prints). Same kit as round two:
# Every pick was chosen by eye from contact sheets of the makers' Commons categories. picks.json maps a pick number to its
# Commons file; raw/<n>.txt is the file page as fetched; ii.json holds the confirmed addresses and sizes.
# Entries are in I/*.py:
#   E(n, title, maker, date label, year, medium, tags, note, evidence, **overrides)
# The first sentence of a note says what is on the sheet, from looking at it. Every other fact needs evidence: R(text) is an exact
# string from the file page in raw/, W(article, text) an exact string from a fetched English Wikipedia article (cleaned of link
# and reference markup; the passages used are written to w/src/). The build refuses to apply if any string is missing.
# Run: python3 tools/round/design5/build.py [--apply]
import json, re, sys, os, hashlib, shutil, urllib.parse
from PIL import Image
APPLY = '--apply' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
WORK = '/home/claude/d5'; VIS = '/home/claude/vis5'
P = ROOT + '/data/works.js'; s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
sq = lambda t: re.sub(r'\s+', ' ', t).strip()
LE = 'Letterform, Score & Ephemera'
EU, AM, EA, SA = 'Europe', 'Americas', 'East & Inner Asia', 'Near East & South Asia'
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
def RAW(n): return open(f'{HERE}/raw/{n}.txt', encoding='utf8').read()
I = []; D = {}
def E(n, title, artist, dl, year, medium, tags, note, evs, **ov):
    o = dict(D); o.update(ov); I.append(dict(n=str(n), t=title, artist=artist, dl=dl, y=year, medium=medium, tags=tags, note=note, evs=evs, o=o))
G = globals()
for f in sorted(os.listdir(HERE + '/I')):
    if f.endswith('.py'): D.clear(); exec(open(f'{HERE}/I/{f}', encoding='utf8').read(), G)
CROPS = json.load(open(HERE + '/crops.json'))
LEFT = json.load(open(HERE + '/left.json'))   # picks dropped while writing, with the reason
picks = {k: v for k, v in json.load(open(HERE + '/picks.json')).items() if k not in LEFT}; ii = json.load(open(HERE + '/ii.json'))
assert len({e['n'] for e in I}) == len(I)
miss = [k for k in picks if k not in {e['n'] for e in I}]
if miss: print('NOT YET WRITTEN', len(miss), ' '.join(miss))
def era(y): return '1800–1920' if y <= 1920 else '1920–Now'
nid = max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT')) + 1
nk = lambda t, a_: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', t).lower()) + '|' + re.sub(r'[^a-z0-9]', '', a_.lower())
KEYS = {nk(w['title'], w.get('artist') or '') for w in d}
LICRE = r'\{\{\s*((?:PD|Pd|pd|CC|Cc|cc-|Flickr-no known|NoC|Licensed-PD|self\|cc|Licence ouverte|No known)[^}\n]*)'
SHELVES = {'Type & lettering', 'Ornament', 'Pattern', 'Colour plates', 'Labels & packaging', 'Wallpaper', 'Bookplates'}
out = []; desc = []; bad = 0
os.makedirs(HERE + '/w/src', exist_ok=True)
for e in I:
    k = e['n']; o = e['o']; t = e['t']; artist = e['artist']; y = e['y']; note = sq(e['note'])
    vid = f'VAULT-{nid}'; nid += 1
    name = picks[k][5:]; ft = 'File:' + name; raw = open(f'{HERE}/raw/{k}.txt', encoding='utf8').read(); inf = ii[k]
    orig = inf['url']; th = inf['thumb']
    un = name.replace(' ', '_'); h = hashlib.md5(un.encode()).hexdigest()
    assert orig.startswith(f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/'), ft
    assert inf['w'] <= 960 or '/960px-' in th, (ft, th)
    if min(inf['w'], inf['h']) < 600: print('SMALL', k, inf['w'], inf['h']); bad += 1
    img = th if inf['w'] > 960 else orig
    crop = CROPS.get(str(k)); cf = f'{WORK}/crop/{k}.jpg'
    url = 'https://commons.wikimedia.org/wiki/' + urllib.parse.quote(ft.replace(' ', '_'), safe=':/(),\'!*')
    lic = sorted({sq(x) for x in re.findall(LICRE, raw)})
    if not lic: print('NO LICENCE TAG', k); bad += 1
    if re.search(r'\bnc\b|\bnd\b|non-?commercial|fair use', ' '.join(lic), re.I): print('NC/ND', k, lic); bad += 1
    rights = o['rights'].replace('{lic}', '; '.join(lic)[:110])
    if url in s or orig in s: print('ALREADY ON SITE', k); bad += 1
    if nk(t, artist) in KEYS: print('TITLE CLASH', k, t); bad += 1
    KEYS.add(nk(t, artist))
    rsq = sq(raw); src = [f'Commons file page ({url}), fetched 19 Dec 2026:\n{raw[:6000]}']; ev = []; wsrc = None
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
            wsrc = wsrc or wurl(x[1]); src.append(f'From {wurl(x[1])} (fetched 19 Dec 2026):\n' + txt[max(0, q - 300):q + len(sq(x[2])) + 300]); ev.append(sq(x[2]))
    if not note: print('NO NOTE', k); bad += 1
    if len(note.split()) > 66: print('LONG', k, len(note.split()))
    ss = [x for x in re.split(r'(?<=[.!?])\s', note) if x]
    if len(ss) > 5 or len(ss) < 2: print('SENTS', k, len(ss))
    if len(ss) > 1 and not ev: print('NOTE WITHOUT EVIDENCE', k); bad += 1
    for sn in ss:
        if len(sn.split()) > 26: print('SENT', k, len(sn.split()), sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]es|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|famous|colour|centre|theatre\b|grey', note, re.I): print('WORD', k, re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]es|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|famous|colour|centre|theatre\b|grey', note, re.I).group(0))
    assert '{' not in rights, (k, rights)
    tf = f'{WORK}/th5/{k}.jpg'; wh = (inf['w'], inf['h'])
    if not os.path.exists(tf) or os.path.getsize(tf) < 5000: tf = f'{WORK}/th/{k}.jpg'
    rawimg, raworig = img, orig
    if crop:
        tf = cf; wh = (crop[4], crop[5]); img = orig = f'images/crops/design5-{k}.jpg'
    w = {'id': vid, 'itemType': 'art', 'title': t, 'artist': artist, 'dateLabel': e['dl'], 'yearNum': y, 'eraBucket': era(y), 'graphicForm': 'Full-Bleed Color', 'craftSpec': '',
         'region': o['region'], 'medium': e['medium'], 'subjectShort': SUBJ[o.get('sj', 'MG')], 'emotionShort': o.get('emo', 'Whimsy'), 'macroRegion': o['mr'], 'macroMedium': o.get('mm', LE),
         'imageUrl': img, 'highResUrl': orig, 'sourceUrl': url, 'museum': o.get('museum', ''), 'iconicScore': o.get('score', 210),
         'searchTags': (f"{e['tags']}, {o.get('kind', 'poster, graphic design, advertising, lithograph')}, " + t.lower())[:400], 'isSeed': True, 'audit': 'verified', 'grow': 'design5',
         'mgHint': o.get('mg', 'Poster & Graphic'), 'rights': rights, 'rightsTier': 'free', 'seeText': ss[0] if ss else '', 'ar': round(wh[0] / wh[1], 3),
         'note': note, 'noteRev': 4, 'noteSource': wsrc if (wsrc and not any(x[0] in 'RX' for x in e['evs'])) else url}
    if o.get('dims'): w['dimensions'] = o['dims']
    if crop: w['rawImageUrl'] = rawimg; w['rawHighResUrl'] = raworig; w['crop'] = crop[:4]
    if o.get('orig'): w['titleOriginal'] = o['orig']
    if o.get('shelf'):
        assert set(o['shelf']) <= SHELVES, k; w['designShelf'] = list(o['shelf'])
    if o.get('euFree'): w['euFree'] = o['euFree']
    w['auditNote'] = ("Design collection, round five (design from around the world), 19 Dec 2026: chosen by eye from contact sheets of Wikimedia Commons categories. Label details from its Commons file "
        + f"({name}; {inf['w']:,} × {inf['h']:,} px), whose page and license tags were read." + (" The picture is Commons' 960 px rendering and the full-size link is the original file." if inf['w'] > 960 else " The file is used whole.")
        + " The note's first sentence describes the sheet from looking at it; its other facts are from the file page" + (f" and the Wikipedia article {', '.join(sorted({x[1] for x in e['evs'] if x[0] == 'W'}))}" if wsrc else '') + '.'
        + (f" Cut from the scan's color-bar surround on 19 Dec 2026 and hosted here at {crop[4]:,} × {crop[5]:,} px; the Commons files are kept as rawImageUrl and rawHighResUrl, the box in crop." if crop else '')
        + (f" The title in the original is {o['orig']}; the English is Claude's." if o.get('orig') else '')
        + (f" {o['an']}" if o.get('an') else '')
        + (f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] else ''))
    out.append(w); desc.append({'id': vid, 'd': w['seeText']})
    open(f'{HERE}/w/src/{k}.txt', 'w', encoding='utf8').write('\n\n'.join(src) + '\n\nEvidence strings:\n' + '\n'.join(ev))
    if APPLY:
        os.makedirs(VIS + '/img', exist_ok=True)
        if crop: shutil.copy(cf, f'{ROOT}/images/crops/design5-{k}.jpg')
        t5 = Image.open(tf).convert('RGB'); t5.thumbnail((500, 500)); t5.save(f'{VIS}/img/{vid}.jpg', quality=88)
json.dump(out, open(HERE + '/dry.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), out[0]['id'] if out else '', out[-1]['id'] if out else '', 'bad', bad)
if APPLY:
    assert not bad and not miss
    d += out; open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:])
    os.makedirs(VIS + '/desc', exist_ok=True)
    with open(VIS + '/desc/design5.jsonl', 'w') as f:
        for x in desc: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print('applied')
