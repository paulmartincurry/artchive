#!/usr/bin/env python3
"""Shelves for design work (19 Dec 2026, Paul: designers may start from what a thing is for, not art history).

A work is on a shelf when its title or medium says so, or when a round set `designShelf` on it (the collection
thread does this for new design works; a value set there is never changed here). Posters, maps and textiles are
not here: they are medGroup already and the Medium panel reads them from there. build_pages ships the union as
`dshelf` (a list) in the site data. Run this file on its own to print the counts and a sample of each shelf."""
import re

SHELVES = ['Type & lettering', 'Ornament', 'Pattern', 'Colour plates', 'Labels & packaging', 'Wallpaper', 'Bookplates']
# read from the title and the medium only: the old searchTags carry mood words ("lettering" on a Giovanni di Paolo)
RULES = {
    'Type & lettering': r'\b(type specimen|specimen characterum|alphabets?|lettering|calligraph\w*|typeface|initial letter|penman|schreibkunst|writing ?book)\b',
    'Ornament': r'(?<!nose )(?<!ear )(?<!head )(?<!hair )(?<!lip )(?<!chest )(?<!neck )(?<!body )(?<!breast )\b(ornament\w*|ornemen\w*|decorative border|arabesques?|cartouches?|grotesques?)\b',
    'Pattern': r'\b(patterns?|textile design|chintz|sidewall|wallpaper|damask|paisley|design for (a |an )?(textile|fabric|wallpaper|carpet|tiles?|silk|printed cotton))\b',
    'Colour plates': r'\b(pochoir|chromolithograph\w*|colou?r plates?)\b',
    'Labels & packaging': r'\b(labels?|trade cards?|packaging|cigar box)\b',
    'Wallpaper': r'\b(wallpaper|sidewall)\b',
    'Bookplates': r'\b(bookplates?|ex ?libris)\b',
}
TITLE_ONLY = {'Labels & packaging'}   # a textile's medium line says "label" for its sewn-in tag
# in a museum's title an "ornament" is often jewellery (nose, hair, chest); on paper it is a design
FLAT = {'Print', 'Drawing & Watercolour', 'Book & Manuscript', 'Poster & Graphic'}
FLAT_ONLY = {'Ornament', 'Colour plates'}
_RX = {k: re.compile(v, re.I) for k, v in RULES.items()}


def shelves(w):
    if w.get('itemType') == 'literature':
        return []
    out = [s for s in (w.get('designShelf') or []) if s in SHELVES]
    title = w.get('title') or ''
    text = f"{title} {w.get('medium') or ''}"
    for k in SHELVES:
        if k in FLAT_ONLY and w.get('medGroup') not in FLAT:
            continue
        if k not in out and _RX[k].search(title if k in TITLE_ONLY else text):
            out.append(k)
    return [k for k in SHELVES if k in out]


if __name__ == '__main__':
    import json, random, collections, os, sys
    os.chdir(os.path.join(os.path.dirname(__file__), '..', '..'))
    t = open('data/works.js').read(); W = json.loads(t[t.index('['):t.rindex(']') + 1])
    c = collections.Counter(); ex = collections.defaultdict(list)
    for w in W:
        for s in shelves(w): c[s] += 1; ex[s].append(f"{w['title'][:50]} / {w.get('artist', '')[:20]} / {w.get('medGroup')}")
    for s in SHELVES:
        print(f'{s}: {c[s]}')
        for x in random.Random(2).sample(ex[s], min(int(sys.argv[1]) if len(sys.argv) > 1 else 6, len(ex[s]))): print('   ', x)
