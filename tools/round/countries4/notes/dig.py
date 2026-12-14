import json,re,os
def clean(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    t=re.sub(r'<ref[^>]*/>','',t); t=re.sub(r'<ref.*?</ref>','',t,flags=re.S)
    for _ in range(6): t=re.sub(r'\{\{[^{}]*\}\}','',t,flags=re.S)
    t=re.sub(r'\{\|.*?\|\}','',t,flags=re.S)
    t=re.sub(r'\[\[(?:File|Image|Archivo|Fichier|Datei|Файл|Ficheiro|Imagem|Fil|Kép|Soubor|Plik|Fájl|Bild|Категория|Category|Categoría|Categoria|Kategori|Kategória)[^\]]*?(\[\[[^\]]*\]\][^\]]*?)*\]\]','',t,flags=re.I)
    t=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',t); t=re.sub(r'\[\[([^\]]*)\]\]',r'\1',t)
    t=re.sub(r"'{2,}",'',t); t=re.sub(r'<[^>]+>','',t); t=re.sub(r'\[https?://\S+ ([^\]]*)\]',r'\1',t)
    t=re.sub(r'\n{2,}','\n',t); return t.strip()
o=json.load(open('sl.json')); plan=json.load(open('plan.json'))
M={x['id']:x for x in json.load(open('../manifest.json'))}
ann={}
for l in open('../ann2.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|')
    if len(p)>4: ann[int(p[0])]=p[4]
ids=sorted(o); srcmap={}
out=[]
for k in ids:
    v=o[k]; p=plan[k]; full=[]; d=[f"## {k[6:]} | {v['title']} | {v['artist']} | {v['date']} | {v['museum']} | {v['country']}","PIC: "+ann.get(M[k]['idx'],'?')]
    srcmap[k]=[]
    for n,(u,f) in enumerate(p['work']):
        c=clean(open(f,encoding='utf8').read()); full.append(c); srcmap[k].append([u,len(c)])
        d.append(f"W[{u.split('//')[1][:2]}]: "+c[:1500 if n==0 else 600].replace('\n',' '))
    for n,(u,f) in enumerate(p['maker'][:1]):
        c=clean(open(f,encoding='utf8').read()); full.append(c); srcmap[k].append([u,len(c)])
        d.append(f"M[{u.split('//')[1][:2]}]: "+c[:600 if p['work'] else 1000].replace('\n',' '))
    open(f'w/src/{k}.txt','w',encoding='utf8').write('\n\n'.join(full))
    json.dump(srcmap,open('srcmap.json','w'),ensure_ascii=False)
    out.append('\n'.join(d))
for b in range(0,len(out),24): open(f'dig/d{b//24+1:02d}.txt','w',encoding='utf8').write('\n\n'.join(out[b:b+24]))
print(len(out),[os.path.getsize('dig/'+f) for f in sorted(os.listdir('dig'))])
