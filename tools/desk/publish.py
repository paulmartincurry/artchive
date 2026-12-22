#!/usr/bin/env python3
"""Put this week's desk in desk/ (the Saturday desk, 19 Dec 2026).

The back office reads desk/desk.json and desk/pins.csv from the site. Each Saturday replaces last week's files, so an
unused week just goes away (Paul: "they just reset"). Also adds this week's pins to desk/pinned.json so no work is
pinned twice. Commit the folder through a pull request afterwards (the guard runs), then merge.

  python3 tools/desk/publish.py desk.json [pins.csv] [plan-YYYY-MM.md] [month-YYYY-MM.json] [posts-YYYY-MM.json]
"""
import csv, json, os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'desk')
os.makedirs(OUT, exist_ok=True)
args = sys.argv[1:]
d = json.load(open(args[0]))
for k in ('week', 'made', 'letters', 'posts', 'report'): assert k in d, 'desk.json needs ' + k
shutil.copy(args[0], os.path.join(OUT, 'desk.json')); print('desk/desk.json')
for a in args[1:]:
    name = os.path.basename(a)
    if name.endswith('.csv'):
        shutil.copy(a, os.path.join(OUT, 'pins.csv')); print('desk/pins.csv')
        pf = os.path.join(OUT, 'pinned.json')
        pinned = json.load(open(pf)) if os.path.exists(pf) else {}
        for row in csv.DictReader(open(a, newline='')):
            m = re.search(r'/w/([^/?#]+)\.html', row.get('Link', ''))
            if m: pinned.setdefault(m.group(1), d['week'])
        json.dump(pinned, open(pf, 'w'), indent=0, sort_keys=True); print('desk/pinned.json', len(pinned))
    elif re.match(r'(plan-\d{4}-\d{2}\.md|(month|posts)-\d{4}-\d{2}\.json)$', name):
        shutil.copy(a, os.path.join(OUT, name)); print('desk/' + name)
    else:
        sys.exit('unknown file ' + a)
