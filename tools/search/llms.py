"""Writes llms.txt (19 Dec 2026, SEO and AI-search pass; build_pages runs it).

llms.txt is a plain map of the site for AI assistants and their crawlers: what the site is, how its addresses work,
popular searches as links into the wall, the best-known works as links to their own pages, and the movements.
Everything in it is a fact from the works' own records or a link that already exists. Nothing here is a page built
to catch a search (Google's doorway-page rule): a search is a ?q= link onto the wall.

Popular searches come from tools/search/popular.txt (each one checked in the app before it went in). The best-known
works are the art Paul's taste scores rank highest and the writing with the highest fame, a few per maker.
"""
import os
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
NO_MAKER = ('maker unknown', 'artist unknown', 'anonymous', 'unknown', 'traditional')


def popular():
    groups, cur = [], None
    for line in open(os.path.join(HERE, 'popular.txt'), encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('# '):
            continue
        if line.startswith('## '):
            cur = (line[3:], []); groups.append(cur)
        elif cur:
            cur[1].append(line)
    return groups


def best(works, lit, n, per_maker):
    key = (lambda w: -(w.get('fame') or 0)) if lit else (lambda w: -(40 if w.get('taste') is None else w['taste']))
    out, seen = [], {}
    for w in sorted((w for w in works if (w.get('itemType') == 'literature') == lit and w.get('slug')), key=key):
        m = (w.get('artist') or '').strip()
        if m.lower() not in NO_MAKER:
            if seen.get(m, 0) >= per_maker:
                continue
            seen[m] = seen.get(m, 0) + 1
        out.append(w)
        if len(out) >= n:
            break
    return out


def write(root, site, works, movements, span):
    art = [w for w in works if w.get('itemType') != 'literature']
    lit = [w for w in works if w.get('itemType') == 'literature']
    noted = sum(1 for w in art if w.get('note'))
    holders = len({w.get('museum') for w in art if w.get('museum')})
    countries = len({w.get('country') for w in art if w.get('country')})

    def item(w):
        bits = ', '.join(x for x in [w.get('artist'), w.get('dateLabel'), None if w.get('itemType') == 'literature' else w.get('museum')] if x)
        return f'- [{w["title"]}]({site}w/{w["slug"]}.html): {bits}\n'

    s = ('# The Open Artchive\n\n'
         '> An archive of public domain art, works, and words, actively sourced from international museums and institutions.\n\n'
         'Iconic art and short, powerful writing for creative people.\n\n'
         f'- {len(art):,} artworks held by {holders:,} museums, libraries, archives and collections, from {countries} countries and territories, and {len(lit):,} pieces of writing.\n'
         f'- Each artwork carries its holder\'s label (title, maker, date, medium, holder); {noted:,} also carry a short note written from a cited source. '
         'Each piece of writing is a pull quote taken word for word from a named edition.\n'
         f'- Search: {site}?q=<words> opens the collection with that search.\n'
         f'- Every work has its own page: {site}w/<name>.html, all listed in {site}sitemap.xml\n'
         f'- What you may do with the pictures and the words: {site}rights.html\n\n'
         '## Popular searches\n\nEach opens the collection searched for those words.\n')
    for head, qs in popular():
        s += f'\n### {head}\n\n' + ''.join(f'- [{q}]({site}?q={quote(q)})\n' for q in qs)
    s += '\n## Best-known artworks\n\n' + ''.join(item(w) for w in best(works, False, 100, 3))
    s += '\n## Best-known writing\n\n' + ''.join(item(w) for w in best(works, True, 40, 3))
    s += ('\n## Movements and styles\n\nEach opens the collection searched for that movement.\n\n' +
          ''.join(f'- [{i["show"]}]({site}?q={quote(i["name"])}): {span(i) + ", " if span(i) else ""}{i["n"]:,} works\n'
                  for i in sorted(movements.values(), key=lambda i: i['show'].lower())))
    p = os.path.join(root, 'llms.txt')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != s:
        open(p, 'w', encoding='utf-8').write(s)
