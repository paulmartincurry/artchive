import json,re
a=json.load(open('all.json'))
P=[]
for r in a:
    if not any(x['term']=='Malerei' for x in r['sammlungdk']): continue
    if not any('Public Domain' in x['term'] for x in r.get('urheberrechte',[])): continue
    if not r.get('bilder') or not r.get('person'): continue
    ps=r['person']
    if any(p.get('role')!='Künstler*in' for p in ps if p.get('role','').startswith('Künstler')): continue
    if any(p.get('role','').startswith('Erfinder') for p in ps): continue
    n=' '.join(p['anzeigename'] for p in ps)
    if re.search(r' - |\(\?\)|^nach |Kopie|Werkstatt|Nachfolge|Umkreis|Schule|Nachahmer',n): continue
    if re.search(r'Kopie|nach ',r.get('titel','')): continue
    try: s,e=int(r['anfang']),int(r['ende'])
    except: continue
    if e>1930 or e-s>40: continue
    b=sorted(r['bilder'],key=lambda x:int(x.get('position',0)))[0]
    if b.get('rechte')!='Public Domain' or b.get('download')!='ja': continue
    P.append(dict(id=r['imdasid'],inv=r['inventarnummer'],t=r.get('titel',''),m=n,s=s,e=e,u=b['uuid'],w=int(b['width']),h=int(b['height'])))
print(len(P)); json.dump(P,open('pool.json','w'),ensure_ascii=False)
