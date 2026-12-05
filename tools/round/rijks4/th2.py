import json,os,subprocess,concurrent.futures as cf
d=json.load(open('imgs.json'))
def one(kv):
    i,u=kv; p=f'th/{i}.jpg'
    if not u or os.path.exists(p): return
    subprocess.run(['curl','-s','-m','60','-o',p,u.replace('/full/max/','/full/300,/')])
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(one,d.items()))
print(len(os.listdir('th')))
