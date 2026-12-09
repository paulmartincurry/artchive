import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import norm
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
T=[(w['id'],norm((w.get('hook') or '')+' '+(w.get('fullText') or '')+' '+(w.get('olderText') or ''))) for w in d if w['id'].startswith('LIT')]
for ph in json.load(open(sys.argv[1])):
    q=norm(ph); h=[i for i,t in T if q in t]
    if h: print('ONSITE',ph,h[:3])
