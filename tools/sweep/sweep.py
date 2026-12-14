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
# One more try for anything that failed, so a blip on the night doesn't read as a break.
again = [(k, u) for k, u in todo if done[k] not in ('ok', 'skip-commons')]
fetched = [k for k, _ in todo if done[k] != 'skip-commons']
if fetched and len(again) > 0.8 * len(fetched):
    print('most images failed: this machine looks blocked, skipping the retry', flush=True); again = []
if again:
    print('retrying', len(again), flush=True)
    with cf.ThreadPoolExecutor(5) as ex:
        for (k, _), st in zip(again, ex.map(lambda t: probe(t[1]), again)): done[k] = st
    json.dump(done, open(resf, 'w'))

# The nightly host log (health-log branch, written by .github/workflows/nightly-hosts.yml).
# A whole host goes on DOWN_HOSTS only after STREAK nights down in a row, and comes off after STREAK nights up.
import re
byid0 = {w['id']: w for w in W}
streak_txt = []
try:
    subprocess.run(['git', '-C', ROOT, 'fetch', '-q', 'origin', 'health-log'], check=True, capture_output=True)
    log = json.loads(subprocess.run(['git', '-C', ROOT, 'show', 'FETCH_HEAD:log.json'], check=True, capture_output=True).stdout)
    N = log.get('streakToAct', 3); st = log.get('streak', {})
    down_now = re.search(r"DOWN_HOSTS\s*=\s*\(([^)]*)\)", open(os.path.join(ROOT, 'tools/build_pages.py')).read())
    down_now = set(re.findall(r"'([^']+)'", down_now.group(1))) if down_now else set()
    act = sorted(h for h, e in st.items() if e['state'] == 'down' and e['nights'] >= N and h not in down_now)
    # This run's own view: if most hosts failed here too, this machine can't see out, so go by the log alone.
    hb = collections.defaultdict(lambda: [0, 0])
    for k, v in done.items():
        u = byid0[k.split('|')[0]].get('imageUrl', '')
        if k.endswith('|imageUrl') and '//' in u and v != 'skip-commons': hb[u.split('/')[2]][v == 'ok'] += 1
    blind_here = sum(1 for b in hb.values() if b[1] == 0) > 0.8 * max(1, len(hb))
    if not blind_here: act = [h for h in act if hb.get(h, [0, 0])[1] == 0]
    wait = sorted(f"{h} ({e['nights']})" for h, e in st.items() if e['state'] == 'down' and e['nights'] < N)
    back = sorted(h for h in down_now if st.get(h, {}).get('state') == 'up' and st[h]['nights'] >= N)
    partial = sorted(h for h, e in st.items() if e['state'] == 'partial')
    streak_txt = [f"nightly log: {len(log['nights'])} nights, last {log['nights'][-1]['date']}",
                  f"down {N}+ nights, add to DOWN_HOSTS: {act or 'none'}",
                  f"down fewer nights, wait (don't touch their works): {wait or 'none'}",
                  f"on DOWN_HOSTS but up {N}+ nights, take off: {back or 'none'}",
                  f"partly answering last night: {partial or 'none'}",
                  "this machine couldn't reach most hosts, so the list above goes by the nightly log alone" if blind_here else "hosts to add were also down in this run"]
except Exception as e:
    streak_txt = [f"nightly log not read ({e.__class__.__name__}); act on whole hosts only with Paul's yes"]

byid = {w['id']: w for w in W}
bad = [(k, v) for k, v in done.items() if v not in ('ok', 'skip-commons')]
hosts = collections.Counter(byid[k.split('|')[0]].get('imageUrl', '').split('/')[2] if '//' in byid[k.split('|')[0]].get('imageUrl', '') else 'local' for k, _ in bad)
with open(os.path.join(out, 'report.txt'), 'w') as f:
    f.write('\n'.join(streak_txt) + '\n')
    f.write(f"checked {len(done)}; bad {len(bad)}\nbad by host: {dict(hosts)}\n")
    for k, v in sorted(bad):
        i, field = k.split('|'); w = byid[i]
        f.write(f"{i}\t{field}\t{v}\t{w.get('title','')[:60]}\t{w.get(field)}\n")
print(open(os.path.join(out, 'report.txt')).read()[:3000])
