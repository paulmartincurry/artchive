import json,urllib.request,urllib.parse,time,os,ssl
from meta import C,W
L=json.load(open('look.json'));K=json.load(open('keep2.json'))
ctx=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
for i in K:
    w=W[C[L[i]]['q']]
    if not w.get('en') or os.path.exists(f'wiki/{i}.txt'): continue
    t=w['en'][0].split('/wiki/')[1]
    u='https://en.wikipedia.org/w/index.php?title='+t+'&action=raw'
    for a in range(4):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':'art-archive-notes/1.0 (research; python-urllib)'})
            x=urllib.request.urlopen(r,timeout=30,context=ctx).read().decode()
            open(f'wiki/{i}.txt','w').write(x); break
        except Exception as e:
            print(i,e,flush=True); time.sleep(8*(a+1))
    time.sleep(1.2)
print('done')
