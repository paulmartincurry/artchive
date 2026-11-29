import json,subprocess,os,time,urllib.parse
exec(open('ann.py').read())
k=json.load(open('keep1.json'))
for i in A:
    id=k[i]; f=id.replace(':','_')
    if not os.path.exists(f'en/{f}.html'):
        subprocess.run(['curl','-s','-o',f'en/{f}.html',f'https://www.webumenia.sk/en/dielo/{id}'])
    if not os.path.exists(f'v2/{f}.json'):
        subprocess.run(['curl','-s','-o',f'v2/{f}.json',f'https://www.webumenia.sk/api/v2/items/{id}'])
    time.sleep(0.3)
