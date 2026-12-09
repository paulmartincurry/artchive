import json,re,html,os,time,urllib.request
P={p['oid']:p for p in json.load(open('order.json'))['pool']}
ids=json.load(open('picks10.json'))
os.makedirs('pg',exist_ok=True); os.makedirs('big',exist_ok=True); DL={}
for i in ids:
    dl=[u for u in P[i]['imgs'] if '/download' in u]; DL[i]=dl[0] if dl else ''
    link=DL[i].split('/download')[0]
    f=f'pg/{i}.html'
    if link and not os.path.exists(f):
        try: open(f,'w').write(urllib.request.urlopen(link,timeout=60).read().decode()); time.sleep(0.7)
        except Exception as e: print('fail',i,e)
    b=f'big/{i}.jpg'
    if not os.path.exists(b):
        try: open(b,'wb').write(urllib.request.urlopen(P[i]['th'],timeout=60).read())
        except Exception as e: print('failimg',i,e)
json.dump(DL,open('dl10.json','w'))
def txt(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
os.makedirs('src',exist_ok=True); n=0
for i in ids:
    f=f'pg/{i}.html'
    if not os.path.exists(f): continue
    t=open(f).read(); out=[]
    for m in re.finditer(r'<dt class="dsProperty__caption">(.*?)</dt>(.*?)</dl>',t,re.S):
        cap=txt(m.group(1)); val=txt(m.group(2))
        if len(val)>60: out.append(f'{cap}: {val}')
    for m in re.finditer(r'class="dsObjectHistory__item[^"]*">(.*?)</li>',t,re.S): out.append('History: '+txt(m.group(1)))
    for m in re.finditer(r'class="dsProperty__text[^"]*">(.*?)</div>',t,re.S):
        v=txt(m.group(1))
        if len(v)>60 and v not in ' '.join(out): out.append('Text: '+v)
    open(f'src/{i}.txt','w').write('\n'.join(out)); n+=len(' '.join(out))>300
print('with text',n)
