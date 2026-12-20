import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'data1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
C = []; seen = set()
def add(k, src, t, **kw):
    if (src, kw.get('f') or kw.get('id')) in seen: return
    seen.add((src, kw.get('f') or kw.get('id'))); C.append(dict(k=k, src=src, t=t, **kw))
# Du Bois at LoC
for r in json.load(open('/tmp/r1/dubois.json')):
    add(f'L{len(C)}', 'L', r['title'].split(']')[-1].strip(), id=r['pk'], th=r['image']['thumb'] if 'image' in r else None)
Q = ['Album de statistique graphique', 'Statistical atlas of the United States 1874 plate', 'Statistical atlas of the United States 1898 Gannett',
     'Emma Willard chronographer', 'Hitchcock paleontological chart 1840', 'Humboldt Naturgemälde Anden', 'Berghaus Physikalischer Atlas',
     'comparative view heights principal mountains lengths rivers', 'Playfair Commercial and Political Atlas', 'Minard carte figurative',
     'Peabody chronological chart', 'Haeckel Stammbaum des Menschen pedigree', 'Mulhall statistics chart', 'Statistical diagram 1880 census',
     'Halley isogonic chart', 'Humboldt isothermal chart 1823', 'Marey graphical train schedule Paris Lyon', 'Chronological chart of history 1800s',
     'Nightingale diagram mortality', 'Charles Booth descriptive map London poverty']
for q in Q:
    fs = c_search(q, 30); print(q, len(fs), flush=True)
    for f in fs[:30]: add(f'C{len(C)}', 'C', f[:60], f=f)
json.dump(C, open(f'{D}/cand.json', 'w'), ensure_ascii=False, indent=0)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if c['src'] == 'C': c_thumb(c['f'], p)
    else:
        it = loc_item(c['id']); c['rec'] = it; res = it.get('resources') or []
        if res: save(res[0]['medium'], p, ua=False)
json.dump(C, open(f'{D}/cand.json', 'w'), ensure_ascii=False, indent=0)
print(len(C))
