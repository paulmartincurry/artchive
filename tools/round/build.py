import json,re,sys,shutil,os,urllib.request
sys.path.insert(0,'.'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
keep=json.load(open('keep.json')); c=json.load(open('cand.json')); H=json.load(open('host.json')); FO=json.load(open('fullok.json'))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
NAME={'Yūhi 熊斐':'Yūhi','Charles M. Russell':'Charles Marion Russell','Maurice B. Prendergast':'Maurice Prendergast','James Abbott McNeill Whistler':'James McNeill Whistler','Vassily Kandinsky':'Wassily Kandinsky','Master of the Legend of Saint Lucy':'Master of the Saint Lucy Legend','Henry Moret':'Henri Moret','Giovanni Battista Cima da Conegliano':'Cima da Conegliano','Malwa School':'Maker unknown','Old Bull':'Old Bull','Louis Henri Sullivan':'Louis Sullivan','Louis Comfort Tiffany':'Louis Comfort Tiffany (Tiffany Studios)','Possibly Master of the Madonna Grog':'Possibly the Master of the Madonna Grog','Attributed to Jean Poyer and his workshop':'Attributed to Jean Poyer and workshop'}
def maker(v):
    a0=re.sub(r';.*','',v['artist'] or '').strip(); a0=re.sub(r'^(Painter|Designer|Manuscript illuminator):\s*','',a0)
    if a0==(v['country'] or '') or re.match(r'^(China|Japan|India|Persia|Iraq|Egypt|Africa|Solomon Islands|France|Tibet)\b',a0): return 'Maker unknown'
    return NAME.get(a0,a0)
def year(dd):
    dd=dd or ''
    m=re.search(r'(\d+)(?:st|nd|rd|th)\s*[–-]\s*(?:early |late |mid )?(\d+)(?:st|nd|rd|th) century',dd)
    if m: return int(m.group(1))*100
    m=re.search(r'(\d+)(?:st|nd|rd|th) century( BCE)?',dd)
    if m:
        y=(int(m.group(1))-1)*100+50; l=dd.lower()
        if 'first half' in l: y-=25
        elif 'second half' in l: y+=25
        elif 'early' in l: y-=35
        elif 'late' in l: y+=35
        return -y if m.group(2) else y
    m=re.search(r'(\d{3,4})',dd)
    if m: y=int(m.group(1)); return -y if 'BCE' in dd else y
def clean_date(dd):
    dd=(dd or '').replace('ca.','c.').replace('about','c.'); dd=re.sub(r'(\d)-(\d)',r'\1–\2',dd); dd=re.sub(r'(st|nd|rd|th)-(\d)',r'\1–\2',dd); dd=re.sub(r'\s*\(altered 1920\)',', altered 1920',dd)
    return (dd if dd.startswith('c.') else dd[0].upper()+dd[1:]) if dd else dd
def dims(v):
    t=v.get('dimension') or ''; m=re.search(r'\(([\d.]+ [×x] [\d.]+(?: [×x] [\d.]+)? cm)\)',t)
    return m.group(1).replace(' x ',' × ') if m else None
REG={'Japan':('Japan','East & Inner Asia'),'China':('China','East & Inner Asia'),'India':('India','Near East & South Asia'),'Iran':('Iran','Near East & South Asia'),'Iraq':('Iraq','Near East & South Asia'),'Egypt':('Egypt','Africa, Oceania & Indigenous Americas'),'Solomon Islands':('Solomon Islands','Africa, Oceania & Indigenous Americas'),'Tanzania':('Tanzania','Africa, Oceania & Indigenous Americas'),'Peru':('Peru','Africa, Oceania & Indigenous Americas'),'United States':('United States','Americas'),'France, United States':('France','Americas'),'Spain, United States':('Spain','Americas'),'Netherlands':('Netherlands','Europe'),'France':('France','Europe'),'Austria':('Austria','Europe'),'Germany':('Germany','Europe'),'Italy':('Italy','Europe'),'England':('England','Europe'),'Spain':('Spain','Europe')}
ROVR={95:('North Africa','Africa, Oceania & Indigenous Americas'),112:('United States (Lakota)','Africa, Oceania & Indigenous Americas'),132:('United States (Acoma Pueblo)','Africa, Oceania & Indigenous Americas'),138:('Switzerland','Europe'),139:('England (London)','Europe'),141:('French Polynesia (Tahiti)','Europe'),167:('Morocco (Tangier)','Europe'),110:('Egypt','Americas'),104:('Italy','Americas')}
TITLE={53:'Bodhidharma',75:'Ibaraki: left of a pair',83:'Ibaraki: right of a pair',12:'Ox and Herdboy',57:'Cao Guojiu and Lan Caihe (Daoist Immortals)',31:'Liu Haichan (Daoist Immortals)',40:'Vasudeva Carries the Infant Krishna across the Yamuna River',49:'Krishna Kills the Crane Demon (Bhagavata Purana)',85:'Tile Painting of Bahram Gur and Fitna',160:'Lamentation with Saint John the Baptist and Saint Catherine of Alexandria',158:'Portrait of a Cardinal',150:'Christ and the Woman Taken in Adultery',6:'Imperial Curtain Hanging',95:"Page from a Qur'an",8:"Manchu Woman's Semiformal Court Vest",27:'Queen Trisala on Her Couch',14:'Table Cover',88:'Deep Dish',124:'Ornamental Relief',122:'Section of a Frieze',147:'Covered Bowl in the Form of a Melon',132:'Vessel',99:'Kapkap',100:'Broad Collar',101:'Hair Comb',156:'Miniature from a Book of Hours with Virgin and Christ Child'}
def title(n,v):
    if n in TITLE: return TITLE[n]
    t=re.sub(r'\s+',' ',v['title']).strip(); m=re.search(r'\[(.*?)\]',t); t=re.sub(r'\s*\[.*?\]','',t).strip()
    return t
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
FLAG={'Henri Matisse','André Derain','Maxfield Parrish','Piet Mondrian','Wassily Kandinsky','Ernst Ludwig Kirchner','Ueda Tekkō','Eanger Irving Couse','Philip Little','Edwin M. Dawes','Richard E. Miller','Old Bull'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); n=n0; added=[]; desc=[]
os.makedirs('/home/claude/artchive/images/mia',exist_ok=True)
for k in sorted(A):
    i=keep[k]; v=c[i]; h=H[i]; mood,subj,tags,see=A[k]; artist=maker(v); t=title(k,v)
    kk=key(t,artist)
    if kk in have: t=t+': '+ (re.search(r'\[(.*?)\]',v['title']).group(1) if '[' in v['title'] else v['accession_number']); kk=key(t,artist)
    assert kk not in have,(k,t,artist); have.add(kk)
    dl=clean_date(v['dated']); yr=year(v['dated']); assert yr is not None,(k,v['dated'])
    cl=v['classification'] or ''; ink=k in INK
    if re.search(r'Painting',cl): kind='Painting'
    elif re.search(r'Textile|Clothing',cl): kind='Diagram, Cyanotype & Textile'
    elif re.search(r'Drawing|Calligraphy',cl): kind='Scroll & Paper' if k!=95 else 'Letterform, Score & Ephemera'
    else: kind='Sculpture & Metalwork'
    gf='3D Totem & Silhouette' if kind=='Sculpture & Metalwork' else 'Line & Cut' if ink else 'Full-Bleed Color'
    reg,mac=ROVR.get(k) or REG[v['country'] if v['country'] in REG else {'Asia':'Japan'}.get(v['continent'],v['country'])]
    n+=1; vid=f'VAULT-{n}'; W,Hh=h['size']; url=f'https://collections.artsmia.org/art/{i}'
    med=re.sub(r'<.*?>','',v['medium'] or '').replace('\r\n','; ').replace('\n','; ').strip(); med=med[0].upper()+med[1:] if med else ''
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':yr,'eraBucket':era(yr),'graphicForm':gf,'craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':kind,
      'sourceUrl':url,'museum':'Minneapolis Institute of Art','note':'','noteSource':url,'noteRev':4,'iconicScore':SCORE.get(k,225),'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W/Hh,3)}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    raw=f'https://1.api.artsmia.org/800/{i}.jpg'; rawH=f'https://1.api.artsmia.org/full/{i}.jpg' if FO.get(i) else raw
    note=f"Minneapolis round, 28 Nov 2026. Title, maker, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}); the museum marks the image Public Domain. Holder's title: {re.sub(r'\\s+',' ',v['title']).strip()}. Holder's maker line: {re.sub(r'\\s+',' ',v['artist'] or '').strip()}."
    if artist in FLAG: note+=" The free tier rests on the holder's public-domain mark alone; take down at once if a rights holder asks."
    if v.get('old_obj'): note+=f" In the museum's collection since {v['acc']}." if v.get('acc') else ''
    if h['host']:
        fn=f'images/mia/{i}.jpg'; rec.update(imageUrl=fn,highResUrl=(fn if h['crop'] else rawH))
        if h['crop']: rec.update(rawImageUrl=raw,rawHighResUrl=rawH,crop=[round(x,4) for x in h['box']]); note+=" Cropped to the work; the uncropped file is kept in rawImageUrl."
        else: note+=" The holder's screen file is small for this shape, so a 1,600 px copy of its full file is hosted here."
        if APPLY: shutil.copy(f'fin/{i}.jpg','/home/claude/artchive/'+fn)
    else: rec.update(imageUrl=raw,highResUrl=rawH)
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,t[:46],artist[:28],dl,yr,reg,kind[:10])); desc.append({'id':vid,'d':see})
    if APPLY:
        im=Image.open(f'fin/{i}.jpg'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/mia.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); json.dump(added,open('added.json','w'))
