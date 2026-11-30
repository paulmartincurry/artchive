# Minneapolis provenance re-pull, 30 Nov 2026. Reads /home/claude/r84 (cand.json from the 28 Nov pool, final.json, m800/).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r84'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/final.json')); C={str(v['id']):v for v in json.load(open(f'{RD}/cand.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'artsmia' in w.get('sourceUrl','')}
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
REG={'Nigeria':A_,'Democratic Republic of the Congo':A_,'Somalia':A_,'Papua New Guinea':A_,'Ghana':A_,'Ethiopia':A_,'Guinea':A_,'Mali':A_,'Egypt':A_,"Côte d'Ivoire":A_,
     'Tibet':E,'China':E,'Japan':E,'Cambodia':E,'Myanmar (Burma)':E,'Vietnam':E,'India':S_,'Iran':S_,'Iran, Uzbekistan':S_,'Mexico':M_,'Honduras':M_,
     'France':U,'England':U,'Spain':U,'Greece':U,'Italy':U,'Germany':U,'Greece, Italy':U,'Flanders, Germany, India':U,None:U}
RNAME={'Myanmar (Burma)':'Myanmar','Iran, Uzbekistan':'Iran or Uzbekistan','Greece, Italy':'Roman Empire','Flanders, Germany, India':'Flanders or Germany, with Indian work',None:'Roman Empire','Nigeria':'Nigeria','Democratic Republic of the Congo':'Democratic Republic of the Congo'}
def region(v):
    c=v['country']; r=RNAME.get(c,c); cu=v.get('culture')
    if cu and cu not in ('None',) and not cu.startswith('Ancient') and c not in (None,): r=f'{r} ({cu})' if cu not in r else r
    if cu=='Ancient Yoruba': r='Nigeria (Yoruba, ancient Ife)'
    if v['id']==1801: r='Roman Empire'
    return r,REG[c]
def maker(v):
    a=v['artist'] or ''
    if re.search(r'artist$|^(Unidentified|Tibet|China|Japan|Egypt|Greece|Spain|Germany|Vietnam|Ethiopia|India|Persia|Khmer|Myanmar|England|Roman|Papua|Copy of|Goldsmith)',a): return 'Maker unknown'
    a=re.sub(r'^Designer:\s*(.*)',r'\1 (designer)',a)
    return a
def year(dd):
    dd=dd or ''
    m=re.fullmatch(r'(\d+)[–-](\d+)',dd.strip())
    if m: return (int(m.group(1))+int(m.group(2)))//2
    m=re.search(r'(\d+) BCE\s*[–-]\s*(\d+) CE',dd)
    if m: return (int(m.group(2))-int(m.group(1)))//2
    m=re.search(r'(\d{3,4})\s*[–-]\s*(\d{3,4})',dd)
    if m:
        y=(int(m.group(1))+int(m.group(2)))//2; return -y if 'BCE' in dd and 'CE' not in dd.replace('BCE','') else y
    m=re.search(r'(\d+)(?:st|nd|rd|th)?\s*[–-]\s*(?:early |late |mid )?(\d+)(?:st|nd|rd|th) century( BCE)?',dd)
    if m:
        y=(int(m.group(1))+int(m.group(2)))*50-100+0; y=(int(m.group(1))-1)*100+ (int(m.group(2))-int(m.group(1))+1)*50
        return -y if m.group(3) else y
    m=re.search(r'(\d+)(?:st|nd|rd|th) century( BCE)?',dd)
    if m:
        y=(int(m.group(1))-1)*100+50; l=dd.lower()
        if 'first half' in l: y-=25
        elif 'second half' in l: y+=25
        elif 'early' in l: y-=35
        elif 'late' in l: y+=35
        elif 'mid' in l: pass
        return -y if m.group(2) else y
    m=re.search(r'(\d{3,4})',dd); y=int(m.group(1)); return -y if 'BCE' in dd else y
def clean_date(dd):
    dd=(dd or '').replace('ca.','c.').replace('about','c.'); dd=re.sub(r'(\d)-(\d)',r'\1–\2',dd); dd=re.sub(r'(st|nd|rd|th)-(\d)',r'\1–\2',dd); dd=re.sub(r'(century)-',r'\1–',dd); dd=re.sub(r'\s+-\s*|\s*-\s+','–',dd); dd=re.sub(r'^c\.(\d)',r'c. \1',dd)
    return dd if dd.startswith('c.') else dd[0].upper()+dd[1:]
def dims(v):
    t=v.get('dimension') or ''; m=re.search(r'\(([\d.]+ ?[×x] ?[\d.]+(?: ?[×x] ?[\d.]+)? ?cm)\.?\)',t)
    return re.sub(r'\s*[×x]\s*',' × ',m.group(1)).replace('cm',' cm').replace('  ',' ') if m else None
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def macro(cl): return 'Painting' if 'Painting' in cl else 'Diagram, Cyanotype & Textile' if 'Textile' in cl else 'Sculpture & Metalwork'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in ids:
    v=C[i]; subj,mood,see,tags,score=A[i]; assert i not in srcs,i
    t=re.sub(r'\s+',' ',v['title']).strip(); artist=maker(v)
    if key(t,artist) in have: t=f"{t}, {v['accession_number']}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    dl=clean_date(v['dated']); ym=year(v['dated']); assert ym<=1930,(i,dl)
    reg,mac=region(v); mm=macro(v['classification'] or '')
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://collections.artsmia.org/art/{i}'
    med=re.sub(r'<.*?>','',v['medium'] or '').replace('\r\n','; ').replace('\n','; ').strip(); med=med[0].upper()+med[1:] if med else ''
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'3D Totem & Silhouette' if mm.startswith('Sculpture') else 'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':f'https://1.api.artsmia.org/800/{i}.jpg','highResUrl':f'https://1.api.artsmia.org/full/{i}.jpg','sourceUrl':url,'museum':'Minneapolis Institute of Art','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including colonial-era seizures and antiquities without early paperwork; "
          f"returned, seized or criminal-case objects stay out). Left out of the 28 Nov Minneapolis round by the older rules ({', '.join(v['flag'])}). Title, date, medium and size from the Minneapolis Institute of Art's own record "
          f"({v['accession_number']}; {v.get('creditline') or ''}); the museum marks the image Public Domain. Holder's maker line: {v['artist']}. Holder's culture: {v.get('culture') or 'not given'}. "
          f"The museum's public record gives no provenance chain; its credit line and text were read for the dealers and cases the policy keeps out, and none appear.")
    if v.get('room') and v['room'].startswith('G'): note+=f" On view ({v['room']})."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    im=Image.open(f'{RD}/m800/{i}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],artist[:20],dl,ym,reg)); desc.append({'id':vid,'d':see})
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/miaprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
