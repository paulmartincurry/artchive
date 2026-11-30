import json,re,sys,os,hashlib,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
MG='Mirrors & Gardens'; GD='Gods & Cosmos'; DB='Demons & Beasts'; SD='Skulls & Death'
S='Sublime'; Y='Yearning'; R='Resolve'; M_='Melancholy'; D='Dread'; H='Dark Humor'
A={
'r169':(MG,H,'A huge dark green pumpkin lies on a white cloth on a ledge, a small note pinned to the brick wall behind. Feel: odd, still, earthy, wry.','pumpkin still life trompe l oeil',190),
'r218':(SD,M_,'Christ crowned with thorns sits pale and half-naked before a stone wall, his eyes heavy. Feel: sorrowful, still, intimate, grave.','christ crowned with thorns man of sorrows bellini',200),
'r284':(MG,S,'A pewter plate heaped with glossy red cherries on a dark table. Feel: bright, exact, quiet, rich.','cherries still life beert',195),
'r381':(SD,M_,'The aged Saint Jerome, half-naked, holds a cross and a knotted scourge, his red cardinal\'s hat and a book beside him. Feel: austere, raw, intense, still.','penitent saint jerome la tour',225),
'r415':(DB,H,'An old satyr with a wreath and a creased bare body plays a flute, absorbed. Feel: earthy, wry, warm, alive.','old satyr flute jordaens',200),
'r539':(GD,R,'Saint Peter in gold and Saint Paul in red stand side by side, Paul\'s hand on an open book. Feel: intense, solemn, vivid, devout.','saint peter and saint paul el greco apostles',225),
'r599':(GD,M_,'Saint Jerome kneels beating his breast in a rocky wilderness, his lion beside him and a crucifix before him. Feel: austere, wild, devout, detailed.','penitent saint jerome sellaio',190),
'k177':(GD,Y,'A woman in blue enthroned on a rocky height with putti, poets gathered below. Feel: lofty, misty, strange, dreamlike.','poetry and poets goya allegory',205),
'k304':(MG,M_,'Sunlight falls through a window onto the grey wall and floor of an empty room with a sofa and chairs. Feel: hushed, empty, still, lonely.','sunshine in the drawing room hammershoi interior',215),
'k306':(MG,R,'A woman in a black dress, hat and veil stands upright against grey. Feel: elegant, cool, poised, dark.','the parisian woman manet',210),
'r201':(MG,Y,'A girl reads at a table by a window in a bright room with red doors and flowers. Feel: bright, homely, quiet, warm.','lisbeth reading carl larsson',195),
}
MAP={'Georges de La Tour':'Georges de La Tour','Jean Siméon Chardin':'Jean Siméon Chardin','Lucas Cranach d.ä.':'Lucas Cranach the Elder','Francisco Goya y Lucientes':'Francisco de Goya','Camille Jean Baptiste Corot':'Jean-Baptiste-Camille Corot','Édouard Manet':'Édouard Manet','Dirk Bouts':'Dieric Bouts'}
REG={'r169':'Sweden','r218':'Italy (Venice)','r284':'Flanders','r381':'France (Lorraine)','r415':'Flanders','r539':'Spain','r599':'Italy (Florence)','k177':'Spain','k304':'Denmark','k306':'France','r201':'Sweden'}
MM=json.load(open('meta.json')); N=json.load(open('nmd.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
def key(t,ar): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',ar.lower())
have={key(w['title'],w['artist']) for w in d}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]
for k,(subj,mood,see,tags,score) in A.items():
    m=MM[k]; x=N[k]
    raw=open(f"raw/{m['h']}.txt",encoding='utf8',errors='ignore').read(); assert 'PD-Nationalmuseum' in raw or 'Nationalmuseum Stockholm cooperation project' in raw,k
    pr=x['person']; a0=re.sub(r'\s*\(.*$','',pr).strip(); artist=MAP.get(a0,a0)
    dd=re.findall(r'\(\s*\d*\s*-\s*(\d{4})\)',pr); dy=int(dd[0]) if dd else 0
    te=re.search(r'Title \(en\): (.*)',x['title']); t=te.group(1).strip()
    dl=x['date'].strip(); dl=re.sub(r'^(Made|Signed|Sign\.|Executed)\s+','',dl); dl=dl.replace(' - ','–').replace('ca. ','c. ').replace('17th-century','17th century')
    ys=[int(y) for y in re.findall(r'1\d{3}',dl)]
    y0=(ys[0]+ys[-1])//2 if ys else {'r284':1610,'r169':1757}[k]
    if 'before' in dl: y0=ys[0]-3
    if 'early 1530s' in dl: y0=1531
    if dl.endswith('s') and len(ys)==1 and re.search(r'\d{4}s$',dl): y0=ys[0]+5
    if key(t,artist) in have: t=f'{t}, {ys[0] if ys else ""}'.rstrip(', ')
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    md=(x['mt'] or '').strip()
    dim=re.search(r'(\d+(?:[.,]\d+)?) x (\d+(?:[.,]\d+)?)(?: x [\d.,]+)? cm',(x['dim'] or '').split('\n')[0]); dim=f"{dim.group(1)} × {dim.group(2)} cm".replace(',','.') if dim else ''
    fn=m['file'][5:]; enc=urllib.parse.quote(fn); hx=hashlib.md5(fn.encode()).hexdigest()
    pre='lossy-page1-' if fn.lower().endswith(('.tif','.tiff')) else ''; suf='.jpg' if pre else ''
    base=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{enc}/'
    img=f'{base}{pre}960px-{enc}{suf}'; big=f'{base}{pre}1920px-{enc}{suf}'
    im=Image.open(f"l/{m['h']}.jpg").convert('RGB')
    n+=1; vid=f'VAULT-{n}'; oid=x['oid']
    url=f"https://collection.nationalmuseum.se/en/collection/item/{oid}/"
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':REG[k],'medium':md,'subjectShort':subj,'emotionShort':mood,
      'macroRegion':'Europe','macroMedium':'Scroll & Paper' if re.search(r'(?i)watercol|paper',md) else 'Painting','sourceUrl':url,'museum':'Nationalmuseum, Stockholm','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' nationalmuseum stockholm')[:400],'isSeed':True,'audit':'verified','grow':'nms',
      'rights':'Public domain (Nationalmuseum, Stockholm). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(im.width/im.height,3),'imageUrl':img,'highResUrl':big}
    if dim: rec['dimensions']=dim
    if not md: rec['mediumBlank']=True
    note=(f"Nationalmuseum leads, 30 Nov 2026: one of the works left out of the 29 Nov round because the Commons record gave no date. Title, maker, date, medium and size from the museum's own catalogue record (object {oid}, {x['inv']}), read from its collection site; "
          f"the image is the file the museum gave Wikimedia Commons ({fn.replace('_',' ')}), which carries its public-domain tag. Holder's date line: {x['date']}. Maker as the record gives it: {pr}.")
    if len(ys)!=1 or 'c.' in dl or 'before' in dl or not ys: note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); desc.append({'id':vid,'d':see}); print(vid,k,t[:40],artist,dl,md[:30],dim)
    if APPLY: v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/nmlead.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
