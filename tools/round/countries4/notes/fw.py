import json,urllib.request,urllib.parse,time,os,ssl,re
ctx=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
NAT={'Russia':'ru','Spain':'es','Australia':'en','Hungary':'hu','Norway':'no','Ireland':'en','Portugal':'pt','Brazil':'pt','Canada':'en','Argentina':'es','Estonia':'et','Venezuela':'es','Czechia':'cs','New Zealand':'en','Latvia':'lv','Ukraine':'uk','Philippines':'en','Armenia':'hy','Georgia':'ka','Uruguay':'es','Bulgaria':'bg','Chile':'es','Croatia':'hr','Serbia':'sr','Albania':'sq','Greece':'el','Mexico':'es','Peru':'es','Poland':'pl','Denmark':'da','Iran':'fa','Turkey':'tr','Romania':'ro','Korea':'ko','Germany':'de','France':'fr','Colombia':'es','Wales':'en','Slovenia':'sl','Lithuania':'lt','Belarus':'be','Iceland':'is','Cuba':'es','Puerto Rico':'es','Bolivia':'es','Ecuador':'es','El Salvador':'es','Indonesia':'id'}
PREF=['en','ru','de','fr','es','pt','it','uk','pl','hu','no','cs','nl','sv','ca']
def pick(d,nat,skip_en=False):
    o=[]
    if nat in d and not(skip_en and nat=='en'): o.append(nat)
    for l in PREF:
        if l in d and l not in o and not(skip_en and l=='en'): o.append(l); break
    return o[:2]
def raw(url):
    host,t=url.split('/wiki/'); fn='src2/'+__import__('hashlib').md5(url.encode()).hexdigest()+'.txt'
    if os.path.exists(fn): return fn
    u=host+'/w/index.php?title='+urllib.parse.quote(urllib.parse.unquote(t))+'&action=raw'
    for a in range(4):
        try:
            x=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30,context=ctx).read().decode()
            open(fn,'w').write(x); time.sleep(1.2); return fn
        except Exception as e: print(fn,e,flush=True); time.sleep(8*(a+1))
o=json.load(open('sl.json')); plan={}
for k,v in o.items():
    nat=NAT.get(v['country'],'en'); p={'work':[],'maker':[]}
    for l in pick(v['work'],nat): 
        f=raw(v['work'][l]); 
        if f: p['work'].append([v['work'][l],f])
    ml=pick(v['maker'],nat)
    if 'en' in v['maker'] and 'en' not in ml: ml=['en']+ml[:1]
    for l in ml:
        f=raw(v['maker'][l])
        if f: p['maker'].append([v['maker'][l],f])
    plan[k]=p
json.dump(plan,open('plan2.json','w'),ensure_ascii=False,indent=0)
print('done',len(os.listdir('src2')))
