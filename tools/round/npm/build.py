import json,re,sys,html,os,urllib.request,time
sys.path.insert(0,'/home/claude/r58'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
keep=json.load(open('keep.json'));det=json.load(open('det.json'));src=json.load(open('src.json'));info=json.load(open('info.json'))
L={x['dep']+str(x['cid']):x for x in json.load(open('list.json'))} if isinstance(json.load(open('list.json')),list) else json.load(open('list.json'))
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def flat(k):
    h=open(f'det/{k}.html').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); t=re.sub(r'<[^>]+>',' | ',t); t=re.sub(r'(\s*\|\s*)+',' | ',html.unescape(t)); return re.sub(r'\s+',' ',t)
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for k in sorted(A):
    K=keep[k]; v=L[K]; D=det[K]; artist,dl,yr,subj,mood,see,tags=A[k]
    zh,_,en=D['title'].partition(' | '); en=en.strip(); t=TITLE.get(k,en); t=t.replace('’',"'")
    obj=K.startswith('U'); ft=flat(K)
    kk=key(t,artist)
    if kk in have:
        t=t+': '+{15:'album leaf'}.get(k,D['objno'][:9] if D['objno'] else K); kk=key(t,artist)
    assert kk not in have,(k,t,artist); have.add(kk)
    if obj:
        med='Carved red lacquer' if '剔紅' in zh else 'Cloisonné enamel on gilt copper' if '掐絲' in zh else 'Painted enamel on copper'
        m=re.search(r'\| Dimensions \| ([^|]*?公分[^|]*) \|',ft); dm=m.group(1).strip() if m else None
        if dm:
            for c,e in [('通高','overall height '),('底徑長','base length '),('底徑','base diameter '),('托徑','ring diameter '),('口徑','mouth diameter '),('高','height '),('長','length '),('寬','width '),('深','depth ')]: dm=dm.replace(c,e)
            dm=re.sub(r'\s*公分\s*',' cm, ',dm).strip(' ,'); dm=dm[0].upper()+dm[1:]
        kind='Sculpture & Metalwork'; gf='3D Totem & Silhouette'
    else:
        fmt='Hanging scroll' if ' 軸' in zh else 'Handscroll' if ' 卷' in zh else 'Album leaf'
        mat=(re.search(r'本幅 \| (絹|紙|綾)',D['mat'] or '') or [None,None])[1]; matE={'絹':'silk','紙':'paper','綾':'silk damask',None:''}[mat]
        if '緙絲' in zh: med=f'Silk tapestry (kesi), mounted as a {fmt.lower()}'; kind='Diagram, Cyanotype & Textile'
        elif '繡' in zh: med=f'Silk embroidery, mounted as a{"n" if fmt[0]=="A" else ""} {fmt.lower()}'; kind='Diagram, Cyanotype & Textile'
        else: med=f'{fmt}, ink and colour on {matE}'; kind='Painting'
        m=re.search(r'本幅 \| ([\d.]+)x([\d.]+)',D['dims'] or ''); dm=f'{m.group(1)} × {m.group(2)} cm' if m else None
        gf='Line & Cut' if k in (21,35,45,69) else 'Full-Bleed Color'
    n+=1; vid=f'VAULT-{n}'; url=f"https://digitalarchive.npm.gov.tw/Collection/Detail?id={v['cid']}&dep={v['dep']}"
    b_=src[K]['iiif']; W,H=info[K]['w'],info[K]['h']
    if k in CROP:
        x0,y0,x1,y1=CROP[k]; reg='pct:%g,%g,%g,%g'%(round(x0*100,2),round(y0*100,2),round((x1-x0)*100,2),round((y1-y0)*100,2)); cw,ch=W*(x1-x0),H*(y1-y0)
    else: reg='full'; cw,ch=W,H
    w=int(min(1000,cw))
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':yr,'eraBucket':era(yr),'graphicForm':gf,'craftSpec':'','region':'China','medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':'East & Inner Asia','macroMedium':kind,
      'sourceUrl':url,'museum':'National Palace Museum, Taipei','note':'','noteSource':url,'noteRev':4,'iconicScore':SCORE.get(k,225),'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' national palace museum taipei china chinese')[:400],'isSeed':True,'audit':'verified','grow':'npm',
      'rights':'Free to use with credit (National Palace Museum, Taipei, CC BY 4.0).','rightsTier':'free','photoCredit':'The National Palace Museum, Taipei, CC BY 4.0','labelOnly':True,'seeText':see,'ar':round(cw/ch,3),
      'imageUrl':f'{b_}/{reg}/{w},/0/default.jpg','highResUrl':f'{b_}/{reg}/full/0/default.jpg'}
    if dm: rec['dimensions']=dm
    note=f"National Palace Museum round, 28 Nov 2026. From the museum's Open Data record ({D['objno']}); the museum offers its images under CC BY 4.0 with a credit, and this image comes from its IIIF server. Holder's titles: {zh.strip()} / {en}."
    if t!=en.replace('’',"'"): note+=" A spelling slip in the holder's English title is corrected in ours." if k in (57,84,89,72) else " Title lightly tidied from the holder's."
    if obj: note+=" Date and size are the holder's (Dynasty and Dimensions fields); the medium is read from the holder's title. Palace collection piece (accession prefix 故), not an excavated one."
    else:
        note+=" The holder's record gives the format and support in Chinese (軸 hanging scroll, 卷 handscroll, 冊 album; 絹 silk, 紙 paper), turned into the medium line here; 'ink and colour' is from looking. Size is the holder's 本幅 (the picture itself)."
        if artist.startswith('Attributed to'): note+=" The dynasty and maker are those in the holder's Chinese title; attributions this old are traditional, so the label says attributed."
        elif artist==U: note+=" The holder's title names the dynasty and no maker."
        elif artist==GC and k==80: note+=" Unsigned; the holder's text says it is in fact by Lang Shining (Giuseppe Castiglione), painted 1745."
        elif artist==GC: note+=" Maker from the holder's Chinese title (郎世寧, Lang Shining), whom the holder's own text names as Giuseppe Castiglione."
        else: note+=" Maker's name romanised in pinyin from the holder's Chinese title."+(" The Western name is in the holder's own text." if '(' in artist else '')
        if re.match(r'\d{4}',dl): note+=" Year from the holder's Time field."
        elif dl in (SONG,YUAN,MING,QING): note+=" The holder gives only the dynasty; yearNum is a rough placing for the timeline, not a date."
        if fmt=='Handscroll': note+=" The image is one section of the handscroll."
        if k==17: note+=" The image shows two facing leaves of the album."
        if k in (33,48): note+=" The holder's image shows two facing leaves; cropped to the leaf this record names"+(" (its label reads 高宗皇帝后)." if k==48 else ".")
    if k in CROP: rec.update(rawImageUrl=f'{b_}/full/1000,/0/default.jpg',rawHighResUrl=f'{b_}/full/full/0/default.jpg',crop=CROP[k]); note+=" Cropped to the work by IIIF region (colour bar, mount or album surround left off); the uncropped file is kept in rawImageUrl."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:50],artist[:30],dl[:26],med[:40],dm,rec['ar'])); desc.append({'id':vid,'d':see})
    f=f'fin/{K}.jpg'
    if not os.path.exists(f):
        open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'{b_}/{reg}/!700,700/0/default.jpg',headers=UA),timeout=60).read()); time.sleep(0.5)
    if APPLY:
        im=Image.open(f).convert('RGB'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/npm.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); json.dump([list(x) for x in added],open('added.json','w'))
    print('APPLIED')
