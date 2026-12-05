import json,sys,html,re
p=json.load(open('pool.json')); o=json.load(open('order.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(o))):
    v=p[o[i]]; x=v['x']
    print(i,'|',re.sub('<[^>]+>','',html.unescape(v['en'] or v['title'] or ''))[:55],'|',html.unescape(x.get('cobas-34-s') or '')[:28],'|',(x.get('cobas-37-s') or '')[:24])
