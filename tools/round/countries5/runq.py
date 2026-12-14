import sys,time,os
from sq import run
C={'South Africa':'Q258','Union of South Africa':'Q193619','Egypt':'Q79','Lebanon':'Q822','Turkey':'Q43','Ottoman':'Q12560','Iran':'Q794','Israel':'Q801','Mandatory Palestine':'Q193714','Palestine':'Q219060','Algeria':'Q262','Tunisia':'Q948','Morocco':'Q1028','Syria':'Q858','Iraq':'Q796','Nigeria':'Q1033','Ghana':'Q117','Kenya':'Q114','Senegal':'Q1041','Ethiopia':'Q115','Azerbaijan':'Q227','Kazakhstan':'Q232','Uzbekistan':'Q265','Zimbabwe':'Q954','Madagascar':'Q1019','Sudan':'Q1049','Libya':'Q1016','Jordan':'Q810','Saudi Arabia':'Q851','DR Congo':'Q974','Angola':'Q916','Mozambique':'Q1029','Namibia':'Q1030','Tanzania':'Q924','Uganda':'Q1036','Pakistan':'Q843','Afghanistan':'Q889','Cyprus':'Q229','Malta':'Q233'}
for n,qid in C.items():
    out=f'q/{n}.json'
    if os.path.exists(out): continue
    q='''SELECT ?w ?wLabel ?cr ?crLabel ?death ?img ?sl ?inc ?collLabel WHERE {
  ?cr wdt:P106 wd:Q1028181 ; wdt:P570 ?death . { ?cr wdt:P19 ?bp . ?bp wdt:P17 wd:%s } UNION { ?cr wdt:P27 wd:%s } .
  FILTER(YEAR(?death)<1956)
  ?w wdt:P170 ?cr ; wdt:P31 wd:Q3305213 ; wdt:P18 ?img ; wikibase:sitelinks ?sl .
  OPTIONAL { ?w wdt:P571 ?inc } OPTIONAL { ?w wdt:P195 ?coll }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en" }
}'''%(qid,qid)
    run(q,out); time.sleep(8)
print('QDONE')
