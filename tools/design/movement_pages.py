"""Movement pages (19 Dec 2026, Paul picked "all three" from the designer mocks).

A door for people who start from design and art history: movements.html lists every movement with a dozen works or
more, grouped, and m/<slug>.html shows one movement's works, its years, its makers and its colours. The site
calls them movements, never schools (Paul read "school" as a building). Everything on these pages comes from the
works' own records: the years are the middle 80% of its dated works, the colours are drawn from its best-known
pictures' measured palettes, and "Around the same time" lists movements in the same group whose years overlap. No
written description: nothing here is authored, so nothing can be a wrong fact.

build_pages calls pick() before it writes the work pages (so a work's movement line can link to its page) and
write() after. data/movements.json carries the same facts for the in-app header on a movement search.

Since 19 Dec 2026 (Paul: quality over quantity) the pages themselves are gone: m/<slug>.html and movements.html are
plain redirects to the wall with the movement searched (instant meta refresh plus canonical, which Google reads as a
permanent move), kept so old links land, and left out of the sitemap. Pages that showed crawlers text and sent people
elsewhere risked reading as sneaky redirects or doorway pages. pick() still feeds data/movements.json, the w/ pages'
movement links and llms.txt."""
import json, os, re, unicodedata
from collections import Counter

MIN_WORKS = 12
NO_MAKER = re.compile(r'^(?:Maker unknown|Anonymous|Unknown|Traditional|Various|Attributed|Workshop|Circle|Follower|After)\b', re.I)
# design and illustration: the movements a designer reaches for first, whatever medium their works are in
DESIGN = {'Arts and Crafts movement', 'Aestheticism', 'Art Nouveau', 'Vienna Secession', 'Jugendstil', 'Wiener Werkstätte', 'Art Deco',
          'Bauhaus', 'Golden Age of Illustration', 'Plakatstil', 'Constructivism', 'De Stijl', 'Glasgow Style', 'Photochrom',
          'Beggarstaffs', 'Aesthetic Movement', 'Russian avant-garde', 'Suprematism', 'Futurism', 'Vorticism', 'Shin-hanga',
          'Federal Art Project', 'WPA Federal Art Project', 'Sōsaku-hanga', 'Nabis', 'Kelmscott Press', 'Private press movement'}
ASIA = {'East Asia', 'South Asia', 'Southeast Asia', 'Central Asia'}
GROUPS = [('design', 'Design and illustration'), ('painting', 'Painting and sculpture'), ('asia', 'Asia'),
          ('world', 'Africa, the Americas and the Middle East'), ('ancient', 'Ancient and medieval'), ('photo', 'Photography')]


def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:70]


def shown(name):
    return re.sub(r' movement$', '', name)


def _hex(c):
    return int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)


def pick(works):
    art = [w for w in works if w.get('itemType') != 'literature']
    by = {}
    for w in art:
        for m in (w.get('movement') or '').split(' · '):
            m = m.strip()
            if m: by.setdefault(m, []).append(w)
    out = {}
    used = set()
    for m, ws in by.items():
        if len(ws) < MIN_WORKS:
            continue
        ws = sorted(ws, key=lambda w: -float(w.get('taste') or w.get('iconicScore') or 0))
        ys = sorted(w['yearNum'] for w in ws if isinstance(w.get('yearNum'), (int, float)))
        y0 = ys[len(ys) // 10] if ys else None
        y1 = ys[-(len(ys) // 10) - 1] if ys else None
        makers = [a for a, _ in Counter(w.get('artist') for w in ws if w.get('artist') and not NO_MAKER.match(w['artist'])).most_common(5)]
        pal = []
        for w in ws[:60]:
            for c in (w.get('palette') or [])[:3]:
                if not re.fullmatch(r'#[0-9A-Fa-f]{6}', c or ''): continue
                if all(sum(abs(a - b) for a, b in zip(_hex(c), _hex(p))) > 90 for p in pal):
                    pal.append(c.upper())
            if len(pal) >= 8: break
        places = Counter(w.get('place') for w in ws)
        meds = Counter(w.get('medGroup') for w in ws)
        top_place = places.most_common(1)[0][0] if places else None
        mid = ys[len(ys) // 2] if ys else 1800
        if m in DESIGN: g = 'design'
        elif meds.most_common(1)[0][0] == 'Photograph': g = 'photo'
        elif mid < 1400: g = 'ancient'
        elif top_place in ASIA: g = 'asia'
        elif top_place not in ('Europe', 'North America', None): g = 'world'
        else: g = 'painting'
        s = slugify(shown(m)) or 'movement'
        while s in used: s += '-2'
        used.add(s)
        out[m] = {'name': m, 'show': shown(m), 'slug': s, 'y0': y0, 'y1': y1, 'n': len(ws), 'makers': makers, 'pal': pal[:8],
                  'group': g, 'works': ws}
    return out


def span(i):
    a, b = i['y0'], i['y1']
    if a is None: return ''
    f = lambda y: f'{-y} BC' if y < 0 else str(y)
    return f(a) if a == b else f'{f(a)}–{f(b)}'


def redirect(to, title, esc):
    """A plain, honest redirect (Paul, 19 Dec 2026): an instant meta refresh, which Google reads as a permanent move,
    a canonical naming the same address, and a link for anything that follows neither. Nothing else on the page, so it
    can't read as a doorway page or a sneaky redirect. GitHub Pages can't send a server 301, so this is the next best."""
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>{esc(title) if title == 'The Artchive' else esc(title) + ' · The Artchive'}</title>
<meta http-equiv="refresh" content="0; url={esc(to)}">
<link rel="canonical" href="{esc(to)}">
<meta name="viewport" content="width=device-width, initial-scale=1">
</head><body><p>Moved to <a href="{esc(to)}">{esc(title)} on The Artchive</a>.</p></body></html>
'''


def write(info, root, site, move, thumb, esc):
    """Movement pages were search landing pages; since 19 Dec 2026 each m/<slug>.html and movements.html is only a
    redirect to the wall (with the movement searched), kept so old links still land. None of them is in the sitemap."""
    from urllib.parse import quote
    out = os.path.join(root, 'm')
    os.makedirs(out, exist_ok=True)
    keep = set()
    for i in info.values():
        fn = f'{i["slug"]}.html'
        keep.add(fn)
        page = redirect(f'{site}?q={quote(i["name"])}', i['show'], esc)
        p = os.path.join(out, fn)
        if not os.path.exists(p) or open(p, encoding='utf-8').read() != page:
            open(p, 'w', encoding='utf-8').write(page)
    for fn in os.listdir(out):
        if fn.endswith('.html') and fn not in keep:
            os.remove(os.path.join(out, fn))
    page = redirect(site, 'The Artchive', esc)
    p = os.path.join(root, 'movements.html')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != page:
        open(p, 'w', encoding='utf-8').write(page)
    urls = []

    # llms.txt (19 Dec 2026, Paul: be smart for AI search too): what the site is and where its pages are, facts only
    llms = ('# The Artchive\n\n> An archive of public domain art, works, and words, actively sourced from international museums and institutions.\n\n'
            f'- Search: {site}?q=<words> opens the collection with that search.\n'
            f'- Every work has its own page (title, maker, date, medium, holder, and for most a note written from a cited source): {site}w/<name>.html, all listed in {site}sitemap.xml\n'
            f'- What you may do with the pictures and the words: {site}rights.html\n\n'
            '## Movements and styles\n\nEach opens the collection searched for that movement.\n\n' +
            ''.join(f'- [{i["show"]}]({site}?q={quote(i["name"])}): {span(i) + ", " if span(i) else ""}{i["n"]:,} works\n'
                    for i in sorted(info.values(), key=lambda i: i['show'].lower())))
    p = os.path.join(root, 'llms.txt')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != llms:
        open(p, 'w', encoding='utf-8').write(llms)

    # the in-app header reads the same facts (index.html, movement header)
    mj = json.dumps({i['name']: [i['slug'], i['show'], i['y0'], i['y1'], i['n'], i['makers'], i['pal']] for i in info.values()},
                    ensure_ascii=False, separators=(',', ':'))
    p = os.path.join(root, 'data', 'movements.json')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != mj:
        open(p, 'w', encoding='utf-8').write(mj)
    return urls, mj
