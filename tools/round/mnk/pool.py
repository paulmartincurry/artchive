import json,subprocess,time
out=[]
for p in range(1,30):
    r=subprocess.run(['curl','-sg',f'https://api-zbiory.mnk.pl/api/search/Object/page/{p}?maxPerPage=100&filter[copyrights][]=74188&filter[types][]=100489'],capture_output=True,text=True).stdout
    d=json.loads(r)['data']; out+=d['items']
    if p>=d['paginatorDetails']['totalPagesCount']: break
    time.sleep(1)
json.dump(out,open('search.json','w'),ensure_ascii=False); print(len(out))
