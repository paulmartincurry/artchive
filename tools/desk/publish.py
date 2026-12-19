#!/usr/bin/env python3
"""Put this week's desk on the `desk` branch (the Saturday desk, 19 Dec 2026).

The back office reads desk.json and pins.csv from raw.githubusercontent.com on that branch, so main gets no
weekly commit and the site isn't rebuilt. Each Saturday replaces last week's files, so an unused week just goes
away (Paul: "they just reset"). Uses `gh api` (contents API), no clone of the branch needed.

  python3 tools/desk/publish.py desk.json [pins.csv]
"""
import base64, json, subprocess, sys
REPO = 'repos/paulmartincurry/artchive'
def gh(*a, inp=None):
    r = subprocess.run(['gh', 'api', *a], input=inp, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr
def ensure_branch():
    if gh(f'{REPO}/branches/desk')[0] == 0: return
    sha = json.loads(gh(f'{REPO}/git/ref/heads/main')[1])['object']['sha']
    code, out, err = gh('-X', 'POST', f'{REPO}/git/refs', '-f', 'ref=refs/heads/desk', '-f', f'sha={sha}')
    if code: sys.exit('could not make the desk branch: ' + err)
def put(path, local):
    body = {'message': f'Desk: {path}', 'branch': 'desk', 'content': base64.b64encode(open(local, 'rb').read()).decode()}
    code, out, _ = gh(f'{REPO}/contents/{path}?ref=desk')
    if code == 0: body['sha'] = json.loads(out)['sha']
    code, out, err = gh('-X', 'PUT', f'{REPO}/contents/{path}', '--input', '-', inp=json.dumps(body))
    if code: sys.exit(f'could not write {path}: {err}')
    print('wrote', path)
d = json.load(open(sys.argv[1]))
for k in ('week', 'made', 'letters', 'posts', 'report'): assert k in d, 'desk.json needs ' + k
ensure_branch(); put('desk.json', sys.argv[1])
if len(sys.argv) > 2: put('pins.csv', sys.argv[2])
