#!/usr/bin/env python3
"""American spelling in medium lines (Paul, 22 Dec 2026; BRAND.md: American spelling in everything a visitor reads).

The holder's own wording is kept in `mediumOriginal`, once, and never overwritten by a second run.
Word list and exceptions come from american.py. Run after a round whose records carry British medium lines:
  python3 tools/notes/spelling/medium.py [--apply]   then build_pages.
"""
import json, sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from american import american, P
s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
n = colour = 0; c = collections.Counter()
for w in d:
    t = w.get('medium') or ''; u = american(t)
    if u == t: continue
    n += 1; colour += 'colour' in t.lower(); c[(w['itemType'], t, u)] += 1
    w.setdefault('mediumOriginal', t); w['medium'] = u
if '-v' in sys.argv:
    for (k, t, u), m in c.most_common(): print(m, k, '|', t, '->', u)
print(n, 'medium lines changed,', colour, 'of them "colour"')
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:]); print('applied')
