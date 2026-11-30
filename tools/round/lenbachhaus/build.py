import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r79'); exec(open('ann.py').read())
APPLY='--apply' in sys.argv
P=json.load(open('pool.json'))
PATH='/home/claude/artchive/data/works.js'; s=open(PATH,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
REG={'Robert Delaunay':'France','Carl Rottmann':'Greece','Carl Wilhelm Freiherr von Heideck':'Greece','Alexej von Jawlensky':'Germany'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def nd(x):
    x=x.strip(); x=re.sub(r'^um ','c. ',x); x=re.sub(r'^nach ','after ',x); x=re.sub(r'^Sommer ','summer ',x)
    x=x.replace(' oder ',' or ').replace(' - ','–'); x=re.sub(r'(\d{4})/(\d{2,4})',r'\1–\2',x); return x
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
os.makedirs('/home/claude/artchive/images/lenbachhaus',exist_ok=True)
for k in sorted(A):
    o=P[k]; subj,mood,gloss,see,score=A[k]; artist=o['maker']; t=o['title']
    dl=nd(o['date']); ys=[int(y) for y in re.findall(r'1[89]\d\d',dl)]; y0=(ys[0]+ys[-1])//2; assert max(ys)<=1930
    if key(t,artist) in have: t=f"{t}, {dl}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    im=Image.open(f"big/{o['slug']}.jpg").convert('RGB'); im.thumbnail((1600,1600)); W,H=im.size
    full='https://www.lenbachhaus.de'+o['imgs'][0]; src='https://www.lenbachhaus.de/en/digital/collection-online/detail/'+o['slug']
    url=f"https://www.paulmartincurry.com/artchive/images/lenbachhaus/{o['slug']}.jpg"
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'region':REG.get(artist,'Germany'),'medium':'','mediumBlank':True,
      'subjectShort':subj,'emotionShort':mood,'sourceUrl':src,'museum':'Lenbachhaus, Munich','note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(gloss+' '+artist.lower()+' '+t.lower()+' lenbachhaus munich blaue reiter')[:400],'isSeed':True,'audit':'verified','grow':'lenbachhaus',
      'rights':'Lenbachhaus: CC0 1.0 (the work page marks the image CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':url,'highResUrl':full,'ar':round(W/H,3),
      'macroMedium':'Painting','dimensions':o['dims'].replace(' x ',' × ').replace(',','.')}
    note=(f"Lenbachhaus round, 30 Nov 2026. Title, maker, date and size from the Städtische Galerie im Lenbachhaus's own online collection (work page {src}; inventory {o['inv']}); the page marks the image CC0 1.0. "
          f"The record is in German, so the title is the holder's and no medium is shown (the record gives: {o['med']}). ")
    if dl!=o['date']: note+=f"Holder's date line: {o['date']}. "
    if artist in DIED: note+=f"{artist} died in {DIED[artist]}; the work is dated {dl} and the free tier rests on the holder's CC0 mark and the date. Take down at once if a rights holder asks. "
    note+=f"Credit line as the record gives it: {o['credit'][:200]}. "
    rec['auditNote']=note+"Image: the holder's file, hosted here at 1,600 px; the full file is the highResUrl."
    d.append(rec); added.append((vid,t[:36],artist[:22],dl)); desc.append({'id':vid,'d':see})
    if APPLY:
        im.save(f"/home/claude/artchive/images/lenbachhaus/{o['slug']}.jpg",quality=85)
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added[:5]]
if APPLY:
    open(PATH,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/lenbach.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
