#!/usr/bin/env python3
"""Notes wave 4 (30 Nov 2026): the Getty's own curatorial description for label-only Getty works.

Finds the Linked Art record through the Getty's SPARQL endpoint (the object page is the record's
`subject_of`), reads the referred_to_by statement classified "Description", and writes
<workdir>/src/<id>.m.txt and <workdir>/sheet3.txt in the same shape as fetch_museum.py.
Usage: python3 tools/notes/fetch_getty.py <workdir> <n>
"""
import json, os, re, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; museum notes)'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import sentences, KEY
from fetch_museum import clean


def get(url, accept='application/json'):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': accept})
    return json.load(urllib.request.urlopen(req, timeout=40))


def record(page):
    q = ('PREFIX crm: <http://www.cidoc-crm.org/cidoc-crm/> SELECT ?o WHERE { ?o crm:P129i_is_subject_of <%s> } LIMIT 1' % page)
    j = get('https://data.getty.edu/museum/collection/sparql?' + urllib.parse.urlencode({'query': q}), 'application/sparql-results+json')
    b = j['results']['bindings']
    return get(b[0]['o']['value']) if b else None


def main(wd, n):
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['):src.rindex(']') + 1])
    cand = [w for w in works if w.get('itemType') != 'literature' and not (w.get('note') or '').strip()
            and re.search(r'getty\.edu/art/collection/object/', w.get('sourceUrl') or '')]
    cand.sort(key=lambda w: -(w.get('taste') or 0))
    sheet, kept = [], 0
    for w in cand[:n]:
        p = os.path.join(wd, 'src', w['id'] + '.m.txt')
        su = w['sourceUrl'].replace('http://', 'https://')
        try:
            if not os.path.exists(p):
                r = record(su) or {}
                txt = ''
                for x in r.get('referred_to_by', []):
                    labs = [c.get('_label') for c in x.get('classified_as', [])]
                    if 'Description' in labs and x.get('content'):
                        t = clean(x['content'])
                        if len(t) > len(txt): txt = t
                open(p, 'w', encoding='utf-8').write(txt); time.sleep(0.5)
        except Exception as e:
            print('skip', w['id'], str(e)[:60]); continue
        text = open(p, encoding='utf-8').read()
        facts = sentences(text)
        if len(text) < 150 or not any(KEY.search(s) for s in facts): continue
        kept += 1
        sheet.append(f"### {w['id']} | {w['title']} | {w['artist']} | {w.get('dateLabel')} | {w.get('medium') or ''} | {w.get('museum')} | src: {su}\n"
                     + '\n'.join(f'- {s}' for s in facts[:9]))
    open(os.path.join(wd, 'sheet3.txt'), 'w', encoding='utf-8').write('\n\n'.join(sheet))
    print('kept', kept, 'of', min(n, len(cand)))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]))
