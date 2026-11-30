import json,subprocess,time
out=[]
for p in range(1,79):
    r=subprocess.run(['curl','-s',f'https://cyfrowe-api.mnw.art.pl/api/search/Object/page/{p}?filter%5Bcopyrights%5D%5B%5D=500&filter%5Btypes%5D%5B%5D=116727&maxPerPage=100'],capture_output=True,text=True)
    try: out+=json.loads(r.stdout)['data']['items']
    except Exception as e: print('fail',p,r.stdout[:100])
    time.sleep(1)
json.dump(out,open('pool.json','w'),ensure_ascii=False); print(len(out))
