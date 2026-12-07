#!/usr/bin/env python3
"""Find Wikidata ids for makers that tools/taste/match.json left unmatched (Paul, 7 Dec 2026: put the movement on
every work that could have one). Writes tools/movements/mq_extra.json: {maker string: QID}.

Each maker string gives a few name variants (qualifiers stripped: Attributed to, Workshop of, Circle of...; the
part after ", called"; the part before ", after"; brackets dropped and taken alone). Variants go through Wikidata's own
entity search, run inside the query service (mwapi EntitySearch, 40 names a query; the plain API rate-limits the sandbox),
and only humans are kept. A match is kept only when the person has an art occupation and, where the site gives a
year, was alive or nearly so when the work was made; among several such people none is taken (ambiguous).
"""
import json, re, sys, time, urllib.parse, urllib.request, collections
UA = 'ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; movement tags)'
def q(sp, tries=5):
    for t in range(tries):
        try:
            r = urllib.request.Request('https://query.wikidata.org/sparql', data=urllib.parse.urlencode({'query': sp}).encode(),
                headers={'Accept': 'application/sparql-results+json', 'User-Agent': UA})
            d = json.load(urllib.request.urlopen(r, timeout=180)); return [{k: v['value'] for k, v in b.items()} for b in d['results']['bindings']]
        except Exception as e:
            print('retry', t, str(e)[:90], file=sys.stderr); time.sleep(12 * (t + 1))
    return None
s = open('data/works.js', encoding='utf8').read(); d = json.loads(s[s.index('['):s.rindex(']') + 1])
M = json.load(open('tools/taste/match.json'))
ANON = re.compile(r'(?i)^(maker unknown|unknown|anonymous|unidentified|artist unknown)')
QUAL = re.compile(r'^(Attributed to|Workshop of|Studio of|Circle of|School of|Follower of|Manner of|Style of|Possibly by|Probably by|Formerly attributed to|After a design by|After designs by|After designs attributed to|After a design attributed to|After|Copy after|Imitator of|Circle or workshop of|Workshop or Circle of|Workshop active in .*? of) ', re.I)
def variants(m):
    out = []
    def add(x):
        x = re.sub(r'\s+', ' ', x).strip(' ,;.')
        if x and len(x) > 2 and x not in out: out.append(x)
    base = QUAL.sub('', m)
    base = re.sub(r'\s+(and|or) workshop$', '', base, flags=re.I)
    add(base)
    if ', called ' in base: add(base.split(', called ')[1]); add(base.split(', called ')[0])
    if ', after ' in base: add(base.split(', after ')[0])
    for sep in (' & ', ' and ', '; '):
        if sep in base and not base.startswith('The '): add(base.split(sep)[0])
    br = re.findall(r'\(([^)]+)\)', base)
    nob = re.sub(r'\s*\([^)]*\)', '', base); add(nob)
    for b in br: add(b)
    add(re.sub(r'^(Sir|Dame|Lord) ', '', nob))
    add(re.sub(r',? (Jr\.|Sr\.|the Elder|the Younger|I|II|III)$', '', nob))
    return out[:6]
years = collections.defaultdict(list)
for w in d:
    if w['itemType'] != 'art' or (M.get(w['id']) or {}).get('mq') or ANON.match(w['artist']): continue
    y = w.get('yearNum')
    try: years[w['artist']].append(float(y))
    except (TypeError, ValueError): pass
    years[w['artist']]
makers = sorted(years)
V = {m: variants(m) for m in makers}
names = sorted({v for vs in V.values() for v in vs})
print('makers', len(makers), 'name variants', len(names), file=sys.stderr)
ART = ('painter','artist','printmaker','engraver','sculptor','photographer','illustrator','draftsperson','draughtsman','designer',
 'architect','ceramicist','potter','calligrapher','illuminator','miniaturist','goldsmith','silversmith','lithographer','etcher',
 'woodcut','cartographer','caricaturist','cartoonist','poster','watercolourist','watercolorist','textile','weaver','glass',
 'jeweller','jeweler','enamel','lacquer','furniture','cabinetmaker','medallist','decorator','botanical illustrator','scientific illustrator','film director',
 'cinematographer','scenographer','set designer','costume designer','graphic','typographer','muralist','icon','ukiyo-e','woodblock')
cache_p = '/home/claude/mv/lab_hits.json'
try: hits = json.load(open(cache_p))
except (OSError, ValueError): hits = {}
todo = [n for n in names if n not in hits]
for i in range(0, len(todo), 40):
    chunk = todo[i:i + 40]
    vals = ' '.join(json.dumps(n, ensure_ascii=False) for n in chunk)
    sp = f'''SELECT ?n ?p WHERE {{ VALUES ?n {{ {vals} }}
      SERVICE wikibase:mwapi {{ bd:serviceParam wikibase:endpoint "www.wikidata.org"; wikibase:api "EntitySearch";
        mwapi:search ?n; mwapi:language "en"; mwapi:limit "6". ?p wikibase:apiOutputItem mwapi:item. }}
      ?p wdt:P31 wd:Q5 . }}'''
    r = q(sp)
    if r is None: print('failed chunk', i, file=sys.stderr); continue
    for n in chunk: hits.setdefault(n, [])
    for x in r:
        qid = x['p'].rsplit('/', 1)[-1]
        if qid not in hits[x['n']]: hits[x['n']].append(qid)
    json.dump(hits, open(cache_p, 'w'), ensure_ascii=False)
    if i % 400 == 0: print(i, len(r), file=sys.stderr)
    time.sleep(1)
cands = sorted({qq for v in hits.values() for qq in v})
info_p = '/home/claude/mv/person_info.json'
try: info = json.load(open(info_p))
except (OSError, ValueError): info = {}
todo = [c for c in cands if c not in info]
for i in range(0, len(todo), 150):
    chunk = todo[i:i + 150]
    vals = ' '.join('wd:' + c for c in chunk)
    sp = f'''SELECT ?p ?b ?dd (GROUP_CONCAT(DISTINCT ?ol; separator="|") AS ?occ) (COUNT(DISTINCT ?site) AS ?sl) WHERE {{ VALUES ?p {{ {vals} }}
      OPTIONAL {{ ?p wdt:P569 ?b }} OPTIONAL {{ ?p wdt:P570 ?dd }}
      OPTIONAL {{ ?p wdt:P106 ?o . ?o rdfs:label ?ol FILTER(lang(?ol)="en") }}
      OPTIONAL {{ ?site schema:about ?p }} }} GROUP BY ?p ?b ?dd'''
    r = q(sp)
    if r is None: continue
    for x in r:
        qid = x['p'].rsplit('/', 1)[-1]
        e = info.setdefault(qid, {'b': None, 'd': None, 'occ': '', 'sl': 0})
        def yr(v):
            m = re.match(r'(-?\d{1,4})', v or ''); return int(m.group(1)) if m else None
        e['b'] = e['b'] or yr(x.get('b')); e['d'] = e['d'] or yr(x.get('dd')); e['occ'] = x.get('occ') or e['occ']; e['sl'] = max(e['sl'], int(x.get('sl', 0)))
    json.dump(info, open(info_p, 'w'), ensure_ascii=False)
    print('info', i, len(r), file=sys.stderr); time.sleep(2)
out = {}; amb = {}
for m in makers:
    ys = years[m]
    pool = []
    for v in V[m]:
        for qq in hits.get(v, []):
            if qq in pool: continue
            e = info.get(qq) or {}
            if not any(a in (e.get('occ') or '').lower() for a in ART): continue
            if ys and e.get('b') is not None and min(ys) < e['b'] + 8: continue
            if ys and e.get('d') is not None and max(ys) > e['d'] + 25: continue
            pool.append(qq)
        if pool: break
    if len(pool) == 1: out[m] = pool[0]
    elif len(pool) > 1:
        best = sorted(pool, key=lambda qq: -(info[qq].get('sl') or 0))
        if (info[best[0]].get('sl') or 0) >= 3 * max(1, info[best[1]].get('sl') or 0): out[m] = best[0]
        else: amb[m] = pool
json.dump(out, open('tools/movements/mq_extra.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
json.dump(amb, open('/home/claude/mv/ambiguous.json', 'w'), ensure_ascii=False, indent=1)
print('matched', len(out), 'of', len(makers), 'ambiguous', len(amb))
