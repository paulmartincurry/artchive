"""Keep our own copy of every artwork's picture in the R2 bucket (Paul, 20 Dec 2026: "we become a real vault").

Two tiers, both made from the holder's own file, never upscaled or retouched:
  screen  screen/<id>.webp  long side at most 1,600 px, WebP q80, from imageUrl (what the wall shows).
          What the rooms redraw from, so a holder that sends no CORS header no longer blanks them. Free tier.
  vault   vault/<id>.jpg    long side at most 4,000 px, JPEG q85, from highResUrl (else imageUrl).
          The full-size download for creatives. About 38 GB: past the free 10 GB, about $6 a year (Paul's yes).

Usage:
  python3 tools/r2/mirror.py screen [--budget 560] [--threads 12] [--only HOST,HOST] [--skip HOST,HOST]
  python3 tools/r2/mirror.py vault  ...
  python3 tools/r2/mirror.py manifest      writes data/copies.json from the bucket (which works have which tier)

Runs in chunks: it stops starting new work after --budget seconds, and a rerun skips what the bucket holds.
Failures are kept in ~/.cache/artchive-copy/<tier>-fail.json with the reason, and retried on the next run
only with --retry. Caps: the bucket may not pass CAP_GB[tier] in total (60 GB since 21 Dec 2026; 45 GB, the budget Paul agreed to
with the vault, before that; the bucket held 42 GB when the vault was filled on 20 Dec 2026). Keys as in upload.py.
"""
import io, json, os, re, sys, time, threading, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse, urljoin
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import upload

Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.abspath(os.path.dirname(__file__) + '/../..')
TIERS = {'screen': dict(px=1600, fmt='WEBP', ext='webp', kw=dict(quality=80, method=4), src=('imageUrl', 'highResUrl')),
         'vault': dict(px=4000, fmt='JPEG', ext='jpg', kw=dict(quality=85, optimize=True, progressive=True),
                       src=('highResUrl', 'imageUrl'))}
CAP_GB = {'screen': 60.0, 'vault': 60.0}   # the whole bucket; Paul's budget, raised from 45 GB on 21 Dec 2026
SITE = 'https://openartchive.com/'
UA = 'OpenArtchiveCopy/1.0 (https://openartchive.com/; curator@openartchive.com)'
STATE = os.path.expanduser('~/.cache/artchive-copy')

def works():
    sys.path.insert(0, ROOT + '/tools')
    t = open(ROOT + '/data/works.js', encoding='utf-8').read()
    arr = json.loads(t[t.index('['):t.rindex(']') + 1])
    return [w for w in arr if w.get('itemType') != 'literature' and w.get('imageUrl')]

def sources(w, tier):
    """Every address the tier may be made from, best first. When the big file won't load (a 403, a 404, over
    200 MB), the vault copy is made from the next one down: the largest file we could get, never enlarged."""
    out = []
    for f in TIERS[tier]['src']:
        u = w.get(f)
        if u:
            u = u if u.startswith('http') else urljoin(SITE, u)
            if u not in out: out.append(u)
    return out

def source(w, tier):
    return (sources(w, tier) or [None])[0]

WM = re.compile(r'^https://upload\.wikimedia\.org/wikipedia/(commons|en)/(?:thumb/)?[0-9a-f]/[0-9a-f]{2}/([^/]+)(?:/(?:lossy-)?(?:page\d+-)?(\d+)px-[^/]+)?$')
WM_STEPS = {'screen': (1920, 1280, 960), 'vault': (3840, 1920, 1280, 960)}

def wikimedia(u, tier):
    """upload.wikimedia.org throttles cloud machines (429); the wiki's own thumb.php answers. Ask for the largest
    standard width the tier can use and step down when the file is smaller than that."""
    m = WM.match(u)
    if not m: return None
    host = 'commons.wikimedia.org' if m.group(1) == 'commons' else 'en.wikipedia.org'
    last = None
    for w in WM_STEPS[tier]:
        tif = '&lossy=lossy&page=1' if m.group(2).lower().endswith(('.tif', '.tiff')) else ''
        try: return get(f'https://{host}/w/thumb.php?f={m.group(2)}&w={w}{tif}')
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 429: time.sleep(20)
    raise last

def get(u):
    u = urllib.parse.quote(u, safe=':/?&=%#,;@+!$()*~\'')
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA, 'Referer': SITE}), timeout=60)
    b = r.read(200_000_001)
    if len(b) > 200_000_000: raise ValueError('over 200 MB')
    return b

def fetch(u, tier):
    p = urlparse(u)
    if p.netloc == 'openartchive.com' and os.path.isfile(ROOT + p.path):
        return open(ROOT + p.path, 'rb').read()
    return wikimedia(u, tier) or get(u)

def make(b, tier):
    T = TIERS[tier]; im = Image.open(io.BytesIO(b)); im.draft('RGB', (T['px'], T['px']))
    im = im.convert('RGB'); W, H = im.size; s = min(1.0, T['px'] / max(W, H))
    if s < 1: im = im.resize((max(1, round(W * s)), max(1, round(H * s))), Image.LANCZOS)
    out = io.BytesIO(); im.save(out, T['fmt'], **T['kw']); return out.getvalue(), im.size

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    tier = a[0]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    s3 = upload.client()
    have, total = upload.inventory(s3)
    if tier == 'manifest':
        m = {}
        for k in have:
            t, _, f = k.partition('/')
            if t in TIERS: m.setdefault(f.rsplit('.', 1)[0], []).append(t)
        json.dump({i: ''.join(x[0] for x in sorted(v)) for i, v in sorted(m.items())},
                  open(ROOT + '/data/copies.json', 'w'), separators=(',', ':'))
        print(len(m), 'works with a copy'); return
    T = TIERS[tier]; budget = float(opt('--budget', 560)); t0 = time.time()
    only = set(filter(None, (opt('--only') or '').split(','))); skip = set(filter(None, (opt('--skip') or '').split(',')))
    os.makedirs(STATE, exist_ok=True); fp = f'{STATE}/{tier}-fail.json'
    fail = json.load(open(fp)) if os.path.exists(fp) else {}
    todo = []
    for w in works():
        u = source(w, tier); h = urlparse(u).netloc
        if f"{tier}/{w['id']}.{T['ext']}" in have: continue
        if only and h not in only or h in skip: continue
        if w['id'] in fail and '--retry' not in a: continue
        todo.append((w['id'], u, sources(w, tier)[1:]))
    print(f'{tier}: bucket {total/1e9:.2f} GB, {len(todo)} to copy')
    lock = threading.Lock(); st = {'ok': 0, 'bytes': 0, 'fail': 0}
    def one(x):
        i, u, alts = x
        if time.time() - t0 > budget: return
        try:
            try: raw = fetch(u, tier)
            except Exception:
                if not alts: raise
                raw = fetch(alts[0], tier)
            body, size = make(raw, tier)
            with lock:
                if (total + st['bytes'] + len(body)) / 1e9 > CAP_GB[tier]: raise RuntimeError('cap')
                st['bytes'] += len(body)
            s3.put_object(Bucket=upload.BUCKET, Key=f"{tier}/{i}.{T['ext']}", Body=body,
                          ContentType='image/webp' if T['ext'] == 'webp' else 'image/jpeg',
                          CacheControl='public, max-age=31536000, immutable')
            with lock: st['ok'] += 1; fail.pop(i, None)
        except Exception as e:
            if str(e) == 'cap': print('STOP: cap reached'); os._exit(2)
            with lock: st['fail'] += 1; fail[i] = f'{urlparse(u).netloc} {str(e)[:90]}'
    with ThreadPoolExecutor(int(opt('--threads', 12))) as ex: list(ex.map(one, todo))
    json.dump(fail, open(fp, 'w'), indent=0)
    print(f"copied {st['ok']} ({st['bytes']/1e6:.0f} MB), failed {st['fail']}, {len(fail)} on the fail list, "
          f"{time.time()-t0:.0f}s")

if __name__ == '__main__': main()
