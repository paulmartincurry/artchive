# Add newly cut works to the site's cuts.json, keeping every existing entry and leaving out ids in reject.json (looked at on contact sheets).
import json,subprocess,sys,collections
D='/home/claude/cut2/'; S='/home/user/artchive/data/cuts.json'
subprocess.run(['python3',D+'build_cuts.py','/tmp/newcuts.json'],check=True)
old=json.load(open(S)); new=json.load(open('/tmp/newcuts.json')); rej=set(json.load(open(D+'reject.json')))
assert old['themes']==new['themes']
add={k:v for k,v in new['w'].items() if k not in old['w'] and k not in rej}
old['w'].update(add)
open(S,'w').write(json.dumps(old,separators=(',',':')))
c=collections.Counter(t for v in old['w'].values() for t in v['t'])
print('added',len(add),'total',len(old['w']),{old['themes'][k]:n for k,n in sorted(c.items())})
