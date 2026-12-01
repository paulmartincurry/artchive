#!/usr/bin/env python3
"""Notes wave 3 (30 Nov 2026): fetch the English Wikipedia article for label-only artworks that have one.

Candidates: artworks with no note and a `wikiWork` (set by tools/taste/taste.py), best taste first.
Saves plain text to <work>/src/<id>.txt and a short fact sheet to <work>/sheet.txt. A work is skipped
when its article never names the work's holder or the holder's city (the article may be about another version).
Usage: python3 tools/notes/fetch.py <workdir> <n>
"""
import json, os, re, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; museum notes)'
STOP = {'museum', 'of', 'the', 'art', 'arts', 'national', 'gallery', 'collection', 'fine', 'and', 'institute', 'foundation', 'staatliche',
        'kunsthalle', 'museo', 'musee', 'de', 'des', 'du', 'la', 'le', 'van', 'von', 'center', 'centre', 'for', 'british', 'trust', 'city', 'in'}
CITY = {'Metropolitan': 'Metropolitan', 'Art Institute of Chicago': 'Chicago', 'Cleveland': 'Cleveland', 'National Gallery of Art': 'Washington',
        'Getty': 'Getty', 'Rijksmuseum': 'Rijksmuseum', 'Pinakothek': 'Munich', 'Staatsgemäldesammlungen': 'Munich', 'Städel': 'Frankfurt',
        'Belvedere': 'Vienna', 'Wien Museum': 'Vienna', 'Nationalmuseum': 'Stockholm', 'Barnes': 'Barnes', 'Walters': 'Walters',
        'Lenbachhaus': 'Lenbachhaus', 'Karlsruhe': 'Karlsruhe', 'Yale': 'Yale', 'Minneapolis': 'Minneapolis', 'Indianapolis': 'Indianapolis',
        'Statens Museum': 'Copenhagen', 'Ateneum': 'Ateneum', 'Finnish National Gallery': 'Helsinki', 'Warsaw': 'Warsaw', 'Kraków': 'Kraków',
        'Birmingham': 'Birmingham', 'Smithsonian': 'Smithsonian', 'Freer': 'Freer', 'Library of Congress': 'Library of Congress'}


def plain(wt):
    wt = re.sub(r'<ref[^>]*/>', '', wt); wt = re.sub(r'<ref[^>]*>.*?</ref>', '', wt, flags=re.S)
    wt = re.sub(r'<!--.*?-->', '', wt, flags=re.S)
    for _ in range(4): wt = re.sub(r'\{\{[^{}]*\}\}', '', wt)
    wt = re.sub(r'\{\|.*?\|\}', '', wt, flags=re.S)
    wt = re.sub(r'\[\[(?:File|Image|Category):[^\]]*(?:\[\[[^\]]*\]\][^\]]*)*\]\]', '', wt)
    wt = re.sub(r'\[\[([^\]|]*)\|([^\]]*)\]\]', r'\2', wt); wt = re.sub(r'\[\[([^\]]*)\]\]', r'\1', wt)
    wt = re.sub(r'\[https?://\S+ ([^\]]*)\]', r'\1', wt); wt = re.sub(r"'{2,}", '', wt)
    wt = re.sub(r'<[^>]+>', '', wt); wt = re.sub(r'&nbsp;', ' ', wt)
    cut = re.search(r'\n==\s*(See also|References|Notes|Further reading|External links|Sources|Bibliography)\s*==', wt)
    if cut: wt = wt[:cut.start()]
    return re.sub(r'\n{3,}', '\n\n', wt).strip()


KEY = re.compile(r'\b(\d{3,4}|commission\w*|paid|bought|sold|purchas\w*|acquired|bequea\w*|gift|donat\w*|stolen|theft|damag\w*|restor\w*|'
                 r'destroy\w*|burn\w*|rejected|exhibit\w*|Salon|unfinished|completed|aged|age of|years old|model|posed|sat for|wife|daughter|'
                 r'son|copy|copies|version|cut|X-ray|infrared|overpaint\w*|later|seized|confiscat\w*|auction|price|lost|found|discover\w*|'
                 r'attribut\w*|signed|dated|weeks|months|days)\b', re.I)


def sentences(text):
    text = re.sub(r'\n=+[^=\n]+=+\n', '\n', text)
    out = []
    for para in text.split('\n'):
        para = para.strip()
        if len(para) < 40 or para.startswith(('*', '|', '!', '#')): continue
        out += [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', para) if 30 < len(s.strip()) < 400]
    return out


def main(wd, n):
    os.makedirs(os.path.join(wd, 'src'), exist_ok=True)
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['):src.rindex(']') + 1])
    cand = [w for w in works if w.get('itemType') != 'literature' and not (w.get('note') or '').strip() and w.get('wikiWork')]
    cand.sort(key=lambda w: -(w.get('taste') or 0))
    sheet, kept, skipped = [], 0, []
    for w in cand:
        if kept >= n: break
        p = os.path.join(wd, 'src', w['id'] + '.txt')
        if not os.path.exists(p):
            url = 'https://en.wikipedia.org/w/index.php?' + urllib.parse.urlencode({'title': w['wikiWork'], 'action': 'raw', 'redirect': 'yes'})
            try:
                raw = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40).read().decode('utf-8')
            except Exception as e:
                skipped.append((w['id'], 'fetch ' + str(e)[:40])); time.sleep(2); continue
            m = re.match(r'#REDIRECT\s*\[\[([^\]]+)\]\]', raw, re.I)
            if m:
                time.sleep(1)
                url = 'https://en.wikipedia.org/w/index.php?' + urllib.parse.urlencode({'title': m.group(1), 'action': 'raw'})
                raw = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40).read().decode('utf-8')
            open(p, 'w', encoding='utf-8').write(plain(raw)); time.sleep(1)
        text = open(p, encoding='utf-8').read()
        mus = w.get('museum') or ''
        words = [x for x in re.findall(r"[A-Za-zÀ-ÿ]{4,}", mus) if x.lower() not in STOP]
        words += [v for k, v in CITY.items() if k in mus]
        if mus and not any(x.lower() in text.lower() for x in words):
            skipped.append((w['id'], 'holder not named')); continue
        if len(text) < 600:
            skipped.append((w['id'], 'short article')); continue
        facts = [s for s in sentences(text) if KEY.search(s)][:10]
        if len(facts) < 2:
            skipped.append((w['id'], 'few facts')); continue
        kept += 1
        sheet.append(f"### {w['id']} | {w['title']} | {w['artist']} | {w.get('dateLabel')} | {w.get('medium') or ''} | {mus} | wiki: {w['wikiWork']}\n"
                     + '\n'.join(f'- {s}' for s in facts))
    open(os.path.join(wd, 'sheet.txt'), 'w', encoding='utf-8').write('\n\n'.join(sheet))
    json.dump(skipped, open(os.path.join(wd, 'skipped.json'), 'w'), ensure_ascii=False, indent=0)
    print('kept', kept, 'skipped', len(skipped), 'candidates', len(cand))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]))
