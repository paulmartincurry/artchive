import json,subprocess,re,html,time,os,sys
C=json.load(open('cand.json'))
idx=[0,10,11,12,15,18,30,35,45,52,53,61,62,63,66,68,72,85,88,97,106,107,111,117,128,129,142,152,162,174,176,178,189,191,199,215,244,247,277,278,280,283,302,335,351,376,394,409,414,417,427,432,436,445,449,451,454,461,464,465,471,474,296,341,370,358,307,289,250,269,104,140,143,334,251,241,84,2,14,1050,1073,1075,1083,1085,1091,1092,1104,790,740,737]
os.makedirs('pg',exist_ok=True); out={}
B='https://dams.birminghammuseums.org.uk/assetbank-birminghammuseums/action/viewAsset?id='
def field(t,name):
    m=re.search(r'\| '+name+r' \|[ |]*([^|]+?) \|',t); return m.group(1).strip() if m else ''
for i in idx:
    k=C[i][0]; f=f'pg/{k}.html'
    if not os.path.exists(f) or os.path.getsize(f)<5000:
        subprocess.run(['curl','-s','-L','-m','40','-b','jar.txt','-c','jar.txt','-o',f,B+k]); time.sleep(0.7)
    s=open(f,errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' | ',t)))
    a=t.find('| Details |'); b=t.find('Audit Information'); body=t[a:b]
    parts=[p.strip() for p in body.split('|') if p.strip() and p.strip() not in('Show more','Show less','Details','/')]
    out[k]={'i':i,'parts':parts}
    print(i,k,' ¦ '.join(parts)[:330])
json.dump(out,open('meta.json','w'))
