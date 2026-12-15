import sys,json,urllib.parse
sys.path.insert(0,'/home/user/artchive/tools')
import sources as S
T=['Kaapverdische','Praia','Comoren','Anjouan','Koeweit','Kuwait','Obock','Djiboeti','Burundi','Usumbura','Nauru','Funafuti','Ellice','Qatar','Doha','Lomé','Bathurst','Fernando Po','Massaua','Asmara','Maldiven','Palau','Pelew','Mauritanië','Port Louis','Sao Thomé','Basseterre','Dili','Santiago, Kaapverd']
out={}
for t in T:
    j=S.get('https://data.rijksmuseum.nl/search/collection?'+urllib.parse.urlencode({'title':t,'imageAvailable':'true'})) or {}
    ids=[x['id'] for x in j.get('orderedItems',[])][:20]
    print('==',t,j.get('partOf',{}).get('totalItems'),flush=True)
    rs=[]
    for i in ids:
        try:
            r=S.rijks_record(i)
            if r: rs.append(r);print('  ',r['id'],r['title'][:80],'|',r['maker'][:30],'|',r['date'],flush=True)
        except Exception as e: print('  err',e,flush=True)
    out[t]=rs;json.dump(out,open('rkb.json','w'),ensure_ascii=False)
print('DONE')
