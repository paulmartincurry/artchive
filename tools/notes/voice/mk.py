"""Make a batch file from a queue stretch and a dict of rewrites.  usage: mk.py START END OUT.json REWRITES.json
Every id in the stretch not in REWRITES is marked read and left ({"skip": true})."""
import json, sys
Q = json.load(open('/tmp/voice/queue.json')); a, b = int(sys.argv[1]), int(sys.argv[2])
R = json.load(open(sys.argv[4])); ids = [q[0] for q in Q[a:b]]
miss = set(R) - set(ids)
if miss: sys.exit('not in stretch: ' + ', '.join(miss))
json.dump({i: (R[i] if isinstance(R[i], dict) else {'note': R[i]}) if i in R else {'skip': True} for i in ids}, open(sys.argv[3], 'w'), ensure_ascii=False)
