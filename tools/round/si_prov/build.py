# Smithsonian (Freer and African Art) provenance re-pull, 30 Nov 2026. Reads /home/claude/r86.
import json,re,sys,os
from PIL import Image
RD='/home/claude/r86'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
o=json.load(open(f'{RD}/order.json')); C={p['id']:p for p in json.load(open(f'{RD}/cand.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
E='East & Inner Asia'; S_='Near East & South Asia'; A_='Africa, Oceania & Indigenous Americas'
def region(p):
    t=p['place']+' '+p['geo']
    for rx,r,m in [(r'Sierra Leone','Sierra Leone',A_),(r'Ethiopia','Ethiopia',A_),(r'Mali|Niger Delta','Mali',A_),(r'Ghana','Ghana (Akan)',A_),(r'Congo','Democratic Republic of the Congo (Luba)',A_),
                   (r'Japan','Japan',E),(r'Indonesia|Borobudur','Indonesia (Java)',E),(r'Uzbek','Uzbekistan (Timurid)',S_),(r'Iran','Iran',S_),(r'Orissa|India','India (Odisha)',S_),(r'Nepal','Nepal',S_),(r'China|Steppe','China',E)]:
        if re.search(rx,t): return r,m
    return 'China',E
def yr(t):
    t=re.sub(r'<.*?>','',t); bce='BCE' in t or 'B.C' in t
    if re.search(r'BCE\s*-\s*\d+ CE',t): return 0
    m=re.search(r'(\d{3,4})\s*-\s*(\d{2,4})',t)
    if m: a,b=int(m.group(1)),int(m.group(2)); 
    if m: return -((a+b)//2) if bce else (a+b)//2
    m=re.search(r'(\d+)(?:st|nd|rd|th)(?:[-–/ ]+(?:or |early |late |to )?(\d+)(?:st|nd|rd|th))? century',t)
    if m:
        a=int(m.group(1)); b=int(m.group(2) or a); y=(a-1)*100+((b-a+1)*100)//2
        l=t.lower()
        if 'late' in l.split('century')[0][-12:]: y+=30
        if 'early' in l.split('century')[0][-14:] or 'first half' in l: y-=25
        return -y if bce else y
    m=re.search(r'(\d{3,4})',t); return -int(m.group(1)) if bce else int(m.group(1))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for k in sorted(A):
    p=C[o[k]]; subj,mood,see,tags,score=A[k]
    t=re.sub(r'<.*?>','',p['title']).strip(); t=t[0].upper()+t[1:]
    mk=[x for x in p['maker'].split(' | ') if x and not re.search(r'artist$|Style|Orthodox|Unknown',x)]
    artist=re.sub(r'\s*\(.*','',mk[0]) if mk and p['unit']=='NMAA' and re.search(r'Kaikei',mk[0]) else 'Maker unknown'
    acc=p['acc'] or p['link'].rstrip('/').rsplit('/',1)[1]
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    dl=re.sub(r'<.*?>','',p['date'].split(' | ')[0]).replace('ca. ','c. '); dl=re.sub(r'(\d)-(\d)',r'\1–\2',dl); dl=re.sub(r'(\w)-(\w)',r'\1–\2',dl); dl=dl.replace(' C. E.',''); dl=dl if dl.startswith('c. ') else dl[0].upper()+dl[1:]
    ym=yr(p['date'].split(' | ')[0]); assert ym<=1930,(k,dl)
    reg,mac=region(p); afr=p['unit']=='NMAfA'
    n0+=1; vid=f'VAULT-{n0}'
    mus='National Museum of African Art, Washington' if afr else 'National Museum of Asian Art (Freer Gallery of Art), Washington'
    paint=k==30
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color' if paint else '3D Totem & Silhouette','craftSpec':'',
      'region':reg,'medium':re.sub(r'<.*?>','',p['medium'].split(' | ')[0]).strip(),'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':'Painting' if paint else 'Sculpture & Metalwork',
      'imageUrl':p['img']+'&max=960','highResUrl':p['img'],'sourceUrl':p['link'],'museum':mus,'note':'','noteSource':p['link'],'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' smithsonian')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    m=re.search(r'([\d.]+(?: x [\d.]+)*) cm',p['dims'])
    if m: rec['dimensions']=m.group(1).replace(' x ',' × ')+' cm'
    if not rec['medium']: rec['mediumBlank']=True
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including colonial-era seizures and antiquities without early paperwork; "
          f"returned, seized or criminal-case objects stay out). Title, date, medium and size from the Smithsonian's own record ({acc}, {mus}) via the Smithsonian Open Access API; image marked CC0. "
          f"Holder's maker and culture line: {p['maker'] or 'none'}. Holder's provenance: {re.sub(r'\\s+',' ',p['prov'])[:800] or 'none given'}.")
    if ym!=int(re.findall(r'\d+',dl)[0]) : note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    if k==836: rec['note']='The head comes from the South Cave of the northern Xiangtangshan cave temples in Hebei province. Charles Lang Freer bought it from Yamanaka & Company in New York in 1913.'
    if k==860: rec['note']='The head comes from Borobudur in Java. It was with the Amsterdam dealer Aaron Vecht by 1939 and was bought in 1946 by Eduard von der Heydt; the United States government seized his property under the Trading with the Enemy Act in 1951, and the head came to the Smithsonian in 1964.'
    if rec['note']: rec['labelOnly']=False
    im=Image.open(f"{RD}/th/{o[k]}.jpg").convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist,dl,ym,reg)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/siprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
