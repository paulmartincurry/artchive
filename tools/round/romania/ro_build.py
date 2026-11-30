import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r75'); exec(open('ro_ann.py').read())
APPLY='--apply' in sys.argv
R={o['k']:o for o in json.load(open('ro_picks.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for k in sorted(A):
    o=R[k]; subj,mood,see,tags,score=A[k]
    raw=o['m']; artist=next(v for kk,v in NAMES.items() if kk in raw)
    t=o['t'].strip(); dl0=o['date'].strip()
    dl=dl0.strip('[]'); approx=dl0.startswith('[')
    dl=re.sub(r'\s*-\s*','–',dl)
    if approx: dl='c. '+dl
    ys=[int(y) for y in re.findall(r'1\d{3}',dl)]; y0=(ys[0]+ys[-1])//2
    if key(t,artist) in have: t=f"{t}, {dl}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    img=o['img']; W,H=Image.open(f'big_ro/{k}.jpg').size
    reg='Spain' if 'Theotokopoulos' in raw else 'Romania'
    n0+=1; vid=f'VAULT-{n0}'
    rec_={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'region':reg,'medium':'','mediumBlank':True,
      'subjectShort':subj,'emotionShort':mood,'sourceUrl':o['at'],'museum':'National Museum of Art of Romania, Bucharest','note':'','noteSource':o['at'],'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+t.lower()+' romania bucharest mnar').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'mnar',
      'rights':'National Museum of Art of Romania: CC BY-SA 4.0 (the holder\'s licence on the record, through Europeana). Free to use with credit.','photoCredit':'National Museum of Art of Romania (CC BY-SA 4.0)',
      'rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':img,'highResUrl':img,'ar':round(W/H,3),'macroMedium':'Painting'}
    if o['ext']: rec_['dimensions']=o['ext'].replace(' x ',' × ')
    if re.search(r'acuarel|guaș|creion|sanguin',o['med']+see.lower()) or k in (236,282,95,50,657): rec_['macroMedium']='Drawing & Watercolour'
    note=(f"Romania round, 30 Nov 2026. Title, maker, date and size from the National Museum of Art of Romania's record in the Romanian national register (cIMeC) as delivered to Europeana (record {o['eid']}; inventory {o['inv']}); licence on the record: CC BY-SA 4.0. "
          f"The record is in Romanian, so the title is the holder's and no medium is shown{(' (the record gives: '+o['med']+')') if o['med'] and not o['med'].startswith('http') else ''}. "
          "The museum applies the same licence to every record it gives Europeana, including works still in copyright, so only makers dead before 1931 and works dated in the record were taken. ")
    if dl!=dl0: note+=f"Holder's date line: {dl0} (square brackets in the record mark a date the museum has assigned, given here as c.). "
    note+=f"Maker as the record gives it: {raw}. "
    rec_['auditNote']=note+"Image looked at in the holder's own file (about 1,200 px)."
    d.append(rec_); added.append((vid,t[:40],artist,dl)); desc.append({'id':vid,'d':see})
    if APPLY: v=Image.open(f'big_ro/{k}.jpg').convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/ro.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
