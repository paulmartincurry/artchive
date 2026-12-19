#!/usr/bin/env python3
"""Candidate pools for the Saturday desk, for Claude to choose from by eye (titles, makers, notes, pictures).

  python3 tools/desk/candidates.py colour '#6b1f1a' [--n 60] [--name 'Oxblood']
  python3 tools/desk/candidates.py nation Japan
  python3 tools/desk/candidates.py year 1889 1889
  python3 tools/desk/candidates.py pins [--n 200]          strong, unpinned artworks for Pinterest
Prints id | title | maker | date | taste. --used ids.txt leaves those out (sent in a letter, or pinned; slugs work too, so the keys of desk/pinned.json can go straight in).
Themes go through the app's own search instead: tools/desk/search.js.
"""
import glob, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
a = sys.argv[1:]; n = int(a[a.index('--n') + 1]) if '--n' in a else 60
used = set(open(a[a.index('--used') + 1]).read().split()) if '--used' in a else set()
W = [w for f in sorted(glob.glob(ROOT + '/data/works/*.jsonl')) for w in map(json.loads, open(f, encoding='utf8'))]
art = [w for w in W if w.get('itemType') != 'literature' and not w.get('isDetail') and w.get('imageUrl') and w['id'] not in used and w.get('slug') not in used]
t = lambda w: w.get('taste') or w.get('fame') or 0
def rgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def out(ws):
    seen = {}
    for w in ws:
        m = (w.get('artist') or '').lower()
        if seen.get(m, 0) >= 2: continue
        seen[m] = seen.get(m, 0) + 1
        print(f"{w['id']} | {w['title'][:70]} | {w.get('artist', '')[:40]} | {w.get('dateLabel', '')} | {t(w)}")
        n_left[0] -= 1
        if not n_left[0]: break
n_left = [n]
if a[0] == 'colour':
    c = rgb(a[1])
    def d(w):
        p = w.get('palette') or []
        return min((math.dist(rgb(x), c) + 6 * i for i, x in enumerate(p[:4])), default=1e9) - t(w) * 0.5
    out(sorted((w for w in art if w.get('palette')), key=d))
    # Writing only when the line names the color or a close one (Paul, 19 Dec 2026); --name adds the color's own words.
    import re
    cw = {k: v for k, v in json.load(open(HERE + '/colour_words.json')).items() if k != '_'}
    named = set(a[a.index('--name') + 1].lower().split()) if '--name' in a else set()
    ws = [k for k, v in cw.items() if k in named or math.dist(rgb(v), c) < 60]
    if ws:
        rx = re.compile(r'\b(' + '|'.join(ws) + r')\b', re.I)
        lines = sorted((w for w in W if w.get('itemType') == 'literature' and w['id'] not in used and rx.search(w.get('hook') or '')), key=lambda w: -t(w))
        print(f'-- lines that name it ({", ".join(ws)}):'); n_left[0] = 12; out(lines)
elif a[0] == 'nation':
    out(sorted((w for w in W if (w.get('country') or '') == a[1] and w['id'] not in used and not w.get('isDetail')), key=lambda w: -t(w)))
elif a[0] == 'year':
    y0, y1 = int(a[1]), int(a[2])
    out(sorted((w for w in W if y0 <= (w.get('yearNum') or -9999) <= y1 and w['id'] not in used and not w.get('isDetail')), key=lambda w: -t(w)))
elif a[0] == 'pins':
    out(sorted((w for w in art if w.get('slug') and not w.get('euFree') and not w.get('noPrint')), key=lambda w: -t(w)))
