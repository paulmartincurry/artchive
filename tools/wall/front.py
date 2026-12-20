#!/usr/bin/env python3
"""The front-of-house pool, picked by the build (Paul, 20 Dec 2026: "we will grow and trim continually, so nothing
should wait on my picks and get outdated").

The first screen of the wall is dealt from four piles: dramatic (D), quiet (Q), famous (F) and words (W). Paul's
hand-picked ids in index.html (`const POOL`) stay one ingredient. This file adds the rest every time
tools/build_pages.py runs, so a new round can reach the first screen on the day it lands and a trimmed work
simply drops out:

  * every round (`grow`) puts up its best few works: about sqrt(size) / 3, at least 1, at most 6 (art)
    or 3 (writing), ranked inside the round, because taste is not comparable across rounds
    (a round of design plates scores lower than a round of famous paintings, yet its best plate is first-screen worthy);
  * a round that is among the newest gets twice the chance (the newest ids in the library), so new work shows up;
  * the art must be fit for a first impression: a note, a picture that is not a pale archive sheet, no "attributed
    to / workshop of / after" maker (rule 6), a shape the wall can lay out, a host that is up;
  * a work's mood decides its pile (dramatic moods to D, the rest to Q); F takes the best-known art by taste;
  * writing goes to W by fame.

Returns {id: 'P|round|weight'}; build_pages writes it on each record as `foh`, and the page deals a third of each
pile from it (frontOfHouse() in index.html). Run on its own to see the pool: python3 tools/wall/front.py
"""
import math, re, sys, os, json, collections

DRAMATIC = {'Dread', 'Fury', 'Dark Humor', 'Sublime', 'Tension', 'Ecstasy'}
MOODW = {'Dread': 1.0, 'Fury': 1.0, 'Sublime': 0.85, 'Dark Humor': 0.75, 'Melancholy': 0.7, 'Yearning': 0.55, 'Resolve': 0.5}
QUALIFIED = re.compile(r'^(attributed to|workshop of|studio of|circle of|follower of|school of|after|manner of|style of|copy after|possibly|probably)\b', re.I)
FAMOUS_TASTE = 75      # F: the best-known art (about 250 works); front of house leans on them as it always has
FRESH_IDS = 3000       # a round whose newest work is among the last 3,000 ids is new
DOWN = ('iiifod.npm.gov.tw',)


def num(wid):
    m = re.search(r'(\d+)$', wid or '')
    return int(m.group(1)) if m else 0


def fit_art(w):
    if (w.get('itemType') == 'literature' or w.get('isDetail') or w.get('labelOnly') or w.get('_broken')
            or not (w.get('note') or '').strip() or not w.get('imageUrl') or w.get('mediumBlank')):
        return False
    if any(h in w['imageUrl'] for h in DOWN):
        return False
    if QUALIFIED.match((w.get('artist') or '').strip()):
        return False
    ar = w.get('ar')
    if isinstance(ar, (int, float)) and not (0.4 <= ar <= 2.6):
        return False
    cs = w.get('colourStrength') or []
    if len(cs) == 9 and cs[8] >= 55 and max(cs[:5]) < 15:     # a pale sheet with no colour in it (as in taste.py)
        return False
    return True


def fit_lit(w):
    return w.get('itemType') == 'literature' and bool((w.get('hook') or '').strip()) and len((w.get('hook') or '').split()) <= 60


def chroma(w):
    cs = w.get('colourStrength') or []
    return max(cs[:5]) if len(cs) >= 5 else 0


def pool(works, hand=frozenset()):
    """works: the full records (with `grow`). hand: Paul's hand-picked ids, left out here (the page has them)."""
    art_ids = [num(w['id']) for w in works if w.get('itemType') != 'literature' and w['id'].startswith('VAULT-')]
    lit_ids = [num(w['id']) for w in works if w.get('itemType') == 'literature' and w['id'].startswith('LIT-')]
    newest = {'a': (max(art_ids) if art_ids else 0) - FRESH_IDS, 'l': (max(lit_ids) if lit_ids else 0) - FRESH_IDS // 6}
    rounds = collections.defaultdict(list)
    for w in works:
        kind = 'l' if w.get('itemType') == 'literature' else 'a'
        rounds[(kind, w.get('grow') or 'core')].append(w)
    out = {}
    for (kind, g), ws in rounds.items():
        fit = [w for w in ws if (fit_lit(w) if kind == 'l' else fit_art(w)) and w['id'] not in hand]
        if not fit:
            continue
        cap = 3 if kind == 'l' else 6
        q = max(1, min(cap, round(math.sqrt(len(ws)) / 3)))
        if kind == 'l':
            fit.sort(key=lambda w: (-(w.get('fame') or 0), num(w['id'])))
        else:
            fit.sort(key=lambda w: (-(w.get('taste') or 0), -MOODW.get(w.get('emotionShort'), 0.5),
                                    -bool(w.get('seeObjs')), -chroma(w), num(w['id'])))
        fresh = max(num(w['id']) for w in ws) > newest[kind]
        wt = 2 if fresh else 1
        tag = re.sub(r'[^a-z0-9-]', '', g.lower())[:24] or 'core'
        for w in fit[:q]:
            p = 'W' if kind == 'l' else ('D' if w.get('emotionShort') in DRAMATIC else 'Q')
            out[w['id']] = f'{p}|{tag}|{wt}'
    for w in works:   # F: the best-known art, whatever round it came in
        if w['id'] not in hand and w['id'] not in out and fit_art(w) and (w.get('taste') or 0) >= FAMOUS_TASTE:
            out[w['id']] = f"F|{re.sub(r'[^a-z0-9-]', '', (w.get('grow') or 'core').lower())[:24] or 'core'}|1"
    return out


def hand_ids(index_html):
    m = re.search(r'const POOL = \{(.*?)\n\s*\};', index_html, re.S)
    return frozenset(re.findall(r"'((?:VAULT|LIT)-\d+)'", m.group(1))) if m else frozenset()


if __name__ == '__main__':
    ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['):src.rindex(']') + 1])
    hand = hand_ids(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read())
    p = pool(works, hand)
    byp = collections.Counter(v.split('|')[0] for v in p.values())
    print('hand-picked', len(hand), '| automatic', len(p), dict(byp))
    print('rounds in the pool', len({v.split('|')[1] for v in p.values()}), '| fresh works', sum(v.endswith('|2') for v in p.values()))
    if '-v' in sys.argv:
        byid = {w['id']: w for w in works}
        for k, v in sorted(p.items(), key=lambda kv: kv[1]):
            w = byid[k]; print(v.ljust(30), k.ljust(12), (w.get('title') or '')[:50], '·', (w.get('artist') or '')[:28])
