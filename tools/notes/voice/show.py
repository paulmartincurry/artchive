"""Print a stretch of the voice queue.  usage: show.py START COUNT"""
import json, sys
t = open('data/works.js').read()
D = {w['id']: w for w in json.loads(t[t.index('['):t.rindex(']') + 1])}
Q = json.load(open('/tmp/voice/queue.json')); a, n = int(sys.argv[1]), int(sys.argv[2])
for k, (i, h) in enumerate(Q[a:a + n]):
    w = D[i]; print(f"[{a + k}] {i} {','.join(h)} | {w.get('title','')} | {w.get('artist','')}"); print('   ', w['note'])
