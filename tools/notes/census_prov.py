#!/usr/bin/env python3
"""Notes census, second pass (1 Dec 2026): the holder's own provenance text for label-only artworks.

Provenance is where "who paid, what happened to it afterwards" lives, so it is note material even when
the holder has no curator text. Writes <workdir>/src/<id>.prov.txt (empty if none).
Holders: Chicago (provenance_text), Cleveland (provenance list), Rijksmuseum (Linked Art, English provenance), Walters (open-data CSV), NGA (open-data
objects.csv; run once by hand from /home/claude/nationalgalleryofart/opendata).
Usage: python3 tools/notes/census_prov.py <workdir>
"""
import csv, json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import jget, host, WALTERS_CSV, ROOT
from fetch_museum import clean
from fetch_getty import record as getty_record

_w = None


def walters_prov(acc):
    global _w
    if _w is None:
        csv.field_size_limit(10 ** 8); _w = {}
        for r in csv.DictReader(open(WALTERS_CSV, encoding='utf-8', newline='')):
            _w[r['AccessionNumber']] = r.get('Provenance') or ''
    return clean(_w.get(acc, ''))


def prov(w):
    su = (w.get('sourceUrl') or '').replace('http://', 'https://')
    m = re.search(r'artic\.edu/artworks/(\d+)', su)
    if m:
        return clean(jget(f'https://api.artic.edu/api/v1/artworks/{m.group(1)}?fields=id,provenance_text')['data'].get('provenance_text'))
    if 'clevelandart.org/art/' in su:
        d = jget(f"https://openaccess-api.clevelandart.org/api/artworks/{su.rstrip('/').rsplit('/', 1)[-1]}")['data']
        out = []
        for p in d.get('provenance') or []:
            t = ', '.join(x for x in [clean(p.get('description')), clean(p.get('date'))] if x)
            if p.get('footnotes'): t += ' [' + clean(' '.join(p['footnotes']) if isinstance(p['footnotes'], list) else p['footnotes']) + ']'
            if t: out.append(t)
        return '\n'.join(out)
    m = re.search(r'rijksmuseum\.nl/(?:en|nl)/collection/([^/?#]+)', su)
    if m:
        s = jget('https://data.rijksmuseum.nl/search/collection?' + urllib.parse.urlencode({'objectNumber': m.group(1)}))
        items = s.get('orderedItems') or []
        if not items: return ''
        o = jget(items[0]['id'], accept='application/ld+json')
        for x in o.get('referred_to_by', []):
            cl = [c.get('id', '') for c in x.get('classified_as', [])]
            la = [l.get('id', '') for l in x.get('language', [])]
            if any(c.endswith('300444174') for c in cl) and any(l.endswith('300388277') for l in la) and x.get('content'):
                return clean(x['content'])
        return ''
    m = re.search(r'thewalters\.org/object/([^/]+)', su)
    if m:
        return walters_prov(m.group(1))
    return None


def main(wd):
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['):src.rindex(']') + 1])
    cand = [w for w in works if str(w.get('id', '')).startswith('VAULT') and not (w.get('note') or '').strip()]
    cand.sort(key=lambda w: -(w.get('taste') or 0))
    n = 0
    for w in cand:
        p = os.path.join(wd, 'src', w['id'] + '.prov.txt')
        if os.path.exists(p): continue
        try:
            t = prov(w)
        except Exception as e:
            print('err', w['id'], host(w.get('sourceUrl')), str(e)[:80]); time.sleep(2); continue
        if t is None: continue
        open(p, 'w', encoding='utf-8').write(t); n += 1; time.sleep(0.4)
        if n % 100 == 0: print(n, w['id'], flush=True)
    print('done', n)


if __name__ == '__main__':
    main(sys.argv[1])
