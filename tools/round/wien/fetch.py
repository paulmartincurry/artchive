import json,os,subprocess,concurrent.futures as cf,time,re
ids=json.load(open('ids.json'))
def g(i):
    f=f'pg/{i}.html'
    if os.path.exists(f) and os.path.getsize(f)>20000: return 1
    if not (os.path.exists(f) and 'refresh' in open(f).read()):
        subprocess.run(['curl','-sL','--max-time','40','-o',f,f'https://sammlung.wienmuseum.at/en/object/{i}/'])
    m=re.search(r'url=(https://sammlung\.wienmuseum\.at/en/object/[^"]+)"',open(f).read())
    if m:
        subprocess.run(['curl','-sL','--max-time','40','-o',f,m.group(1)]); time.sleep(0.2)
    return int(os.path.getsize(f)>20000)
with cf.ThreadPoolExecutor(4) as ex: print(sum(ex.map(g,ids)))
