import json,os,sys
from sheet import sheet
C=[d for d in json.load(open('cand2.json')) if d['pd']]
a,b=int(sys.argv[1]),int(sys.argv[2])
C=[d for d in C if a<=int(d['k'][1:])<b and os.path.exists(f"th/{d['k']}.jpg")]
os.makedirs('sh',exist_ok=True)
for s in range(0,len(C),15):
    it=[(f"{d['k'][1:]} {d['artist'].split()[-1][:9]} {d['inc']} {d['title'][:22]}",f"th/{d['k']}.jpg") for d in C[s:s+15]]
    sheet(it,f"sh/{C[s]['k']}.jpg",cols=5,cell=300)
    print(f"sh/{C[s]['k']}.jpg",len(it))
