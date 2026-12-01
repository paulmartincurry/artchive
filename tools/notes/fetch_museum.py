#!/usr/bin/env python3
"""Notes wave 3, second source (30 Nov 2026): the holder's own curatorial text for label-only artworks.

Chicago (api.artic.edu `description`), Minneapolis (search.artsmia.org `text`, wave 4) and Cleveland (openaccess API `description`, `did_you_know`).
Writes <workdir>/src/<id>.m.txt and <workdir>/sheet2.txt (header line carries the source URL).
Usage: python3 tools/notes/fetch_museum.py <workdir> <n>
"""
import html, json, os, re, sys, time, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; museum notes)'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import sentences, KEY


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40))


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t or ''); t = html.unescape(t)
    return re.sub(r'[ \t]+', ' ', t).strip()


def main(wd, n):
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['):src.rindex(']') + 1])
    cand = [w for w in works if w.get('itemType') != 'literature' and not (w.get('note') or '').strip()
            and re.search(r'artic\.edu/artworks/\d+|clevelandart\.org/art/|artsmia\.org/art/\d+', w.get('sourceUrl') or '')]
    cand.sort(key=lambda w: -(w.get('taste') or 0))
    sheet, kept = [], 0
    for w in cand[:n]:
        p = os.path.join(wd, 'src', w['id'] + '.m.txt')
        su = w['sourceUrl']
        m = re.search(r'artic\.edu/artworks/(\d+)', su)
        try:
            if not os.path.exists(p):
                mm = re.search(r'artsmia\.org/art/(\d+)', su)
                if mm:
                    txt = clean(get(f'https://search.artsmia.org/id/{mm.group(1)}').get('text'))
                elif m:
                    d = get(f'https://api.artic.edu/api/v1/artworks/{m.group(1)}?fields=id,description,short_description')['data']
                    txt = clean(d.get('description')) or clean(d.get('short_description'))
                else:
                    acc = su.rstrip('/').rsplit('/', 1)[-1]
                    d = get(f'https://openaccess-api.clevelandart.org/api/artworks/{acc}')['data']
                    txt = '\n'.join(x for x in [clean(d.get('description')), clean(d.get('did_you_know'))] if x)
                open(p, 'w', encoding='utf-8').write(txt or ''); time.sleep(0.5)
        except Exception as e:
            print('skip', w['id'], str(e)[:60]); continue
        text = open(p, encoding='utf-8').read()
        facts = sentences(text)
        if len(text) < 150 or not any(KEY.search(s) for s in facts): continue
        kept += 1
        sheet.append(f"### {w['id']} | {w['title']} | {w['artist']} | {w.get('dateLabel')} | {w.get('medium') or ''} | {w.get('museum')} | src: {su}\n"
                     + '\n'.join(f'- {s}' for s in facts[:9]))
    open(os.path.join(wd, 'sheet2.txt'), 'w', encoding='utf-8').write('\n\n'.join(sheet))
    print('kept', kept, 'of', min(n, len(cand)))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]))
