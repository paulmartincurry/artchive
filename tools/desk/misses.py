#!/usr/bin/env python3
"""Searches that came up short (the Saturday desk; Paul, 19 Dec 2026: weekly, small, specific, actionable).

Reads the week's searches from GoatCounter (the site counts each settled search as an event search/<words>),
runs each through the app itself (tools/desk/search.js), and writes the ones worth a look: no results, a placard,
fewer than 12 results, or (for Claude to judge by eye) top results that don't answer the words. The weekly task
reads the output, groups what's real, and names a small round for each gap it would fill at the bar.

  python3 tools/desk/misses.py /tmp/desk [--days 7]
Token: ~/.config/artchive/goatcounter_token (read-only stats; never in the repo).
"""
import json, os, subprocess, sys, time, urllib.parse, urllib.request, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/desk'; os.makedirs(out, exist_ok=True)
days = int(sys.argv[sys.argv.index('--days') + 1]) if '--days' in sys.argv else 7
tok = open(os.path.expanduser('~/.config/artchive/goatcounter_token')).read().strip()
end = datetime.date.today() + datetime.timedelta(days=1); start = end - datetime.timedelta(days=days + 1)
def get(path, **q):
    q = urllib.parse.urlencode(q)
    r = urllib.request.Request(f'https://artchive.goatcounter.com/api/v0/{path}?{q}', headers={'Authorization': 'Bearer ' + tok})
    return json.load(urllib.request.urlopen(r, timeout=30))
qs, after = {}, None
for _ in range(20):
    kw = dict(start=start.isoformat(), end=end.isoformat(), limit=100)
    if after: kw['exclude_paths'] = after
    j = get('stats/hits', **kw)
    for h in j.get('hits', []):
        if h.get('event') and h['path'].startswith('search/'):
            q = h['path'][7:].strip().lower()
            if q: qs[q] = qs.get(q, 0) + h['count']
    if not j.get('more'): break
    after = ','.join(str(h['path_id']) for h in j['hits']); time.sleep(1)
print(len(qs), 'distinct searches in', days, 'days')
json.dump(sorted(qs, key=lambda q: -qs[q])[:150], open(out + '/queries.json', 'w'))
if not qs: json.dump([], open(out + '/misses.json', 'w')); sys.exit(0)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    time.sleep(1); subprocess.run(['node', HERE + '/search.js', out + '/queries.json', out + '/results.json'], check=True, cwd=ROOT)
finally: srv.terminate()
res = json.load(open(out + '/results.json'))
for r in res:
    r['count'] = qs.get(r['q'], 0)
    r['flag'] = 'none' if r['n'] == 0 else 'placard' if r['placard'] else 'thin' if r['n'] < 12 else 'check'
json.dump(res, open(out + '/misses.json', 'w'), indent=1, ensure_ascii=False)
print({f: sum(1 for r in res if r['flag'] == f) for f in ('none', 'placard', 'thin', 'check')}, '->', out + '/misses.json')
