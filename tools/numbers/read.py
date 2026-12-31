#!/usr/bin/env python3
"""Read the visit counts from a script (31 Dec 2026). Needs ~/.config/artchive/goatcounter_token (the project memory's
keys file). Never commit what it prints: the repo is public.

  python3 tools/numbers/read.py [days]              a plain summary of the last week (or that many days)
  python3 tools/numbers/read.py --rows [days]       the raw visits, one JSON array a line
  python3 tools/numbers/read.py --say "…" "…"       leave Saturday's read on the Numbers page (it shows for nine days)
"""
import collections, datetime, hashlib, json, os, sys, urllib.request, zoneinfo
TOK = open(os.path.expanduser('~/.config/artchive/goatcounter_token')).read().strip()
KEY = hashlib.sha256(('artchive-numbers:' + TOK).encode()).hexdigest()
F = 'd id t who k c dev br os lang ref tag path act dep ev pf'.split()


def call(path, body=None):
    r = urllib.request.Request('https://openartchive.com/_n/' + path, data=json.dumps(body).encode() if body else None,
                               headers={'User-Agent': 'ArtchiveNumbers/1.0', 'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=40).read())


def rows(days):
    """Every visit of the last `days` whole or part days, robots and our own left out."""
    today = datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago')).date(); out = []
    while True:
        j = call('rows?from=%s&to=%s&off=%d' % (today - datetime.timedelta(days=days - 1), today, len(out)))
        out += j['rows']
        if j['n'] < 1000: break
    out = [dict(zip(F, r)) for r in out]
    for v in out:
        for f in ('ev', 'pf'):
            if isinstance(v[f], str): v[f] = json.loads(v[f] or ('[]' if f == 'ev' else '{}'))
    return out


def main():
    a = sys.argv[1:]
    if a and a[0] == '--say':
        if not a[1:]: sys.exit('nothing to say')
        return print(call('extra', {'k': 'readout', 'v': {'at': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), 'items': a[1:]}}))
    days = next((int(x) for x in a if x.isdigit()), 7); R = rows(days)
    if '--rows' in a: return [print(json.dumps(v, ensure_ascii=False)) for v in R] and None
    P = [v for v in R if v['k'] == 0]; ev = lambda k: [(v, e) for v in P for e in v['ev'] if e[1] == k]
    top = lambda it, n=12: ', '.join('%s %d' % x for x in collections.Counter(it).most_common(n)) or 'none'
    print(f"{len(P)} visits by people in {days} days ({sum(v['k'] == 1 for v in R)} more never touched the page)")
    print('from      ', top(v['tag'] or v['ref'] or 'no source given' for v in P)); print('countries ', top(v['c'] for v in P)); print('devices   ', top(v['dev'] for v in P))
    print('landed on ', top(v['path'] for v in P)); print('opened    ', top(e[2] for _, e in ev('o'))); print('saved     ', top(e[2] for _, e in ev('v'))); print('downloaded', top(e[2] for _, e in ev('d')))
    print('tools     ', top(e[2] for _, e in ev('t'))); print('searches  ', top('%s (%s)' % (e[2], e[3]) for _, e in ev('s'))); print('filters   ', top('%s: %s' % (e[2], e[3]) for _, e in ev('f'))); print('errors    ', top('%s %s' % (e[2], e[3]) for _, e in ev('e')))


if __name__ == '__main__': main()
