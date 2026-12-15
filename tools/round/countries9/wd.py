import json,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)','Accept':'application/sparql-results+json'}
C={'Trinidad and Tobago':'Q754','Iceland':'Q189','Bosnia and Herzegovina':'Q225','North Macedonia':'Q221','Montenegro':'Q236','Moldova':'Q217','Namibia':'Q1030','Libya':'Q1016','Togo':'Q945','Malawi':'Q1020','Rwanda':'Q1037','Chad':'Q657','Saudi Arabia':'Q851','Senegal':'Q1041','Paraguay':'Q733','Nicaragua':'Q811','Bahamas':'Q778','Barbados':'Q244','Guyana':'Q734','Luxembourg':'Q32','Malta':'Q233','Kazakhstan':'Q232','Belarus':'Q184','Georgia':'Q230','Slovenia':'Q215','Croatia':'Q224','Lithuania':'Q37','Latvia':'Q211','El Salvador':'Q792','Honduras':'Q783','Haiti':'Q790','Albania':'Q222','Kosovo':'Q1246','Cyprus':'Q229','Suriname':'Q730','Martinique':'Q17054','Greenland':'Q223','Faroe Islands':'Q4628','Dominican Republic':'Q786','Costa Rica':'Q800','Panama':'Q804','Ecuador':'Q736','Bolivia':'Q750','Tunisia':'Q948','Syria':'Q858','Iraq':'Q796','Jordan':'Q810','Armenia':'Q399','Azerbaijan':'Q227'}
import os
out=json.load(open('wd.json')) if os.path.exists('wd.json') else {}
for n,q in C.items():
    if n in out: continue
    ok=False
    sp=f'''SELECT ?w ?wLabel ?img ?m ?mLabel ?dod ?inc ?collLabel ?links WHERE {{
 ?w wdt:P31 wd:Q3305213; wdt:P18 ?img; wdt:P170 ?m.
 {{ ?m wdt:P27 wd:{q} }} UNION {{ ?m wdt:P19/wdt:P17 wd:{q} }}
 ?m wdt:P570 ?dod. FILTER(YEAR(?dod)<1956)
 OPTIONAL{{?w wdt:P571 ?inc}} OPTIONAL{{?w wdt:P195 ?coll}} OPTIONAL{{?m wikibase:sitelinks ?links}}
 SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,fr,de,es,ru,sl,hr,lt,lv,ka,is,mk,sr,ro". }} }} LIMIT 3000'''
    for a in range(3):
        try:
            r=json.loads(urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?'+urllib.parse.urlencode({'query':sp}),headers=UA),timeout=120).read())['results']['bindings']; ok=True; break
        except Exception as e: print(n,'ERR',str(e)[:60]); r=[]; time.sleep(70)
    seen={}; 
    for b in r:
        k=b['w']['value']
        seen.setdefault(k,{x:b[x]['value'] for x in b})
    if not ok: continue
    out[n]=list(seen.values()); json.dump(out,open('wd.json','w'),ensure_ascii=False)
    import collections
    mk=collections.Counter(x['mLabel'] for x in out[n])
    print(n,len(out[n]),mk.most_common(8),flush=True); time.sleep(62)
json.dump(out,open('wd.json','w'),ensure_ascii=False)
