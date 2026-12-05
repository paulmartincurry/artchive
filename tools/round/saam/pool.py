import json,os,sys,time,urllib.parse,urllib.request
K=open(os.path.expanduser('~/.config/artchive/si_key')).read().strip()
q=sys.argv[1]; out=sys.argv[2]; R=[]
start=0
while True:
    u='https://api.si.edu/openaccess/api/v1.0/search?'+urllib.parse.urlencode({'q':q,'rows':100,'start':start,'api_key':K})
    for t in range(4):
        try: j=json.load(urllib.request.urlopen(u,timeout=90)); break
        except Exception as e: print('err',e); time.sleep(10)
    rows=j['response']['rows']
    R+=rows; start+=100
    if start%2000==0: print(start,len(R),flush=True)
    if not rows or start>=j['response']['rowCount']: break
    time.sleep(0.6)
json.dump(R,open(out,'w')); print('done',len(R))
