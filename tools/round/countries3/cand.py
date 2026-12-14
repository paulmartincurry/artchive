import json,collections,re,os,urllib.parse
import pool
from collections import Counter
W=pool.W
site=collections.defaultdict(Counter)
for w in W:
    if w.get('itemType')=='art' and w.get('country'): site[w.get('artist')][w['country']]+=1
CAP={
'Russia':{'Ilya Repin':12,'Ivan Aivazovsky':10,'Isaac Levitan':12,'Vasily Polenov':8,'Viktor Vasnetsov':8,'Valentin Serov':10,'Arkhip Kuindzhi':8,'Vasily Vereshchagin':8,'Mikhail Vrubel':8,'Ivan Kramskoi':6,'Fyodor Vasilyev':4,'Karl Bryullov':5,'Vasily Perov':6,'Boris Kustodiev':8,'Dmitry Levitzky':4,'Vladimir Borovikovsky':5,'Ivan Shishkin':6,'Vasily Surikov':5,'Kazimir Malevich':8,'Nikolai Yaroshenko':4,'Léon Bakst':4,'Marie Bashkirtseva':4,'Nikolai Dmitriyevich Kuznetsov':3,'Rufin Sudkovsky':2,'Henryk Siemiradzki':0},
'Ukraine':{'Taras Shevchenko':6,'Oleksandr Murashko':8,'Mykola Pymonenko':6,'Serhii Vasylkivsky':5,'Ivan Trush':4,'Oleksa Novakivsky':3,'Mykhailo Boychuk':2,'Fedir Krychevsky':3,'Abraham A. Manievich':3},
'Ireland':{'William Orpen':14,'Daniel Maclise':6,'Francis Danby':5,'William Mulready':5,'James Barry':5,'Walter Osborne':10,"Roderic O'Conor":8,'Nathaniel Hone the Elder':3,'Nathaniel Hone the Younger':4,'Norman Garstin':4,'Charles Jervas':2,'Hugh Douglas Hamilton':3,"James Arthur O'Connor":4,'George Barret, Sr.':3,"Aloysius O'Kelly":4,'Henry Jones Thaddeus':3,'Joseph Malachy Kavanagh':2,'Sarah Purser':3,'Thomas Hickey':2,'William Ashford':2,'Helen Mabel Trevor':2,'Sarah Cecilia Harrison':2,'Augustus Nicholas Burke':2,'Frederic William Burton':3,'Paul Henry':0},
'Northern Ireland':{'John Lavery':12,'John Butler Yeats':5,'Andrew Nicholl':2,'Hugh Frazer':1},
'Wales':{'Richard Wilson':12,'Gwen John':12,'James Dickson Innes':8,'Thomas Jones':8,'Christopher Williams':5,'Penry Williams':4,'Hugh Hughes':2,'William Roos':1},
'Portugal':{'José Malhoa':12,'Columbano Bordalo Pinheiro':10,'Amadeo de Souza Cardoso':10,'Adriano de Sousa Lopes':4,'António Carneiro':5,'Carlos Reis':4,'Veloso Salgado':4,'João Vaz':3,'João Marques de Oliveira':4,'José Júlio de Sousa Pinto':5,'Aurélia de Souza':5,'Artur Loureiro':3,'Ernesto Ferreira Condeixa':2,'Roque Gameiro':2,'Carlos Bonvalot':2,'Henrique Pousão':6,'António da Silva Porto':5},
'Hungary':{'László Mednyánszky':12,'Mihály Munkácsy':12,'Károly Ferenczy':10,'József Rippl-Rónai':10,'Bertalan Székely':5,'Károly Lotz':4,'Simon Hollósy':4,'Gyula Derkovits':5,'Vilmos Aba-Novák':4,'József Borsos':4,'Miklós Barabás':3,'Viktor Madarász':3,'Dezső Czigány':4,'Янош Васари':5,'Adolf Fényes':3,'Jenő Gyárfás':2,'Ádám Mányoki':2,'Károly Brocky':2,'Antal Ligeti':2,'Tivadar Csontváry Kosztka':6,'Pál Szinyei Merse':6,'Lajos Gulácsy':5},
'Czechia':{'Alphonse Mucha':10,'Jakub Schikaneder':10,'Vojtěch Hynais':4,'Václav Špála':6,'Josef Čapek':5,'Antonín Procházka':5,'Emil Orlík':4,'Joža Uprka':5,'Zdenka Braunerová':3,'František Kaván':3,'Alois Kalvoda':2,'Antonín Hudeček':3,'František Ženíšek':2,'Жорж Карс':4,'Tavík František Šimon':2,'Antonín Slavíček':5,'Max Švabinský':0,'Bohumil Kubišta':5,'Jan Preisler':4},
'Romania':{'Nicolae Grigorescu':10,'Ion Andreescu':4,'Arthur Segal':4,'Apcar Baltazar':2,'Octav Băncilă':2,'Gheorghe Tattarescu':1,'Constantin Lecca':1,'Nicolae Tonitza':1,'Ștefan Luchian':5,'Theodor Aman':4,'Sava Henția':1,'Ion Theodorescu-Sion':1},
'Bulgaria':{'Q469063':6,'Jules Pascin':6,'Жюль Паскин':6,'Jaroslav Věšín':5,'Nikola Marinov':2,'Georgi Mitov':2,'Nikola Petrov':1,'Ivan Angelov':1,'Ivan Mrkvička':2},
'Serbia':{'Uroš Predić':8,'Nadežda Petrović':2,'Uroš Knežević':1,'Stevan Todorović':1,'Poleksija Todorović':1,'Mališa Glišić':1,'Arsenije Teodorović':1,'Adam Stefanović':1,'Vidosava Kovačević':1},
'Croatia':{'Vlaho Bukovac':10,'Bela Čikoš Sesija':4,'Mato Celestin Medović':1,'Vjekoslav Karas':1,'Sava Šumanović':1,'Federiko Benković':2},
'Slovenia':{'Ivana Kobilca':8,'Anton Ažbe':6,'Ivan Grohar':5,'Matija Jama':2,'Anton Karinger':3,'Ivan Žabota':3,'Jurij Šubic':1,'Alojz Šubic':1,'Matevž Langus':1,'Anton Perko':2,'Fortunat Bergant':1},
'Lithuania':{'Mikalojus Konstantinas Čiurlionis':6,'Kanuty Rusiecki':2,'Wincenty Smokowski':1,'Yehuda Pen':4},
'Latvia':{'Janis Rozentāls':5,'Vilhelms Purvītis':3,'Jāzeps Grosvalds':4,'Johann Walter-Kurau':4,'Julius Fedders':3,'Carl Huns':2},
'Belarus':{'Ivan Khrutsky':6,'Ferdynand Ruszczyc':5,'Apollinary Goravsky':3,'Stanisław Żukowski':3,'Jazep Drazdovič':2},
'Estonia':{'Konrad Mägi':6,'Nikolai Triik':4,'Paul Raud':4,'Ants Laikmaa':2},
'Georgia':{'Niko Pirosmani':4,'Gigo Gabashvili':5},
'Armenia':{'Gevorg Bashinjaghian':5,'Vardges Sureniants':5,'Yeghishe Tadevosyan':4},
'Iceland':{'Þórarinn B. Þorláksson':2},
}
A2C={a:c for c,m in CAP.items() for a in m}
def loadp(path):
    ws={}
    for r in json.load(open(path)):
        k=r['w']['value'].split('/')[-1]
        d=ws.setdefault(k,dict(q=k,title=r.get('wLabel',{}).get('value',''),artist=r['crLabel']['value'],death=r.get('death',{}).get('value','')[:4],sl=int(r['sl']['value']),img=urllib.parse.unquote(r['img']['value'].split('FilePath/')[-1]).replace(' ','_'),coll=set(),inc=(lambda v: v if v.isdigit() else '')(r.get('inc',{}).get('value','')[:4])))
        if 'collLabel' in r: d['coll'].add(r['collLabel']['value'])
    return ws
ALL={}
files=['q/'+f for f in sorted(os.listdir('q'))]+['/home/claude/cr1/q/%s.json'%n for n in ('Russia','Ireland','Portugal','Hungary','Czechia','Romania','Bulgaria','Serbia','Croatia','Slovenia','Lithuania','Latvia','Estonia','Georgia','Armenia','Iceland','Ukraine')]
for f in files:
    for k,d in loadp(f).items():
        if k in ALL: ALL[k]['coll']|=d['coll']
        else: ALL[k]=d
L=[d for d in ALL.values() if d['artist'] in A2C and d['q'] not in pool.seen and d['img'] not in pool.havefile and pool.nk(d['title'])+'|'+pool.nk(d['artist']) not in pool.havekey and not re.fullmatch(r'Q\d+',d['title']) and d['img'].lower().endswith(('.jpg','.jpeg','.png','.tif','.tiff')) and (not d['inc'] or int(d['inc'])<=1930)]
def score(d): return d['sl']*10+(3 if d['coll'] else 0)+(4 if d['inc'] else 0)
L.sort(key=lambda d:-score(d))
per=Counter(); out=[]
for d in L:
    c=A2C[d['artist']]; cap=CAP[c][d['artist']]
    if per[d['artist']]>=cap: continue
    if not d['inc'] and d['artist'] not in ('Mikalojus Konstantinas Čiurlionis','Ivan Shishkin','Þórarinn B. Þorláksson','Niko Pirosmani'): continue
    per[d['artist']]+=1; d['c']=c; d['sitec']=dict(site.get(d['artist'],{})); d['coll']=sorted(d['coll']); out.append(d)
for i,d in enumerate(out): d['k']=f'e{i:03d}'
json.dump(out,open('cand.json','w'),ensure_ascii=False,indent=0)
open('picks.txt','w').write(' '.join(d['k'] for d in out))
print(len(out)); cc=Counter(d['c'] for d in out); print(cc)
print('missing artists:',[a for a in A2C if per[a]==0 and CAP[A2C[a]][a]>0])
print('site convention clashes:',{d['artist']:(d['c'],d['sitec']) for d in out if d['sitec'] and d['c'] not in d['sitec']})
