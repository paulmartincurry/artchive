import json,urllib.request,urllib.parse,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
man=json.load(open('manifest.json'))
def get(u):
    for a in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read().decode('utf8','replace')
        except Exception as e:
            if getattr(e,'code',0)==404: return ''
            time.sleep(8*(a+1))
    return ''
SL=json.load(open('n/sl.json')) if os.path.exists('n/sl.json') else {}
for m in man:
    q=m['q']
    if q in SL: continue
    t=get(f'https://www.wikidata.org/wiki/Special:EntityData/{q}.json')
    try:
        e=json.loads(t)['entities'][q]; SL[q]={'sl':{k:v['title'] for k,v in e.get('sitelinks',{}).items() if k.endswith('wiki') and k not in('commonswiki',)},'desc':e.get('descriptions',{}).get('en',{}).get('value',''),
          'claims':{p:[c['mainsnak'].get('datavalue',{}).get('value') for c in e['claims'].get(p,[])] for p in ('P2048','P2049','P180','P921','P217','P1476')}}
    except Exception as ex: SL[q]={'sl':{},'err':str(ex)}
    json.dump(SL,open('n/sl.json','w'),ensure_ascii=False); time.sleep(3)
MAK={'Azim Azimzade':'Azim_Azimzade','Bahruz Kangarli':'Bahruz_Kangarli','Georges Hanna Sabbagh':'Georges_Hanna_Sabbagh','Kamal-ol-molk':'Kamal-ol-molk','Mirza Abolhassan Khan Ghaffari':"Abu'l-Hasan_Sani_al-Mulk",'Muhammad Hasan Afshar':'Muhammad_Hasan_Afshar',
 'Abdul Qadir Al Rassam':'Abdul_Qadir_Al_Rassam','Yosef Zvi Geiger':'Yosef_Zvi_Geiger','Daoud Corm':'Daoud_Corm','Harry Stratford Caldecott':'Harry_Stratford_Caldecott','Robert Gwelo Goodman':'Robert_Gwelo_Goodman','Konstantin Kapıdağlı':'Konstantin_Kapıdağlı','Levni':'Abdulcelil_Levni','Osman Hamdi Bey':'Osman_Hamdi_Bey'}
for a,t in MAK.items():
    p=f'n/wp/en_{t}.txt'
    if os.path.exists(p): continue
    x=get('https://en.wikipedia.org/w/index.php?action=raw&title='+urllib.parse.quote(t)); open(p,'w').write(x); time.sleep(1.2)
for q,v in SL.items():
    for site,t in v['sl'].items():
        lang=site[:-4]; p=f"n/wp/{lang}_{q}.txt"
        if os.path.exists(p): continue
        x=get(f'https://{lang}.wikipedia.org/w/index.php?action=raw&title='+urllib.parse.quote(t.replace(' ','_'))); open(p,'w').write(x); time.sleep(1.2)
print('NDONE')
