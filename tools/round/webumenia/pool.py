import json,subprocess,time
out=[];page=1
while True:
    u=f"https://www.webumenia.sk/api/v1/items?size=100&page={page}&filter[work_type]=maliarstvo&filter[is_free]=true&filter[has_image]=true"
    s=subprocess.run(['curl','-s','-g','-m','60',u],capture_output=True,text=True).stdout
    d=json.loads(s); out+= [x['content'] for x in d['data']]
    if page>=d['last_page']: break
    page+=1; time.sleep(0.5)
json.dump(out,open('pool.json','w'),ensure_ascii=False); print(len(out))
