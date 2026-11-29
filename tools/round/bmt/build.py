import json,re,sys,shutil,os
sys.path.insert(0,'/home/claude/r62'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
R=json.load(open('rec.json')); Hh=json.load(open('host.json'))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
MEDRX=re.compile(r'^(Unfinished oil painting|Oil\b.*|Tempera\b.*|Watercolour\b.*|Unvarnished.*|Gouache.*)$',re.I)
for k,(artist,dy,subj,mood,see,tags,score) in A.items():
    r=R[k]; assert 'Creative Commons 0' in r['rights'],k
    acc,_,t0=r['title'].partition(' '); line=r['desc'][1] if len(r['desc'])>1 else ''
    m=re.match(r'^(.*?),?\s+(\d{4}(?:\s*-\s*\d{1,4})?)$',line); assert m and re.sub(r'\W','',m.group(1)).lower()==re.sub(r'\W','',t0).lower(),(k,line,t0)
    dl=re.sub(r'\s*-\s*','–',m.group(2)); y0=int(dl[:4]); assert y0<=1930,(k,dl)
    t=t0
    if k=='3493': t='Last Summer Things Were Greener (Boer War, 1900–1901)'
    if k=='21355': t='Rosso Vestita (Dressed in Red)'
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=next((x for x in r['desc'][2:6] if MEDRX.match(x)),'')
    if k=='22044': med='Gouache'
    h=Hh[k]; n+=1; vid=f'VAULT-{n}'; url=f'https://dams.birminghammuseums.org.uk/asset-bank/action/viewAsset?id={k}'
    reg='Italy' if k=='6753' else 'England'
    paper=bool(re.search(r'watercolour|gouache',med,re.I))
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':'Europe','macroMedium':'Scroll & Paper' if paper else 'Painting',
      'sourceUrl':url,'museum':'Birmingham Museums Trust','note':'','noteSource':url,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' birmingham museum and art gallery')[:400],'isSeed':True,'audit':'verified','grow':'bmt',
      'rights':'CC0 (Birmingham Museums Trust). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(h['w']/h['h'],3),
      'imageUrl':f'images/bmt/{k}.jpg','highResUrl':f'images/bmt/{k}.jpg'}
    if not med: rec['mediumBlank']=True
    if 'crop' in h: rec['crop']=h['crop']
    note=f"Birmingham Museums Trust round, 29 Nov 2026. Title, date and maker from the Trust's image site ({acc}; holder's title line: {line}); the record's usage rights read: {r['rights'][:110].strip()}. The picture is a 1,600 px copy hosted on the site, cut from the Trust's free download (the Trust's own image addresses are signed and expire); the full file is on the source page."
    if not med: note+=" The record states no medium."
    if 'crop' in h: note+=" Cropped to the picture: the photograph's border or colour bar is trimmed off."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    if dy>1930: note+=f" A maker died in {dy}; the free tier rests on the Trust's CC0 release of its photograph and the work's date. Take down at once if a rights holder asks."
    if dy==0: note+=" The maker's dates are not on record."
    rec['auditNote']=note+" Image looked at full size on a contact sheet."
    d.append(rec); added.append((vid,k,t[:44],artist[:22],dl,med[:26],'crop' if 'crop' in h else '')); desc.append({'id':vid,'d':see})
    if APPLY:
        os.makedirs('/home/claude/artchive/images/bmt',exist_ok=True); shutil.copy(f'host/{k}.jpg',f'/home/claude/artchive/images/bmt/{k}.jpg')
        im=Image.open(f'host/{k}.jpg'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/bmt.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
