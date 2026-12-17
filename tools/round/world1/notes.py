"""Notes for the round, each fact an exact string from the edition the text came from. Writes w/notes/m.json and
w/src/<id>.txt (the paragraphs of the edition that hold the evidence) for tools/notes/apply.py."""
import json,os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__)); G=os.environ.get('WORLD_G','/home/claude/world/g')
sq=lambda s: re.sub(r'\s+',' ',s).strip()
dry={ (w['title'],w['artist']):w for w in json.load(open(HERE+'/dry.json'))}
def wid(t): 
    h=[w for (tt,a),w in dry.items() if tt.startswith(t)]; assert len(h)==1,t; return h[0]
N=[
 ('The Nightingale with Drops',74883,"Gertrude Bell’s note to this poem says Hafiz wrote it on the death of his son.",["Hafiz wrote this poem upon the death of his son."]),
 ('My Lady, That Did Change',74883,"Bell’s note says the poem is said to have been written on the death of the poet’s wife.",["This poem is said to have been written by Hafiz upon the death of his"]),
 ('The Bustan — A Moth',60471,"A moth is told to keep away from the candle and answers that it burns because it loves. The story is from the Bustan’s chapter on love. Sadi wrote the book after thirty years of travel.",["CONCERNING LOVE","extending over a period of thirty years, in the course of which he"]),
 ('The Bustan — A Raindrop',60471,"The Bustan, or Garden, is one of twenty-two works by Sadi. This story of a raindrop that becomes a pearl opens its chapter on humility.",["If among the twenty-two works with which Sadi enriched the literature of","CONCERNING HUMILITY"]),
 ('The Bustan — Sorrow',60471,"A sage speaks to a man tearing his clothes over a death. It comes from the chapter on repentance. Sadi says he wrote the Bustan so as not to return to his friends at Shiraz empty-handed.",["CONCERNING REPENTANCE","wishing, as he tells us, to return empty-handed to his friends at Shiraz,"]),
 ('Lāmiyyat',37985,"Shanfará of Azd was a brigand, an outlaw and a swift runner. In this ode he names a wolf, a leopard and a hyena as his comrades, then his bow. Nicholson translated the passage for his history of Arabic literature in 1907.",["As types of the ideal Arab hero we may take Shanfará of Azd and his","Both were brigands, outlaws,","First edition (T. Fisher Unwin) 1907, reprinted 1914, 1923"]),
 ('Bury Me Not',37985,"Shanfará’s tribe cast him out when enemies came seeking vengeance for the blood he had spilt. Nicholson gives these lines as what he said on leaving.",["On quitting his tribe, who cast him out when they were threatened on all","sides by enemies seeking vengeance for the blood that he had spilt,"]),
 ('Song of Vengeance',37985,"The poet is called to avenge his uncle, killed by the tribesmen of Hudhayl. The song is usually given to Ta’abbaṭa Sharran, though some call it a forgery by Khalaf al-Aḥmar. Goethe read it in a Latin translation and published a German version.",["The poet tells how he was summoned to avenge his uncle, slain by the","shall now attempt to render in English verse is usually attributed to","although some pronounce it to be a forgery by","Latin translation, published a German rendering, with some fine"]),
 ('My Death',54036,"The speaker goes through his own funeral, from the shroud to the grave. Bedros Tourian was born in 1852 and died in 1872.",["Bedros Tourian, 1852–1872—"]),
 ('Meditations in Mid-Ocean',61386,"A ship in a storm, and then the night sky doubled in the water. Judah Halevi was born at Toledo in the last quarter of the eleventh century. He died in the Orient in the middle of the twelfth.",["[Lucid thinker and melodious singer. Born at Toledo in the last","quarter of the eleventh century, and died in the Orient in the"]),
 ('A Vow to Seek Wisdom',61386,"Solomon ibn Gabirol was born at Malaga about 1021 and died at Valencia about 1058. Here he answers those who chide him for his learning.",["minds of medieval Jewry. He was born at Malaga about 1021, and died","at Valencia about 1058."]),
 ('The Talk of a Man',15932,"A man weary of life argues with his own soul over whether to kill himself. The soul holds him back by saying there will be no one to bury him properly. These lines are his answer.",["The man weary of life discusses with his soul,","kill himself or not. He is willing to do so, but is only kept from his","to bury him properly, and to see that the funerary ceremonies are duly"]),
 ('Hanalei Is a Hall',20299,"Hanalei is a rainy valley on Kauai. Emerson’s note says the chant compares it to a halau, a dance-hall, because the columns of rain seem to close the valley in like walls.",["_Halau_. The rainy valley of Hanalei, on Kauai,","is here compared to a halau, a dance-hall, apparently because","the rain-columns seem to draw together and inclose the valley"]),
]
os.makedirs(HERE+'/w/notes',exist_ok=True); os.makedirs(HERE+'/w/src',exist_ok=True); out={}; bad=0
for t,g,note,evs in N:
    w=wid(t); book=open(f'{G}/{g}.txt',encoding='utf8').read().replace('\r',''); paras=re.split(r'\n\s*\n',book); keep=[]
    for e in evs:
        h=[p for p in paras if sq(e) in sq(p)]
        if not h: print('EV MISSING',t,'|',e); bad+=1; continue
        if h[0] not in keep: keep.append(h[0])
    open(f"{HERE}/w/src/{w['id']}.txt",'w',encoding='utf8').write('\n\n'.join(keep))
    out[w['id']]={'note':note,'ev':evs,'src':f'https://www.gutenberg.org/ebooks/{g}'}
    if len(note.split())>62: print('LONG',t,len(note.split()))
json.dump(out,open(HERE+'/w/notes/m.json','w'),ensure_ascii=False,indent=0); print('notes',len(out),'bad',bad)
