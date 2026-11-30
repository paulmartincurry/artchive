# RISD provenance re-pull, 30 Nov 2026: the Fayum portraits, icons and Tibetan works the 29 Nov round left out. Reads /home/claude/r88.
import json,re,sys,html
from PIL import Image
APPLY='--apply' in sys.argv; RD='/home/claude/r88'
P0=json.load(open(f'{RD}/pool.json')); G=json.load(open(f'{RD}/dlg.json')); PG=json.load(open(f'{RD}/pages.json'))
ids=[k for k in json.load(open(f'{RD}/order.json')) if k!='1460136']
MG='Mirrors & Gardens'; GD='Gods & Cosmos'; DB='Demons & Beasts'; SD='Skulls & Death'; BD='Blades & Duels'
S='Sublime'; Y='Yearning'; R='Resolve'; M='Melancholy'; F='Dread'; FU='Fury'
A={'1195846':(SD,M,'A painted wooden portrait of a man with short grey hair and dark eyes, in a white tunic. Feel: present, intimate, haunting, alive.','fayum mummy portrait man',200),
 '1426966':(SD,M,'A painted wooden portrait of a young man with curly hair, a beard and large dark eyes. Feel: alive, intense, intimate, haunting.','fayum mummy portrait young man curls',205),
 '1444861':(GD,S,'A small icon of the Annunciation: the angel and the Virgin before red and gold buildings. Feel: bright, devout, jewel-like, intimate.','icon annunciation post byzantine',185),
 '1295491':(SD,M,'An encaustic portrait of a woman with dark hair and large eyes, on a wooden panel. Feel: alive, haunting, intimate, grave.','fayum mummy portrait woman encaustic',205),
 '1280346':(GD,R,'A Russian icon of Christ holding an open book, framed in gold with a silver halo. Feel: solemn, gleaming, devout, stern.','russian icon christ pantocrator',180),
 '1394231':(GD,S,'A painted scroll of a teacher seated in red robes with two lamas below. Feel: calm, devout, warm, ordered.','tsongkhapa thangka tibet',180),
 '1394256':(DB,FU,'A painted scroll of the wrathful goddess Palden Lhamo riding a mule through flames. Feel: ferocious, wild, dark, sacred.','palden lhamo thangka wrathful',190),
 '1426731':(GD,S,'A painted scroll of the Buddha seated at the centre, scenes of his life around him. Feel: ordered, crowded, sacred, warm.','shakyamuni life scenes thangka',185),
 '1460111':(DB,FU,'A dark painted scroll of the wrathful protector Begtse in armour amid flames. Feel: ferocious, dark, wild, sacred.','begtse thangka protector',185),
 '1569326':(GD,S,'A gilt bronze eleven-headed bodhisattva with many arms standing on a lotus. Feel: radiant, many, sacred, golden.','eleven headed avalokiteshvara gilt bronze tibet',185),
 '1534986':(GD,S,'An appliqué silk hanging of a seated figure in bright blues, reds and whites, with a silk border. Feel: vivid, soft, sacred, bright.','applique silk thangka',180),
 '1413061':(GD,S,'A large gilt bronze Buddha seated on a lotus, one hand raised, dated 1662. Feel: radiant, calm, golden, grand.','dipankara buddha gilt bronze 1662',195),
 '1584526':(BD,FU,'A gilded ritual dagger with a horse-headed wrathful deity at the top of the hilt. Feel: fierce, gleaming, sacred, sharp.','phurba hayagriva dagger',185)}
Pw='/home/claude/artchive/data/works.js'; s=open(Pw,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for k in ids:
    p=P0[k]; subj,mood,see,tags,score=A[k]; assert PG[k]['cc0'] and PG[k]['ims'][0]['copy']=='public'
    t=html.unescape(p['title']).strip().split(', previous title')[0]; artist='Maker unknown'
    tb=re.sub(r'\s+',' ',G[k]['text']); m=re.search(re.escape(html.unescape(p['title']))+r', (.+?) (?=[A-Za-z]*\s*(?:tempera|Tempera|Encaustic|encaustic|Probably|gouache|Gilded|Gilt|gilt|Appliqued))',tb)
    dl0=m.group(1) if m else ''; dl=dl0.replace('ca. ','c. ').replace('-','–')
    yf,yt=int(p['datingYearFrom']),int(p['datingYearTo']); ym=(yf+yt)//2; cul=p['culture']
    if cul=='Egyptian':
        nn=[int(x) for x in re.findall(r'\d+',dl)]; ym=sum(nn)//len(nn); dl=dl+' CE'
    dl=dl[0].upper()+dl[1:] if not dl.startswith('c.') else dl
    acc=p['objectNumber']
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    cul=p['culture']; reg,mac={'Egyptian':('Egypt (Roman)','Africa, Oceania & Indigenous Americas'),'Byzantine':('Byzantine tradition','Europe'),'Russian':('Russia','Europe'),'Tibetan':('Tibet','East & Inner Asia')}[cul]
    paint=bool(re.search(r'tempera|encaustic|gouache',' '.join(p['medium']),re.I)); tex='silk' in ' '.join(p['medium'])
    links=[u for u,_ in G[k]['links']]
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://risdmuseum.org/art-design/collection/{k}'
    med=', '.join(p['medium']); med=med[0].upper()+med[1:]
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl or f'{yf}–{yt}','yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color' if paint or tex else '3D Totem & Silhouette','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':'Painting' if paint else 'Diagram, Cyanotype & Textile' if tex else 'Sculpture & Metalwork',
      'imageUrl':links[0],'highResUrl':links[1],'thumbUrl':PG[k]['ims'][0]['prev'],'sourceUrl':url,'museum':'RISD Museum, Providence','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]?]','',t).lower()+' risd museum providence')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (RISD Museum, CC0). Free to use.','photoCredit':'Courtesy of the RISD Museum, Providence, RI','rightsTier':'free','labelOnly':True,'seeText':see}
    if p.get('dimensions'): rec['dimensions']=p['dimensions'].split(' (')[0].replace('Figure: ','').replace('Length: ','')
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in; returned, seized or criminal-case objects stay out). "
          f"Left out of the 29 Nov RISD round. Title, date, medium and size from the museum's record ({acc}; {p.get('credit')}); its image download page marks the object Public Domain under CC0 1.0. Holder's tombstone date: {dl0 or 'none'}; the record's year range is {yf}–{yt}.")
    if yf!=yt: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    im=Image.open(f'{RD}/th/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],rec['dateLabel'],ym,reg)); desc.append({'id':vid,'d':see})
    if APPLY: v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(Pw,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/risdprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
