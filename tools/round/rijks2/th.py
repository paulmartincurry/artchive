import json,os,urllib.request,concurrent.futures as cf,time
d=json.load(open('/home/claude/r100/imgs.json'))
def one(kv):
    i,u=kv
    p=f'th/{i}.jpg'
    if not u or os.path.exists(p): return
    for k in range(3):
        try:
            b=urllib.request.urlopen(u.replace('/full/max/','/full/300,/'),timeout=60).read()
            open(p,'wb').write(b); return
        except Exception: time.sleep(3)
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(one,d.items()))
print(len(os.listdir('th')))
