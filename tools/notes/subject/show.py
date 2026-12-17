"""Print a batch of the queue with full label and note, and make a numbered contact sheet.
usage: show.py START COUNT  -> /tmp/subj/sheet_START.jpg"""
import json, sys, io, os, re, urllib.request, concurrent.futures as cf
from PIL import Image, ImageDraw
t = open('data/works.js').read()
D = {w['id']: w for w in json.loads(t[t.index('['):t.rindex(']') + 1])}
Q = json.load(open('/tmp/subj/queue.json'))
a, n = int(sys.argv[1]), int(sys.argv[2])
B = Q[a:a + n]
import time
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'artchive-notes/1.0 (research)'}), timeout=40)
    return Image.open(io.BytesIO(r.read())).convert('RGB')
def small(u):
    m = re.match(r'(https://upload\.wikimedia\.org/wikipedia/(?:commons|en))/(?!thumb/)(\w/\w\w)/([^/?]+)$', u)
    if m and not u.lower().endswith(('.svg', '.tif', '.tiff')):
        return f"{m.group(1)}/thumb/{m.group(2)}/{m.group(3)}/400px-{m.group(3)}"
    u = re.sub(r'/thumb/(.+?)/\d+px-', r'/thumb/\1/400px-', u)
    u = re.sub(r'/full/(?:\d+,|full|max)/0/', '/full/400,/0/', u)
    return u
def thumb(u):
    if u.startswith('http'):
        su = small(u)
        if su != u:
            for k in range(2):
                try: return get(su)
                except Exception: time.sleep(2)
    if not u.startswith('http'):
        try: return Image.open(u).convert('RGB')
        except Exception: return None
    for k in range(4):
        try: return get(u)
        except Exception: time.sleep(3 + 4 * k)
    return None
with cf.ThreadPoolExecutor(3) as ex:
    ims = list(ex.map(lambda q: thumb(D[q[0]].get('imageUrl', '')), B))
C, S = 4, 360
rows = (len(B) + C - 1) // C
sheet = Image.new('RGB', (C * S, rows * (S + 22)), (30, 30, 30))
d = ImageDraw.Draw(sheet)
for k, (q, im) in enumerate(zip(B, ims)):
    x, y = (k % C) * S, (k // C) * (S + 22)
    if im:
        im.thumbnail((S - 8, S - 8)); sheet.paste(im, (x + 4, y + 22))
    d.text((x + 6, y + 4), f"{a + k}  {q[0]}" + ('' if im else '  NO IMAGE'), fill=(255, 255, 0))
sheet.save(f'/tmp/subj/sheet_{a}.jpg', quality=85)
for k, q in enumerate(B):
    w = D[q[0]]
    print(f"[{a + k}] {w['id']} {'S' if q[1] else ''}{'L' if q[2] else ''} | {w['title']} | {w.get('artist','')} | {w.get('dateLabel','')} | {w.get('medium','')}")
    print('   ', w['note'])
    if w.get('seeText'): print('    SEE:', w['seeText'].split(' Feel:')[0])
held = [q[0] for q, im in zip(B, ims) if not im]
if held:
    hp = '/tmp/subj/held.json'
    h = json.load(open(hp)) if os.path.exists(hp) else []
    json.dump(sorted(set(h) | set(held)), open(hp, 'w'))
