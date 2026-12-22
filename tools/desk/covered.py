#!/usr/bin/env python3
"""What Paul has already done, so the desk leaves it alone (Paul, 19 Dec 2026: prep "IF I haven't already done it").

  python3 tools/desk/covered.py 2027-01-03 [2027-01-30]      one week, or every week from the first date to the second

Reads Buttondown with the key in ~/.config/artchive/buttondown_key: the letters scheduled or sent in each week (Sunday
to Saturday, by Chicago's clock), and the back office Calendar's own marks, which it keeps in the newsletter's metadata
(officeCal): Posts marked as loaded for a week, and letters Paul planned by hand. Prints one line a week and, with
--json, the same as JSON. The rule for the desk: a week with two letters scheduled gets no letters from the desk; with
one, only the kind that is missing; a week whose Posts are marked gets no posts. A day Paul planned by hand is his
subject: prep that letter, never a different one in its place. Posts on the Calendar (officeCal.social, 22 Dec 2026): the
ones Paul locked, changed, made or dropped are listed with their day, and are his; never write over them or repeat them.
"""
import datetime as dt, json, os, sys, urllib.request
from zoneinfo import ZoneInfo
TZ = ZoneInfo('America/Chicago')
KEY = open(os.path.expanduser('~/.config/artchive/buttondown_key')).read().strip()
def get(path):
    req = urllib.request.Request('https://api.buttondown.com/v1/' + path, headers={'Authorization': 'Token ' + KEY})
    return json.load(urllib.request.urlopen(req, timeout=40))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
a = dt.date.fromisoformat(args[0]); b = dt.date.fromisoformat(args[1]) if len(args) > 1 else a
sunday = lambda d: d - dt.timedelta((d.weekday() + 1) % 7)
mail = []
for st in ('scheduled', 'sent'):
    for e in get(f'emails?status={st}&page_size=100&ordering=-publish_date').get('results', []):
        if e.get('publish_date'):
            when = dt.datetime.fromisoformat(e['publish_date'].replace('Z', '+00:00')).astimezone(TZ)
            mail.append({'date': when.date().isoformat(), 'subject': e.get('subject') or '', 'status': st, 'kind': (e.get('metadata') or {}).get('office_kind', '')})
cal = ((get('newsletters').get('results') or [{}])[0].get('metadata') or {}).get('officeCal') or {}
weeks, w = [], sunday(a)
while w <= b:
    days = [(w + dt.timedelta(i)).isoformat() for i in range(7)]
    L = [m for m in mail if m['date'] in days]
    kinds = [m['kind'] for m in L]
    missing = [] if len(L) >= 2 else [k for k, has in (('colour', 'colour' in kinds), ('other', any(x and x != 'colour' for x in kinds))) if not has]
    if len(L) == 1 and not kinds[0]: missing = ['one more']
    weeks.append({'week': w.isoformat(), 'letters': L, 'prep_letters': missing, 'posts_done': bool((cal.get('posts') or {}).get(w.isoformat())),
                  'planned': {d: (cal.get('plans') or {})[d] for d in days if d in (cal.get('plans') or {})}})
    weeks[-1]['social'] = [{'id': i, 'date': p.get('date'), 'title': p.get('title', ''), 'state': 'dropped' if p.get('gone') else 'locked' if p.get('lock') else 'changed'}
                           for i, p in sorted((cal.get('social') or {}).items()) if p.get('date') in days]
    w += dt.timedelta(7)
if '--json' in sys.argv: print(json.dumps(weeks, indent=1))
else:
    for x in weeks:
        print(f"week of {x['week']}: {len(x['letters'])} letter(s) in" + ''.join(f"\n    {m['date']} {m['status']}: {m['subject']}" for m in x['letters'])
              + f"\n    letters to prep: {', '.join(x['prep_letters']) or 'none, leave it alone'}; posts: {'marked done, leave them alone' if x['posts_done'] else 'prep'}"
              + ''.join(f"\n    planned by Paul on {d}: " + '; '.join((p.get('kind') or '') + ' ' + (p.get('q') or '') for p in ps) for d, ps in x['planned'].items())
              + ''.join(f"\n    post {p['date']} {p['state']} by Paul: {p['title'] or p['id']}" for p in x['social']))
