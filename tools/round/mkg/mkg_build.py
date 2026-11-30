import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r75'); exec(open('mkg_ann.py').read())
APPLY='--apply' in sys.argv
R={o['k']:o for o in json.load(open('mkg_recs.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
A[1158]=A[1158][:5]+('Persia',)
DEATH={'Roller':1935,'Urban, Joseph':1933,'Combaz':1941,'Orazi':1934,'Metlicovitz':1944,'Livemont':1936,'Thorn Prikker':1932,'Mucha':1939,'Hofbauer':1944,'Kysela':1941,'König, Friedrich':1941,'Hansen, Frida':1931,'Rusiñol':1931,'Bugatti':1940,'Holmboe':1935,'Fischer, Paul':1934,'Lalique':1945,'Tiffany':1933,'Bamberger':1936,'Keller, Alfred':1945,'Demachy':1936,'Krog':1931,'Mackintosh':1928,'Klimt':1918,'Moser':1918,'Kurzweil':1916,'Boehm':1927,'Preisler':1918,'Stolba':1929,'Lefler':1919,'De̜bicki':1924,'Wagner, Otto':1918,'Larche':1912,'Grasset':1917,'Perscheid':1930,'Zeshin':1891,'Hagenauer':1928,'Kähler':1917,'Wallander':1914,'Dammouse':1926,'Massier':1917,'Dalpayrat':1910,'Brateau':1923,'Seger':1893,'Christian, Désiré':1907,'Valentien':1925,'Hulbe':1917,'Thielen':1901,'Engelhardt':1915,'Gallé':1904,'Morris, William':1896,'Burne-Jones':1898}
FIRMW=re.compile(r'Söhne|Anstalt|Lith|Imprimerie|Affiches|& |Cie|Manufaktur|Manfaktur|Druckerei|Verlags|Kunstanstalt|Smichov|Ricordi|Studios|Company|Pottery|Thonet|Bourgerie|Goffart|Etabl|Champenois|Lemercier|Trommer|Unie|Senefelder|Gesellschaft|Kloster|Billedvaeveri|Kříž|Utrillo|Carter|Lankhout|Piller|Decouville|Hollerbaum|Reisser|Malherbe|Wiener, René|Vigne|Rörstrand|Porzellan',re.I)
def nm(x):
    if ',' in x and not FIRMW.search(x): l,f=[t.strip() for t in x.split(',',1)]; x=f+' '+l
    return NAMES.get(x,x)
NAMES2={'Alfons Mucha':'Alphonse Mucha','Emile Gallé':'Émile Gallé','Stanisław De̜bicki':'Stanisław Dębicki','František Kysela':'František Kysela','Privat Antoine Théodore Livemont':'Privat-Livemont'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
os.makedirs('/home/claude/artchive/images/crops',exist_ok=True)
for k in sorted(A):
    o=R[k]; subj,mood,see,tags,score,reg=A[k]
    raw=[p[0] for p in o['people']]
    people=[p for p in raw if not FIRMW.search(p) and p!='Unbekannt']
    firms=[p for p in raw if FIRMW.search(p)]
    if people: artist=' and '.join(NAMES2.get(nm(p),nm(p)) for p in people)
    elif firms: artist=firms[0]
    else: artist='Maker unknown'
    if artist=='Königlich Sächsische Porzellan-Manufaktur': artist='Meissen Porcelain Manufactory'
    t=o['t_de'].strip()
    dl0=re.sub(r'\s*\((Entwurf|Herstellung|Ausführung|Ausstellung)\)','',o['date']).strip()
    dl=re.sub(r'^um ','c. ',dl0); dl=re.sub(r'^ca\. ','c. ',dl); dl=re.sub(r'^vor ','before ',dl); dl=re.sub(r'(\d{4})-(\d{4})',r'\1–\2',dl); dl=re.sub(r'(\d{4})/(\d{2})\b',r'\1–\2',dl)
    dl={'Anfang 19. Jahrhundert':'Early 19th century','18. Jahrhundert':'18th century'}.get(dl,dl)
    ys=[int(y) for y in re.findall(r'1\d{3}',dl)]
    y0=(ys[0]+ys[-1])//2 if ys else {'Early 19th century':1810,'18th century':1750}[dl]
    assert y0<=1930,(k,dl)
    if key(t,artist) in have: t=f"{t}, {dl}"
    if key(t,artist) in have: t=f"{t} ({o['inv'].split()[0]})"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    inv=o['inv'].replace(' (Inventarnummer)','')
    img=o['img'].replace('http://','https://'); raw_img=None
    im=Image.open(f'big_mkg/{k}.jpg').convert('RGB'); W,H=im.size
    if k in CROP or k==1210:
        b=CROP.get(k,(0.08,0.08,0.895,0.89)); raw_img=img
        im=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H))); W,H=im.size
        img=f'https://www.paulmartincurry.com/artchive/images/crops/mkg_{k}.jpg'
        if APPLY: im.save(f'/home/claude/artchive/images/crops/mkg_{k}.jpg',quality=90)
    src=(o['at'] or [''])[0] if isinstance(o['at'],list) else o['at']
    src=(src or '').replace('http://','https://')
    n0+=1; vid=f'VAULT-{n0}'
    med='Poster & Graphic' if 'Plakat' in ' '.join(o['types']) else ''
    rec_={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'region':reg,'medium':'','mediumBlank':True,
      'subjectShort':subj,'emotionShort':mood,'sourceUrl':src,'museum':'Museum für Kunst und Gewerbe Hamburg','note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' mkg hamburg').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'mkg',
      'rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':img,'highResUrl':img,'ar':round(W/H,3)}
    lic=o['rights']
    if 'zero' in lic: rec_['rights']="Museum für Kunst und Gewerbe Hamburg: CC0 1.0 (the holder's mark on the record). Free to use."
    else:
        rec_['rights']="Museum für Kunst und Gewerbe Hamburg: CC BY 3.0 (the holder's mark on the record). Free to use with credit."
        rec_['photoCredit']='Museum für Kunst und Gewerbe Hamburg (CC BY 3.0)'
    if raw_img: rec_['rawImageUrl']=raw_img; rec_['rawHighResUrl']=raw_img; rec_['crop']=list(CROP.get(k,(0.08,0.08,0.895,0.89)))
    if o['ext']: rec_['dimensions']=re.sub(r'^Gesamt: ','',o['ext'])
    note=(f"MKG round, 29–30 Nov 2026. Title, maker, date, technique and size from the Museum für Kunst und Gewerbe Hamburg's own record as delivered to Europeana (record {o['eid']}; MKG inventory {inv}); licence on the record: {lic}. "
          f"The record is in German, so the title is the holder's and no medium is shown (the record gives: {', '.join(o['fmt'])[:200]}). ")
    if dl!=dl0: note+=f"Holder's date line: {o['date']}. "
    if raw!=[artist] : note+=f"Makers as the record gives them: {'; '.join(raw)}. "
    for kk,v in DEATH.items():
        if any(kk in p for p in raw) and v>1930:
            note+=f"{nm([p for p in raw if kk in p][0])} died in {v}; the work is dated {dl} and the free tier rests on the holder's mark and the date. Take down at once if a rights holder asks. "
    if raw_img: note+="Cropped to the work (colour bar or mount removed); the uncropped file is kept. "
    rec_['auditNote']=note+"Image looked at in the holder's own file."
    d.append(rec_); added.append((vid,t[:40],artist[:30],dl)); desc.append({'id':vid,'d':see})
    if APPLY: v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added))
for x in added: print(' ',x)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mkg.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
