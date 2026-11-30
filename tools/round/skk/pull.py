import json,urllib.request,time
out=[]
for fst in range(0,11600,500):
    u=f"https://expo.bsz-bw.de/skk/sammlung/selekt?mim=json&fst={fst}&len=500&srt=inventarnummer&ord=asc"
    d=json.load(urllib.request.urlopen(u,timeout=120)); out+=d['records']; print(fst,len(out),flush=True); time.sleep(1)
json.dump(out,open('all.json','w'),ensure_ascii=False)
