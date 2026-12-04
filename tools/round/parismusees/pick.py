#!/usr/bin/env python3
# pick.py SOURCE(target or ranked.json) i j k ... : add those positions to picks.json
import json, sys
src = sys.argv[1]; idx = [int(x) for x in sys.argv[2:]]
if src.endswith('.json'): rows = json.load(open(src))
else: rows = [r for r in map(json.loads, open('tiles.jsonl')) if r['target'] == src]
try: P = json.load(open('picks.json'))
except Exception: P = {}
for i in idx:
    r = rows[i]; P[r['node']] = {k: r[k] for k in ('node', 'url', 'title', 'date', 'maker', 'museum', 'thumb', 'target')}
json.dump(P, open('picks.json', 'w'), ensure_ascii=False, indent=0)
print(len(P), 'picks;', ', '.join(rows[i]['title'][:28] for i in idx))
