import json, os, subprocess, time
for u,n in json.load(open('thq.json')):
    fn=f'th/{n}.jpg'
    if not u or (os.path.exists(fn) and os.path.getsize(fn)>500): continue
    subprocess.run(['curl','-s','--http1.1','-m','60',u,'-o',fn]); time.sleep(1)
print('done',flush=True)
