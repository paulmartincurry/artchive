"""Apply a subject-pass batch.  usage: apply.py BATCH.json [--apply]
Batch (an entry {"skip": true} marks a note read and left as it is): {"VAULT-1": {"note": "...", "how": "image|title|source|trim", "ev": "optional: snippet for any new fact"}}
Checks length rules, writes works.js, keeps old and new notes in data/subject-notes-<k>.json, adds ids to done.json."""
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
B0 = json.load(open(sys.argv[1])); apply = '--apply' in sys.argv
SKIP = [i for i, n in B0.items() if n.get('skip')]; B = {i: n for i, n in B0.items() if not n.get('skip')}
p = os.path.join(ROOT, 'data', 'works.js'); src = open(p, encoding='utf-8').read()
a0, a1 = src.index('['), src.rindex(']') + 1
works = json.loads(src[a0:a1]); by = {w['id']: w for w in works}
bad = []
for i, n in B.items():
    t = n['note'].strip(); s = re.split(r'(?<=[.!?])\s+', t)
    if i not in by: bad.append((i, 'no such id')); continue
    if len(t.split()) > 70: bad.append((i, f'{len(t.split())} words'))
    if len(s) > 5: bad.append((i, f'{len(s)} sentences'))
    for x in s:
        if len(x.split()) > 32: bad.append((i, 'long sentence: ' + x[:60]))
    if re.search(r'[—–]\s|\b(stunning|masterpiece|iconic|haunting|evocative|breathtaking)\b', t, re.I): bad.append((i, 'dash or praise word'))
for b in bad: print('HOLD', *b)
print(len(B), 'in batch,', len({b[0] for b in bad}), 'held')
if bad or not apply: sys.exit(1 if bad else 0)
rec = {}
for i, n in B.items():
    w = by[i]; rec[i] = {'old': w.get('note', ''), 'note': n['note'].strip(), 'how': n.get('how', ''), 'source': w.get('noteSource', ''), 'evidence': n.get('ev', '')}
    w['note'] = n['note'].strip(); w.pop('labelOnly', None)
k = 1
while os.path.exists(os.path.join(ROOT, 'data', f'subject-notes-{k}.json')): k += 1
json.dump(rec, open(os.path.join(ROOT, 'data', f'subject-notes-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(p, 'w', encoding='utf-8').write(src[:a0] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + src[a1:])
dp = os.path.join(ROOT, 'tools/notes/subject/done.json')
done = json.load(open(dp)) if os.path.exists(dp) else []
json.dump(sorted(set(done) | set(B) | set(SKIP)), open(dp, 'w'))
print('wrote', len(B), '-> data/subject-notes-%d.json' % k)
