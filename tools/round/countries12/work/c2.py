import json,os,urllib.request,urllib.parse,time,re
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
want={'gambia':r'Wassu Stone Circle\.jpg|Wassu stone circles \(1\)|Wassu monolithes|shaunamullally 01|Senegambian Megaliths','mauritania':r'Decorative|Oualata 03|Oualata 05','kuwait':r'Antiquities of Failaka','maldives':r'Laquer|Idu Miskit|Mandala in Idu|Laage33|Malaafaiy|Darumavanta|Mandala8','palau':r'Necklace, sea|toluk|Pandan','eritrea':r'halskruis|makhala','eqguinea':r'calabaza|relicario','mauritius':r'View of Mauritius, 1683','djibouti':r'Asa Koma','timor':r'Textile, East Timor|Tais from East Timor|Tais\.jpg','togo':r'Vaso Ewe|Musée africain Lyon'}
L=[]
for k,p in want.items():
    for f in json.load(open('/home/claude/cr11/ch/%s.json'%k)):
        if re.search(p,f): L.append((k,f))
json.dump(L,open('picks2.json','w'),ensure_ascii=False,indent=0)
os.makedirs('fp',exist_ok=True)
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>500: return True
    for i in range(5):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); open(p,'wb').write(d); return True
        except Exception as e: print('ERR',p,str(e)[:60],flush=True); time.sleep(25+15*i)
    return False
for i,(k,f) in enumerate(L):
    get('https://commons.wikimedia.org/w/index.php?title='+urllib.parse.quote(f)+'&action=raw','fp/%02d.txt'%i); time.sleep(2)
    ok=get('https://commons.wikimedia.org/w/thumb.php?f='+urllib.parse.quote(f[5:])+'&w=1000','im/c_%02d.jpg'%i)
    print(i,k,f[:50],ok,flush=True); time.sleep(20)
print('DONE',flush=True)
