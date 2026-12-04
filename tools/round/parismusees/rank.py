#!/usr/bin/env python3
# rank.py TARGET OUT.json [colour|dark] — orders a target's listed tiles (dated 1930 or earlier) by colourfulness or by darkness
import json, sys, os, re
from PIL import Image, ImageStat
t, out = sys.argv[1], sys.argv[2]
mode = sys.argv[3] if len(sys.argv) > 3 else 'colour'
rows = [json.loads(l) for l in open('tiles.jsonl')]
rows = [r for r in rows if r['target'] == t]
def year(s):
    ys = [int(y) for y in re.findall(r'\b(1[0-9]{3}|20[0-9]{2})\b', s or '')]
    return max(ys) if ys else None
res = []
for r in rows:
    y = year(r['date'])
    if y is not None and y > 1930: continue
    fn = f'th/{r["node"]}.jpg'
    if not os.path.exists(fn): continue
    try: im = Image.open(fn).convert('RGB')
    except Exception: continue
    im.thumbnail((120, 120))
    px = list(im.getdata())
    rg = [abs(p[0] - p[1]) for p in px]; yb = [abs((p[0] + p[1]) / 2 - p[2]) for p in px]
    import statistics as st
    colourful = (st.pstdev(rg) ** 2 + st.pstdev(yb) ** 2) ** .5 + .3 * (st.mean(rg) ** 2 + st.mean(yb) ** 2) ** .5
    lum = [0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2] for p in px]
    dark = 255 - st.mean(lum) + st.pstdev(lum)
    r['score'] = colourful if mode == 'colour' else dark
    r['year'] = y
    res.append(r)
res.sort(key=lambda r: -r['score'])
json.dump(res, open(out, 'w'), ensure_ascii=False)
print(len(res), 'ranked of', len(rows))
