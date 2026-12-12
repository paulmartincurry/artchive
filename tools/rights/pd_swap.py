"""Public-domain swap for quoted writing (Paul, 12 Dec 2026).

The ~225 writing cards whose pull quote is a line from a translation still in copyright (audit: 'quoted') keep
that famous wording as the default. Where the record already holds a public-domain translation of the same
passage (olderText, olderTranslator, olderSourceUrl), the card offers a button that swaps it in.

The swap's pull quote (pdHook) is not new: it is the exact line the 10 Dec rights pass cut from olderText
(commit d58b1af1e), recovered into pd_hooks.json. This script writes pdHook and pdWr ('pd' or 'us') onto the
records, after checking every pdHook letters-only against olderText and the translator against olderTranslator.
Run:  python3 tools/rights/pd_swap.py [--apply]
"""
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'data', 'works.js')
src = json.load(open(os.path.join(os.path.dirname(__file__), 'pd_hooks.json'), encoding='utf-8'))
t = open(P, encoding='utf-8').read()
i, j = t.index('['), t.rindex(']')
W = json.loads(t[i:j + 1])
L = lambda s: re.sub(r'[^a-z]', '', (s or '').lower())
n = bad = 0
for w in W:
    s = src.get(w.get('id'))
    if not s:
        if 'pdHook' in w: del w['pdHook']; w.pop('pdWr', None)
        continue
    ok = (w.get('audit') == 'quoted' and w.get('olderText') and L(s['hook']) in L(w['olderText'])
          and (s.get('translator') or '') == (w.get('olderTranslator') or ''))
    if not ok:
        bad += 1; print('skip', w['id']); continue
    yrs = [int(y) for y in re.findall(r'1[5-9]\d\d', w.get('olderTranslator') or '')]
    w['pdHook'] = s['hook']
    # published before 1931 is public domain in the US; before 1900 we call it plain public domain
    w['pdWr'] = 'pd' if yrs and max(yrs) < 1900 else 'us'
    n += 1
print(n, 'with a public-domain version;', bad, 'skipped')
if '--apply' in sys.argv:
    open(P, 'w', encoding='utf-8').write(t[:i] + json.dumps(W, ensure_ascii=False, separators=(',', ':')) + t[j + 1:])
    print('written')
