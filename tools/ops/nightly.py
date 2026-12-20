#!/usr/bin/env python3
"""Nightly ops check (20 Dec 2026): measures every 'nightly' row of tools/ops/limits.json for free, with no keys,
and writes ops.json beside the host log on the health-log branch. It changes nothing on the site.

  python3 tools/ops/nightly.py <limits.json> <ops.json>

Reads GitHub through its API (GITHUB_TOKEN in Actions, or the gh CLI), the domain registry (RDAP), public DNS
(dns.google) and the live addresses. A row is ok, warn (at its warn share, 0.8 unless said), over, or unknown
when the check itself could not run; unknown is never counted as a problem by itself.
"""
import datetime, fnmatch, json, os, re, socket, ssl, subprocess, sys, urllib.request

REPO = os.environ.get('GITHUB_REPOSITORY', 'paulmartincurry/artchive')
UA = 'ArtchiveOpsCheck/1.0 (+https://github.com/paulmartincurry/artchive)'
TOKEN = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
KEEP = 90
NOW = datetime.datetime.now(datetime.timezone.utc)


def get(url, headers=None, timeout=30):
    h = {'User-Agent': UA}; h.update(headers or {})
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as r:
        return r.read()


def gh(path):
    """GitHub REST: with a token over HTTPS, else through the gh CLI (for a run by hand)."""
    if TOKEN or not subprocess.run(['which', 'gh'], capture_output=True).returncode == 0:
        h = {'Accept': 'application/vnd.github+json'}
        if TOKEN: h['Authorization'] = 'Bearer ' + TOKEN
        return json.loads(get('https://api.github.com/' + path, h))
    r = subprocess.run(['gh', 'api', path], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr.strip()[:120] or r.stdout[:120])
    return json.loads(r.stdout)


def raw(path, ref='main'):
    return get(f'https://raw.githubusercontent.com/{REPO}/{ref}/{path}').decode('utf-8')


def grade(used, row):
    lim = row.get('limit')
    if used is None or not lim: return 'unknown' if used is None else 'ok'
    if used > lim: return 'over'
    return 'warn' if used >= lim * row.get('warn', 0.8) else 'ok'


def days_to(when, row):
    """For dates: limit is the days of notice wanted."""
    left = (when - NOW).days
    return left, ('over' if left < 0 else 'warn' if left <= row.get('limit', 30) else 'ok')


# ---------- the checks; each returns (used, state, note) ----------
TREE = {}


def tree():
    if not TREE:
        t = gh(f'repos/{REPO}/git/trees/main?recursive=1')
        TREE['files'] = {e['path']: e.get('size', 0) for e in t['tree'] if e['type'] == 'blob'}
        TREE['dirs'] = {e['path'] for e in t['tree'] if e['type'] == 'tree'}
        TREE['truncated'] = t.get('truncated')
    return TREE


def excludes():
    """What Jekyll leaves out of the published site: names starting _ or ., and _config.yml's exclude list."""
    try: text = raw('_config.yml')
    except Exception: return []
    out, on = [], False
    for l in text.splitlines():
        s = l.strip()
        if not s or s.startswith('#'): continue
        if not l.startswith((' ', '-')): on = s.startswith('exclude:'); continue
        if on and s.startswith('- '): out.append(s[2:].strip().strip('\'"').rstrip('/'))
    return out


def c_pages_size(row):
    t, ex = tree(), excludes(); total = 0
    for f, n in t['files'].items():
        if any(p.startswith(('_', '.')) for p in f.split('/')): continue
        if any(f == e or f.startswith(e + '/') or fnmatch.fnmatch(f, e) for e in ex): continue
        total += n
    mb = round(total / 1e6)
    return mb, grade(mb, row), ('tree cut short by GitHub, so this is a floor' if t['truncated'] else '')


def c_big_file(row):
    f, n = max(tree()['files'].items(), key=lambda kv: kv[1])
    mb = round(n / 1e6, 1)
    return mb, grade(mb, row), f


def c_repo_size(row):
    r = gh(f'repos/{REPO}'); mb = round(r['size'] / 1000)
    return mb, grade(mb, row), ''


def c_repo_public(row):
    r = gh(f'repos/{REPO}')
    return None, ('over' if r.get('private') else 'ok'), 'private' if r.get('private') else 'public'


def c_idle_days(row):
    c = gh(f'repos/{REPO}/commits?sha=main&per_page=1')[0]
    when = datetime.datetime.fromisoformat(c['commit']['committer']['date'].replace('Z', '+00:00'))
    d = (NOW - when).days
    return d, grade(d, row), 'last change on main ' + when.strftime('%-d %b %Y')


def c_pages_deploy(row):
    try:
        b = gh(f'repos/{REPO}/pages/builds/latest')
        st = b.get('status'); err = (b.get('error') or {}).get('message') or ''
        when = (b.get('updated_at') or '')[:10]
        return None, 'ok' if st == 'built' else 'warn' if st in ('building', 'queued') else 'over', f'{st} {when}{": " + err if err else ""}'
    except Exception:
        # Fall back to the Pages deploy workflow's last run.
        runs = gh(f'repos/{REPO}/actions/runs?per_page=30')['workflow_runs']
        p = [r for r in runs if 'pages' in (r.get('name') or '').lower() and r.get('status') == 'completed']
        if not p: return None, 'unknown', 'no Pages run seen'
        r = p[0]
        return None, 'ok' if r['conclusion'] == 'success' else 'over', f"{r['conclusion']} {r['updated_at'][:10]}"


def c_workflows(row):
    wf = gh(f'repos/{REPO}/actions/workflows')['workflows']; bad, seen = [], []
    for w in wf:
        if w['path'].startswith('dynamic/'): continue
        seen.append(w['name'])
        if w['state'] != 'active': bad.append(f"{w['name']} is {w['state'].replace('_', ' ')}"); continue
        runs = gh(f"repos/{REPO}/actions/workflows/{w['id']}/runs?per_page=5&branch=main").get('workflow_runs', [])
        done = [r for r in runs if r['status'] == 'completed']
        if done and done[0]['conclusion'] not in ('success', 'skipped'): bad.append(f"{w['name']} last run {done[0]['conclusion']}")
    return None, ('over' if any('disabled' in b for b in bad) else 'warn' if bad else 'ok'), '; '.join(bad) or (', '.join(seen) + ' all green')


def c_claude_md(row):
    n = len(raw('CLAUDE.md'))
    return n, grade(n, row), ''


def c_claude_md_paths(row):
    t, text = tree(), raw('CLAUDE.md'); ign = set(row.get('ignore', [])); miss = []
    tops = {p.split('/')[0] for p in t['files']}
    for m in re.findall(r'`([^`\s]+)`', text):
        s = m.strip().rstrip('.,').lstrip('/')
        if '/' not in s or re.search(r'[<>*…{}$=|?#]|YYYY|^(https?:|~|tmp/|mnt/|opt/)', s): continue
        s = s.rstrip('/')
        if s.split('/')[0] not in tops or s in ign: continue
        if s in t['files'] or s in t['dirs']: continue
        miss.append(s)
    miss = sorted(set(miss))
    return len(miss), ('warn' if miss else 'ok'), ', '.join(miss[:8]) + (f' and {len(miss) - 8} more' if len(miss) > 8 else '')


def curl(url):
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-m', '20', '-A', UA, '-w', '%{http_code} %{redirect_url}', url], capture_output=True, text=True)
    code, _, loc = r.stdout.partition(' ')
    return code, loc


def c_site_up(row):
    want = [('https://openartchive.com/', '200', ''),
            ('https://www.openartchive.com/', '30', 'openartchive.com'),
            ('https://theopenartchive.com/', '30', 'openartchive.com'),
            ('https://www.paulmartincurry.com/artchive/', '30', 'openartchive.com'),
            ('https://paulmartincurry.github.io/artchive/', '200', '')]
    bad = []
    for url, code, to in want:
        c, loc = curl(url)
        if not c.startswith(code) or (to and to not in loc): bad.append(f"{url.split('//')[1].rstrip('/')} answered {c or 'nothing'}")
    return None, ('over' if any(b.startswith('openartchive.com ') for b in bad) else 'warn' if bad else 'ok'), '; '.join(bad)


def c_tls(row):
    ctx = ssl.create_default_context()
    with socket.create_connection(('openartchive.com', 443), timeout=15) as s, ctx.wrap_socket(s, server_hostname='openartchive.com') as t:
        end = datetime.datetime.fromtimestamp(ssl.cert_time_to_seconds(t.getpeercert()['notAfter']), datetime.timezone.utc)
    left = (end - NOW).days
    return left, ('over' if left < 3 else 'warn' if left < row['limit'] else 'ok'), 'expires ' + end.strftime('%-d %b %Y')


def doh(name, typ):
    j = json.loads(get(f'https://dns.google/resolve?name={name}&type={typ}'))
    return [a.get('data', '') for a in j.get('Answer', [])]


def c_mail_dns(row):
    bad = []
    mx = ' '.join(doh('openartchive.com', 'MX')).lower()
    if 'zoho' not in mx: bad.append('MX not at Zoho')
    if not any('include:zohomail.com' in t for t in doh('openartchive.com', 'TXT')): bad.append('SPF missing')
    if not any('p=' in t for t in doh('zmail._domainkey.openartchive.com', 'TXT')): bad.append('DKIM missing')
    if not any('v=DMARC1' in t for t in doh('_dmarc.openartchive.com', 'TXT')): bad.append('DMARC missing')
    return None, ('over' if 'MX not at Zoho' in bad else 'warn' if bad else 'ok'), '; '.join(bad)


def c_domain(row):
    j = json.loads(get('https://rdap.verisign.com/com/v1/domain/' + row['domain']))
    exp = next(e['eventDate'] for e in j['events'] if e['eventAction'] == 'expiration')
    when = datetime.datetime.fromisoformat(exp.replace('Z', '+00:00'))
    left, st = days_to(when, row)
    return left, st, 'renews by ' + when.strftime('%-d %b %Y')


def c_date(row):
    when = datetime.datetime.fromisoformat(row['due'] + 'T00:00:00+00:00')
    left, st = days_to(when, row)
    return left, st, 'due ' + when.strftime('%-d %b %Y')


CHECKS = {'pages_size': c_pages_size, 'big_file': c_big_file, 'repo_size': c_repo_size, 'repo_public': c_repo_public,
          'idle_days': c_idle_days, 'pages_deploy': c_pages_deploy, 'workflows': c_workflows, 'claude_md': c_claude_md,
          'claude_md_paths': c_claude_md_paths, 'site_up': c_site_up, 'tls': c_tls, 'mail_dns': c_mail_dns}


def main():
    limits_path, out_path = sys.argv[1], sys.argv[2]
    rows = json.load(open(limits_path))['rows']
    try: log = json.load(open(out_path))
    except Exception: log = {}
    hist = log.get('history', {})
    out = []
    for row in rows:
        fn = CHECKS.get(row['id']) or (c_domain if row.get('domain') else c_date if row['how'] == 'date' else None)
        if not fn: continue
        try: used, state, note = fn(row)
        except Exception as e: used, state, note = None, 'unknown', 'check failed: ' + str(e)[:100]
        out.append({'id': row['id'], 'used': used, 'state': state, 'note': note})
        if used is not None:
            h = [p for p in hist.get(row['id'], []) if p[0] != NOW.strftime('%Y-%m-%d')]
            hist[row['id']] = (h + [[NOW.strftime('%Y-%m-%d'), used]])[-KEEP:]
    json.dump({'at': NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), 'rows': out, 'history': hist}, open(out_path, 'w'), indent=1)
    for r in out:
        print(f"{r['state']:<8} {r['id']:<26} {'' if r['used'] is None else r['used']!s:>8}  {r['note']}")
        if r['state'] in ('warn', 'over'):
            print(f"::warning title=Ops {r['id']}::{r['state']}: {r['note'] or r['used']}")


if __name__ == '__main__':
    main()
