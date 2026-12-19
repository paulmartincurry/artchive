#!/usr/bin/env python3
"""The push guard (19 Dec 2026, launch plan; Paul: "automate, block a bad one").

Runs on every pull request and push to main (.github/workflows/guard.yml). Reads data/works/*.jsonl, the
split master record that git holds, so it needs no join. Checks the rules in CLAUDE.md that a script can see:

  hook       a writing pull quote must occur, letters only, in its fullText or olderText (a skip marked …/...)
  look       no artwork carries rightsTier 'look'
  ncnd       no artwork names a non-commercial or no-derivatives licence (license, photoCredit, rights fields)
  dupid      ids are unique
  long       a note over 75 words (the rule is about 60; 75 leaves room for a long label of names)
  spelling   British spelling in a note (tools/notes/spelling/american.py's own rules)

Works that already fail sit in baseline.json and are listed, not counted, so the guard blocks only new
breaks. Fix a listed one and it drops off with --save-baseline. Never add to the baseline to get a push
through: fix the record.

  python3 tools/guard/check.py                 report; exit 1 on anything new
  python3 tools/guard/check.py --save-baseline write the current failures as the baseline
"""
import glob, json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
sys.path.insert(0, ROOT + '/tools/notes/spelling')
from american import american  # noqa: E402

def letters(t):
    t = unicodedata.normalize('NFKD', t or '')
    return ''.join(c for c in t.lower() if c.isalnum())

NCND = re.compile(r'non-?commercial|no-?derivatives?|\bBY-NC\b|\bNC-ND\b|\bBY-ND\b|\bCC[ -]BY[ -](NC|ND)', re.I)

def failures(works):
    out = {k: set() for k in ('hook', 'look', 'ncnd', 'dupid', 'long', 'spelling')}
    seen = set()
    for w in works:
        i = w.get('id', '?')
        if i in seen: out['dupid'].add(i)
        seen.add(i)
        lit = w.get('itemType') == 'literature'
        if lit and (w.get('hook') or '').strip():
            body = letters((w.get('fullText') or '') + ' ' + (w.get('olderText') or ''))
            parts = [letters(p) for p in re.split(r'…|\.\.\.', w['hook'])]
            if any(p and p not in body for p in parts): out['hook'].add(i)
        if not lit:
            if w.get('rightsTier') == 'look': out['look'].add(i)
            if any(NCND.search(str(w.get(k) or '')) for k in ('license', 'photoCredit', 'rights', 'rightsLine', 'imageLicense')):
                out['ncnd'].add(i)
        note = w.get('note') or ''
        if len(note.split()) > 75: out['long'].add(i)
        if note and american(note, w.get('title') or '', i) != note: out['spelling'].add(i)
    return out

def main():
    works = [json.loads(l) for f in sorted(glob.glob(ROOT + '/data/works/*.jsonl')) for l in open(f, encoding='utf8') if l.strip()]
    got = failures(works); bp = HERE + '/baseline.json'
    if '--save-baseline' in sys.argv:
        json.dump({k: sorted(v) for k, v in got.items()}, open(bp, 'w'), indent=1); print('baseline saved:', {k: len(v) for k, v in got.items()}); return 0
    base = {k: set(v) for k, v in json.load(open(bp)).items()} if os.path.exists(bp) else {}
    new = {k: sorted(v - base.get(k, set())) for k, v in got.items()}
    fixed = {k: len(base.get(k, set()) - v) for k, v in got.items()}
    print(f'{len(works)} works checked')
    bad = 0
    for k in got:
        line = f'  {k:9} {len(got[k]):5} failing, {len(got[k]) - len(new[k])} known'
        if fixed[k]: line += f', {fixed[k]} fixed since the baseline'
        print(line)
        if new[k]:
            bad += len(new[k]); print('    NEW:', ', '.join(new[k][:40]) + (' …' if len(new[k]) > 40 else ''))
    if bad: print(f'\nGuard: {bad} new failures. Fix the records (see the rules at the top of tools/guard/check.py).'); return 1
    print('\nGuard: clean.'); return 0

if __name__ == '__main__':
    sys.exit(main())
