import json,re,sys,os,subprocess
sys.path.insert(0,'/home/claude/r65'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
M=json.load(open('meta.json')); B=json.load(open('boxes.json')); B['22712']=[0.085,0.06,0.905,0.935]; B['330']=[0.1075,0.1413,0.8888,0.815]
MAP={'Sir Lawrence Alma-Tadema':'Lawrence Alma-Tadema','Claude Gellée, called Claude Lorrain':'Claude Lorrain','Henri Rousseau, called Le Douanier Rousseau':'Henri Rousseau','Pierre-Auguste Renoir':'Auguste Renoir','Benvenuto Tisi, called il Garofalo':'Garofalo','Henry Fuseli':'Henry Fuseli (Johann Heinrich Füssli)','Unknown':'Maker unknown'}
REG={'American':'United States','French':'France','Italian':'Italy','Dutch':'Netherlands','Netherlandish':'Netherlands','Flemish':'Flanders','German':'Germany','Spanish':'Spain','British':'England','Russian':'Russia','Swiss':'Switzerland','Austrian':'Austria','Indian':'India','Chinese':'China',
 'Lampung':'Indonesia (Sumatra, Lampung)','Sumba':'Indonesia (Sumba)','Iban':'Borneo (Iban)','Galumpang Toraja':'Indonesia (Sulawesi, Toraja)','Minangkabau':'Indonesia (Sumatra, Minangkabau)','Palembang':'Indonesia (Sumatra, Palembang)','Palembang or Komering':'Indonesia (Sumatra, Palembang)','Java':'Indonesia (Java)','Tai Yai':'Southeast Asia (Tai Yai)','possibly Lampung':'Indonesia (Sumatra)'}
RX={8888:'Morocco',26347:'French Polynesia (Tahiti)',9448:'France',43994:'Germany (Murnau)',45338:'Russia',48979:'France',8569:'England',20:'United States',127182:'United States',332549:'United States',333812:'United States',323997:'Netherlands',52916:'France',169132:'France'}
YR={'19th century':1850,'late 19th–early 20th century':1900,'18th century':1750,'probably late 19th century':1890,'ca. 1800 or earlier':1800,'late 18th–19th century':1800,'early 18th century':1710,'late 18th century':1790,'late 17th century':1690}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for k,(subj,mood,see,tags,score) in A.items():
    m=M[str(k)]; md=m['md']; g=lambda x:(md.get(x) or [''])[0].strip()
    assert g('Copyright Statement').lower()=='public domain',k
    cr=g('Creator(s)') or ('Artist: '+m['label'].split(',')[0] if k==323997 else 'Maker: Unknown')
    cm=re.match(r'^(?:Artist|Maker|Carver)[^:]*:\s*(.*?)(?:\s*\((.*)\))?$',cr); a0=cm.group(1).strip(); par=cm.group(2) or ''
    assert not re.search(r'(?i)attributed|after|follower|workshop|circle|school|possibly',cr),(k,cr)
    ys=re.findall(r'(\d{4})',par); dy=int(ys[-1]) if len(ys)>=2 else 0
    artist=MAP.get(a0,a0); t0=g('Title'); t=t0
    dl=g('Date'); dl=re.sub(r'^ca\.',' c.',dl).strip(); dl=re.sub(r'(\d)-(\d)',r'\1–\2',dl)
    yy=[int(x) for x in re.findall(r'\b(1[0-9]{3})\b',dl)]; y0=yy[0] if yy else YR[dl]; assert max(yy or [y0])<=1930,(k,dl)
    if key(t,artist) in have and yy: t=f'{t}, {y0}'
    if key(t,artist) in have: t=f"{t0}, {g('Object Number')}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=g('Medium'); cul=g('Culture'); cl=g('Classification')
    dm=re.search(r'\(?([\d.]+) × ([\d.]+)(?: × [\d.]+)? cm',g('Dimensions')); dim=f'{dm.group(1)} × {dm.group(2)} cm' if dm else ''
    reg=RX.get(k) or REG.get(cul.split(',')[0].strip()) or REG.get(cul); assert reg,(k,cul)
    mr='East & Inner Asia' if re.search('Indonesia|Borneo|Southeast Asia|China',reg) else 'Near East & South Asia' if reg=='India' else 'Americas' if reg=='United States' else 'Europe'
    if k==8888: mr='Near East & South Asia'
    mm='Diagram, Cyanotype & Textile' if cl in ('Textiles','Apparel/Costume') or k==47586 else 'Painting' if k==14963 else 'Scroll & Paper' if 'watercolor on' in med.lower() or 'paper' in med.lower() and 'canvas' not in med.lower() else 'Painting'
    svc=m['svc']; box=B.get(str(k)); W_,H_=m['w'],m['h']
    if box:
        x0,y0b,x1,y1=box; regn=f'pct:{x0*100:.2f},{y0b*100:.2f},{(x1-x0)*100:.2f},{(y1-y0b)*100:.2f}'; ar=round(((x1-x0)*W_)/((y1-y0b)*H_),3)
    else: regn='full'; ar=round(W_/H_,3)
    img=f'{svc}/{regn}/1200,/0/default.jpg'; big=f'{svc}/{regn}/full/0/default.jpg'
    n+=1; vid=f'VAULT-{n}'; url=f'https://artgallery.yale.edu/collections/objects/{k}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':url,'museum':'Yale University Art Gallery, New Haven','note':'','noteSource':url,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' yale university art gallery')[:400],'isSeed':True,'audit':'verified','grow':'yuag',
      'rights':'Public domain (Yale University Art Gallery). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,'imageUrl':img,'highResUrl':big}
    if dim: rec['dimensions']=dim
    if box: rec['crop']=box; rec['rawImageUrl']=f'{svc}/full/1200,/0/default.jpg'; rec['rawHighResUrl']=f'{svc}/full/full/0/default.jpg'
    on=g('Object Number')
    note=f"Yale University Art Gallery round, 29 Nov 2026. Title, maker, date, medium and size from the Gallery's record ({on}), whose copyright statement reads Public domain; the Gallery's Using Images page says images of works believed to be in the public domain may be used by anyone without application, authorization or fees under Yale's Open-Access Policy."
    if artist!=a0: note+=f" Maker as the Gallery gives it: {a0}."
    if artist=='Maker unknown' and cul: note+=f" The Gallery gives the culture as {cul}."
    if k==323997: note+=" The record's maker field is empty; the maker is from the label of the Gallery's image manifest."
    if t!=t0: note+=f" Holder's title as given: {t0} (the year or the Gallery's object number is added because another work here shares the title)."
    if not yy: note+=f" The Gallery dates it only as {dl}; the year used for the timeline ({y0}) is a rough placing."
    if on.startswith('ILE'): note+=" The object number marks a loan to the Gallery, not an accession."
    if box: note+=" Cropped to the work by a IIIF region: the backdrop or frame in the Gallery's photograph is trimmed off; the uncropped addresses are kept."
    if dy>1930: note+=f" The maker died in {dy}; the free tier rests on the Gallery's public-domain statement and the work's date. Take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:40],artist[:22],dl,y0,mm[:6],reg[:14],dim,dy if dy>1930 else '')); desc.append({'id':vid,'d':see})
    if APPLY:
        p=f'/home/claude/vis/img/{vid}.jpg'
        if box: subprocess.run(['curl','-s','-m','90','-o',p,f'{svc}/{regn}/500,/0/default.jpg'])
        else:
            im=Image.open(f'l/{k}.jpg').convert('RGB'); im.thumbnail((500,500)); im.save(p,quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/yuag.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
