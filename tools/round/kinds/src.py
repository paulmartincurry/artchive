"""Fetch helpers for the new-kinds rounds (19 Dec 2026). The Commons API answers this sandbox 429, so Commons is read
through its HTML search, category pages, action=raw and thumb.php. LoC through its pictures JSON; the Met through v1.1."""
import json, re, os, time, hashlib, subprocess, urllib.parse
UA = 'ArtchiveResearchBot/1.0 (https://www.paulmartincurry.com/artchive/)'
WORK = '/home/user/kw'
def curl(u, ua=True, tries=4):
    for i in range(tries):
        r = subprocess.run(['curl', '-s', '-L', '--max-time', '60'] + (['-A', UA] if ua else []) + [u], capture_output=True)
        if r.returncode == 0 and r.stdout and b'too many requests' not in r.stdout[:400].lower(): return r.stdout
        time.sleep(5 * (i + 1))
    return r.stdout
def save(u, p, ua=True):
    if os.path.exists(p) and os.path.getsize(p) > 3000: return True
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for i in range(4):
        subprocess.run(['curl', '-s', '-L', '--max-time', '90'] + (['-A', UA] if ua else []) + ['-o', p, u])
        if os.path.exists(p) and os.path.getsize(p) > 3000:
            with open(p, 'rb') as f: h = f.read(4)
            if h[:2] == b'\xff\xd8' or h == b'\x89PNG': return True
        time.sleep(4 * (i + 1))
    return False
# ---- Commons
BADEXT = ('.pdf', '.djvu', '.tif', '.tiff', '.svg', '.ogg', '.webm', '.ogv', '.mp3', '.wav', '.gif', '.webp')
def c_search(q, n=40, offset=0):
    u = 'https://commons.wikimedia.org/w/index.php?' + urllib.parse.urlencode({'search': q, 'title': 'Special:Search', 'ns6': 1, 'fulltext': 1, 'limit': n, 'offset': offset})
    for i in range(5):
        h = curl(u).decode('utf8', 'replace')
        if 'mw-search-result-heading' in h or ('mw-search-nonefound' in h and i >= 2): break
        time.sleep(6 * (i + 1))
    h = h.split('mw-search-results', 1)[-1]; out = []
    for m in re.findall(r'href="/wiki/(File:[^"#?]*)"', h):
        f = urllib.parse.unquote(m)[5:].replace('_', ' ')
        if f not in out and not f.lower().endswith(BADEXT): out.append(f)
    time.sleep(4); return out
def c_cat(cat, maxp=8):
    out = []; u = 'https://commons.wikimedia.org/wiki/Category:' + urllib.parse.quote(cat.replace(' ', '_'))
    for _ in range(maxp):
        h = curl(u).decode('utf8', 'replace')
        g = h.split('id="mw-category-media"', 1)[-1] if 'mw-category-media' in h else ''
        for m in re.findall(r'href="/wiki/(File:[^"#?]*)"', g):
            f = urllib.parse.unquote(m)[5:].replace('_', ' ')
            if f not in out and not f.lower().endswith(BADEXT): out.append(f)
        nx = re.search(r'<a href="([^"]*filefrom=[^"]*)"[^>]*>next page', g)
        if not nx: break
        u = 'https://commons.wikimedia.org' + nx.group(1).replace('&amp;', '&'); time.sleep(2)
    time.sleep(2); return out
def c_subcats(cat):
    h = curl('https://commons.wikimedia.org/wiki/Category:' + urllib.parse.quote(cat.replace(' ', '_'))).decode('utf8', 'replace')
    g = h.split('id="mw-subcategories"', 1)[-1].split('id="mw-pages"')[0].split('id="mw-category-media"')[0] if 'mw-subcategories' in h else ''
    return sorted({urllib.parse.unquote(m).replace('_', ' ') for m in re.findall(r'href="/wiki/Category:([^"#?]*)"', g)})
def c_thumb(f, p, w=330): return save('https://commons.wikimedia.org/w/thumb.php?' + urllib.parse.urlencode({'f': f, 'w': w}), p)
def c_page(f):
    raw = curl('https://commons.wikimedia.org/w/index.php?' + urllib.parse.urlencode({'title': 'File:' + f, 'action': 'raw'})).decode('utf8', 'replace')
    h = curl('https://commons.wikimedia.org/wiki/' + urllib.parse.quote(('File:' + f).replace(' ', '_'))).decode('utf8', 'replace')
    m = re.search(r'Original file</a>[^(]*\(([\d,]+) × ([\d,]+) pixels', h) or re.search(r'class="fileInfo">([\d,]+) × ([\d,]+) pixels', h) or re.search(r'\(([\d,]+) × ([\d,]+) pixels, file size', h)
    w, hh = (int(m.group(1).replace(',', '')), int(m.group(2).replace(',', ''))) if m else (0, 0)
    time.sleep(1.5); return raw, w, hh
def c_urls(f, w):
    un = f.replace(' ', '_'); h = hashlib.md5(un.encode()).hexdigest(); e = urllib.parse.quote(un, safe="(),'!*")
    orig = f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{e}'
    th = f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{e}/960px-{e}' + ('.jpg' if f.lower().endswith(('.tif', '.tiff')) else '')
    return orig, (th if w > 960 else orig)
# ---- Library of Congress (prints and photographs)
def loc_search(q, co=None, pages=3):
    out = []
    for p in range(1, pages + 1):
        u = f'https://www.loc.gov/pictures/search/?q={urllib.parse.quote(q)}&fo=json&c=100&sp={p}' + (f'&co={co}' if co else '')
        try: d = json.loads(curl(u, ua=False))
        except Exception: break
        rs = d.get('results', []); out += rs
        if len(rs) < 100: break
        time.sleep(1)
    return out
def loc_item(pk):
    return json.loads(curl(f'https://www.loc.gov/pictures/item/{pk}/?fo=json', ua=False))
# ---- the Met
def met_search(q, n=80, **kw):
    a = {'q': q, 'hasImages': 'true', 'limit': n}; a.update(kw)
    return json.loads(curl('https://collectionapi.metmuseum.org/public/collection/v1.1/search?' + urllib.parse.urlencode(a), ua=False)).get('objectIDs') or []
def met_obj(i):
    p = f'{WORK}/met/{i}.json'
    if os.path.exists(p): return json.load(open(p))
    j = json.loads(curl(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}', ua=False)); os.makedirs(f'{WORK}/met', exist_ok=True)
    json.dump(j, open(p, 'w')); return j
