import json,urllib.request,urllib.parse,time,os
P=open('picks.txt').read().split(); C={d['k']:d for d in json.load(open('cand.json'))}
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
for k in P:
    p=f'raw/{k}.txt'
    if os.path.exists(p): continue
    u='https://commons.wikimedia.org/w/index.php?action=raw&title=File:'+urllib.parse.quote(C[k]['img'])
    for a in range(4):
        try:
            t=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read().decode(); open(p,'w').write(t); break
        except Exception as e:
            if getattr(e,'code',0)==404: open(p,'w').write('404'); break
            time.sleep(10*(a+1))
    time.sleep(0.8)
print('done')
