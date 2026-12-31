#!/usr/bin/env python3
"""Weekly ops check (20 Dec 2026): the rows of tools/ops/limits.json that need a key, run by the weekly ops watch
(a Claude scheduled task; steps in tools/ops/README.md). Keys are read from ~/.config/artchive/ and never printed.

  python3 tools/ops/weekly.py [--write]     report; --write also saves desk/ops.json when something changed

desk/ is public, so the file holds only what is harmless there: R2's size, which keys answered, the task check
and the states. Subscriber and visitor numbers stay out of it; the office reads those live with Paul's own keys.
Exit code 1 when any row is warn or over, so the task knows whether to speak.
"""
import datetime, json, os, subprocess, sys, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
CFG = os.path.expanduser('~/.config/artchive/')
NOW = datetime.datetime.now(datetime.timezone.utc)
UA = 'ArtchiveOpsCheck/1.0 (+https://github.com/paulmartincurry/artchive)'


def key(name):
    try: return open(CFG + name).read().strip()
    except OSError: return os.environ.get(name.upper(), '')


def get(url, headers=None):
    h = {'User-Agent': UA}; h.update(headers or {})
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=40) as r:
        return r.status, r.read()


def grade(used, row):
    lim = row.get('limit')
    if used is None: return 'unknown'
    if not lim: return 'ok'
    return 'over' if used > lim else 'warn' if used >= lim * row.get('warn', 0.8) else 'ok'


def pageviews():
    """GoatCounter pageviews over the last 30 days, and the busiest single day times 30 (a spike shows up early)."""
    tok = key('goatcounter_token')
    if not tok: return None, None
    a, b = (NOW - datetime.timedelta(days=30)).strftime('%Y-%m-%dT00:00:00Z'), NOW.strftime('%Y-%m-%dT23:59:59Z')
    j = json.loads(get(f'https://artchive.goatcounter.com/api/v0/stats/total?start={a}&end={b}', {'Authorization': 'Bearer ' + tok})[1])
    peak = max((d.get('daily', 0) for d in j.get('stats', [])), default=0)
    return j.get('total', 0), peak * 30


def r2_size():
    import boto3
    s3 = boto3.client('s3', endpoint_url=f"https://{key('r2_account')}.r2.cloudflarestorage.com", region_name='auto',
                      aws_access_key_id=key('r2_key_id'), aws_secret_access_key=key('r2_secret'))
    total = n = 0
    for page in s3.get_paginator('list_objects_v2').paginate(Bucket='artchive'):
        for o in page.get('Contents', []): total += o['Size']; n += 1
    return total / 1e9, n


def ping(name, url, headers=None):
    try: return name, get(url, headers)[0] == 200, ''
    except urllib.error.HTTPError as e: return name, False, 'answered %d' % e.code
    except Exception as e: return name, None, 'no answer'      # the network, not the key


def main():
    rows = {r['id']: r for r in json.load(open(HERE + '/limits.json'))['rows']}
    out = []
    def add(i, used, state, note=''): out.append({'id': i, 'used': used, 'state': state, 'note': note})

    try: pv, pace = pageviews()
    except Exception as e: pv = pace = None
    if pv is None: add('goatcounter', None, 'unknown', 'no token or no answer')
    else:
        add('goatcounter', None, 'ok', '')          # the number itself stays out of the public file
        worst = max(pv, pace)
        for i, per, div in (('pages_bw', 'perVisitMB', 1000), ('vercel_bw', 'perVisitMB', 1000), ('vercel_req', 'perVisit', 1)):
            est = worst * rows[i][per] / div; rd = rows[i].get('reading')
            age = (NOW - datetime.datetime.fromisoformat(rd['at'] + 'T00:00:00+00:00')).days if rd else None
            if rd and age <= 30:      # a reading from the Usage page beats the estimate while it is inside the 30-day window
                add(i, rd['used'], grade(max(rd['used'], est), rows[i]), 'read from the Usage page ' + ('today' if age < 1 else '%d day%s ago' % (age, '' if age == 1 else 's')))
            else:
                add(i, None, grade(est, rows[i]), ('about %d%% of the limit at the busiest day\'s pace' % round(100 * est / rows[i]['limit']) if est >= rows[i]['limit'] * 0.05 else 'under 5% of the limit')
                    + ' (an estimate that misses bots and our own tools' + ('; the last real reading is %d days old)' % age if rd else ')'))

    try:
        bk = key('buttondown_key')
        n = json.loads(get('https://api.buttondown.com/v1/subscribers?page_size=1', {'Authorization': 'Token ' + bk})[1])['count'] if bk else None
        add('buttondown', None, grade(n, rows['buttondown']), '' if n is None else '%d%% of the free plan' % round(100 * n / rows['buttondown']['limit']))
    except Exception: add('buttondown', None, 'unknown', 'no answer')

    try:        # what the Saturday desk last read from Cloudflare (tools/numbers/robots.js)
        import hashlib
        k = hashlib.sha256(('artchive-numbers:' + key('goatcounter_token')).encode()).hexdigest()
        rb = json.loads(get('https://openartchive.com/_n/extra', {'Authorization': 'Bearer ' + k})[1]).get('robots') or {}
        u = rb.get('used'); share = max(u['requests'] / 1e5, u['written'] / 1e5, u['read'] / 5e6, u['mb'] / 500) if u else None
        old = u and (NOW - datetime.datetime.fromisoformat(rb['at'].replace('Z', '+00:00'))).days > 15
        add('numbers', None, 'unknown' if share is None or old else grade(share * rows['numbers']['limit'], rows['numbers']),
            'the desk has not read it for two weeks' if old else '' if share is None else '%s of the nearest free limit' % ('under 1%' if share < .01 else '%d%%' % round(100 * share)))
    except Exception: add('numbers', None, 'unknown', 'no answer')

    try:
        gb, n = r2_size()
        add('r2_size', round(gb, 2), grade(gb, rows['r2_size']), '%s objects; over 10 GB it bills $0.0185 a GB-month (about $%.2f a month now)' % (format(n, ','), max(0, gb - 10) * 0.0185))
    except Exception as e: add('r2_size', None, 'unknown', 'could not list the bucket: ' + str(e)[:80])

    pings = [ping('Buttondown', 'https://api.buttondown.com/v1/newsletters', {'Authorization': 'Token ' + key('buttondown_key')}) if key('buttondown_key') else None,
             ping('GoatCounter', 'https://artchive.goatcounter.com/api/v0/me', {'Authorization': 'Bearer ' + key('goatcounter_token')}) if key('goatcounter_token') else None,
             ping('Smithsonian', 'https://api.si.edu/openaccess/api/v1.0/search?q=cat&rows=1&api_key=' + key('si_key')) if key('si_key') else None,
             ping('Harvard', 'https://api.harvardartmuseums.org/object?size=1&apikey=' + key('harvard_key')) if key('harvard_key') else None,
             ping('NYPL', 'https://api.repo.nypl.org/api/v2/items/search?q=cat&per_page=1', {'Authorization': 'Token token="%s"' % key('nypl_token')}) if key('nypl_token') else None,
             ping('BHL', 'https://www.biodiversitylibrary.org/api3?op=PublicationSearch&searchterm=cat&format=json&apikey=' + key('bhl_key')) if key('bhl_key') else None]
    pings = [p for p in pings if p]
    refused = [f'{n} {why}' for n, ok, why in pings if ok is False]
    add('keys', None, 'warn' if refused else 'ok' if pings else 'unknown',
        '; '.join(refused) or ', '.join(n for n, ok, _ in pings if ok) + ' accepted' + (''.join(f'; {n} not reachable from here' for n, ok, _ in pings if ok is None)))

    # The task row is filled in by the ops watch itself (it reads the scheduled tasks with its own tool): --tasks "ok" or --tasks "warn: text"
    if '--tasks' in sys.argv:
        t = sys.argv[sys.argv.index('--tasks') + 1]; st, _, note = t.partition(':')
        add('tasks', None, st.strip() if st.strip() in ('ok', 'warn', 'over') else 'warn', note.strip())

    for r in out: print(f"{r['state']:<8} {r['id']:<14} {'' if r['used'] is None else r['used']!s:>8}  {r['note']}")
    path = ROOT + '/desk/ops.json'
    try: old = json.load(open(path))
    except Exception: old = {}
    sig = lambda d: [(r['id'], r['state']) for r in d.get('rows', [])]
    r2 = lambda d: next((r['used'] or 0 for r in d.get('rows', []) if r['id'] == 'r2_size'), 0)
    new = {'at': NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), 'rows': out}
    aged = not old or (NOW - datetime.datetime.fromisoformat(old['at'].replace('Z', '+00:00'))).days >= 27
    changed = sig(old) != sig(new) or abs(r2(new) - r2(old)) >= 1 or aged
    if '--write' in sys.argv and changed:
        json.dump(new, open(path, 'w'), indent=1); print('desk/ops.json written')
    elif '--write' in sys.argv: print('nothing changed: desk/ops.json left as it is (no commit needed)')
    return 1 if any(r['state'] in ('warn', 'over') for r in out) else 0


if __name__ == '__main__': sys.exit(main())
