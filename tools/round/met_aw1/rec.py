import json,subprocess,sys,os,re
from concurrent.futures import ThreadPoolExecutor
ids=json.load(open(sys.argv[1]))
s=open('/home/claude/artchive/data/works.js',encoding='utf8').read()
have=set(map(int,re.findall(r'metmuseum\.org/art/collection/search/(\d+)',s)))
todo=[i for i in ids if i not in have and not os.path.exists(f'obj/{i}.json')]
print(len(ids),len(have&set(ids)),len(todo))
def g(i):
    r=subprocess.run(['curl','-s','-m','40',f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}'],capture_output=True,text=True).stdout
    try:
        j=json.loads(r)
        if 'objectID' in j: open(f'obj/{i}.json','w').write(r)
    except Exception: pass
with ThreadPoolExecutor(6) as ex: list(ex.map(g,todo))
print(len(os.listdir('obj')))
