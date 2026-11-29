import json,subprocess,os,time,urllib.parse,hashlib
UA='ArtchiveBot/1.0 (https://www.paulmartincurry.com/artchive/; site maintenance, slow)'
R=json.load(open('rank.json')); K=json.load(open('key.json'))
ri=[0,1,2,19,23,24,30,34,37,43,70,78,83,88,90,91,107,108,109,112,120,122,130,133,136,140,143,152,154,155,167,169,176,179,181,187,192,197,199,201,214,216,218,221,222,225,240,243,256,262,267,273,284,286,289,290,291,293,296,299,306,307,308,321,324,326,329,340,351,353,358,365,367,368,378,380,381,385,393,411,413,415,417,419,421,439,443,444,446,450,460,463,468,469,476,484,497,514,516,518,519,527,532,537,538,539,545,558,565,566,587,599,603,607,608,609,612,622,626,627]
ki=[0,3,6,10,18,22,33,35,37,46,48,54,57,72,74,75,76,77,79,80,81,84,85,86,87,88,90,92,94,97,101,102,104,110,111,112,113,114,115,118,122,126,127,128,131,136,138,142,147,153,156,158,161,163,164,165,166,169,170,174,177,179,180,182,183,185,186,190,197,199,203,206,209,210,216,218,221,224,230,234,237,238,239,242,246,248,250,252,254,267,268,269,270,273,274,276,280,283,285,288,291,295,298,301,302,303,304,306]
P=[('r%d'%i,R[i][0]) for i in ri]+[('k%d'%i,K[i][1]) for i in ki]
seen=set(); Q=[]
for t,f in P:
    if f in seen: continue
    seen.add(f); Q.append((t,f))
json.dump(Q,open('picks.json','w')); print(len(Q),flush=True)
def get(u,p):
    for a in range(4):
        r=subprocess.run(['curl','-s','-L','-m','90','-A',UA,'-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if r=='200': time.sleep(1.5); return True
        time.sleep(30 if r=='429' else 5)
    if os.path.exists(p): os.remove(p)
    print('fail',p,flush=True); return False
for t,f in Q:
    h=hashlib.md5(f.encode()).hexdigest()[:12]; q=urllib.parse.quote(f[5:])
    if not os.path.exists(f'raw/{h}.txt'): get('https://commons.wikimedia.org/w/index.php?title=File:'+q+'&action=raw',f'raw/{h}.txt')
    if not os.path.exists(f'l/{h}.jpg'): get('https://commons.wikimedia.org/wiki/Special:FilePath/'+q+'?width=960',f'l/{h}.jpg')
print('done',flush=True)
