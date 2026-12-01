import json, re, sys, os
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from medium import tr
p=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'works.js'); src=open(p,encoding='utf-8').read()
a0=src.index('['); a1=src.rindex(']')+1; works=json.loads(src[a0:a1]); n=0
for w in works:
    if not w.get('mediumBlank'): continue
    a=w.get('auditNote') or ''
    m=re.search(r'the record gives: (.*?)\)\. ',a) or re.search(r'medium only in Swedish \((.*?)\), so',a)
    if not m: continue
    t=tr(m.group(1))
    if not t: continue
    w['medium']=t; w.pop('mediumBlank',None)
    w['auditNote']=a.rstrip()+' Medium line translated into English by Claude from the holder\'s record (Paul, 1 Dec 2026).'
    n+=1
open(p,'w',encoding='utf-8').write(src[:a0]+json.dumps(works,ensure_ascii=False,separators=(',',':'))+src[a1:])
print('translated',n)
