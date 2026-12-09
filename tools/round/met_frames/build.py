# Four framed Met panels, cropped to the painted surface (9 Dec 2026). Images from /home/claude/metc (the Met's original files, saved through Paul's Chrome at 1,800 px).
import json,sys,os
from PIL import Image
APPLY='--apply' in sys.argv
R='/home/claude/artchive'; P=R+'/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
B=json.load(open('/home/claude/metc/boxes.json'))
W=[ # oid, file, title, artist, dateLabel, year, medium, dims, accession, credit, subj, mood, see, tags, wd
 (435896,'DP-44361-001','Portrait of a Carthusian','Petrus Christus','1446',1446,'Oil on oak','Overall 29.2 × 21.6 cm; painted surface 29.2 × 18.7 cm','49.7.19','The Jules Bache Collection, 1949','Portraits & Faces','Melancholy',
  'Bust of a bearded monk in a white Carthusian habit and cowl against a red wall inside a painted stone niche, a fly painted on the ledge below. Feel: close, grave, uncanny.','carthusian monk portrait beard white habit fly trompe l oeil netherlandish'),
 (438754,'DP142735','Madonna and Child','Duccio di Buoninsegna','c. 1290–1300',1295,'Tempera and gold on wood','Overall, with engaged frame, 27.9 × 21 cm; painted surface 23.8 × 16.5 cm','2004.442','Purchase, Rogers Fund, Walter and Leonore Annenberg and The Annenberg Foundation Gift, Lila Acheson Wallace Gift, Annette de la Renta Gift, Harris Brisbane Dick, Fletcher, Louis V. Bell, and Dodge Funds, Joseph Pulitzer Bequest, several members of The Chairman\'s Council Gifts, Elaine L. Rosenberg and Stephenson Family Foundation Gifts, 2004 Benefit Fund, and other gifts and funds from various donors, 2004','Gods & Cosmos','Tender',
  'On a cracked gold ground the Virgin in a dark green mantle holds the Child, who reaches up to pull at her veil; a painted parapet runs along the bottom. Feel: small, tender, worn.','madonna child virgin gold ground sienese stroganoff duccio tempera'),
 (437487,'DP-26278-001',"Francesco d'Este",'Rogier van der Weyden','c. 1460',1460,'Oil on wood','Overall 31.8 × 22.2 cm; painted surface, each side 29.8 × 20.3 cm','32.100.43','The Friedsam Collection, Bequest of Michael Friedsam, 1931','Portraits & Faces','Melancholy',
  'A young man with a pale face and a bowl of brown hair, in black with a red collar, holds a small hammer and a ring against a plain white ground. Feel: cool, aloof, exact.','francesco d este portrait young man hammer ring white background netherlandish'),
 (437056,'DP-44362-005','Tommaso di Folco Portinari and Maria Portinari','Hans Memling','c. 1470',1470,'Oil on oak','Each panel 44.1 cm high; painted surfaces about 42.2 × 31.8 and 42.2 × 32.1 cm','14.40.626–27','Bequest of Benjamin Altman, 1913','Portraits & Faces','Tender',
  'Two panels side by side against black: a man in black with hands joined in prayer, and a young woman in a tall black hennin and veil with a jewelled gold necklace, also praying. Feel: hushed, devout, rich.','portinari tommaso maria portrait couple praying hennin necklace diptych triptych netherlandish'),
]
ME={435896:"Portrait of a Carthusian",437487:"Francesco d'Este (born ca. 1429, died after 1486)",437056:"Tommaso di Folco Portinari (1428–1501); Maria Portinari (Maria Maddalena Baroncelli, born 1456)",438754:'Madonna and Child'}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]
srcs={w.get('sourceUrl') for w in d}
for oid,f,t,ar_,dl,y,med,dim,acc,cred,subj,mood,see,tags in W:
    src=f'https://www.metmuseum.org/art/collection/search/{oid}'; assert src not in srcs
    b=B[f]; im=Image.open(f'/home/claude/metc/{f}.jpg'); w0,h0=im.size
    c=im.crop((int(b[0]*w0),int(b[1]*h0),int(b[2]*w0),int(b[3]*h0))).convert('RGB'); c.thumbnail((1600,1600))
    n+=1; vid=f'VAULT-{n}'; fn=f'images/crops/met_{oid}.jpg'
    url='https://www.paulmartincurry.com/artchive/'+fn
    rec={'id':vid,'itemType':'art','title':t,'artist':ar_,'dateLabel':dl,'yearNum':y,'eraBucket':'Ancient & Medieval' if y<1400 else '1400–1650','graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':'Italy' if oid==438754 else 'Flanders','medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':'Europe','macroMedium':'Painting','sourceUrl':src,
      'museum':'The Metropolitan Museum of Art, New York','note':'','noteSource':'','noteRev':4,'iconicScore':235,'searchTags':(tags+' '+t.lower()+' metropolitan museum met')[:400],
      'isSeed':True,'audit':'verified','grow':'met_ep','rights':'Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.','rightsTier':'free','seeText':see,
      'ar':round(c.size[0]/c.size[1],3),'imageUrl':fn,'highResUrl':fn,'rawImageUrl':f'https://images.metmuseum.org/CRDImages/ep/web-large/{f}.jpg','rawHighResUrl':f'https://images.metmuseum.org/CRDImages/ep/original/{f}.jpg',
      'crop':[round(v,3) for v in b],'dimensions':dim,'labelOnly':True}
    rec['auditNote']=(f"Met framed panels, 9 Dec 2026: one of four Met highlights left out of the European Paintings rounds because the Met's photograph shows the frame. "
      f"Title, maker, date, medium and size from the Met's collection API (object {oid}, accession {acc}, a Met highlight, isPublicDomain true: Open Access, CC0; credit: {cred}). "
      f"The Met's title as given: {ME[oid]}. " + ("The engaged frame is part of the original panel; the picture is cropped to the painted surface, parapet included. " if oid==438754 else "The picture is cropped to the painted surface and the frame removed. ")
      + "Cut by eye from the Met's original file (saved through Paul's Chrome at 1,800 px) and hosted at 1,600 px; the Met's own addresses are kept in rawImageUrl and rawHighResUrl. Label only until the Met's object page is read.")
    if APPLY:
        c.save(R+'/'+fn,quality=90); v=c.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
    d.append(rec); desc.append({'id':vid,'d':see}); print(vid,t,rec['ar'])
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/met_frames.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
