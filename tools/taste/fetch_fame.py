#!/usr/bin/env python3
"""How well known each maker and work is, from Wikidata (30 Nov 2026).

n = how many Wikipedia editions have an article on it. Writes tools/taste/fame.json:
{"makers": [{id, name, aka, n}], "works": [{id, wiki, name, aka, maker, n}]}. tools/taste/taste.py reads it.
Two passes, because asking for labels in the same query times out: ids and counts first,
then English (or "mul") labels and English aliases in chunks. Run from the repo root, a few minutes.
"""
import json, os, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
UA = 'ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; taste score)'


def q(sparql, tries=4):
    url = 'https://query.wikidata.org/sparql'
    data = urllib.parse.urlencode({'query': sparql}).encode()
    for t in range(tries):
        try:
            r = urllib.request.Request(url, data=data, headers={'Accept': 'application/sparql-results+json', 'User-Agent': UA})
            d = json.load(urllib.request.urlopen(r, timeout=170))
            return [{k: v['value'] for k, v in b.items()} for b in d['results']['bindings']]
        except Exception as e:
            print('  retry', t, str(e)[:90], file=sys.stderr); time.sleep(20 * (t + 1))
    print('  gave up', file=sys.stderr); return []


qid = lambda u: u.rsplit('/', 1)[-1]
OCC = [('Q1028181', 6), ('Q11569986', 5), ('Q1281618', 6), ('Q33231', 6), ('Q644687', 6), ('Q15296811', 5),
       ('Q329439', 5), ('Q42973', 10), ('Q5322166', 8), ('Q3391743', 6), ('Q1925963', 5), ('Q10862983', 5)]
WK = [('Q3305213', 3), ('Q11060274', 3), ('Q860861', 4), ('Q93184', 3), ('Q125191', 3), ('Q18761202', 4),
      ('Q15123870', 3), ('Q219423', 4), ('Q87167', 3), ('Q48498', 3)]

makers, works = {}, {}
for occ, fl in OCC:
    rows = q(f'SELECT ?i ?n WHERE {{ ?i wdt:P106 wd:{occ}; wikibase:sitelinks ?n. FILTER(?n>={fl}) }}')
    for r in rows: makers[qid(r['i'])] = {'id': qid(r['i']), 'n': int(r['n'])}
    print(occ, len(rows), file=sys.stderr); time.sleep(2)
for cls, fl in WK:
    rows = q(f'''SELECT ?i ?n ?c WHERE {{ ?i wdt:P31 wd:{cls}; wikibase:sitelinks ?n. FILTER(?n>={fl}) OPTIONAL{{?i wdt:P170 ?c}} }}''')
    for r in rows:
        k = qid(r['i'])
        w = works.setdefault(k, {'id': k, 'n': int(r['n']), 'wiki': r.get('wiki'), 'makerId': None})
        if r.get('c') and not w['makerId']: w['makerId'] = qid(r['c'])
    print(cls, len(rows), file=sys.stderr); time.sleep(2)

need = list(set(makers) | set(works) | {w['makerId'] for w in works.values() if w['makerId']})
lab = {}
for s in range(0, len(need), 400):
    vals = ' '.join('wd:' + x for x in need[s:s + 400])
    rows = q(f'''SELECT ?i ?en ?mul ?al ?wiki WHERE {{ VALUES ?i {{ {vals} }}
      OPTIONAL{{?i rdfs:label ?en. FILTER(LANG(?en)="en")}} OPTIONAL{{?i rdfs:label ?mul. FILTER(LANG(?mul)="mul")}}
      OPTIONAL{{?i skos:altLabel ?al. FILTER(LANG(?al)="en")}}
      OPTIONAL{{?a schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?wiki.}} }}''')
    for r in rows:
        e = lab.setdefault(qid(r['i']), {'name': None, 'aka': set(), 'wiki': None})
        if r.get('wiki'): e['wiki'] = r['wiki']
        e['name'] = e['name'] or r.get('en') or r.get('mul')
        if r.get('al'): e['aka'].add(r['al'])
    if s % 4000 == 0: print('labels', s, len(need), file=sys.stderr)
    time.sleep(1)

M, W = [], []
for k, m in makers.items():
    e = lab.get(k)
    if e and e['name']: M.append({'id': k, 'name': e['name'], 'aka': sorted(e['aka'])[:10], 'n': m['n']})
for k, w in works.items():
    e = lab.get(k)
    if not (e and e['name']): continue
    mk = lab.get(w['makerId'] or '', {}).get('name')
    W.append({'id': k, 'wiki': e.get('wiki'), 'name': e['name'], 'aka': sorted(e['aka'])[:8], 'maker': mk, 'n': w['n']})
json.dump({'makers': M, 'works': W}, open(os.path.join(HERE, 'fame.json'), 'w'), ensure_ascii=False)
print('makers', len(M), 'works', len(W), file=sys.stderr)
