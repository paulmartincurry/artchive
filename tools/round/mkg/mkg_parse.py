import json,re
picks=json.load(open('mkg_picks.json'))
out=[]
def first(d,keys=('en','de','def')):
    if not d: return ''
    for k in keys:
        if d.get(k): return d[k][0]
    return list(d.values())[0][0]
for k in picks:
    r=json.load(open(f'rec_mkg/{k}.json'))['object']
    px=[p for p in r['proxies'] if not p.get('europeanaProxy')][0]
    ag={a['about']:a for a in r.get('agents',[])}
    cre=px.get('dcCreator',{}).get('def',[])
    people=[]
    for c in cre:
        a=ag.get(c)
        name=first(a['prefLabel']) if a else c
        b=(a.get('begin') or [''])[0] if a else ''; e=(a.get('end') or [''])[0] if a else ''
        people.append((name,b[:4] if isinstance(b,str) else '',e[:4] if isinstance(e,str) else ''))
    out.append(dict(k=k,eid=r['about'],t_de=first(px.get('dcTitle'),('de','def')),t_en=(px.get('dcTitle',{}).get('en') or [''])[0],
      people=people,date=first(px.get('dctermsCreated'),('de','def')) or first(px.get('dcDate'),('de','def')),fmt=px.get('dcFormat',{}).get('def',[]),
      ext=first(px.get('dctermsExtent'),('de','def')),inv=first(px.get('dcIdentifier')),types=px.get('dcType',{}).get('def',[]),
      prov=first(px.get('dctermsProvenance')) if px.get('dctermsProvenance') else '',
      img=r['aggregations'][0]['edmIsShownBy'],at=r['aggregations'][0].get('edmIsShownAt'),rights=r['aggregations'][0]['edmRights']['def'][0]))
json.dump(out,open('mkg_recs.json','w'),ensure_ascii=False,indent=0)
for i,o in enumerate(out): print(i,o['k'],'|',o['t_de'][:60],'|',o['people'][:3],'|',o['date'],'|',o['inv'],'|',o['rights'][-12:])
