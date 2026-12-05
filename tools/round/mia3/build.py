# Minneapolis round three, 5 Dec 2026: paintings and on-view objects with curator text.
import json,re,sys,os,subprocess,io
from PIL import Image
RD='/home/claude/r121'; exec(open(RD+'/ann.py').read())
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/final.json')); C={str(v['id']):v for v in json.load(open(f'{RD}/cand.json'))}
E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
PLACE=re.compile(r'^(India|China|Japan|Korea|Persia|Egypt|Uzbekistan)\b|school$|School$')
def maker(v):
    a=(v['artist'] or '').strip(); a=re.sub(r'^(Sculptor|Painter|Artist): ','',a)
    if PLACE.search(a): return 'Maker unknown'
    a=a.split(';')[0].strip()
    a=re.sub(r'^(attributed to|studio of|circle or workshop of)',lambda m:m.group(1)[0].upper()+m.group(1)[1:],a)
    return {'Baron François-Pascal-Simon Gérard':'François Gérard','Geiai 芸愛':'Geiai','Edouard Vuillard':'Édouard Vuillard','Jacob Jansz.':'Jacob Jansz','Nurpur workshop':'Nurpur workshop'}.get(a,a)
def region(v):
    c=v['country'] or ''
    if c in ('China','Japan','Korea'): return c,E
    if c=='India': return 'India',S_
    if c=='Iran': return 'Iran (Persia)',S_
    if c=='Uzbekistan': return 'Uzbekistan (Bukhara)',E
    if c=='United States': return c,M_
    return c,U
def macro(cl,i):
    if 'Textile' in cl: return 'Diagram, Cyanotype & Textile'
    if 'Sculpture' in cl: return 'Sculpture & Metalwork'
    return 'Painting'
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'artsmia' in w.get('sourceUrl','')}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
os.makedirs('/home/claude/artchive/images/mia',exist_ok=True)
for i in ids:
    v=C[i]; subj,mood,see,tags,score=A[int(i)]; assert i not in srcs,i
    t=re.sub(r'\s+',' ',re.sub(r'<.*?>','',v['title'])).strip(); artist=maker(v)
    if key(t,artist) in have: t=f"{t}, {v['accession_number'].split(',')[0].split(' ')[0]}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    dl=clean_date(v['dated']); ym=YM.get(i) or year(v['dated']); assert ym and ym<=1930,(i,dl)
    reg,mac=region(v); mm=macro(v['classification'] or '',i)
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://collections.artsmia.org/art/{i}'
    med=re.sub(r'<.*?>','',v['medium'] or '').replace('\r\n','; ').replace('\n','; ').strip(); med=med[0].upper()+med[1:] if med else ''
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'3D Totem & Silhouette' if mm.startswith('Sculpture') else 'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':f'https://1.api.artsmia.org/800/{i}.jpg','highResUrl':f'https://1.api.artsmia.org/full/{i}.jpg','sourceUrl':url,'museum':'Minneapolis Institute of Art','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia3',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round three, 5 Dec 2026 (run to 20,000). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
          f"the museum marks the image Public Domain. Holder's maker line: {v['artist']}{' ('+v['life_date']+')' if v.get('life_date') else ''}.")
    if artist=='Maker unknown': note+=f" Holder's place or school: {v['artist']}."
    if i in LATE: note+=f" {LATE[i]}; the work is dated 1930 or earlier and the free tier rests on the museum's Public Domain mark and the date: take down at once if a rights holder asks."
    if i in YM and not re.search(r'\d{4}',v['dated'] or ''): note+=" The holder dates it by century; yearNum is a rough placing for the timeline."
    im=Image.open(f'{RD}/m800/{i}.jpg').convert('RGB')
    if i in CROP:
        x0,y0,x1,y1=CROP[i]; fn=f'/home/claude/artchive/images/mia/{i}.jpg'
        if not os.path.exists(fn):
            b=subprocess.run(['curl','-s','-m','90',f'https://1.api.artsmia.org/full/{i}.jpg'],capture_output=True).stdout
            try: big=Image.open(io.BytesIO(b)).convert('RGB')
            except Exception: big=im
            W,H=big.size; c=big.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); c.thumbnail((1600,1600)); c.save(fn,quality=88)
        rec.update(rawImageUrl=rec['imageUrl'],rawHighResUrl=rec['highResUrl'],crop=CROP[i],imageUrl=f'images/mia/{i}.jpg',highResUrl=f'images/mia/{i}.jpg')
        W,H=im.size; im=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); note+=" Cropped to the work (gallery wall, stand or black band left off); the uncropped files are kept in rawImageUrl and rawHighResUrl."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger."; rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],artist[:28],dl,ym,reg[:20])); desc.append({'id':vid,'d':see})
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mia3.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
