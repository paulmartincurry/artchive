#!/usr/bin/env python3
# Polite lister for parismuseescollections.paris.fr (robots: Crawl-delay 10).
# Lists open-image works per target, then fetches tile thumbnails (separate host, 2 s apart).
import re, html, json, os, sys, time, subprocess, urllib.parse
B = 'https://www.parismuseescollections.paris.fr'
OUT = 'tiles.jsonl'
LOG = open('crawl.log', 'a', buffering=1)
def log(*a): LOG.write(time.strftime('%H:%M:%S ') + ' '.join(map(str, a)) + '\n')

def q(s): return urllib.parse.quote(s, safe='')
T = [  # (key, path facets, max pages of 100)
 ('hugo',      f'auteur/{q("Hugo, Victor")}/denominations/166238', 8),
 ('carn_aff',  'musee/12/denominations/166743', 12),
 ('pp_paint',  'musee/20/denominations/166168', 25),
 ('carn_paint','musee/12/denominations/166168', 20),
 ('cern',      'musee/13', 20),
 #('atget',     f'auteur/{q("Atget, Eugène (Jean Eugène Auguste Atget, dit)")}', 15),
 ('vrom_paint','musee/19/denominations/166168', 5),
 ('cj_paint',  'musee/14/denominations/166168', 5),
 #('gall_dess', 'musee/15/denominations/166238', 10),
]
last = [0.0]
def get(path, out, tries=7, need=0):
    for i in range(tries):
        w = 10.5 - (time.time() - last[0])
        if w > 0: time.sleep(w)
        last[0] = time.time()
        r = subprocess.run(['curl', '-s', '-m', '120', '--http1.1', '--compressed', '-L', B + path, '-o', out], capture_output=True)
        ok = os.path.exists(out) and os.path.getsize(out) > 2000
        if ok:
            t = open(out, encoding='utf-8', errors='replace').read()
            if 'Service indisponible' not in t[:3000] and ('</html>' in t[-3000:] or (need and t.count('class="node node-oeuvre')>=need)): return True
            ok = 'Service indisponible' in t[:3000]
        log('unavailable' if ok else 'empty', path, 'try', i); time.sleep(600 if i >= 1 else 60)   # their server is down at night: wait it out
    return False

def tiles(t):
    res = []
    for blk in re.findall(r'<article id="node-(\d+)" class="node node-oeuvre.*?</article>', t, re.S):
        pass
    for m in re.finditer(r'<article id="node-(\d+)" class="node node-oeuvre[^"]*"\s+about="([^"]+)".*?</article>', t, re.S):
        b = m.group(0)
        g = lambda rx: (lambda x: html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', x.group(1)))).strip() if x else '')(re.search(rx, b, re.S))
        img = re.search(r'<img[^>]+src="([^"]+)"', b)
        res.append(dict(node=m.group(1), url=m.group(2), title=g(r'<h3>(.*?)</h3>'),
                        date=g(r'pm-date-precision">(.*?)</div>'), maker=g(r'auteur-nom">(.*?)</div>'),
                        museum=g(r'field-name-field-musee.*?field-item even">(.*?)</div>'),
                        thumb=html.unescape(img.group(1)) if img else ''))
    return res

seen = set()
if os.path.exists(OUT):
    for l in open(OUT): seen.add(json.loads(l)['node'])
done_t = set(open('targets_done').read().split()) if os.path.exists('targets_done') else set()
def fetch_block(key, fac, L, k):
    """page k (1-based) at page size L; on failure split into smaller pages. Returns tiles or None."""
    path = f'/fr/recherche/type/oeuvre/{fac}/image-libre/1?limit={L}' + (f'&page={k}' if k > 1 else '')
    if get(path, f'pg_{key}.html', tries=4 if L > 5 else 2, need=L):
        return tiles(open(f'pg_{key}.html', encoding='utf-8', errors='replace').read())
    nxt = {100: 50, 50: 25, 25: 5}.get(L)
    if not nxt: log('skip block', key, L, k); return []
    out = []
    m = L // nxt
    for j in range(m):
        r = fetch_block(key, fac, nxt, (k - 1) * m + j + 1)
        if r is None: return out
        out += r
        if len(r) < nxt: break
    return out
for key, fac, maxp in T:
    if key in done_t: continue
    for p in range(maxp):
        ts = fetch_block(key, fac, 100, p + 1)
        new = 0
        with open(OUT, 'a') as f:
            for x in ts:
                if x['node'] in seen: continue
                seen.add(x['node']); x['target'] = key; f.write(json.dumps(x, ensure_ascii=False) + '\n'); new += 1
        log(key, 'page', p, 'tiles', len(ts), 'new', new)
        if len(ts) < 90: break
    open('targets_done', 'a').write(key + '\n')
log('listing done')
# thumbnails
os.makedirs('th', exist_ok=True)
for l in open(OUT):
    x = json.loads(l)
    fn = f'th/{x["node"]}.jpg'
    if os.path.exists(fn) or not x['thumb']: continue
    subprocess.run(['curl', '-s', '--http1.1', '-m', '60', x['thumb'], '-o', fn])
    time.sleep(2)
log('thumbs done')
