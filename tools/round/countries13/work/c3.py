import json,os,urllib.request,urllib.parse,time,re
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
want={'eritrea':r'adi alauti con pitture|sfinge di adi gramaten|incensiere da keskesse|Figuretta reale','kuwait':r'Antiquities of Failaka island 0[123]|Archaeological sites in Failaka Island (1|10|12|14)\.jpg|Ancient archaeological sites on Failaka Island\.jpg','qatar':r'Archaelogical site of Al Zubarah 0[1357]|Zubara castel|Oldzubarahtower|Desertedtownzubarah','djibouti':r'Balho','tuvalu':r'TROOST|double canoe','nauru':r'Ornament|Old Nauruan|Nauruan people\.jpg|Fishing on Nauru','maldives':r"Male' Hukuru Miskiy [1234]\.jpg|Friedhof 0[1-4]",'burundi':r'Tervuren|Africa Museum|Afrique centrale|Cuenco|Couteau'}
L=[]
for k,p in want.items():
    d=json.load(open('ch/%s.json'%k)); n=0
    for f,v in d.items():
        if re.search(p,f) and min(v['w'],v['h'])>=600:
            if k=='eritrea' and 'adi alauti' in f:
                n+=1
                if n>8: continue
            L.append((k,f,v['w'],v['h']))
json.dump(L,open('picks3.json','w'),ensure_ascii=False,indent=0)
print(len(L),flush=True)
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>500: return True
    for i in range(5):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); open(p,'wb').write(d); return True
        except Exception as e: print('ERR',p,str(e)[:60],flush=True); time.sleep(25+15*i)
    return False
for i,(k,f,w,h) in enumerate(L):
    get('https://commons.wikimedia.org/w/index.php?title='+urllib.parse.quote(f)+'&action=raw','fp/%02d.txt'%i); time.sleep(2)
    ok=get('https://commons.wikimedia.org/w/thumb.php?f='+urllib.parse.quote(f[5:])+'&w=1000','im/c_%02d.jpg'%i)
    print(i,k,f[:60],ok,flush=True); time.sleep(18)
print('DONE',flush=True)
