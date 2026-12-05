# NASM round, 5 Dec 2026. National Air and Space Museum (Smithsonian Open Access, CC0): aircraft, engines, models and a balloon basket made by 1930. Reads /home/claude/r113.
import json,re,sys,os
from PIL import Image
RD='/home/claude/r113'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
F=json.load(open(f'{RD}/picks.json')); RR={r['id']:r for r in json.load(open(f'{RD}/NASM.json'))}
C={p['id']:p for p in json.load(open(f'{RD}/nasm_p.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def datefix(x):
    x=x.strip(); x=re.sub(r'^(ca\.?|Circa|circa)\s+','c. ',x); x=re.sub(r'(\d{4})\s*-\s*(\d{4})',r'\1–\2',x)
    return x if x.startswith('c. ') else x[0].upper()+x[1:]
def ymid(x):
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',x)]; return (min(ys)+max(ys))//2
PRI=['Manufacturer','Model Maker','Designer','Builder','Artist','Maker']
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={};idmap={}
for k in F:
    r=RR[k]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    t=dn['title']['content'].strip()
    t=re.sub(r'^Model, Static, (.*)$',r'Model of the \1',t)
    t=re.sub(r'^Motorcycle, Curtiss V-8$','Curtiss V-8 Motorcycle',t)
    t=t.replace('Ryan NYP "Spirit of St. Louis", Charles A. Lindbergh','Ryan NYP "Spirit of St. Louis"').replace('Lockheed Vega 5B, Amelia Earhart',"Lockheed Vega 5B, Amelia Earhart's")
    names=[(x['label'],x['content']) for x in ft.get('name',[])]
    artist=None
    for lab in PRI:
        for l,c in names:
            if l==lab: artist=c; break
        if artist: break
    if artist:
        artist=re.sub(r'\s*\((?:[^()]|\([^)]*\))*\)\s*$','',artist).strip()
        artist=re.sub(r'^CURTISS,HAMMONDSPORT,N\.Y\.$','Curtiss',artist)
    else: artist='Maker unknown'
    if k.endswith('1643400022052-0'): artist='Maker unknown'
    OV={'1643400023622-0':'Wilbur and Orville Wright','1643400021987-0':'Samuel P. Langley','1643400021990-0':'Samuel P. Langley','1643400037265-0':'Sopwith','1643400022004-0':'Curtiss Aeroplane Company','1643400024348-0':'Henri L. Albisser','1643400022340-0':'Thomas Scott Baldwin','1643400021993-0':'Clément','1643400035485-0':'Nieuport','1643400022403-0':'Glenn Curtiss'}
    for kk,v in OV.items():
        if k.endswith(kk): artist=v
    dates=[x['content'] for x in ft.get('date',[])]; dl=datefix(dates[0]); ym=ymid(dates[0]); assert ym<=1930,(k,dl)
    if re.match(r'December 14, 1928',dl): pass
    acc=(ft.get('identifier') or [{}])[0].get('content','')
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    pl=[x['content'] for x in ft.get('place',[])]
    reg=pl[0] if pl else 'United States'
    reg={'United States of America':'United States','Germany':'Germany','France':'France','United Kingdom':'England','Netherlands':'Netherlands'}.get(reg,reg)
    mac='Americas' if reg=='United States' else 'Europe'
    pd=[(x['label'],x['content']) for x in ft.get('physicalDescription',[])]
    mats=[c for l,c in pd if l in('Materials','Medium')]
    med=re.sub(r'\s*,\s*$','',mats[0]).strip() if mats else ''
    med=re.sub(r'^(Airframe|Frame|Fuselage|Cowling|Wings|Cowling):\s*','',med)
    if 'Wood: overall cloth' in med: med=''
    if med=='Bandbox': med='Block-printed paper on pasteboard'
    if med:
        parts=[p.strip() for p in med.split(',') if p.strip()]
        med=', '.join(dict.fromkeys(p.lower() for p in parts[:6])); med=med[0].upper()+med[1:]
    dims=[c for l,c in pd if l=='Dimensions']
    dm=None
    if dims:
        m=re.search(r'([\d.,]+\s*(?:m|cm|mm)\b[^()]*)',dims[0]); 
        dm=re.sub(r'\s*\(.*?\)','',dims[0]).strip()
        if len(dims)>1 and dims[0].startswith('Wingspan'): dm='; '.join(re.sub(r'\s*\(.*?\)','',x).strip() for x in dims[:2])
        dm=re.sub(r'(\d)cm',r'\1 cm',dm); dm=re.sub(r'(\d)m\b',r'\1 m',dm)
        dm=re.sub(r'^(3-D|Overall|Model|Approximate|Large Object):\s*','',dm); dm=re.sub(r',\s*[\d.]+\s*(kg|lb\.?)(,.*)?$','',dm)
        if re.search(r'ft|Other:|^[\d.]+\s*kg',dm) or not re.search(r'\d',dm): dm=None
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('guid'); idmap[k]=vid
    img=C[k]['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':'Craft & Object',
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'National Air and Space Museum, Smithsonian Institution, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' aviation aircraft flight national air and space museum smithsonian')[:400],'isSeed':True,'audit':'verified','grow':'nasm',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"NASM round, 5 Dec 2026 (run to 20,000). Title, maker, date, materials and size from the National Air and Space Museum's own record ({acc}) via the Smithsonian Open Access API; image marked CC0. The photograph is the museum's, of the object itself. Holder's title: {dn['title']['content']}. Holder's names: {'; '.join(f'{l}: {c}' for l,c in names) or 'none given'}. Holder's date: {' | '.join(dates)}.")
    if re.search(r'–|-|c\. ',dl): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site."
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:45],artist[:28],dl,ym,reg,med[:40],dm))
    desc.append({'id':vid,'d':see})
    srcs[vid]='\n'.join(x['content'] for x in ft.get('notes',[]))+'\n'+'\n'.join(f"{l}: {c}" for l,c in names)+'\n'+'\n'.join(c for l,c in pd)+'\nDate: '+' | '.join(dates)+'\nTitle: '+dn['title']['content']+'\nPlace: '+'; '.join(pl)+'\n'+'\n'.join(x['content'] for x in ft.get('creditLine',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False); json.dump(idmap,open(f'{RD}/idmap.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/nasm.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    print('APPLIED')
