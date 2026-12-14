import json,collections,re,os
import pool
from collections import Counter
EX={'Giovanni Battista Gaulli','Théodore Chassériau','John James Audubon','Oswald Birley','Jan Toorop','Willy Martens','Johannes Evert Hendrik Akkeringa','Johannes Janson','Floris Arntzenius','H.Th. Hesselaar','Arthur Briët','Carolina Anna Teixeira de Mattos','Karel Albert Schmidt','Jan Frank Niemantsverdriet','Henrique Bernardelli','Francis Luis Mora','Federico Beltrán Masses','Fritz Melbye','Manuel Ussel de Guimbarda','Aimée Duvivier','Henri-Joseph de Forestier','Fortuné Dufau','Didier Petit de Meurville','Julien-Michel Gué','Antoni Coll i Pi','Carlos Grethe','Mary Young Hunter','Federico del Campo','Ignacio Manzoni','John J. Peoli'}
MEX_OUT={'Ángel Zárraga','José Clemente Orozco','Fermín Revueltas Sánchez','Joaquín Clausell','Germán Gedovius','Gonzalo Carrasco Espinosa'}
CAPX={'Raden Saleh':14,'Prilidiano Pueyrredón':8,'Luis Candido Lopez':8,'Pedro Figari':8,'Gottfried Lindauer':6,'C. F. Goldie':6,'Charles Blomfield':6,'John Gully':4,'Petrus Van der Velden':8,'Frances Hodgkins':7,'Pancho Fierro':5,'José Gil de Castro':6,'Juan Luna':8,'Félix Resurrección Hidalgo':6,'Miguel Cabrera':6,'Cristóbal de Villalpando':6,'José Campeche':6}
ORDER=['Named','Argentina','Uruguay','Chile','Peru','Bolivia','Ecuador','Colombia','Venezuela','Cuba','El Salvador','Trinidad and Tobago','Philippines','Indonesia','New Zealand','Mexico']
ALL={}
for n in ORDER:
    for d in pool.load(n):
        if d['artist'] in EX or re.fullmatch(r'Q\d+',d['artist']): continue
        if n=='Mexico' and (d['artist'] in MEX_OUT or (d['death'] and int(d['death'])>1925)): continue
        if n=='Named': d['c']='Puerto Rico'
        ALL.setdefault(d['q'],d)
L=sorted(ALL.values(),key=lambda d:-(d['sl']*10+(3 if d['coll'] else 0)))
per=Counter();out=[]
for d in L:
    cap=CAPX.get(d['artist'],4 if d['c'] in('Mexico','New Zealand') else 6)
    if per[d['artist']]>=cap: continue
    per[d['artist']]+=1; d['coll']=sorted(d['coll']); out.append(d)
out.sort(key=lambda d:(ORDER.index(d['c']) if d['c'] in ORDER else 0,d['artist']))
for i,d in enumerate(out): d['k']=f'e{i:03d}'
json.dump(out,open('cand.json','w'),ensure_ascii=False,indent=0)
open('picks.txt','w').write(' '.join(d['k'] for d in out))
print(len(out),Counter(d['c'] for d in out))
