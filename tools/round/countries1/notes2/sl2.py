import json,urllib.request,time,os,ssl
ctx=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
def ent(q):
    for a in range(4):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(f'https://www.wikidata.org/wiki/Special:EntityData/{q}.json',headers=UA),timeout=40,context=ctx).read().decode())['entities'].popitem()[1]
        except Exception as e: print('retry',q,e,flush=True); time.sleep(15*(a+1))
sl=lambda e:{k[:-4]:v['url'] if 'url' in v else 'https://%s.wikipedia.org/wiki/%s'%(k[:-4].replace('_','-'),v['title'].replace(' ','_')) for k,v in e.get('sitelinks',{}).items() if k.endswith('wiki') and k not in('commonswiki','specieswiki','metawiki','wikidatawiki')}
o=json.load(open('sl.json')); mc={}
for v in o.values():
    if v['mq'] and v['maker']: mc[v['mq']]=v['maker']
n=0
for k,v in o.items():
    if not v['mq']:
        e=ent(v['q']); time.sleep(3)
        if not e: continue
        v['work']=sl(e)
        try: v['mq']=e['claims']['P170'][0]['mainsnak']['datavalue']['value']['id']
        except: pass
    if v['mq'] and not v['maker']:
        if v['mq'] not in mc:
            e=ent(v['mq']); time.sleep(3); mc[v['mq']]=sl(e) if e else {}
        v['maker']=mc[v['mq']]
    n+=1
    if n%20==0: json.dump(o,open('sl.json','w'),ensure_ascii=False,indent=0); print(n,flush=True)
json.dump(o,open('sl.json','w'),ensure_ascii=False,indent=0)
import collections
print(collections.Counter((bool(v['work']),bool(v['maker'])) for v in o.values()))
