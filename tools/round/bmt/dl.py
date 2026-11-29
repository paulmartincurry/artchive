import subprocess,re,json,os,time
B='https://dams.birminghammuseums.org.uk/assetbank-birminghammuseums'
F=['7301','8419','3114','7585','3117','10215','3467','7304','6967','3946','7359','3458','8228','8391','19716','3478','6753','15233','4075','4079','15125','3491','9438','3435','3493','6863','3112','13113','6754','8745','7327','7276','1','3948','8275','19708','8779','12366','10157','11554','20608','9453','8383','3949','7376','8386','19668','22044','3508','14960','6847','19706','19710','21407','21355']
json.dump(F,open('final.json','w'))
def curl(*a): return subprocess.run(['curl','-s','-m','180','-b','jar.txt','-c','jar.txt',*a],capture_output=True,text=True).stdout
for k in F:
    f=f'full/{k}.jpg'
    if os.path.exists(f) and os.path.getsize(f)>50000: continue
    pg=curl('-L','-o',f'pg/{k}.html',f'{B}/action/viewAsset?id={k}'); s=open(f'pg/{k}.html',errors='ignore').read()
    T=re.search(r'springCsrfToken = "([^"]+)"',s).group(1)
    subprocess.run(['curl','-s','-m','180','-b','jar.txt','-c','jar.txt','-H','Content-Type: application/json','-H','Accept: application/json','-X','POST','-d',json.dumps({"assetIds":[int(k)],"usageTypeFormatId":14,"otherDetails":"","cropInfo":None,"convertToPPT":False}),'-D','h.txt','-o','/dev/null',f'{B}/go/download/usage-type-format?_csrf={T}'])
    loc=re.search(r'(?im)^Location: (\S+)',open('h.txt').read())
    if not loc: print('noloc',k); continue
    u=loc.group(1); u=u if u.startswith('http') else 'https://dams.birminghammuseums.org.uk'+u
    subprocess.run(['curl','-s','-L','-m','240','-b','jar.txt','-c','jar.txt','-o',f,u]); print(k,os.path.getsize(f),flush=True); time.sleep(1)
