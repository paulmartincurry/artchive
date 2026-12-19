#!/usr/bin/env python3
"""The week's Pinterest file (the Saturday desk, 19 Dec 2026).

Pinterest's own bulk upload (business account, Settings, Bulk create Pins) takes a .csv of up to 200 pins with a
public image address, a board, a title, a description, a link and a publish date. Claude picks the works by eye
and the board for each; this writes the file. The words are the label only: title, maker, date, medium, holder,
and the site's plain rights line. Each pin links to the work's own page. Pins are spread over the coming week.

  python3 tools/desk/pins.py picks.json pins.csv [--start YYYY-MM-DD]
picks.json: [{"id": "VAULT-554", "board": "Dark and dramatic art"}, ...]   (boards from tools/desk/boards.json)
Skips writing, details, works without a page or picture, euFree works (free in the US only) and noPrint works.
"""
import csv, datetime, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
sys.path.insert(0, ROOT + '/tools/design')
SITE = 'https://www.paulmartincurry.com/artchive/'
BOARDS = json.load(open(HERE + '/boards.json'))['boards']
try:
    from holders import short as holder_short
except Exception:
    holder_short = lambda s: s
def load():
    import glob
    return {w['id']: w for f in glob.glob(ROOT + '/data/works/*.jsonl') for w in map(json.loads, open(f, encoding='utf8'))}
def main():
    picks = json.load(open(sys.argv[1])); dest = sys.argv[2]
    start = datetime.date.fromisoformat(sys.argv[sys.argv.index('--start') + 1]) if '--start' in sys.argv else datetime.date.today() + datetime.timedelta(days=1)
    W = load(); rows, skipped = [], []
    hours = [15, 18, 21, 0, 2]      # UTC: morning, midday, afternoon and evening across US time zones
    for p in picks:
        w = W.get(p['id'])
        if not w or w.get('itemType') == 'literature' or w.get('isDetail') or not w.get('slug') or not w.get('imageUrl') or w.get('euFree') or w.get('noPrint'):
            skipped.append(p['id']); continue
        if p['board'] not in BOARDS: sys.exit(f"unknown board {p['board']!r}: add it to boards.json first")
        n = len(rows); day = start + datetime.timedelta(days=n // len(hours)); h = hours[n % len(hours)]
        if h < 12: day += datetime.timedelta(days=1)
        maker = w.get('artist') or 'Maker unknown'; date = w.get('dateLabel') or ''
        title = ', '.join(x for x in (w['title'], maker, date) if x)
        if len(title) > 100: title = (w['title'] + ', ' + maker)[:99].rstrip() + '…' if len(w['title'] + ', ' + maker) > 100 else w['title'] + ', ' + maker
        holder = holder_short(w.get('museum') or '')
        desc = '. '.join(x.rstrip('.') for x in (w['title'], ', '.join(x for x in (maker, date) if x), w.get('medium') or '', holder) if x) + '. Free to use, full size.'
        mv = w.get('movements') or ''; mv = mv if isinstance(mv, list) else mv.split(',')
        kw = ', '.join(dict.fromkeys(x.strip() for x in [*mv, w.get('macroMedium') or '', w.get('country') or ''] if x and x.strip()))
        rows.append([title, w['imageUrl'], p['board'], '', desc[:500], SITE + 'w/' + w['slug'] + '.html', f'{day.isoformat()}T{h:02d}:00:00', kw[:200]])
    with open(dest, 'w', newline='', encoding='utf8') as f:
        c = csv.writer(f); c.writerow(['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords']); c.writerows(rows)
    print(len(rows), 'pins written', '· skipped: ' + ', '.join(skipped) if skipped else '')
if __name__ == '__main__': main()
