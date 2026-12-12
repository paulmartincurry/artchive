import json,re,os,sys
from PIL import Image
import numpy as np
D='/home/claude/cut2/'
raw=json.load(open(D+'cuts_raw.json')); meta=json.load(open(D+'meta.json'))
TH=[('Figures',r'\b(man|woman|men|women|figure|nude|bather|boy|girl|lady|gentleman|saint|virgin|madonna|christ|king|queen|warrior|soldier|monk|people|portrait|youth|child)\b'),
('Faces',r'\b(head|face|portrait|bust|mask)\b'),
('Statues',r'\b(statue|sculpture|bust|marble|bronze|figure of|relief|figurine|carved)\b'),
('Horses',r'\b(horse|horses|rider|equestrian|steed|pony|mare|stallion)\b'),
('Cats',r'\b(cat|cats|kitten|lion|lions|tiger|tigers|leopard|jaguar|panther|lioness)\b'),
('Dogs',r'\b(dog|dogs|hound|hounds|puppy|spaniel|terrier)\b'),
('Birds',r'\b(bird|birds|owl|eagle|hawk|falcon|parrot|crane|cranes|heron|peacock|duck|goose|swan|crow|raven|rooster|cock|hen|dove|pheasant|egret|sparrow|magpie|kingfisher|hummingbird)\b'),
('Sea creatures',r'\b(fish|carp|koi|octopus|crab|lobster|whale|dolphin|shell|shells|squid|eel|turtle|seahorse|coral)\b'),
('Insects',r'\b(insect|insects|butterfly|butterflies|moth|beetle|bee|bees|dragonfly|grasshopper|spider|cicada)\b'),
('Beasts',r'\b(elephant|bull|ox|cow|deer|stag|monkey|ape|bear|wolf|fox|rabbit|hare|goat|ram|camel|boar|pig|rhinoceros|zebra|giraffe|squirrel|frog|toad|snake|serpent|lizard|crocodile)\b'),
('Monsters',r'\b(dragon|dragons|monster|demon|devil|beast|griffin|sphinx|chimera|gorgon|medusa|siren|mermaid|centaur|satyr|ghost|oni|qilin|phoenix|harpy|unicorn)\b'),
('Flowers',r'\b(flower|flowers|rose|roses|lily|lilies|tulip|iris|irises|peony|peonies|poppy|poppies|lotus|bouquet|blossom|chrysanthemum|sunflower|orchid|plant|plants|tree|leaf|leaves)\b'),
('Fruit',r'\b(fruit|fruits|apple|apples|pear|grape|grapes|peach|lemon|melon|cherries|cherry|plum|orange|pomegranate|fig|strawberr\w*|basket)\b'),
('Vessels',r'\b(vase|jar|bowl|cup|ewer|pitcher|teapot|vessel|jug|urn|amphora|bottle|flask|krater|goblet|dish|plate|chalice|censer|incense burner)\b'),
('Masks',r'\b(mask|masks)\b'),
('Skulls',r'\b(skull|skulls|skeleton|skeletons|bones|death|memento mori|vanitas)\b'),
('Gold',r'\b(gold|golden|gilt|gilded|treasure|jewel|jewelry|jewellery|pendant|crown|necklace|ornament)\b'),
('Angels & gods',r'\b(angel|angels|god|goddess|deity|buddha|bodhisattva|shiva|vishnu|krishna|guanyin|apollo|venus|cupid|amor|hermes|mercury|athena|minerva|zeus|jupiter|nymph|muse)\b'),
('Ships',r'\b(ship|ships|boat|boats|vessel at sea|sail|sailing|galleon|junk|canoe|steamer|yacht)\b'),
('Armour',r'\b(armor|armour|helmet|sword|shield|weapon|dagger|knight|samurai|cuirass|spear|gun)\b'),
('Dancers',r'\b(dance|dancer|dancers|dancing|ballet|ballerina)\b'),
('Music',r'\b(music|musician|lute|guitar|violin|harp|flute|drum|piano|singer|singing|instrument)\b'),
]
names=[t for t,_ in TH]; rx=[re.compile(r,re.I) for _,r in TH]
def col(i):
  for p in (D+'sm/'+i+'.jpg',):
    if os.path.exists(p) and os.path.exists(D+'masks/'+i+'.png'):
      a=np.asarray(Image.open(p).convert('RGB')).astype(float)
      m=np.asarray(Image.open(D+'masks/'+i+'.png').convert('L').resize((a.shape[1],a.shape[0])))>128
      if m.sum()>20:
        c=a[m].mean(0); return '#%02X%02X%02X'%tuple(int(x) for x in c)
  pl=(meta.get(i) or {}).get('pal5') or []
  return pl[min(2,len(pl)-1)] if pl else '#777777'
out={}
for i,r in raw.items():
  if not r.get('ok') or i not in meta: continue
  m=meta[i]; txt=' '.join([m['t'],m['s'],m['tags']])
  # title and see first: tags only weak
  ts=[k for k,x in enumerate(rx) if x.search(m['t']+' '+m['s'])]
  if m['mg']=='Sculpture' and 2 not in ts: ts.append(2)
  out[i]={'b':r['b'],'p':r['p'],'t':sorted(ts),'c':col(i)}
js={'v':1,'themes':names,'w':out}
open(sys.argv[1] if len(sys.argv)>1 else D+'cuts.json','w').write(json.dumps(js,separators=(',',':')))
from collections import Counter
c=Counter(t for v in out.values() for t in v['t'])
print(len(out),{names[k]:n for k,n in sorted(c.items())})
