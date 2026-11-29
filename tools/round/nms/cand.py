import json,re
F=json.load(open('files.json'))
WANT=['Carl Larsson','Anders Zorn','Bruno Liljefors','Ernst Josephson','Eugène Jansson','August Strindberg','Richard Bergh','Karl Nordström','Nils Kreuger','Helmer Osslund','Anna Boberg','Carl Fredrik Hill','Ivar Arosenius','August Malmström','Gustaf Cederström','Marcus Larson','Georg von Rosen','Carl Gustaf Hellqvist','Nils Forsberg','Hanna Pauli','Carl Wilhelmson','Olof Sager-Nelson','Jenny Nyström','Hugo Birger','Pierre Jacques Volaire','Louis Jean Desprez','François Boucher','Jean Siméon Chardin','Lucas Cranach d.ä.','Jean-Baptiste Oudry','Gustave Courbet','Jan Bruegel d.ä.','Jan Fyt','Hubert Robert','Elias Martin','Pehr Hilleström d.ä.','Alexander Roslin','Carl Skånberg','Per Ekström','Eva Bonnier','Oscar Björck','Laurits Andersen Ring','Albert Edelfelt','Johan Fredrik Höckert','Egron Lundgren','Kilian Zoll','Hugo Salmson','Alfred Wahlberg','Carl Johan Fahlcrantz','Adolf Ulrik Wertmüller','Willem van de Velde the Younger','Adam Willaerts']
C=[]; small={}
from collections import Counter
art=Counter()
for n in F:
    t=n.replace('_',' ')
    m=re.search(r'\(([^()]+)\) - Nationalmuseum - \d+',t); a=m.group(1) if m else '?'
    art[a]+=1; small.setdefault(a,[]).append(n)
for a,ns in small.items():
    if a in WANT or (a!='?' and len(ns)<=5 and a not in('anonymous','Okänd')): C+=ns
json.dump(C,open('cand.json','w')); print(len(C))
# print small-artist names to judge
print(sorted(a for a,ns in small.items() if len(ns)<=5)[:400])
