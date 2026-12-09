import json,glob,sys,re,os
ids={m:v for v,m in json.load(open('/home/claude/mn/ids.json'))}
f=sorted(glob.glob('/tmp/claude-tool-results/*/*'+sys.argv[1]+'*'))[0]
t=json.load(open(f))[0]['text']
print(len(t), 'TRUNC' if 'cut off here' in t[-400:] or 'truncated' in t[-400:] else 'full')
n=0
for blk in t.split('@@')[1:]:
    m=re.match(r'(\d+)\n@L ?(.*)\n@P ?(.*)',blk,re.S)
    if not m: print('bad',blk[:40]); continue
    oid,l,p=m.groups(); v=ids.get(oid) or ('VAULT-20566' if oid=='10835' else None)
    if not v: continue
    p=re.sub(r'\\+"','"',p).replace('\\u003c','<').replace('\\u003e','>').replace('\\u0026','&').replace('\\"','"')
    p=re.sub(r'<[^>]+>',' ',p); 
    open(f'/home/claude/mn/src/{v}.txt','w').write(l.strip()); open(f'/home/claude/mn/src/{v}.prov.txt','w').write(p.strip()); n+=1
print('wrote',n, len(glob.glob('/home/claude/mn/src/*.prov.txt')))
