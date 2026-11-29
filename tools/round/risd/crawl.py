import json,subprocess,time,sys,os
def get(q,page):
    for k in range(4):
        r=subprocess.run(['curl','-s','-m','60',f'https://risdmuseum.org/api/v1/collection?{q}&items_per_page=25&page={page}'],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(8)
    return None
q=sys.argv[1]; out=sys.argv[2]; maxp=int(sys.argv[3]) if len(sys.argv)>3 else 10000
R=json.load(open(out)) if os.path.exists(out) else {}
p=0
while p<maxp:
    j=get(q,p)
    if not j: break
    for x in j: R[x['id']]=x
    p+=1
    if p%20==0: json.dump(R,open(out,'w')); print(p,len(R),flush=True)
    time.sleep(0.6)
json.dump(R,open(out,'w')); print('done',p,len(R))
