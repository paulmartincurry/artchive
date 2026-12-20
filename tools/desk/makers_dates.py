#!/usr/bin/env python3
"""Birth and death days of the makers on the site, for the Calendar (19 Dec 2026).

  python3 tools/desk/makers_dates.py        writes tools/desk/makers-dates.json (about five minutes)

Asks Wikidata, by English name, for every maker with 4 or more works or one work of taste 60 or more; keeps the
best-known person of that name (most sitelinks) and only dates given to the day. A name can match the wrong person and
an old date can be a baptism or a guess, so the Calendar says "by Wikidata" and a letter checks before it leans on one.
Run it again after a big round of new makers; dates.py reads the file.
"""
import json, os, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t = open(os.path.join(ROOT, 'data/works.js'), encoding='utf-8').read()
W = json.loads(t[t.index('['):t.rindex(']') + 1])
n, best = {}, {}
for w in W:
    a = (w.get('artist') or '').strip()
    if not a or 'unknown' in a.lower(): continue
    n[a] = n.get(a, 0) + 1
    try: best[a] = max(best.get(a, 0), float(w.get('taste') or w.get('fame') or 0))
    except ValueError: pass
names = sorted((a for a in n if n[a] >= 4 or best.get(a, 0) >= 60), key=lambda a: -best.get(a, 0))
out = {}
def q(batch):
    vals = ' '.join('"%s"@en' % x.replace('\\', '').replace('"', '') for x in batch)
    s = f'''SELECT ?name ?p ?sl ?b ?bp ?d ?dp WHERE {{ VALUES ?name {{ {vals} }}
      ?p rdfs:label ?name; wdt:P31 wd:Q5; wikibase:sitelinks ?sl.
      OPTIONAL {{ ?p p:P569/psv:P569 [wikibase:timeValue ?b; wikibase:timePrecision ?bp] }}
      OPTIONAL {{ ?p p:P570/psv:P570 [wikibase:timeValue ?d; wikibase:timePrecision ?dp] }} }}'''
    req = urllib.request.Request('https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': s}),
        headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'ArtchiveDesk/1.0 (calendar; github.com/paulmartincurry/artchive)'})
    for k in range(3):
        try: return json.load(urllib.request.urlopen(req, timeout=90))['results']['bindings']
        except Exception as e: print('retry', e, file=sys.stderr); time.sleep(8 * (k + 1))
    return []
for i in range(0, len(names), 60):
    for r in q(names[i:i + 60]):
        name, sl, qid = r['name']['value'], int(r['sl']['value']), r['p']['value'].rsplit('/', 1)[1]
        if name in out and out[name]['sl'] > sl: continue
        g = lambda k: r[k]['value'][:11].rstrip('T') if k in r and r.get(k + 'p', {}).get('value') == '11' else None
        prev = out[name] if name in out and out[name]['q'] == qid else {}
        out[name] = {'q': qid, 'sl': sl, 'b': g('b') or prev.get('b'), 'd': g('d') or prev.get('d')}
    time.sleep(2); print(i, len(out), file=sys.stderr)
people = {a: out[a] for a in names if a in out and (out[a]['b'] or out[a]['d'])}
json.dump({'made': time.strftime('%Y-%m-%d'), 'order': [a for a in names if a in people], 'people': people},
          open(os.path.join(ROOT, 'tools/desk/makers-dates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(people), 'makers with a day')
