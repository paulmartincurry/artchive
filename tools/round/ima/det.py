import json,subprocess,re,time,os
ids=open('cand.txt').read().split(); D=json.load(open('det.json')) if os.path.exists('det.json') else {}
for i,k in enumerate(ids):
    if k in D: continue
    s=subprocess.run(['curl','-s','-m','40',f'https://collections.discovernewfields.org/art/artwork/{k}'],capture_output=True).stdout.decode('utf8','replace')
    pay=''.join(re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>',s,flags=re.S))
    try: pay=json.loads('"'+pay+'"')
    except Exception as e: print('dec',k,e); continue
    j=pay.find('{"artwork":{')
    if j<0: print('no',k); time.sleep(3); continue
    try: o,_=json.JSONDecoder().raw_decode(pay[j:]); D[k]=o['artwork']
    except Exception as e: print('js',k,e)
    if i%50==0: json.dump(D,open('det.json','w')); print(i,flush=True)
    time.sleep(1.0)
json.dump(D,open('det.json','w')); print(len(D))
