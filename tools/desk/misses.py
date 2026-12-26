#!/usr/bin/env python3
"""Searches that came up short (the Saturday desk; Paul, 19 Dec 2026: weekly, small, specific, actionable).

Reads the week's searches from GoatCounter (the site counts each settled search as an event search/<words>),
runs each through the app itself (tools/desk/search.js), and writes the ones worth a look: no results, a placard,
fewer than 12 results, or (for Claude to judge by eye) top results that don't answer the words. The weekly task
reads the output, groups what's real, and names a small round for each gap it would fill at the bar.

  python3 tools/desk/misses.py /tmp/desk [--days 7]
Token: ~/.config/artchive/goatcounter_token (read-only stats; never in the repo).
"""
import json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/desk'; os.makedirs(out, exist_ok=True)
days = int(sys.argv[sys.argv.index('--days') + 1]) if '--days' in sys.argv else 7
tok = open(os.path.expanduser('~/.config/artchive/goatcounter_token')).read().strip()
end = datetime.date.today() + datetime.timedelta(days=1); start = end - datetime.timedelta(days=days + 1)
def get(path, **q):
    q = urllib.parse.urlencode(q)
    r = urllib.request.Request(f'https://artchive.goatcounter.com/api/v0/{path}?{q}', headers={'Authorization': 'Bearer ' + tok})
    return json.load(urllib.request.urlopen(r, timeout=30))
# One day at a time, and each page excludes every path seen so far that day (26 Dec 2026: excluding only the last page
# went in circles, and a week of paths in one address comes back 404).
qs = {}
for i in range(days + 1):
    day = start + datetime.timedelta(days=i); seen = []
    for _ in range(20):
        kw = dict(start=day.isoformat(), end=(day + datetime.timedelta(days=1)).isoformat(), limit=100)
        if seen: kw['exclude_paths'] = ','.join(seen)
        try: j = get('stats/hits', **kw)
        except urllib.error.HTTPError as e:
            print(day, 'stopped after', len(seen), 'paths:', e.code); break
        hits = j.get('hits') or []
        for h in hits:
            if h.get('event') and h['path'].startswith('search/'):
                q = h['path'][7:].strip().lower()
                if q: qs[q] = qs.get(q, 0) + h['count']
        seen += [str(h['path_id']) for h in hits]
        time.sleep(0.5)
        if not j.get('more') or not hits: break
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
