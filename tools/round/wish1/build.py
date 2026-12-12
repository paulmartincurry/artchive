# Wishlist round (12 Dec 2026): free works the persona tests named as missing. Holders' own records; images free (Met public domain,
# Chicago public-domain flag, Wellcome Public Domain Mark, Library of Congress / Berlin State Library scan of an 1846 book, Getty
# Research Institute scan of an 1821 book on archive.org). Working files in /home/claude/r210.
import json,sys,shutil,os
from PIL import Image
APPLY='--apply' in sys.argv
R='/home/user/artchive'; P=R+'/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
D='/home/claude/r210/'
MET={r['objectID']:r for r in json.load(open('/home/claude/wish/metd.json'))+json.load(open('/home/claude/wish/met1.json'))}
BOX=json.load(open(D+'metbox.json')); WEL=json.load(open(D+'wel.json')); HOK=json.load(open(D+'hok.json'))
BEW={str(r['id']):r for r in json.load(open(D+'bew.json'))['data']}
SP=json.load(open('/home/claude/wish/sp_ids.json'))
recs=[]
def add(**k): recs.append(k)
# --- Duchenne, the Met
DU={623060:('Fright','Fear and dread, a man\'s face pulled into fright by currents on the cheek muscles'),
    623062:('Terror','Terror'),623058:('Surprise','Surprise'),623071:('Lady Macbeth','Cruelty'),623067:('Prayer','Prayer'),623068:('Coquetry','Coquetry')}
SEE={623060:'An old man in an oval photograph, brow furrowed and eyes wide, mouth pulled sideways, wires touching his scalp and neck. Feel: startled, raw, uncanny.',
 623062:'An old man seen in half profile, head thrown back and mouth wide open in a scream, a wire at his temple and an electrode at his throat. Feel: terrified, grotesque, strange.',
 623058:'An old man facing out, eyebrows lifted high and mouth a little open, two electrodes held to his forehead by hands at the edges. Feel: startled, comic, uncanny.',
 623071:'A young woman with long loose hair looks out from under a hard frown, a hand at the top of the frame pressing a probe to her brow. Feel: fierce, cold, theatrical.',
 623067:'A young woman in a white veil and a cross necklace looks up, eyes rolled toward the sky, a wire touching her temple. Feel: devout, eerie, still.',
 623068:'A young woman with curls tilts her head back with half a smile while two hands hold electrodes to her cheeks. Feel: coy, odd, staged.'}
for i in DU:
  r=MET[i]; b=BOX[str(i)]
  add(key=f'met{i}',title=r['title'],artist='Guillaume-Benjamin-Amand Duchenne de Boulogne',dateLabel='1854–56, printed 1862',yearNum=1856,era='1800–1920',region='France',mreg='Europe',
      medium=r['medium'],museum='The Metropolitan Museum of Art, New York',dims=r['dimensions'].split('\n')[0].replace('Image (Oval): ','').replace('Image: ',''),
      src=r['objectURL'],img=f'images/crops/met_{i}.jpg',hi=r['primaryImage'],raw=(r['primaryImageSmall'],r['primaryImage']),crop=b,mg='Photograph',mm='Photograph & Film',
      subj='Faces & Figures',mood='Dread' if i in (623060,623062) else 'Dark Humor' if i==623058 else 'Yearning',see=SEE[i],
      tags='duchenne mecanisme de la physionomie humaine expression emotion face facial expression electrode electricity muscles physiognomy albumen print photograph 1862 '+r['title'].lower(),
      al='Duchenne, Mechanism of Human Facial Expression',
      note=None,
      an=f"Wishlist round, 12 Dec 2026 (persona tests named Duchenne as missing). Label from the Met's record (object {i}, accession {r['accessionNumber']}; {r['creditLine']}); the Met marks it public domain. Plate from Mécanisme de la physionomie humaine (Paris, 1862). The picture is cropped to the print on its mount (box kept in crop) and hosted; the Met's full file is the full-size link. Paul's line on medical photographs was weighed: these are held and shown by the Met as photographs, and the plates taken here include the book's staged scenes; flagged to him.")
# --- Hokusai Manga, the Met (2013.898)
HS={5:('Archers','Archers drawing longbows in a dozen poses across two facing pages, quick ink figures with touches of pale red and grey. Feel: lively, practical, quick.'),
    9:('Horses','Grooms shoeing and leading spotted horses and a rider at full gallop, across an open book. Feel: busy, physical, sure.'),
    12:('Horses running','A herd of horses rearing, rolling and running over two pages, manes and tails flying, in grey ink and pale wash. Feel: wild, rhythmic, free.'),
    15:('Boar and hunter','A huge boar leaps through cloud on the left page; on the right a hunter in armour twists with a spear. Feel: fierce, dramatic, airy.'),
    17:('Spearmen','Rows of small men practising with long spears, lunging and parrying across two pages. Feel: drilled, energetic, comic.')}
r=MET[78912]
for k,(nm,see) in HS.items():
  u=HOK[str(k)]
  add(key=f'hok{k}',title=f'Hokusai Manga, volume 6, spread {k}',artist='Katsushika Hokusai',dateLabel='19th century (volume 6 first published 1817)',yearNum=1817,era='1800–1920',region='Japan',mreg='East Asia',
      medium=r['medium'],museum='The Metropolitan Museum of Art, New York',dims=r['dimensions'],src=r['objectURL'],img=u.replace('/original/','/web-large/'),hi=u,mg='Book & Manuscript',mm='Print & Woodcut',
      subj='Faces & Figures',mood='Wonder',see=see,tags='hokusai manga sketchbook sketches woodblock printed book edo japan drawing reference '+nm.lower(),al='Hokusai Sketchbooks, Denshin kaishu',
      an=f"Wishlist round, 12 Dec 2026 (persona tests named the Hokusai Manga). Label from the Met's record for the volume (object 78912, accession {r['accessionNumber']}; {r['creditLine']}); the Met marks it public domain and dates this copy 19th century. The Met's title reads 'Volume 6 … (Denshin kaishu: Hokusai manga, gohen)'; the cover in its photographs reads 六編, volume 6. This card is the Met's image {k} of the book (an open spread); the title gives that number because the spreads carry no headings of their own. The note's first-publication year for volume 6 is from Wikipedia's Hokusai Manga article.")
# --- Bewick, Art Institute of Chicago
BW={'20141':'The Night-Jar','20142':'The Peacock','20136':'The Leopard','20130':'The White-Throat','20140':'The Brent Goose','20135':'The Grosbeak','20131':'The Fox-Hound','20127':'The Serval'}
BSEE={'20141':'A nightjar crouched flat on a branch in fine wood engraving, its mottled feathers in silvery lines, with a printed caption beneath. Feel: quiet, exact, homely.',
'20142':'A peacock stands on a fence with its long tail sweeping down over the grass, every feather cut in tiny white lines. Feel: proud, intricate, calm.',
'20136':'A spotted leopard walks to the right across a bare strip of ground, drawn in crisp black and white. Feel: alert, plain, precise.',
'20130':'A small warbler perched on a twig among leaves, its feathers cut in fine lines. Feel: delicate, tidy, quiet.',
'20140':'A brent goose stands on a shore with a ruined castle and sea behind it. Feel: still, sturdy, exact.',
'20135':'A heavy-billed grosbeak perched on a branch against a soft landscape. Feel: neat, alert, quiet.',
'20131':'A white foxhound with dark patches runs past a broken tree root. Feel: eager, quick, plain.',
'20127':'A spotted wild cat with big ears crouches along a branch, tail hanging. Feel: watchful, sleek, crisp.'}
for i,t in BW.items():
  r=BEW[i]
  add(key=f'bew{i}',title=t,artist='Thomas Bewick',dateLabel='Undated (made between 1773 and 1828)',yearNum=1800,era='1650–1800' if False else '1800–1920',region='England',mreg='Europe',
      medium=r['medium_display'] if False else 'Wood engraving on paper',museum='Art Institute of Chicago',dims=r['dimensions'].replace('Image/sheet: ',''),src=f"https://www.artic.edu/artworks/{i}",
      img=f"https://www.artic.edu/iiif/2/{r['image_id']}/full/843,/0/default.jpg",hi=f"https://www.artic.edu/iiif/2/{r['image_id']}/full/1686,/0/default.jpg",mg='Print',mm='Print & Woodcut',
      subj='Birds & Beasts',mood='Tender',see=BSEE[i],tags='bewick wood engraving woodcut natural history british birds quadrupeds animal print '+t.lower(),al='',
      an=f"Wishlist round, 12 Dec 2026 (persona tests named Bewick). Label from the Art Institute of Chicago's record (artwork {i}, reference {r['main_reference_number']}; {r['credit_line']}), public-domain flag set. Chicago gives no date beyond the span of Bewick's working life (1773–1828) and calls the medium 'Woodcut'; the label says wood engraving, which is Bewick's technique, and keeps Chicago's word here. Chicago's medium line: {r['medium_display']}.")
# --- Wellcome Collection (Public Domain Mark)
WL=[('vc3376fz','Study of a Hand','Adèle Mongrédien','1881',1881,'Charcoal on paper','56.2 × 39 cm','Drawing & Watercolour','Drawing','Faces & Figures','Melancholy',
     'A single hand drawn in heavy charcoal on grey paper, fingers curled and lit from one side against deep shadow. Feel: sculptural, quiet, intent.','hand hands study drawing charcoal academic drawing anatomy','Dated 28 July 1881 in the title, 1881/08/28 in the production line.'),
    ('tbywhmpn','Movement of the Hand, a Hand Drawing a Circle','Eadweard Muybridge','1887',1887,'Collotype','19.5 × 39 cm','Photograph','Photograph & Film','Faces & Figures','Wonder',
     'Rows of small photographs show one hand moving a pencil round in a circle, frame by frame, against a dark ground. Feel: methodical, hypnotic, exact.','muybridge animal locomotion hand hands gesture motion study sequence photograph 1887','From Animal Locomotion (Philadelphia: University of Pennsylvania, 1887).'),
    ('htgx2dd3','Superficial Myology of the Human Body: Artistic Anatomy, plate (Myologie superficielle du corps humain)','Alphonse Lami','1861',1861,'Lithograph','','Book & Manuscript','Print & Woodcut','Faces & Figures','Resolve',
     'An écorché figure seen from behind, every surface muscle shown, leaning on a spade as if digging, on a small plinth. Feel: strong, clinical, classical.','ecorche anatomy for artists artistic anatomy muscles figure drawing myology body back','From Myologie superficielle du corps humain: anatomie artistique (Paris: J.-B. Baillière, 1861). The book\'s plates are unnumbered; this is the Wellcome\'s image of the back view.'),
    ('nray9yh8','Optics: A Colour Circle, after M. E. Chevreul','René Henri Digeon, after Michel Eugène Chevreul','c. 1868',1868,'Aquatint(?), printed in colours','Image 18.1 × 12 cm','Print','Print & Woodcut','Mirrors & Gardens','Wonder',
     'A ring of graded colours, from red through orange, yellow, green, blue and violet back to red, printed around a white centre on a pale sheet. Feel: orderly, bright, scientific.','colour wheel color wheel colour circle chevreul colour theory hue spectrum chromatic circle optics','The Wellcome dates it about 1868 and queries the technique.'),
    ('bgdamver','Sixteen Faces Expressing the Human Passions','J. Pass, after Charles Le Brun','1821',1821,'Line engraving with watercolour','Platemark 26.2 cm high','Print','Print & Woodcut','Faces & Figures','Dark Humor',
     'Sixteen heads in rows on one sheet, coloured by hand, each pulling a different face: wonder, fear, anger, laughter, scorn. Feel: theatrical, odd, didactic.','le brun passions expressions faces emotion physiognomy facial expression reference','Published in London by G. Jones (1821, bracketed in the record).'),
    ('f3k8ew7w','Horror (Heads Representing the Various Passions of the Soul)','After Charles Le Brun','c. 1760',1760,'Engraving','','Print','Print & Woodcut','Faces & Figures','Dread',
     'An old man\'s head in engraving, eyebrows knotted, eyes bulging and mouth pulled back in horror, with a caption below. Feel: aghast, intense, theatrical.','le brun passions horror expression face emotion physiognomy drawing reference','From Heads, Representing the Various Passions of the Soul (London: R. Sayer, [1760?]); the plate is headed Horrour.'),
    ('q2k5wcx9','Terror or Fright (Heads Representing the Various Passions of the Soul)','After Charles Le Brun','c. 1760',1760,'Engraving','','Print','Print & Woodcut','Faces & Figures','Dread',
     'A man\'s head with hair standing up, eyes wide and mouth open in a shout of terror, engraved in black line. Feel: frantic, loud, raw.','le brun passions terror fright scream expression face emotion physiognomy','From the same Sayer edition ([1760?]); the plate is headed Terrour or Fright.'),
    ('eydtte5v','Admiration with Astonishment (Heads Representing the Various Passions of the Soul)','After Charles Le Brun','c. 1760',1760,'Engraving','','Print','Print & Woodcut','Faces & Figures','Wonder',
     'A young woman in a headband looks up and aside, lips parted in astonishment, engraved in fine line. Feel: rapt, open, still.','le brun passions admiration astonishment expression face emotion physiognomy','From the same Sayer edition ([1760?]).'),
    ('kynnna8p','Hatred or Jealousy','After Charles Le Brun','c. 1785',1785,'Engraving','','Print','Print & Woodcut','Faces & Figures','Fury',
     'An old man\'s head scowling sideways with clenched brow and bared teeth, printed in red-brown ink. Feel: bitter, seething, theatrical.','le brun passions hatred jealousy expression face emotion physiognomy','From Bowles\'s edition of Le Brun\'s Passions of the Soul, which the Wellcome dates about 1785; printed in red-brown ink.')]
for k,t,a,dl,y,med,dim,mg,mm,subj,mood,see,tags,ex in WL:
  w=WEL[k]; base=w['base']
  add(key=f'w{k}',title=t,artist=a,dateLabel=dl,yearNum=y,era='1650–1800' if y<1800 else '1800–1920',region='France' if 'Lami' in a or 'Digeon' in a or 'Mongr' in a else 'United States' if 'Muybridge' in a else 'England',mreg='Americas' if 'Muybridge' in a else 'Europe',
      medium=med,museum='Wellcome Collection, London',dims=dim,src=f"https://wellcomecollection.org/works/{w['src']}/images?id={k}",
      img=base+('/full/1200,/0/default.jpg' if w['w']>1200 else '/full/full/0/default.jpg'),hi=base+'/full/full/0/default.jpg',mg=mg,mm=mm,subj=subj,mood=mood,see=see,tags=tags,al='',
      an=f"Wishlist round, 12 Dec 2026 (persona tests asked for hands, artistic anatomy, expression and colour). Label from the Wellcome Collection's catalogue record (work {w['src']}, image {k}), which marks the image Public Domain Mark. {ex}")
# --- Werner's Nomenclature of Colours (1821), Getty Research Institute copy on archive.org
WN={41:('Blues','Blues','Indigo & Prussian'),45:('Purples','Purples',None),49:('Greens','Greens',None),56:('Yellows','Yellows',None),63:('Orange','Orange',None)}
WSEE={41:'A printed table of eleven named blues, each with a hand-painted swatch beside an animal, a plant and a mineral of that colour, from Scotch Blue to Greyish Blue. Feel: orderly, curious, quiet.',
45:'A printed table of named purples with hand-painted swatches, each matched to a butterfly, a flower or a mineral. Feel: orderly, rich, curious.',
49:'A printed table of named greens, from Celandine to Emerald Green, with painted swatches and examples from beetles, leaves and stones. Feel: orderly, cool, curious.',
56:'A printed table of named yellows, Sulphur to Saffron, each with a painted swatch and an example from a bird, a flower or a mineral. Feel: orderly, warm, curious.',
63:'A printed table of six oranges, Dutch Orange to Deep Reddish Orange, with painted swatches beside a wren, a flower and a goldfish. Feel: orderly, warm, curious.'}
for n,(nm,_,_) in WN.items():
  add(key=f'c{n}',title=f"{nm}, from Werner's Nomenclature of Colours",artist='Patrick Syme, after Abraham Gottlob Werner',dateLabel='1821',yearNum=1821,era='1800–1920',region='Scotland',mreg='Europe',
      medium='Printed book with hand-painted colour swatches',museum='Getty Research Institute, Los Angeles',dims='',src=f'https://archive.org/details/gri_c00033125012743312/page/n{n}/mode/2up',
      img=f'images/werner/werner_{nm.lower()}.jpg',hi=f'https://archive.org/download/gri_c00033125012743312/page/n{n}_w1600.jpg',mg='Book & Manuscript',mm='Diagram, Cyanotype & Textile',
      subj='Mirrors & Gardens',mood='Wonder',see=WSEE[n],tags="werner's nomenclature of colours colour names colour chart color swatches patrick syme darwin naturalist colour theory "+nm.lower(),al="Werner's Nomenclature of Colours, Werner colour chart",
      an=f"Wishlist round, 12 Dec 2026 (persona tests asked for colour treatises). From the second edition, Werner's Nomenclature of Colours, with additions … (Edinburgh: Blackwood; London: Cadell, 1821), in the Getty Research Institute's copy scanned to archive.org (gri_c00033125012743312; archive.org marks it not in copyright). Patrick Syme edited the book and painted its swatches; the record lists Werner first. Page n{n} of the scan, cropped to the plate and hosted (1,400 px); the scan's page is the full-size link.")
# --- Struwwelpeter, first editions' 1846 printing (Library of Congress / Berlin State Library)
SPS={42:('Shock-headed Peter (VIII. Der Struwwelpeter)','A boy stands on a plinth with a huge brown shock of hair and long curling fingernails, scissors and a comb either side, German verse in black letter below. Feel: comic, grotesque, bold.'),
     34:('The Dreadful Story of Harriet and the Matches (Die gar traurige Geschichte mit dem Feuerzeug)','A girl in a red dress is caught in leaping yellow flames and grey smoke while two cats on a shelf cry for help and, below, weep by a heap of ash, beside verses in black letter. Feel: shocking, comic, cruel.'),
     20:('The Story of the Man that went out Shooting (III. Die Geschichte vom wilden Jäger)','A hunter in green with spectacles and a long gun strides past a hare hiding in leaves under a smiling sun; below, he sleeps on the grass and the hare walks off with his gun. Feel: comic, bright, absurd.'),
     26:('The Story of Augustus (IV. Die Geschichte vom Suppen-Caspar)','A plump boy in blue refuses his soup at a table, then grows thinner and thinner down the page until only a small grave is left. Feel: comic, cautionary, dark.')}
for i,(t,see) in SPS.items():
  add(key=f'sp{i}',title=t,artist='Heinrich Hoffmann',dateLabel='1846 (second edition; first published 1845)',yearNum=1846,era='1800–1920',region='Germany',mreg='Europe',
      medium='Hand-coloured lithographs in a printed book',museum='Staatsbibliothek zu Berlin',dims='',src='https://www.loc.gov/item/2021666994/',
      img=SP[i]+'/full/1200,/0/default.jpg',hi=SP[i]+'/full/full/0/default.jpg',mg='Book & Manuscript',mm='Print & Woodcut',subj='Faces & Figures',mood='Dark Humor',see=see,
      tags='struwwelpeter shockheaded peter slovenly peter cautionary tale children\'s book picture book hoffmann lustige geschichten und drollige bilder '+t.lower(),al='Struwwelpeter, Shockheaded Peter',
      an=f"Wishlist round, 12 Dec 2026 (persona tests named Struwwelpeter). Page {i+1} of Lustige Geschichten und drollige Bilder (Frankfurt am Main: Literarische Anstalt (J. Rütten), 1846), the book later called Der Struwwelpeter, digitised by the Berlin State Library for the World Digital Library and served by the Library of Congress (item 2021666994, which says Hoffmann first published it in 1845 under the pen name Reimerich Kinderlieb). An 1846 book, public domain. The English title is the story's heading in the English Struwwelpeter (Gutenberg #12116); the German in brackets is the heading printed on this page or its story's first page.")
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]
titles={(w.get('title','').lower(),w.get('artist','')) for w in d}
for r in recs:
  assert (r['title'].lower(),r['artist']) not in titles, r['title']
  im=Image.open(D+'im/'+r['key']+'.jpg').convert('RGB'); n+=1; vid=f'VAULT-{n}'
  rec={'id':vid,'itemType':'art','title':r['title'],'artist':r['artist'],'dateLabel':r['dateLabel'],'yearNum':r['yearNum'],'eraBucket':r['era'],'graphicForm':'Full-Bleed Color',
       'region':r['region'],'medium':r['medium'],'subjectShort':r['subj'],'emotionShort':r['mood'],'macroRegion':r['mreg'],'macroMedium':r['mm'],'mgHint':r['mg'],'sourceUrl':r['src'],'museum':r['museum'],
       'imageUrl':r['img'],'highResUrl':r['hi'],'note':'','labelOnly':True,'iconicScore':200,'audit':'verified','grow':'wish1','rightsTier':'free',
       'searchTags':r['tags'][:400],'seeText':r['see'],'ar':round(im.size[0]/im.size[1],3),'auditNote':r['an']}
  if r.get('dims'): rec['dimensions']=r['dims']
  if r.get('al'): rec['aliases']=r['al']
  if r.get('crop'): rec['crop']=r['crop']; rec['rawImageUrl'],rec['rawHighResUrl']=r['raw']
  if APPLY:
    if r['img'].startswith('images/'):
      os.makedirs(os.path.dirname(R+'/'+r['img']),exist_ok=True); im.save(R+'/'+r['img'],quality=86)
    t=im.copy(); t.thumbnail((500,2000)); t.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
  d.append(rec); desc.append({'id':vid,'d':r['see']}); print(vid,rec['ar'],r['title'][:70])
print(len(recs))
if APPLY:
  open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
  open('/home/claude/vis/desc/wish1.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
