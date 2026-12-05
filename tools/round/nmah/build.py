# NMAH round, 5 Dec 2026. National Museum of American History (Smithsonian Open Access, CC0): Kasebier's Lakota portraits, AEF combat art, quilts, samplers, fire company art, prints. Reads /home/claude/r110.
import json,re,sys,os
from PIL import Image
RD='/home/claude/r110'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
DROP=set(json.load(open(f'{RD}/drop2.json')))
F=[k for k in json.load(open(f'{RD}/picks.json')) if k in A and k not in DROP]
assert len(F)==len(A),(len(F),len(A),set(A)-set(F))
C={p['k']:p for p in json.load(open(f'{RD}/pool1.json'))}; RR=json.load(open(f'{RD}/nmah.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
low={w['artist'].lower():w['artist'] for w in d if w['itemType']=='art'}
SITE={'gertrude kasebier':'Gertrude Käsebier','harvey thomas dunn':'Harvey Dunn','rafael aragon':'Rafael Aragón','thomas alva edison':'Thomas Edison'}
OVER={8978:'Philip Standing Soldier',8059:'Maker unknown',9187:'Maker unknown'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def flip(n):
    n=n.strip()
    if ',' in n and not re.search(r'&|company|co\.|studio',n,re.I):
        a,b=n.split(',',1); n=b.strip()+' '+a.strip()
    return n
def datefix(x):
    x=x.strip()
    m=re.match(r'^(1\d{3})\s+(1\d{3}-\d{2}(-\d{2})?|1\d{3}\s*-\s*1\d{3}|1\d{3} \d\d \d\d.*)$',x)
    if m: x=m.group(1)
    x=re.sub(r'^(1\d{3})-(\d{2})$',lambda m:['January','February','March','April','May','June','July','August','September','October','November','December'][int(m.group(2))-1]+' '+m.group(1),x)
    x=re.sub(r'^(ca\.?|c|about)\s+','c. ',x)
    x=re.sub(r'(\d{4})\s*-\s*(\d{4})',r'\1–\2',x)
    x=re.sub(r'^(1\d{3}) 1\d{3}-1\d{3}$',r'\1',x)
    return x if x.startswith('c. ') else x[0].upper()+x[1:]
def ymid(x):
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',x)]
    return (min(ys)+max(ys))//2
def tfix(t):
    t=re.sub(r'<.*?>','',t).strip()
    t=re.sub(r'^(Lithograph|Fire Painting),?\s+','',t)
    t=re.sub(r', by Gertrude.*$','',t); t=t.replace('Platinum Portrait of ','')
    m=re.match(r'^"([^"]+)"\s*(.*)$',t)
    if m: t=m.group(1)+(', '+m.group(2).lower() if m.group(2) else '')
    t=t.replace('"','')
    return t[0].upper()+t[1:]
def medium(pd):
    tech=[];mat=[]
    for x in pd:
        m=re.match(r'^(.*?)\s*\((.*?)\)$',x)
        if not m: continue
        v,l=m.group(1).strip(),m.group(2)
        if 'color' in l or not v: continue
        (tech if 'technique' in l else mat).append(v)
    tech=list(dict.fromkeys(tech)); mat=list(dict.fromkeys(mat))
    if tech and mat and len(mat)==1 and mat[0] in('paper','canvas','wood','board','silk'):
        t=' and '.join([', '.join(tech[:-1]),tech[-1]] if len(tech)>1 else tech); return (t+' on '+mat[0]).capitalize()
    v=list(dict.fromkeys(tech+mat))[:4]
    return ', '.join(v).capitalize() if v else ''
def dims(pd):
    for x in pd:
        if re.match(r'^\s*(white |)frame',x): continue
        m=re.search(r'([\d.]+)\s*cm\s*x\s*([\d.]+)\s*cm(?:\s*x\s*([\d.]+)\s*cm)?',x)
        if m: return ' × '.join(str(round(float(g),1)).rstrip('0').rstrip('.') for g in m.groups() if g)+' cm'
    return None
PRI=['artist','maker','original artist','artist attribution','graphic artist','printer','publisher']
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    p=C[k]; r=RR[k]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']; assert dn['record_ID']==p['id']
    subj,mood,see,tags,score=A[k]
    t=tfix(dn['title']['content'])
    names=[(x['label'],x['content']) for x in ft.get('name',[])]
    rawn=' | '.join(f'{l}: {c}' for l,c in names)
    artist=None;attr=''
    for lab in PRI:
        for l,c in names:
            if l==lab and c.lower()!='unknown' and 'War Department' not in c: artist=c; attr=lab; break
        if artist: break
    if artist:
        artist=flip(artist); artist=SITE.get(artist.lower()) or low.get(artist.lower()) or artist
        if attr=='artist attribution': artist='Attributed to '+artist
    else: artist='Maker unknown'
    if k in OVER: artist=OVER[k]
    dates=[x['content'] for x in ft.get('date',[])]; dl=datefix(dates[0]); ym=ymid(dates[0]); assert ym<=1930,(k,dl)
    acc=(ft.get('identifier') or [{}])[0].get('content','')
    if key(t,artist) in have: t=f"{t}, {acc}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    pl=[x['content'] for x in ft.get('place',[])]
    reg=pl[0].split(':')[0].strip() if pl else 'United States'
    if k==7085: reg='Germany'
    AEF=(11796,374,10969,11294,10840,11155,11062,11756,10678,992,11457,11292,12138,12129,11840,842,11028,10741,11470,10700,11374,852)
    if k in AEF: reg='France'
    if reg in('World','South Pacific'): reg='United States'
    if artist=='Anonymous': artist='Maker unknown'
    mac='Americas' if reg=='United States' else 'Europe'
    pd=[x['content'] for x in ft.get('physicalDescription',[])]
    med=medium(pd)
    if med:
        toks=[x for x in re.split(r',\s*|;\s*',med) if x.lower() not in('colored','painted','hand-colored')]
        med=', '.join(dict.fromkeys(x.lower() for x in toks)).capitalize() if ' on ' not in med else med.replace(' and colored','')
    ty=' '.join(x['content'] for x in ft.get('objectType',[])).lower()
    mm=('Drawing' if k in(8059,8978,9187) else 'Print & Woodcut' if re.search(r'lithograph|engraving|print ;|^print',ty) or k in(11929,11943,7085) else 'Photograph & Film' if re.search(r'platinum|photograph|gum|albumen',ty) or 'Käsebier' in artist
        else 'Painting' if re.search(r'painting|oil',ty+med.lower()) and 'sketch' not in ty else 'Drawing' if re.search(r'sketch|drawing',ty) or k in(8059,8978,9187) else 'Cyanotype & Textile' if re.search(r'quilt|sampler|flag|cover|embroider|banner|silk',ty+' '+t.lower()) else 'Craft & Object')
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('guid')
    img=p['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'National Museum of American History, Smithsonian Institution, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' national museum of american history smithsonian')[:400],'isSeed':True,'audit':'verified','grow':'nmah',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(pd)
    if dm: rec['dimensions']=dm
    if med=='Paper' and 'Käsebier' in artist and k not in OVER: med=rec['medium']='Photograph on paper'
    if k==8059: med=rec['medium']='Pencil on paper'
    if not med: rec['mediumBlank']=True
    note=(f"NMAH round, 5 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the National Museum of American History's own record ({acc}) via the Smithsonian Open Access API; image marked CC0. Holder's title: {dn['title']['content']}. Holder's names: {rawn or 'none given'}. Holder's date: {' | '.join(dates)}.")
    if k in OVER: note+=" The holder lists Gertrude Käsebier as maker because the drawing came with her photographs; the drawing is by a Lakota man of Buffalo Bill's Wild West, named in the holder's title where it names him."
    if 'Käsebier' in artist or k in(8059,8978,9187): note+=" Gertrude Käsebier died in 1934; the work is dated before 1931 and the free tier rests on the Smithsonian's CC0 release and the date: take down at once if a rights holder asks."
    if re.search(r'–|-|after|c\. ',dl): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    if k in AEF:
        note+=" Made for the War Department in 1918-19, as the holder's record of the War Department's part shows; US government work, so public domain whatever the artist's death date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site."
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:45],artist[:24],dl,ym,reg,mm,med[:40],rec.get('dimensions')))
    desc.append({'id':vid,'d':see})
    srcs[vid]='\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('notes',[]))+'\n'+'\n'.join(f"{l}: {c}" for l,c in names)+'\n'+'\n'.join(pd)+'\nDate: '+' | '.join(dates)+'\nTitle: '+dn['title']['content']+'\nPlace: '+'; '.join(pl)+'\n'+'\n'.join(x['content'] for x in ft.get('creditLine',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/nmah.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    print('APPLIED')
