import ch,json,time
Q=['Obock','Tadjoura','Djibouti 1900','Djibouti postcard','Côte française des Somalis','Danakil engraving','Afar people knife','Afar jile dagger','Tadjourah sultan','Djibouti rock art','Abourma','Djibouti carte postale',
 'Anjouan','Johanna island engraving','Mohéli','Moroni Comores','Grande Comore','Mutsamudu','Comores carte postale','Comoro Islands 19th century','Comoros door carved','Comorian mask','Comores gravure','Sultan Anjouan','Ngazidja','Comoros museum object','Mayotte gravure','Djibouti gravure','Somali coast French engraving','Comores 1900']
out={}
for q in Q:
    r=ch.search(q,100); print(q,len(r),flush=True)
    for k,v in r.items(): out.setdefault(k,v)
    time.sleep(4)
json.dump(out,open('s.json','w'),ensure_ascii=False,indent=0)
