import json,re,sys,html,os,shutil
exec(open('/home/claude/r116/ann2.py').read())
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
fin=json.load(open('fin.json')); p=json.load(open('pool.json')); H=json.load(open('host.json'))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
NAME={'Sesshu Toyo':'Sesshū Tōyō','Ike no Taiga':'Ike Taiga','Kano Sansetsu':'Kano Sansetsu','the Mewar school':'Mewar school','the Jaipur school':'Jaipur school','the Kangra school':'Kangra school','the Murshidabad school':'Murshidabad school','the Igarashi school':'Igarashi school','Kano Tanyu':"Kanō Tan'yū",'Sakai Hoitsu':'Sakai Hōitsu','Maruyama Okyo':'Maruyama Ōkyo','Kano Motonobu':'Kanō Motonobu','Tawaraya Sotatsu':'Tawaraya Sōtatsu','Momota Ryuei':'Momota Ryūei','the Bundi school':'Bundi school','the Bikaner school':'Bikaner school','the Sikh school':'Sikh school'}
def maker(x):
    m=html.unescape(x.get('cobas-34-s') or '').strip()
    if not m or m=='Artist unknown': return 'Maker unknown'
    if m.startswith('Seal of'): return "Maker unknown (I'nen seal)"
    if m.startswith('Okinawa'): return 'Maker unknown'
    if m.startswith('Painting by Tawaraya'): return 'Tawaraya Sōtatsu and Hon\'ami Kōetsu'
    att=m.startswith('Attributed to'); m=re.sub(r'^(By|Attributed to)\s+','',m); m=re.sub(r'\s*\(.*$','',m).strip()
    m=NAME.get(m,m)
    return ('Attributed to '+m) if att else m
def date(x):
    t=html.unescape(x.get('cobas-37-s') or '').strip()
    t=re.sub(r'^(\d{4}) \(Meiji \d+\)$',r'Meiji era, \1',t)
    t=t.replace('Edo  Prophase・17th','Edo period, early 17th century').replace('Edo  Initial・17th','Edo period, early 17th century').replace('Edo  Mid-term・17th','Edo period, 17th century')
    t=re.sub(r'^(Edo|Momoyama|Nanbokuchō)\s*・(\d+)th$',r'\1 period, \2th century',t)
    if t in('Edo','Momoyama','Meiji'): t=t+' period' if t!='Meiji' else 'Meiji era'
    t=re.sub(r'^Edo period (\d)',r'Edo period, \1',t); t=t.replace('Qing dynasty (China) Dated 1712','Qing dynasty, dated 1712').replace('Azuchi-Momoyama to Edo period 16th','Azuchi-Momoyama to Edo period, 16th').replace('Nambokuchō-Muromachi period 14th','Nanbokuchō–Muromachi period, 14th')
    t=t.replace('century-','century–'); t=re.sub(r'(\d+)th century–(\d+)th century',r'\1th–\2th century',t)
    t=re.sub(r'(\d)-(\d)',r'\1–\2',t); t=re.sub(r'(th|st|nd|rd)-(\d)',r'\1–\2',t)
    return t
PER={'Taish':1918,'Joseon':1700,'Edo':1730,'Momoyama':1590,'Meiji':1890,'Muromachi':1480,'Nanbokuch':1360,'Kamakura':1280}
def year(t):
    m=re.search(r'(\d{4})',t)
    if m: return int(m.group(1))
    m=re.search(r'(\d+)(?:th|st|nd|rd)?\s*[–-]\s*(\d+)(?:th|st|nd|rd) century',t)
    if m: return int(m.group(1))*100
    m=re.search(r'(early |mid-|late )?(\d+)(?:th|st|nd|rd) century',t,re.I)
    if m:
        y=(int(m.group(2))-1)*100+50; e=(m.group(1) or '').lower()
        return y-30 if e.startswith('early') else y+30 if e.startswith('late') else y
    if 'First half of 18th' in t: return 1725
    if 'Second half of the 18th' in t: return 1775
    for k,v in PER.items():
        if k in t: return v
def dims(x):
    t=(x.get('cobas-39-s') or x.get('cobas-13-s') or '')
    each='各' in t or 'each' in t.lower()
    m=re.search(r'([\d.]+)\s*(?:cm)?\s*[×xX]\s*([\d.]+)',t.replace('．','.').replace(' x ','×'))
    if not m:
        m=re.search(r'(?:縦|H(?:eight)?)\s*([\d.]+)\s*(?:cm)?[\s,:;　]*(?:横|W(?:idth)?)\s*([\d.]+)',t)
    if not m: return None
    f=lambda v:('%g'%float(v))
    return f'{f(m.group(1))} × {f(m.group(2))} cm'+(' (each)' if each else '')
MUS={'tnm':'Tokyo National Museum','nar':'Nara National Museum','kyu':'Kyushu National Museum','京都国':'Kyoto National Museum','九州国':'Kyushu National Museum'}
def region(k,x,v):
    dt=html.unescape(x.get('cobas-37-s') or '')+' '+(v['en'] or '')
    if re.search(r'Ming|Qing|Yuan|Liao|Song|Tang dynasty',dt): return 'China'
    if 'Joseon' in dt: return 'Korea'
    if re.search(r'Mewar|Jaipur|Bikaner|Kangra|Murshidabad|Pichhwai|Ramayana|Krishna|Vishnu|Lakshmi|Rana Hammir|Nayaka|Ladies Enjoying',dt+' '+(x.get('cobas-34-s') or '')): return 'India'
    if 'Tapis' in dt: return 'Indonesia (Sumatra, Lampung)'
    if re.search(r'Ryu?ky',dt): return 'Japan (Ryukyu)'
    return 'Japan'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
os.makedirs('/home/claude/artchive/images/colbase',exist_ok=True)
for k in sorted(A):
    K=fin[k]; v=p[K]; x=v['x']; subj,mood,see,tags=A[k]; artist=maker(x)
    t=re.sub(r'<[^>]+>','',html.unescape(html.unescape(v['en'] or ''))).strip(); t=re.sub(r'\s+',' ',t).replace('（','(').replace('）',')')
    ref=x.get('cobas-2-s') or K
    if key(t,artist) in have: t=f'{t}: {ref}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    dl=date(x)
    for a_,b_ in [('––','–'),('Southern Song dynasty (China) 13th century','Southern Song dynasty, 13th century'),('Kamakura ・12th～13th','Kamakura period, 12th–13th century'),('Edo ・18th～19th','Edo period, 18th–19th century'),('  ',' ')]: dl=dl.replace(a_,b_)
    if dl=='Taishō': dl='Taishō era (1912–1926)'
    yr={'First half of the 17th century':1625,'First half of 18th century':1725,'Start of the 18th century':1710,'End of the 18th century':1790,'End of the 18th century–start of the 19th century':1800,'First half of the 19th century':1825,'Kamakura period, 12th–13th century':1200,'Edo period, 18th–19th century':1800}.get(dl) or year(dl); assert yr,(k,dl)
    t=t.replace('Clematic,','Clematis,')
    if 'Azuchi-Momoyama period, 16th' in dl: yr=1590
    med=re.sub(r'[\[\]]','',html.unescape(x.get('cobas-38-s') or '')).strip()
    if med in('None',''): med=''
    tp=v['t']
    kind='Painting' if tp=='paint' else 'Diagram, Cyanotype & Textile' if tp=='daw' else 'Sculpture & Metalwork'
    gf='3D Totem & Silhouette' if kind.startswith('Sculpt') else 'Line & Cut' if k in INK else 'Full-Bleed Color'
    reg=region(k,x,v); mac='Near East & South Asia' if reg=='India' else 'East & Inner Asia'
    mus=next(vv for kk,vv in MUS.items() if v['prov'].startswith(kk)); url=v['url']
    n+=1; vid=f'VAULT-{n}'; h=H[K]; fn=f'images/colbase/{K[6:]}.jpg'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':yr,'eraBucket':era(yr),'graphicForm':gf,'craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':kind,
      'sourceUrl':url,'museum':mus,'note':'','noteSource':url,'noteRev':4,'iconicScore':SCORE.get(k,225),'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' '+mus.lower()+' '+reg.lower())[:400],'isSeed':True,'audit':'verified','grow':'colbase2',
      'rights':'Free to use with credit (ColBase, National Institutes for Cultural Heritage, Japan).','rightsTier':'free','photoCredit':'ColBase (https://colbase.nich.go.jp/)','labelOnly':True,'seeText':see,'ar':round(h['out'][0]/h['out'][1],3),'imageUrl':fn,'highResUrl':fn}
    if not med: rec['mediumBlank']=True
    dm=dims(x) if tp=='paint' else None
    if dm: rec['dimensions']=dm
    note=f"ColBase round two, 5 Dec 2026. Title, maker, date, medium and size from the holder's record on ColBase ({ref}), read through Japan Search's API; ColBase's terms allow free use, commercial use included, with the source cited. Holder's titles: {v['title']} / {t}. The image is a 1,600 px copy of the file in ColBase's own download, hosted here because ColBase's image addresses are signed and expire; the full file is on the source page."
    if not med: note+=" The holder's English record gives no medium."
    if artist!=re.sub(r'^(By|Attributed to)\s+','',html.unescape(x.get('cobas-34-s') or '')).strip() and (x.get('cobas-34-s') or ''): note+=f" Holder's maker line: {html.unescape(x.get('cobas-34-s') or '')}."
    if k in FLAG: note+=" The maker died after 1930; the free tier rests on ColBase's terms alone. Take down at once if a rights holder asks."
    if re.search(r'各|each|Each',(x.get('cobas-13-s') or '')+(x.get('cobas-39-s') or '')) or 'Part of' in t: note+=" The work has more than one part; the image shows one."
    if k in CROP: rec['crop']=CROP[k]; rec['rawImageUrl']=v['thumb'].replace('slideshow_s','slideshow_l'); note+=" Cropped to the work (mount, album border or backdrop left off); the box is in crop."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:44],artist[:26],dl[:34],yr,med[:30],dm,mus[:6])); desc.append({'id':vid,'d':see})
    if APPLY:
        shutil.copy(f'out/{K[6:]}.jpg','/home/claude/artchive/'+fn)
        im=Image.open(f'out/{K[6:]}.jpg'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/colbase2.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); json.dump([list(x) for x in added],open('added.json','w')); print('APPLIED')
