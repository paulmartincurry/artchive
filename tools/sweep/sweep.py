# Weekly image sweep. Asks every artwork's screen image and full-size file for its first bytes
# and reports what no longer answers with a picture. Commons files are listed, not fetched
# (Commons throttles the sandbox; check those in Chrome, see CLAUDE.md "Image check").
# Run from the repo root: python3 tools/sweep/sweep.py [outdir]   -> outdir/res.json, outdir/report.txt
import json, os, sys, subprocess, collections, concurrent.futures as cf
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sweep'
os.makedirs(out, exist_ok=True)
if not os.path.exists(os.path.join(ROOT, 'data/works.js')): subprocess.run([sys.executable, os.path.join(ROOT, 'tools/works_join.py')], check=True)
raw = open(os.path.join(ROOT, 'data/works.js')).read()
W = json.loads(raw[raw.index('['):raw.rindex(']') + 1])
resf = os.path.join(out, 'res.json')
done = json.load(open(resf)) if os.path.exists(resf) else {}

def probe(u):
    if not u.startswith('http'):
        p = os.path.join(ROOT, u.lstrip('./'))
        return 'ok' if os.path.exists(p) and os.path.getsize(p) > 1000 else 'missing-local'
    if 'wikimedia.org' in u: return 'skip-commons'
    r = subprocess.run(['curl', '-sL', '-m', '40', '-r', '0-2047', '-o', '-', '-w', '\n%{http_code} %{content_type}', u],
                       capture_output=True)
    body, _, tail = r.stdout.rpartition(b'\n'); tail = tail.decode(errors='ignore'); code = tail.split(' ')[0]
    magic = body[:3] == b'\xff\xd8\xff' or body[:4] in (b'\x89PNG', b'RIFF', b'GIF8') or body[:2] in (b'II', b'MM')
    return 'ok' if code in ('200', '206') and (magic or 'image' in tail) else f'bad {tail}'

todo = []
for w in W:
    if w.get('itemType') == 'literature': continue
    for k in ('imageUrl', 'highResUrl'):
        u = w.get(k) or ''
        if u and not (k == 'highResUrl' and u == w.get('imageUrl')) and f"{w['id']}|{k}" not in done:
            todo.append((f"{w['id']}|{k}", u))
print('to check', len(todo), flush=True)
n = 0
with cf.ThreadPoolExecutor(10) as ex:
    for key, st in zip([t[0] for t in todo], ex.map(lambda t: probe(t[1]), todo)):
        done[key] = st; n += 1
        if n % 1000 == 0: json.dump(done, open(resf, 'w')); print(n, flush=True)
json.dump(done, open(resf, 'w'))

byid = {w['id']: w for w in W}
bad = [(k, v) for k, v in done.items() if v not in ('ok', 'skip-commons')]
hosts = collections.Counter(byid[k.split('|')[0]].get('imageUrl', '').split('/')[2] if '//' in byid[k.split('|')[0]].get('imageUrl', '') else 'local' for k, _ in bad)
with open(os.path.join(out, 'report.txt'), 'w') as f:
    f.write(f"checked {len(done)}; bad {len(bad)}\nbad by host: {dict(hosts)}\n")
    for k, v in sorted(bad):
        i, field = k.split('|'); w = byid[i]
        f.write(f"{i}\t{field}\t{v}\t{w.get('title','')[:60]}\t{w.get(field)}\n")
print(open(os.path.join(out, 'report.txt')).read()[:3000])
