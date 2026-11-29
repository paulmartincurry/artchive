import json,subprocess,time
out=[];frm=0
while True:
    b=json.dumps({"searchTerm":"","type":"ARTWORK","filters":{"is_open_access":True},"size":100,"from":frm})
    r=subprocess.run(['curl','-s','-m','60','-X','POST','-H','Content-Type: application/json','-d',b,'https://collections.discovernewfields.org/api/search'],capture_output=True,text=True).stdout
    try: j=json.loads(r)
    except Exception: print('bad',frm,r[:100]); time.sleep(10); continue
    rs=j['results']
    if not rs: break
    out+=rs; frm+=100
    if frm%1000==0: print(frm,j['total'],flush=True)
    time.sleep(1.5)
json.dump(out,open('pool.json','w'))
print(len(out))
