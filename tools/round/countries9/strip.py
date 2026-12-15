import re,sys,json
def strip(t):
    t=re.sub(r'<ref[^>]*/>','',t); t=re.sub(r'<ref.*?</ref>','',t,flags=re.S)
    t=re.sub(r'<gallery.*?</gallery>','',t,flags=re.S)
    for _ in range(4): t=re.sub(r'\{\{[^{}]*\}\}','',t,flags=re.S)
    t=re.sub(r'\[\[(?:File|Image|Datei|Slika|Fichier|Податотека|Category|Kategorija|Catégorie)[^\]]*\]\]','',t)
    t=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',t); t=re.sub(r'\[\[([^\]]*)\]\]',r'\1',t)
    t=re.sub(r"'{2,}",'',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t.strip()
if __name__=='__main__':
    L=json.load(open('wk/log.json'))
    names=list(L)
    a,b,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    for nm in names[a:b]:
        lang,t,fn=L[nm][0]
        print('#####',nm,lang,t); print(strip(open(fn).read())[:n])
