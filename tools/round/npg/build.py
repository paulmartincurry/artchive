# NPG round, 5 Dec 2026. National Portrait Gallery (Smithsonian Open Access, CC0): portraits of makers on the site and famous sitters. Reads /home/claude/r109.
import json,re,sys
from PIL import Image
RD='/home/claude/r109'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
DROP=set(json.load(open(f'{RD}/drop2.json'))) if __import__('os').path.exists(f'{RD}/drop2.json') else set()
F=[k for k in json.load(open(f'{RD}/picks.json')) if k in A and k not in DROP]
C={p['k']:p for p in json.load(open(f'{RD}/pool1.json'))}; RR={r['id']:r for r in json.load(open(f'{RD}/npg.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
SITE={'george peter alexander healy':'George Peter Alexander Healy','gilbert stuart':'Gilbert Stuart','john trumbull':'John Trumbull','edward sheriff curtis':'Edward S. Curtis','alfred stieglitz':'Alfred Stieglitz','alvin langdon coburn':'Alvin Langdon Coburn','mathew b. brady':'Mathew B. Brady','john singleton copley':'John Singleton Copley','george catlin':'George Catlin','eadweard muybridge':'Eadweard Muybridge','charles willson peale':'Charles Willson Peale','rembrandt peale':'Rembrandt Peale','john la farge':'John La Farge','samuel finley breese morse':'Samuel F. B. Morse','frank duveneck':'Frank Duveneck','edward penfield':'Edward Penfield','winold reiss':'Winold Reiss','arnold genthe':'Arnold Genthe','emanuel gottlieb leutze':'Emanuel Leutze','jacques-emile blanche':'Jacques-Émile Blanche','nathaniel currier':'Nathaniel Currier','charles dana gibson':'Charles Dana Gibson','henry inman':'Henry Inman'}
low={w['artist'].lower():w['artist'] for w in d if w['itemType']=='art'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def year(t):
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',t)]
    m=re.search(r'(1[0-9]{3})\s*[–-]\s*(\d{2})(?!\d)',t)
    if m: ys=[int(m.group(1)),int(m.group(1)[:2]+m.group(2))]
    return (min(ys)+max(ys))//2 if ys else None
def macro(ty,med):
    m=med.lower()
    if ty=='Painting': return 'Painting'
    if ty=='Photograph': return 'Photograph & Film'
    if ty=='Sculpture': return 'Sculpture & Metalwork'
    if ty=='Print' and ('poster' in m or 'lithograph' in m and 'color' in m): return 'Print & Woodcut'
    if ty=='Print': return 'Print & Woodcut'
    return 'Drawing'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    p=C[k]; r=RR[p['id']]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    t=re.sub(r'<.*?>','',dn['title']['content']).strip().replace('George Washington (Lansdowne Portrait)','George Washington, the Lansdowne Portrait')
    names=[(x['label'],x['content']) for x in ft.get('name',[])]
    rawn=' | '.join(f'{l}: {c}' for l,c in names)
    arts=[c for l,c in names if l=='Artist']
    sit=[c for l,c in names if l=='Sitter'][0]
    died=None
    if not arts or arts[0].startswith('Unidentified'): artist='Maker unknown'
    else:
        nm=arts[0].split(',')[0].strip(); artist=SITE.get(nm.lower()) or low.get(nm.lower()) or nm
        yy=re.findall(r'\b(1[0-9]{3})\b',arts[0])
        if len(yy)>=2 and int(yy[-1])>1930: died=yy[-1]
    dates=[x['content'] for x in ft.get('date',[])]; dl=dates[0].strip()
    dl=re.sub(r'\bc\.\s*','c. ',dl); dl=dl[0].upper()+dl[1:] if not dl.startswith('c. ') else dl
    ym=year(dates[0]) if '(after' not in dates[0] else int(re.findall(r'1\d{3}',dates[0])[0]); assert ym and ym<=1930,(k,dl)
    acc=(ft.get('identifier') or [{}])[0].get('content','')
    if key(t,artist) in have: t=f"{t}, {dl.split(' (')[0]}"
    if key(t,artist) in have: t=f"{t} ({acc})"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    pl=' '.join(x['content'] for x in ft.get('place',[]))
    pl=pl.replace('Rossiya','Russia').replace('Italia','Italy')
    reg='United States' if not pl or pl.startswith('United States') else pl.split('\\')[0]
    mac='Americas' if reg=='United States' else 'Europe'
    med=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x['label']=='Medium').strip(); med=med[0].upper()+med[1:] if med else ''
    dims=[x['content'] for x in ft.get('physicalDescription',[]) if x['label']=='Dimensions']
    ty=[x['content'] for x in ft.get('objectType',[])][0]
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('record_link') or ''
    img=p['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':macro(ty,med),
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'National Portrait Gallery, Smithsonian Institution, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' portrait '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' national portrait gallery smithsonian')[:400],'isSeed':True,'audit':'verified','grow':'npg',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'sitter':sit.split(',')[0]}
    if dims:
        m=re.search(r'([\d.]+\s*[×x]\s*[\d.]+(?:\s*[×x]\s*[\d.]+)?)\s*cm',dims[0])
        if m: rec['dimensions']=re.sub(r'\s*[×x]\s*',' × ',m.group(1))+' cm'
    if not med: rec['mediumBlank']=True
    note=(f"NPG round, 5 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the National Portrait Gallery's own record ({acc}) via the Smithsonian Open Access API; image marked CC0. Holder's names: {rawn}. Holder's date: {' | '.join(dates)}.")
    if died: note+=f" The maker died in {died}; the work is dated 1930 or earlier and the free tier rests on the Smithsonian's CC0 release and the date: take down at once if a rights holder asks."
    if re.search(r'–|-|after|or ',dl): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site."
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],artist[:26],dl,ym,reg,rec['macroMedium'])); desc.append({'id':vid,'d':see})
    srcs[vid]='\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('notes',[]))+'\n'+'\n'.join(f"{l}: {c}" for l,c in names)+'\n'+'\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('physicalDescription',[]))+'\nDate: '+' | '.join(dates)+'\nTitle: '+dn['title']['content']+'\n'+'\n'.join(x['content'] for x in ft.get('creditLine',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/npg.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False); print('APPLIED')
