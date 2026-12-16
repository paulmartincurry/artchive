import sys,json,urllib.parse,time
sys.path.insert(0,'/home/user/artchive/tools')
import sources as S
T=['Monaco','Muscat','IJsland','Reykjavik','Montenegro','Cetinje','Tonga','Bahama','Nassau','Madagaskar','Mozambique','Samoa','Barbados','Nicaragua','Bosnië','Sarajevo','Mostar','Macedonië','Moldavië','Vaticaan','Liechtenstein','San Marino','Antigua','Grenada','St. Lucia','St. Vincent','Oman','Bahrein','Fiji','Nieuwe Hebriden','Mekka','Djeddah']
out={}
for t in T:
    j=S.get('https://data.rijksmuseum.nl/search/collection?'+urllib.parse.urlencode({'title':t,'imageAvailable':'true'})) or {}
    ids=[x['id'] for x in j.get('orderedItems',[])][:30]
    print(t,j.get('partOf',{}).get('totalItems'),flush=True)
    rs=[]
    for i in ids:
        try:
            r=S.rijks_record(i)
            if r: rs.append(r);print('  ',r['title'][:70],'|',r['maker'][:30],'|',r['date'],flush=True)
        except Exception as e: print('  err',e,flush=True)
    out[t]=rs;json.dump(out,open('rk14.json','w'),ensure_ascii=False)
print('DONE')
