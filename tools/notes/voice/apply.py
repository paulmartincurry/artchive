"""Apply a voice-pass batch.  usage: apply.py BATCH.json [--apply]
Batch: {"VAULT-1": {"note": "..."}, "VAULT-2": {"skip": true}}   (skip = read and left as it is)
An entry may carry "cut": true when a fact is dropped on purpose (cutting adds no claim).
Guards, since the pass changes wording and never facts:
  - every number and every capitalised word (outside a sentence start) in the new note must be in the old one;
  - every number and name in the old note must survive, unless "cut": true;
  - length (70 words, 5 sentences, 32 words a sentence, or the old note's own if it was longer), no dashes, no praise words, no reader address.
Writes works.js, keeps old and new in data/voice-notes-<k>.json (the push replay reads these), adds ids to done.json."""
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
B0 = json.load(open(sys.argv[1])); apply = '--apply' in sys.argv
SKIP = [i for i, n in B0.items() if n.get('skip')]; B = {i: n for i, n in B0.items() if not n.get('skip')}
p = os.path.join(ROOT, 'data', 'works.js'); src = open(p, encoding='utf-8').read()
a0, a1 = src.index('['), src.rindex(']') + 1
works = json.loads(src[a0:a1]); by = {w['id']: w for w in works}
SMALL = set("I A An The It He She They This That These Those His Her Its Their In On At By For From With Of And But Or As When While After Before Since Until One Two Three Four Five Six Seven Eight Nine Ten Some Most Many Each Every No Nobody Here There What Who Which Where Why How Today Later Then Now Only Both Neither Either Like Unlike Under Over Through During Among Between Behind Beside Above Below Around Across Against Along Beyond Inside Outside Near Within Without Upon Into Onto Toward Towards Twice Once Much Few Several All Any Other Another Such So Yet Still Even Also Again Mr Mrs Ms".split())
def keys(t):
    t2 = re.sub(r'(^|[.!?:;]\s+|["“(]\s*)([A-Z])', lambda m: m.group(1) + m.group(2).lower(), t)  # lower sentence starts
    caps = {norm(c) for c in re.findall(r"\b[A-ZÀ-Þ][\w'’]+", t2) if c not in SMALL}
    nums = set(re.findall(r"\d[\d,.]*\d|\d", t))
    return caps, nums
def norm(x): return re.sub(r"['’]s$", '', x.lower())
def allwords(t):
    ws = {norm(x) for x in re.findall(r"[\w'’]+", t)}
    return ws | {p for x in ws for p in re.split(r"['’]", x) if p}
SPLIT = lambda t: re.split(r'(?<!\b[A-Z]\.)(?<!\bMr\.)(?<!\bMrs\.)(?<!\bJr\.)(?<!\bSt\.)(?<!\bDr\.)(?<!\bca\.)(?<=[.!?])\s+(?=[A-Z"“‘(0-9])', t)
bad = []
for i, n in B.items():
    if i not in by: bad.append((i, 'no such id')); continue
    old = by[i].get('note') or ''; t = n['note'].strip()
    if not old: bad.append((i, 'no old note')); continue
    s = SPLIT(t)
    so = SPLIT(old)  # a rewrite may not be longer than the old note where the old one is past the limits
    if len(t.split()) > max(70, len(old.split())): bad.append((i, f'{len(t.split())} words'))
    if len(s) > max(5, len(so)): bad.append((i, f'{len(s)} sentences'))
    for x in s:
        if len(x.split()) > max(32, max(len(y.split()) for y in so)): bad.append((i, 'long sentence: ' + x[:60]))
    if re.search(r'[—–]\s|\s[—–]|\b(stunning|masterpiece|iconic|haunting|evocative|breathtaking|beautiful|remarkable|extraordinary)\b', t, re.I): bad.append((i, 'dash or praise word'))
    if re.search(r"\b(you|your|look at|look for|notice|we|our)\b", t, re.I) and not re.search(r"\b(you|your|look at|look for|notice|we|our)\b", old, re.I): bad.append((i, 'reader address'))
    nc, nn = keys(t); oc, on = keys(old); ow = allwords(old + ' ' + by[i].get('title', '') + ' ' + by[i].get('artist', ''))
    new_caps = {c for c in nc if c not in ow}
    new_nums = nn - on
    if new_caps: bad.append((i, 'new names: ' + ', '.join(sorted(new_caps))))
    if new_nums: bad.append((i, 'new numbers: ' + ', '.join(sorted(new_nums))))
    if not n.get('cut'):
        nw = allwords(t)
        lost = {c for c in oc if c not in nw} | (on - nn)
        if lost: bad.append((i, 'lost (add "cut": true if meant): ' + ', '.join(sorted(lost))))
for b in bad: print('HOLD', *b)
print(len(B), 'rewritten,', len(SKIP), 'left,', len({b[0] for b in bad}), 'held')
if bad or not apply: sys.exit(1 if bad else 0)
rec = {}
for i, n in B.items():
    w = by[i]; rec[i] = {'old': w.get('note', ''), 'note': n['note'].strip(), 'source': w.get('noteSource', '')}
    w['note'] = n['note'].strip()
k = 1
while os.path.exists(os.path.join(ROOT, 'data', f'voice-notes-{k}.json')): k += 1
json.dump(rec, open(os.path.join(ROOT, 'data', f'voice-notes-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(p, 'w', encoding='utf-8').write(src[:a0] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + src[a1:])
dp = os.path.join(ROOT, 'tools/notes/voice/done.json')
done = json.load(open(dp)) if os.path.exists(dp) else []
json.dump(sorted(set(done) | set(B) | set(SKIP)), open(dp, 'w'))
print('wrote', len(B), '-> data/voice-notes-%d.json' % k)
