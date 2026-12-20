#!/usr/bin/env python3
"""How big is the published site? (20 Dec 2026, after it was found at 1.3 GB.)

GitHub Pages publishes every file in the repo except what Jekyll leaves out (names starting with _ or .,
and the exclude list in _config.yml), and a published Pages site may be no larger than 1 GB. Nothing
warned when the site crept past that, so the guard now measures it on every pull request:

  warn  at WARN_MB and over (a GitHub warning on the run, the check still passes)
  fail  when the site is over LIMIT_MB and bigger than the ceiling in size.json

The ceiling lets the site sit over the limit while it is being brought down, without any change making
it worse. Lower it after a cut (--save-ceiling writes today's size); never raise it to get a push through.

  python3 tools/guard/size.py               report; exit 1 on a fail
  python3 tools/guard/size.py -v            also list the biggest folders
  python3 tools/guard/size.py --save-ceiling
"""
import fnmatch, json, os, subprocess, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
WARN_MB, LIMIT_MB = 900, 1000

def excludes():
    out, on = [], False
    try: lines = open(ROOT + '/_config.yml').read().splitlines()
    except FileNotFoundError: return out
    for l in lines:
        s = l.strip()
        if s.startswith('#') or not s: continue
        if not l.startswith((' ', '-')): on = s.startswith('exclude:'); continue
        if on and s.startswith('- '): out.append(s[2:].strip().strip('\'"').rstrip('/'))
    return out

def published():
    ex = excludes()
    files = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True).stdout.decode().split('\0')
    for f in files:
        if not f or any(p.startswith(('_', '.')) for p in f.split('/')): continue
        if any(f == e or f.startswith(e + '/') or fnmatch.fnmatch(f, e) for e in ex): continue
        p = os.path.join(ROOT, f)
        if os.path.isfile(p): yield f, os.path.getsize(p)

def main():
    by, total = collections.Counter(), 0
    for f, n in published():
        total += n; by[f.split('/')[0] if '/' in f else '(top)'] += n
    mb = total / 1e6; cp = HERE + '/size.json'
    if '--save-ceiling' in sys.argv:
        json.dump({'ceilingMB': round(mb + 1)}, open(cp, 'w')); print(f'ceiling saved: {round(mb + 1)} MB'); return 0
    ceiling = json.load(open(cp))['ceilingMB'] if os.path.exists(cp) else LIMIT_MB
    print(f'published site: {mb:.0f} MB (warn at {WARN_MB}, GitHub limit {LIMIT_MB}, ceiling {ceiling})')
    if '-v' in sys.argv:
        for k, v in by.most_common(12): print(f'  {k:<16} {v/1e6:8.1f} MB')
    if mb > LIMIT_MB and mb > ceiling:
        print(f'FAIL: over GitHub\'s {LIMIT_MB} MB Pages limit and bigger than the {ceiling} MB ceiling. Move big files '
              'out (the R2 bucket) or add a folder visitors never load to _config.yml exclude.'); return 1
    if mb >= WARN_MB:
        print(f'::warning title=Site size::The published site is {mb:.0f} MB; GitHub Pages stops at {LIMIT_MB} MB.')
    return 0

if __name__ == '__main__': sys.exit(main())
