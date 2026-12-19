#!/usr/bin/env python3
"""The Public Domain calendar (the Saturday desk; Paul, 19 Dec 2026: monthly, and worldwide, not just the US).

Everything frees on 1 January, so the work is prep through the year. Under life plus 70 (the EU, the UK and most of
the world) a maker who died in year Y is free on 1 January Y+71; in the US, work published in year P is free on
1 January P+96, so the site's own test is both: free everywhere, or free in the US with an `euFree` label.
This lists makers worldwide who die out of copyright next 1 January, from Wikidata (painters, illustrators,
printmakers, photographers, designers, sculptors, cartoonists, writers and poets), interleaved by continent so
the list is never only European, and marks who is already on the site. Their status is kept in
tools/desk/pd/<year>.json (todo, held, round, skip, with a reason), so each monthly run picks up where the last left.

  python3 tools/desk/pdcal.py [--year 2027] [--top 12]   prints the next makers to look at and updates the file
"""
import datetime, glob, json, os, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
year = int(sys.argv[sys.argv.index('--year') + 1]) if '--year' in sys.argv else datetime.date.today().year + 1
top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 12
died = year - 71
OCC = 'wd:Q1028181 wd:Q644687 wd:Q11569986 wd:Q33231 wd:Q627325 wd:Q1281618 wd:Q1114448 wd:Q36180 wd:Q49757 wd:Q3391743 wd:Q1925963'
def sparql(q):
    req = urllib.request.Request('https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': q}),
        headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'ArtchiveDesk/1.0 (public domain calendar; github.com/paulmartincurry/artchive)'})
    for t in range(3):
        try: return json.load(urllib.request.urlopen(req, timeout=90))['results']['bindings']
        except Exception as e: err = e; time.sleep(5 * (t + 1))
    print('  Wikidata refused one occupation:', err); return []
rows = []
for o in OCC.split():   # one occupation at a time: the whole set in one query times out
    rows += sparql(f'''SELECT ?p ?pLabel ?sl ?cLabel ?ctLabel ?oLabel WHERE {{
      ?p wdt:P106 {o}; wdt:P570 ?d; wikibase:sitelinks ?sl. FILTER(YEAR(?d) = {died} && ?sl >= 12) BIND({o} AS ?o)
      OPTIONAL {{ ?p wdt:P27 ?c. OPTIONAL {{ ?c wdt:P30 ?ct. }} }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}'''); time.sleep(1)
v = lambda b, k: b.get(k, {}).get('value', '')
P = {}
for b in rows:
    q = v(b, 'p').rsplit('/', 1)[-1]
    if v(b, 'pLabel').startswith('Q'): continue
    m = P.setdefault(q, dict(q=q, name=v(b, 'pLabel'), sl=int(v(b, 'sl')), country=v(b, 'cLabel'), continent=v(b, 'ctLabel') or 'Unknown', occ=[]))
    if v(b, 'oLabel') not in m['occ']: m['occ'].append(v(b, 'oLabel'))
    if m['continent'] == 'Unknown' and v(b, 'ctLabel'): m['continent'] = v(b, 'ctLabel')
people = list(P.values())
for m in people: m['occ'] = ', '.join(m['occ'])
# who is on the site already
names = {}
for f in glob.glob(ROOT + '/data/works/*.jsonl'):
    for w in map(json.loads, open(f, encoding='utf8')):
        names[(w.get('artist') or '').lower()] = names.get((w.get('artist') or '').lower(), 0) + 1
for p in people: p['onSite'] = sum(n for a, n in names.items() if p['name'].lower() in a)
path = f'{HERE}/pd/{year}.json'
state = json.load(open(path)) if os.path.exists(path) else {'year': year, 'died': died, 'makers': {}}
for p in people:
    s = state['makers'].setdefault(p['q'], {'status': 'todo', 'why': ''}); s.update({k: p[k] for k in ('name', 'sl', 'country', 'continent', 'occ', 'onSite')})
state['checked'] = datetime.date.today().isoformat()
json.dump(state, open(path, 'w'), indent=1, ensure_ascii=False, sort_keys=True)
# next to look at: todo, interleaved by continent, most-known first
todo = sorted((m for m in state['makers'].values() if m['status'] == 'todo'), key=lambda m: -m['sl'])
by = {}
for m in todo: by.setdefault(m['continent'], []).append(m)
out, i = [], 0
while len(out) < top and any(by.values()):
    for c in sorted(by, key=lambda c: -by[c][0]['sl'] if by[c] else 0):
        if by[c] and len(out) < top: out.append(by[c].pop(0))
print(f'Class of {year} (died {died}): {len(state["makers"])} makers, {sum(1 for m in state["makers"].values() if m["status"] != "todo")} decided.')
for m in out: print(f'  {m["name"]} ({m["country"] or "?"}; {m["occ"]}) {m["sl"]} wikis, {m["onSite"]} on the site')
