# Met American Wing round three (9 Dec 2026). Reads /home/claude/r195 (picks9.json, obj/, th/).
import json,re,sys,os,html
from PIL import Image
RD='/home/claude/r197'; exec(open(os.path.join('/home/claude/artchive/tools/round/met_aw3','ann.py')).read())
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
FIN=[10835]
NAME={'Fitz Henry Lane (formerly Fitz Hugh Lane)':'Fitz Henry Lane','John  A. Woodside':'John A. Woodside','Unknown':'Maker unknown','':'Maker unknown','William Bouguereau':'William-Adolphe Bouguereau','Frederic, Lord Leighton':'Frederic Leighton','Sodoma (Giovanni Antonio Bazzi)':'Sodoma','Michiel Sweerts':'Michael Sweerts','Joseph Mallord William Turner':'J. M. W. Turner','Carolus-Duran (Charles-Auguste-Emile Durant)':'Carolus-Duran','Goya':'Francisco de Goya',"Luca Signorelli (Luca d'Egidio di Luca di Ventura)":'Luca Signorelli',"Piero di Cosimo (Piero di Lorenzo di Piero d'Antonio)":'Piero di Cosimo','Fra Bartolomeo (Bartolomeo di Paolo del Fattorino)':'Fra Bartolomeo','Sir John Everett Millais':'John Everett Millais','Michelino da Besozzo (Michelino de Mulinari)':'Michelino da Besozzo','Gerard ter Borch the Younger':'Gerard ter Borch','Henri Rousseau (le Douanier)':'Henri Rousseau','Canaletto (Giovanni Antonio Canal)':'Canaletto','Raphael (Raffaello Sanzio or Santi)':'Raphael','Sir Edward Burne-Jones':'Edward Burne-Jones','Jusepe de Ribera (called Lo Spagnoletto)':'Jusepe de Ribera','Fra Angelico (Guido di Pietro)':'Fra Angelico','Joseph Wright (Wright of Derby)':'Joseph Wright of Derby','Jacques Louis David':'Jacques-Louis David','Edouard Manet':'Édouard Manet','Rembrandt (Rembrandt van Rijn)':'Rembrandt van Rijn','Camille Corot':'Jean-Baptiste-Camille Corot','Titian (Tiziano Vecellio)':'Titian',
 'Jean Auguste Dominique Ingres':'Jean-Auguste-Dominique Ingres','El Greco (Domenikos Theotokopoulos)':'El Greco',"Andrea del Sarto (Andrea d'Agnolo)":'Andrea del Sarto','Jean Honoré Fragonard':'Jean-Honoré Fragonard',
 'Guercino (Giovanni Francesco Barbieri)':'Guercino','Botticelli (Alessandro di Mariano Filipepi)':'Sandro Botticelli','Goya (Francisco de Goya y Lucientes)':'Francisco de Goya','Velázquez (Diego Rodríguez de Silva y Velázquez)':'Diego Velázquez'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}; srcs={w.get('sourceUrl') for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for oid in FIN:
    o=json.load(open(f'{RD}/obj/{oid}.json')); subj,mood,see,tags,reg=A[oid]
    assert o['isPublicDomain'] and int(o['objectEndDate'])<=1930,oid
    src=f'https://www.metmuseum.org/art/collection/search/{oid}'; assert src not in srcs,oid
    t0=html.unescape(o['title']).strip(); t=re.sub(r'\s+',' ',t0).replace('. . .','…')
    a0_=html.unescape(o['artistDisplayName']).strip(); pre=(o.get('artistPrefix') or '').strip(); suf=(o.get('artistSuffix') or '').strip()
    assert pre in('','Attributed to') and '|' not in a0_,(oid,pre,a0_,suf)
    artist=NAME.get(a0_,a0_)
    if pre: artist=pre+' '+artist
    dl=html.unescape(o['objectDate']).strip(); dl=re.sub(r'\bca\.\s*','c. ',dl); dl={'186[3?]':'1863 (?)'}.get(dl,dl)
    yb,ye=int(o['objectBeginDate']),int(o['objectEndDate']); y0=(yb+ye)//2
    if re.fullmatch(r'\d{4}',dl): y0=int(dl)
    if key(t,artist) in have: t=f"{t}, {o['accessionNumber']}"
    assert key(t,artist) not in have,(oid,t); have.add(key(t,artist))
    med=html.unescape(o['medium'] or '').strip(); med=med[:1].upper()+med[1:]
    dim=re.split(r'\r?\n',html.unescape(o['dimensions'] or '').strip())[0]
    mm='Scroll & Paper' if re.search(r'pastel|on paper|watercolor',med,re.I) and not re.search(r'canvas|wood',med,re.I) else 'Painting'
    url=o['primaryImageSmall']; hi=o['primaryImage'] or url
    im=Image.open(f'{RD}/th/{oid}.jpg'); ar=round(im.size[0]/im.size[1],3)
    n+=1; vid=f'VAULT-{n}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':'Americas','macroMedium':mm,
      'sourceUrl':src,'museum':'The Metropolitan Museum of Art, New York','note':'','noteSource':'','noteRev':4,'iconicScore':235 if o['isHighlight'] else 228,'searchTags':(tags+' '+re.sub(r'[()“”"\[\]…]','',t).lower()+' metropolitan museum met')[:400],'isSeed':True,'audit':'verified','grow':'met_aw',
      'rights':'Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.','rightsTier':'free','seeText':see,'ar':ar,'imageUrl':url,'highResUrl':hi,'labelOnly':True}
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    note=(f"Best-version swap, 9 Dec 2026 (Paul: go with the best version of an image): Ralph Earl's original, which replaces the Art Institute of Chicago's version attributed to Ezra Ames (VAULT-8284, now in data/removed.json). First picked in Met American Wing round three, chosen by eye from the Met's 2,309 public-domain American Wing paintings, ranked by how widely the work and its maker are known (Wikidata sitelinks), the Met's highlight flag and colour. "
          f"Title, maker, date, medium and size from the Met's collection API (object {oid}, accession {o['accessionNumber']}{', a Met highlight' if o['isHighlight'] else ''}, isPublicDomain true: Open Access, CC0). "
          "The API carries no curator text or provenance, so the work is label only until its object page is read. ")
    if suf: note+=f"The Met's maker line: {suf}. "
    if (o.get('artistEndDate') or '')[:4].isdigit() and int(o['artistEndDate'][:4])>1930: note+='The maker died after 1930; the free tier rests on the Met\'s Open Access mark: take down at once if asked. '
    if artist!=a0_: note+=f"Maker in the site's spelling; the Met's form: {a0_}. "
    if t!=t0: note+=f"Holder's title as given: {t0}. "
    if ye-yb>10: note+=f"The year used for the timeline ({y0}) is the middle of the Met's date range. "
    rec['auditNote']=note+"Image looked at in the Met's own file."
    d.append(rec); added.append((vid,oid,t[:44],artist[:24],dl[:22],y0,mm[:6],med[:22])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x_) for x_ in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/earl_swap.jsonl','w').write('\n'.join(json.dumps(x_,ensure_ascii=False) for x_ in desc)); print('APPLIED')
