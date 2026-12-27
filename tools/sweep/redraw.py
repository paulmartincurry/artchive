# Weekly redraw check (19 Dec 2026). The rooms (Studio, Print, Pair, Details, the cut, the palette, the
# Download pile) redraw a picture on a canvas, which only works when the file comes with a CORS header or
# through the site's pass-through (openartchive.com/img/). A picture can show fine on the wall and still be blank in every
# room (18 Dec 2026: 31 Minneapolis files cached by one of the museum's servers without the header).
#
# For every artwork it asks for the address the page would use (window.pvCors, read live from index.html and
# run in node, so this stays in step with the page) the way a browser on openartchive.com would, and
# checks for an image with the header (or, for a pass-through, just an image). Commons is sampled (it always
# sends the header and throttles the sandbox).
#
# Safe repairs it finds on its own: the same file from another address of the same holder (another
# Minneapolis shard, tile.loc.gov for cdn.loc.gov, https for http) that sends the header AND returns the very
# same bytes. With --apply those go into data/works.js (imageUrl, with a dated auditNote line).
# Anything else is reported, never changed.
#
# What failed last time is kept in tools/sweep/redraw_baseline.json, so the report lists only new breaks
# (and works that came back). The ~670 known ones (Walters, SMK, Taipei, webumenia, NYPL's old server,
# archive.org) sit in that baseline.
#
# Run from the repo root:
#   python3 tools/sweep/redraw.py [outdir] [--apply] [--save-baseline] [--commons N] [--only host,host]
#                                 [--sample N] [--log log.json] [--site data/site.js]
#   -> outdir/redraw.json, outdir/redraw.txt   (outdir defaults to /tmp/redraw)
# --sample N: the daily mode (GitHub Action, .github/workflows/nightly-hosts.yml): N random works per holder
#   instead of all; a holder with a new break in its sample is then checked in full. Ranged 4 KB requests only.
# --log: adds the day's result to a redraw log (the Action keeps it on the health-log branch as redraw.json).
# Only a missing header, or a pass-through that fails while the holder's own file loads, counts as a redraw
# break. A picture that doesn't load at all is the image sweep's business (sweep.py, nightly.py): listed, not counted.
import json, os, sys, re, random, hashlib, subprocess, collections, datetime, concurrent.futures as cf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORIGIN = 'https://openartchive.com'
SITE = ORIGIN + '/'
BASE = os.path.join(ROOT, 'tools/sweep/redraw_baseline.json')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = sys.argv[1:]
for f in ('--commons', '--only', '--sample', '--log', '--site'):
    if f in flags: args.remove(flags[flags.index(f) + 1])
out = args[0] if args else '/tmp/redraw'
APPLY, SAVE = '--apply' in flags, '--save-baseline' in flags
COMMONS = int(flags[flags.index('--commons') + 1]) if '--commons' in flags else 150
ONLY = set(flags[flags.index('--only') + 1].split(',')) if '--only' in flags else None
SAMPLE = int(flags[flags.index('--sample') + 1]) if '--sample' in flags else 0
LOG = flags[flags.index('--log') + 1] if '--log' in flags else None
os.makedirs(out, exist_ok=True)
today = datetime.date.today().isoformat()

SITEJS = flags[flags.index('--site') + 1] if '--site' in flags else None
if SITEJS:   # the Action reads the slim library (no works.js there); read-only, so no --apply
    APPLY = False
    sraw = open(SITEJS, encoding='utf8').read()
    cols = json.loads(sraw[sraw.index('})(') + 3:sraw.rindex(')')])
    W = [{k: cols[k][i] for k in ('id', 'itemType', 'imageUrl', 'title') if k in cols} for i in range(len(cols['id']))]
else:
    if not os.path.exists(os.path.join(ROOT, 'data/works.js')):
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools/works_join.py')], check=True)
    P = os.path.join(ROOT, 'data/works.js')
    raw = open(P, encoding='utf8').read()
    a, b = raw.index('['), raw.rindex(']') + 1
    W = json.loads(raw[a:b])
art = [w for w in W if w.get('itemType') != 'literature' and (w.get('imageUrl') or '').startswith(('http', './', 'images/'))]

# The page's own pvCors, run in node as if on the live domain.
html = open(os.path.join(ROOT, 'index.html'), encoding='utf8').read()
js = re.search(r'<script id="pvCorsScript">(.*?)</script>', html, re.S).group(1)
urls = [w['imageUrl'] for w in art]
node = ("const window={}; const location={hostname:'openartchive.com'};" + js +
        ";const u=JSON.parse(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(u.map(window.pvCors)));")
cors = json.loads(subprocess.run(['node', '-e', node], input=json.dumps(urls), capture_output=True, text=True, check=True).stdout)
def page_url(u):   # what the page asks for; relative paths resolve against the live site
    if u.startswith('http'): return u
    return ORIGIN + u if u.startswith('/') else ORIGIN + '/' + u.lstrip('./')
def pv(u):
    return json.loads(subprocess.run(['node', '-e', node], input=json.dumps([u]), capture_output=True, text=True, check=True).stdout)[0]

def fetch(u, full=False):
    """(ok, why, body) the way the page's canvas sees it: image bytes, and a CORS header unless same-origin."""
    cmd = ['curl', '-sL', '-m', '20', '-H', 'Origin: ' + ORIGIN, '-e', SITE, '-D', '-', '-o', '-']
    if not full: cmd[2:2] = ['-r', '0-4095']
    r = subprocess.run(cmd + [u], capture_output=True)
    blob = r.stdout
    # Last header block (after redirects), then the body.
    heads, body = [], blob
    while body.startswith(b'HTTP/'):
        i = body.find(b'\r\n\r\n')
        if i < 0: break
        heads.append(body[:i].decode('latin-1')); body = body[i + 4:]
    if not heads: return False, 'no answer', b''
    h = heads[-1]; code = h.split(' ')[1] if ' ' in h else ''
    hd = {k.strip().lower(): v.strip() for k, _, v in (l.partition(':') for l in h.split('\r\n')[1:])}
    magic = body[:3] == b'\xff\xd8\xff' or body[:4] in (b'\x89PNG', b'RIFF', b'GIF8') or body[:2] in (b'II', b'MM')
    if code not in ('200', '206') or not (magic or hd.get('content-type', '').startswith('image')):
        return False, f'no picture ({code} {hd.get("content-type", "")[:30]})', body
    if not u.startswith(ORIGIN):
        acao = hd.get('access-control-allow-origin', '')
        if acao not in ('*', ORIGIN): return False, 'no CORS header', body
    return True, 'ok', body

def host(u): return u.split('/')[2] if '//' in u else 'local'

# What to check: everything but Commons, plus a sample of Commons.
rng = random.Random(today)
jobs = []
for w, c in zip(art, cors):
    pu = page_url(c)
    if ONLY and host(w['imageUrl']) not in ONLY: continue
    jobs.append((w, pu))
allj = jobs
com = [j for j in jobs if 'wikimedia.org' in j[1]]
if SAMPLE:
    g = collections.defaultdict(list)
    for j in jobs: g[host(j[0]['imageUrl'])].append(j)
    jobs = [j for h, js in sorted(g.items()) for j in rng.sample(js, min(SAMPLE, len(js)))]
else:
    jobs = [j for j in jobs if 'wikimedia.org' not in j[1]] + rng.sample(com, min(COMMONS, len(com)))
print('checking', len(jobs), 'pictures', '(a sample of %d per holder)' % SAMPLE if SAMPLE else '(Commons sampled: %d of %d)' % (min(COMMONS, len(com)), len(com)), flush=True)

res = {}
def run(j):
    ok, why, _ = fetch(j[1])
    if not ok and why != 'no CORS header' and j[1] != page_url(j[0]['imageUrl']):
        # a pass-through that fails: is it the pass-through or the holder's file?
        why = 'pass-through broken' if fetch(page_url(j[0]['imageUrl']), )[1] in ('ok', 'no CORS header') else why
    return j[0]['id'], (ok, why)
def check(js):
    with cf.ThreadPoolExecutor(12) as ex:
        for n, (i, r) in enumerate(ex.map(run, js), 1):
            res[i] = r
            if n % 2000 == 0: print(n, flush=True)
    bad = [j for j in js if not res[j[0]['id']][0]]
    if bad:   # one more try, so a blip doesn't read as a break
        with cf.ThreadPoolExecutor(6) as ex:
            for i, r in ex.map(run, bad): res[i] = r
check(jobs)
byid = {w['id']: w for w in art}
REDRAW = ('no CORS header', 'pass-through broken')
base = json.load(open(BASE)) if os.path.exists(BASE) else {'date': None, 'failing': {}}
old = base['failing']
widened = []
if SAMPLE:   # a holder with a new break in its sample gets checked in full
    widened = sorted({host(byid[i]['imageUrl']) for i, r in res.items() if not r[0] and r[1] in REDRAW and i not in old})
    more = [j for j in allj if host(j[0]['imageUrl']) in widened and j[0]['id'] not in res]
    if more: print('widening to every work on', widened, len(more), flush=True); check(more)
fails = {i: r[1] for i, r in res.items() if not r[0]}
blind = len(fails) > 0.8 * max(1, len(res))

# Safe repairs: another address of the same holder for the same bytes, with the header.
def candidates(u):
    m = re.match(r'https://(\d)\.api\.artsmia\.org/(.*)', u)
    if m: return [f'https://{n}.api.artsmia.org/{m.group(2)}' for n in range(7) if str(n) != m.group(1)]
    # The Library's Cloudflare can hold a copy without the header for a year (27 Dec 2026); a ?v=2 asks for a fresh one.
    if u.startswith('https://cdn.loc.gov/service/'):
        t = 'https://tile.loc.gov/storage-services/' + u[20:]
        return [t, t + '?v=2']
    if u.startswith('https://tile.loc.gov/storage-services/') and '?' not in u: return [u + '?v=2']
    if u.startswith('http://'): return ['https://' + u[7:]]
    return []
fixes = {}
def try_fix(i):
    u = byid[i]['imageUrl']
    if fails[i] != 'no CORS header' or not candidates(u): return i, None   # a missing picture is sweep.py's job
    c0 = subprocess.run(['curl', '-sL', '-m', '60', u], capture_output=True).stdout
    if len(c0) < 1000: return i, None
    for c in candidates(u):
        if pv(c) != c and not pv(c).startswith(ORIGIN): continue   # pvCors would send it elsewhere anyway
        ok, why, _ = fetch(page_url(pv(c)))
        if not ok: continue
        got = subprocess.run(['curl', '-sL', '-m', '60', c], capture_output=True).stdout
        if hashlib.sha1(got).digest() == hashlib.sha1(c0).digest(): return i, c
    return i, None
if not blind:
    with cf.ThreadPoolExecutor(6) as ex:
        for i, c in ex.map(try_fix, list(fails)):
            if c: fixes[i] = c

new = sorted(i for i in fails if i not in old and i not in fixes and fails[i] in REDRAW)
gone = sorted(i for i in fails if i not in old and fails[i] not in REDRAW)
back = sorted(i for i in old if i in res and res[i][0])
still = [i for i in fails if i in old]
hosts = lambda ids: dict(collections.Counter(host(byid[i]['imageUrl']) for i in ids).most_common())

lines = [f'redraw check {today}: {len(res)} pictures asked the way the rooms ask for them',
         f'baseline from {base["date"]}: {len(old)} known not to redraw']
if blind: lines.append('most pictures failed here: this machine looks blocked; nothing below is to be trusted, nothing applied')
lines += [f'new breaks: {len(new)} {hosts(new)}',
          f'fixed on its own (same file, another address of the holder): {len(fixes)} {hosts(fixes)}',
          f'came back since the baseline: {len(back)} {hosts(back)}',
          f'still known not to redraw: {len(still)} {hosts(still)}',
          f"didn't load at all from here (the image sweep's business, not counted): {len(gone)} {hosts(gone)}",
          f'holders checked in full after a new break in the sample: {widened or "none"}', '']
for i in new: lines.append(f'NEW\t{i}\t{fails[i]}\t{byid[i].get("title","")[:50]}\t{byid[i]["imageUrl"]}')
for i, c in sorted(fixes.items()): lines.append(f'FIX\t{i}\t{byid[i]["imageUrl"]} -> {c}')
for i in gone: lines.append(f'GONE\t{i}\t{fails[i]}\t{byid[i]["imageUrl"]}')
for i in back: lines.append(f'BACK\t{i}\t{byid[i].get("title","")[:50]}')
open(os.path.join(out, 'redraw.txt'), 'w').write('\n'.join(lines) + '\n')
json.dump({'fails': fails, 'fixes': fixes, 'new': new, 'back': back, 'blind': blind}, open(os.path.join(out, 'redraw.json'), 'w'), indent=0)
print('\n'.join(lines[:9]))
if LOG:
    try: lg = json.load(open(LOG))
    except Exception: lg = {'days': []}
    day = {'date': today, 'checked': len(res), 'sample': SAMPLE, 'blind': blind, 'new': {i: fails[i] for i in new},
           'fixes': fixes, 'back': back, 'widened': widened, 'stillKnown': len(still), 'gone': len(gone)}
    lg['days'] = [d for d in lg['days'] if d['date'] != today] + [day]
    lg['days'] = lg['days'][-60:]
    json.dump(lg, open(LOG, 'w'), indent=0, separators=(',', ':'))

if APPLY and fixes and not blind:
    for w in W:
        c = fixes.get(w['id'])
        if not c: continue
        oldu = w['imageUrl']; w['imageUrl'] = c
        if w.get('highResUrl') == oldu: w['highResUrl'] = c
        note = f"Redraw check {today}: imageUrl moved from {oldu} to {c}, the same file at another address of the holder, which sends the CORS header the tools need."
        w['auditNote'] = (w.get('auditNote', '').rstrip() + ' ' + note).strip()
    open(P, 'w', encoding='utf8').write(raw[:a] + json.dumps(W, ensure_ascii=False, separators=(',', ':')) + raw[b:])
    print('applied', len(fixes), 'fixes to data/works.js; run tools/build_pages.py')
if SAVE and not blind and not SAMPLE:
    keep = {i: fails[i] for i in fails if i not in fixes}
    if ONLY:   # a run on some holders: keep the baseline for the others
        keep.update({i: r for i, r in old.items() if i in byid and host(byid[i]['imageUrl']) not in ONLY and i not in fixes})
    json.dump({'date': today, 'note': 'Works whose picture the rooms cannot redraw, as of the date. Written by tools/sweep/redraw.py --save-baseline.',
               'failing': dict(sorted(keep.items()))}, open(BASE, 'w'), indent=0)
    print('baseline saved:', len(keep))
