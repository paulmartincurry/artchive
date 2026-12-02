import json,subprocess,re,os,time,urllib.parse
K=open(os.path.expanduser('~/.config/artchive/si_key')).read().strip()
s=open('/home/claude/artchive/data/works.js').read();W=json.loads(s[s.index('['):s.rindex(']')+1]);B={w['id']:w for w in W}
L=json.load(open('lab.json'))
def get(u):
    r=subprocess.run(['curl','-s',u],capture_output=True,text=True).stdout
    try: return json.loads(r)
    except: return {}
def flat(c):
    parts=[]
    ft=c.get('freetext') or {}
    for lab,arr in ft.items():
        for x in arr: parts.append(f"[{lab}:{x.get('label','')}] {x.get('content','')}")
    return parts
n=0
for vid,u,t,*_ in L:
    if not ('si.edu' in u or 'cooperhewitt' in u) or os.path.exists(f'src/{vid}.m.txt'): continue
    a=B[vid].get('auditNote','')
    m=re.search(r'\(((?:chndm|fsg|saam|nmafa|npg|nmaahc|hmsg|nmah)_[^)\s]+)\)',a)
    row=None
    if m:
        j=get(f'https://api.si.edu/openaccess/api/v1.0/content/edanmdm:{m.group(1)}?api_key={K}')
        row=(j.get('response') or {})
    if not row or not row.get('content'):
        q=f'"{t}"'
        j=get('https://api.si.edu/openaccess/api/v1.0/search?'+urllib.parse.urlencode({'q':q,'rows':10,'api_key':K}))
        for x in (j.get('response') or {}).get('rows',[]):
            d=(x.get('content') or {}).get('descriptiveNonRepeating') or {}
            if d.get('record_link','').rstrip('/')==u.rstrip('/') or u.split('id=')[-1] in d.get('record_link','') : row=x;break
    if not row or not row.get('content'): print('miss',vid); continue
    open(f'src/{vid}.m.txt','w').write('\n'.join(flat(row['content']))); n+=1
    time.sleep(0.5)
print(n)
