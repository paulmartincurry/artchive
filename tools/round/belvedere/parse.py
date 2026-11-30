import json,re
P={p['id']:p for p in json.load(open('pool.json'))}
def rec(i):
    d=json.load(open(f'rec/{i}.json'))['object']; p=[x for x in d['proxies'] if x.get('dcTitle')][0]
    g=lambda k:(list(p.get(k,{}).values())[0][0] if p.get(k) else '')
    ag=[(a.get('prefLabel',{}).get('def',[''])[0] if isinstance(a.get('prefLabel'),dict) else '',a.get('dateOfDeath'),a.get('end')) for a in d.get('agents',[])]
    return dict(title=g('dcTitle'),creator=g('dcCreator'),date=g('dctermsCreated') or g('dcDate'),medium=g('dctermsMedium'),ext=g('dctermsExtent'),inv=[v for v in p.get('dcIdentifier',{}).get('def',[]) if not v.startswith('http')][:1],prov=p.get('dctermsProvenance',{}).get('def',[]),agents=ag,desc=g('dcDescription'))
if __name__=='__main__':
    for n,i in enumerate(json.load(open('picks0.json'))):
        r=rec(i); print(n,i,r['creator'][:24],'|',r['title'][:45],'|',r['date'],'|',r['medium'][:25])
