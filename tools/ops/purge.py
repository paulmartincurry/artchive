#!/usr/bin/env python3
"""List the /w/ pages a change touched, ready to clear from Cloudflare (30 Dec 2026).

    python3 tools/ops/purge.py <before> [<after>]     # e.g. purge.py HEAD^ HEAD on main after the merge

Cloudflare holds work pages for 7 days, so an edited or removed page has to be cleared once it is live.
Brand new pages are left out: nothing is cached for them. Prints one JSON body per line, 100 addresses
each (the API's most per call). Sends nothing. Steps in tools/ops/README.md, Clearing changed work pages.
"""
import json, subprocess, sys

SITE = 'https://openartchive.com/'
ZONE = '55ab4195849a5d34ef81b3fb99fdc584'
MANY = 1000   # past this, let them age out unless the edit matters right away

if len(sys.argv) < 2:
    sys.exit(__doc__)
before, after = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'HEAD'
out = subprocess.run(['git', 'diff', '--no-renames', '--name-only', '-z', '--diff-filter=MD', before, after, '--', 'w/'],
                     capture_output=True, text=True, check=True).stdout
urls = [SITE + p for p in out.split('\0') if p.endswith('.html')]
print(f'{len(urls)} changed or removed work pages; POST /zones/{ZONE}/purge_cache', file=sys.stderr)
if len(urls) > MANY:
    print(f'Over {MANY}: let them age out over 7 days, and clear only the ones whose edit matters now.', file=sys.stderr)
for i in range(0, len(urls), 100):
    print(json.dumps({'files': urls[i:i + 100]}))
