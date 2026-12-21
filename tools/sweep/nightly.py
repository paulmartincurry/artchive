# Nightly host check. Cheap and read-only: asks a few works on every image host for the first bytes of
# their screen picture, the way a visitor's browser would (with the site as Referer, so a hotlink block
# shows up), and appends one line per night to a log. It changes nothing on the site.
# The Sunday sweep (tools/sweep/sweep.py) reads the log and acts on a whole host only when it has been
# down STREAK_TO_ACT nights running; a host that has answered that many nights running comes off DOWN_HOSTS.
# Run: python3 tools/sweep/nightly.py <site.js> <log.json>   (GitHub Actions runs it nightly, .github/workflows/nightly-hosts.yml,
# and keeps the log on the health-log branch so main gets no nightly commits.)
import json, sys, subprocess, collections, datetime, random, concurrent.futures as cf

SAMPLE = 5            # works tried per host each night
KEEP = 60             # nights kept in the log
STREAK_TO_ACT = 3     # nights down in a row before the Sunday sweep acts on a host
REFERER = 'https://openartchive.com/'
# Hosts whose bot wall refuses the GitHub runner while visitors load them fine (the Art Institute's
# Cloudflare answers 403). Still sampled and logged, but marked 'refused', never 'down'.
REFUSES_CHECKER = {'www.artic.edu', 'iip.smk.dk', 'img.webumenia.sk'}  # SMK and the Slovak gallery's img. host block cloud machines; visitors load them fine (Dec 2026)
UA = 'ArtchiveHealthCheck/1.0 (+https://github.com/paulmartincurry/artchive)'

site_js, log_path = sys.argv[1], sys.argv[2]
raw = open(site_js, encoding='utf-8').read()
cols = json.loads(raw[raw.index('})(') + 3:raw.rindex(')')])
n = len(cols['id'])
works = [{k: cols[k][i] for k in ('id', 'itemType', 'imageUrl', 'title') if k in cols} for i in range(n)]

groups = collections.defaultdict(list)
for w in works:
    u = w.get('imageUrl') or ''
    if w.get('itemType') == 'literature' or not u.startswith('http'): continue
    groups[u.split('/')[2]].append(w)

today = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
rng = random.Random(today)   # a different handful each night, so a week covers more of each host

def probe(u):
    r = subprocess.run(['curl', '-sL', '-m', '30', '-r', '0-2047', '-A', UA, '-e', REFERER, '-o', '-',
                        '-w', '\n%{http_code} %{content_type}', u], capture_output=True)
    body, _, tail = r.stdout.rpartition(b'\n'); tail = tail.decode(errors='ignore'); code = tail.split(' ')[0]
    magic = body[:3] == b'\xff\xd8\xff' or body[:4] in (b'\x89PNG', b'RIFF', b'GIF8') or body[:2] in (b'II', b'MM')
    return code in ('200', '206') and (magic or tail.split(' ')[-1].startswith('image')), ('no answer' if code in ('', '000') else tail.strip())

jobs = []
for h, ws in groups.items():
    for w in rng.sample(ws, min(SAMPLE, len(ws))): jobs.append((h, w))
with cf.ThreadPoolExecutor(8) as ex:
    res = list(ex.map(lambda j: probe(j[1]['imageUrl']), jobs))

hosts = {}
for (h, w), (ok, why) in zip(jobs, res):
    e = hosts.setdefault(h, {'works': len(groups[h]), 'tried': 0, 'ok': 0, 'bad': []})
    e['tried'] += 1
    if ok: e['ok'] += 1
    else: e['bad'].append([w['id'], why[:60]])
for h, e in hosts.items():
    e['state'] = 'up' if e['ok'] == e['tried'] else ('refused' if h in REFUSES_CHECKER else 'down' if e['ok'] == 0 else 'partial')

try: log = json.load(open(log_path))
except Exception: log = {'nights': []}
# If nothing at all answered, the checker was offline, not the museums: keep the night but mark it blind and don't count it.
blind = all(e['ok'] == 0 for h, e in hosts.items() if h not in REFUSES_CHECKER)
night = {'date': today, 'hosts': hosts}
if blind: night['blind'] = True
log['nights'] = [x for x in log['nights'] if x['date'] != today] + [night]
log['nights'] = log['nights'][-KEEP:]

# Nights in a row, counting back from the latest night: down (no sample answered) or up (every sample answered).
streak = {}
seen = [x for x in log['nights'] if not x.get('blind')]
for h in set(k for x in seen for k in x['hosts']):
    st = [x['hosts'].get(h, {}).get('state') for x in seen]
    last = st[-1]; k = 0
    for s in reversed(st):
        if s != last: break
        k += 1
    streak[h] = {'state': last, 'nights': k}
log.update(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='minutes'),
           streakToAct=STREAK_TO_ACT, streak=streak)
json.dump(log, open(log_path, 'w'), indent=0, separators=(',', ':'))
down = sorted(h for h, e in hosts.items() if e['state'] not in ('up', 'refused'))
if blind: print(today, 'nothing answered: the checker looks offline, night not counted')
print(today, len(hosts), 'hosts,', len(jobs), 'pictures tried; not all up:', ', '.join(f"{h} ({hosts[h]['state']}, {streak.get(h, {}).get('nights', 0)} nights)" for h in down) or 'none')
