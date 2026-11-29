import re,html,json,time,subprocess,sys,urllib.parse
def page(fs,p):
    q='&'.join(f'f%5B{i}%5D='+urllib.parse.quote(f,safe='') for i,f in enumerate(fs))
    return subprocess.run(['curl','-s','-m','60','-L',f'https://artgallery.yale.edu/collection?{q}&page={p}'],capture_output=True,text=True).stdout
def parse(s):
    out=[]
    for m in re.finditer(r'<img src="https://media\.collections\.yale\.edu/thumbnail/yuag/obj/(\d+)".*?teaser-card__title-text" href="[^"]*/objects/(\d+)">(.*?)</a>(.*?)</div>\s*</div>',s,re.S):
        info=html.unescape(re.sub(r'<[^>]+>',' ',m.group(4))); info=re.sub(r'\s+',' ',info).strip()
        out.append((m.group(2),html.unescape(m.group(3)).strip(),info))
    t=re.search(r'([\d,]+) results',s); return out,(int(t.group(1).replace(',','')) if t else 0)
if __name__=='__main__':
    name=sys.argv[1]; fs=sys.argv[2:]; allr={}; p=0
    while True:
        r,tot=parse(page(fs,p))
        if not r: break
        for i,t,inf in r: allr[i]={'title':t,'info':inf}
        p+=1
        if p%20==0: print(name,p,len(allr),tot,flush=True); json.dump(allr,open(f'{name}.json','w'))
        time.sleep(1.2)
    json.dump(allr,open(f'{name}.json','w')); print(name,'done',len(allr),tot)
