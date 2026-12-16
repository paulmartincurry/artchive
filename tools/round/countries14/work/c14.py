import json,os,urllib.request,urllib.parse,time,re
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
want={
'saudi':r'^File:(رسوم صخرية جبل ضرم 0[12]|Qasr al-Farid, Hegra \(Madain Salih\), 1st cent\. CE, Saudi Arabia \((10|5)\)|Qasr al-Farid\.jpg|Mada.in Saleh 2017)',
'belize':r'^File:(Mask Temple Lamanai 0[13]|Lamanai Mask\.jpg|Maya Incense Burner|Friese, El Castillo, Xunantunich \(7981048802\) \(cropped\)|Xunantunich frieze1|Castillo, Xunantunich 1975)',
'botswana':r'^File:(Giraffe Rock|Two Rhino|Animals Rock Art|Tsodilo Hills rock paintings1|Tsodilo hills rock paintings \()',
'iceland':r'^File:(Flateyjarbók fol\. 0122r \(cropped\)|GKS 1005 fol\., 00(05v|76r) .*cropped|Foss thorarinn|Hekla ur|Solarlag|Sumarkvold|Thorarinn thing|Björn M)',
'monaco':r'^File:(Albert Zimmermann Partie|Claude Monet - La Corniche near Monaco - Google|Claude Monet - La Baie|Douai|Franz Alt)',
'montenegro':r'^File:(Savina|Budva Holy Trinity Church 01)',
'nicaragua':r'^File:(Petroglyph on Ometepe|PetroglyphOmetepe 01|Nicaragua Ometepe)',
'vanuatu':r'^File:(Red mat from Pentecost Island, Vanuatu, Honolulu Museum of Art accession 14147|Vanuatu MHNT)',
'tonga':r'^File:(Decorated basket|Panpipes|Tapa printing|Musée d.Aquitaine|Tonga combs|Deity, whale)',
'kiribati':r'^File:(Dance ornament|Man.s dance mat|Warrior armor|Kiribati, isole|Épées)',
'samoa':r'^File:(Siapo|Kava bowl|Samoan tapa print)',
'car':r'^File:(MAAP couteau|Yangere)',
'southsudan':r'^File:(Poteau|Couteau Makaraka|South Sudan Artefact)',
'liechtenstein':r'Vaduz','sanmarino':r'.',
'oman':r'^File:(Nizwa, forte, interno, androne|Bahla Fort, Oman, 12th-15th centuries \(1\)|Bahla Fort 10|Jabr[ie]+n Castle( 0?1)?\.)',
'bahrain':r'^File:(Sceau Dilmun AO25245|Dilmun stamp seal|Kneeling rams|Double vessel)',
'madagascar':r'^File:(Aristide Maria|Mahafaly funerary post Quai Branly 71\.1965\.16\.22 n01|Poteaux fun)',
'micronesia':r'^File:(Combs, wood|Nan Madol megalithic site, Pohnpei \(Federated States of Micronesia\)( 1[02])?\.jpg|.*[Mm]ask)',
'brunei':r'^File:(Omar Ali Saifuddien Mosque in 1958|Exterior of Sultan Omar)',
'chad':r'^File:Felsbild','grenada':r'^File:(Main Mt|Huckerby)',
'palau':r'^File:(Necklace|Palau, belauan|Dilukai from|Palau Islands, Micronesia - Beam - Google Art Project( \(716434\))?\.jpg)',
'gbissau':r'^File:(Bijogo figure|Mask in the form)','eqguinea':r'^File:Botella','togo':r'^File:Kolonfigur'}
L=[]
for k,p in want.items():
    d=json.load(open('ch/%s.json'%k))
    for f,v in d.items():
        if re.search(p,f) and min(v['w'],v['h'])>=600 and not f.lower().endswith(('.svg','.pdf')): L.append((k,f,v['w'],v['h']))
json.dump(L,open('picks.json','w'),ensure_ascii=False,indent=0)
print(len(L),flush=True)
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>500: return True
    for i in range(5):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); open(p,'wb').write(d); return True
        except Exception as e: print('ERR',p,str(e)[:60],flush=True); time.sleep(25+15*i)
    return False
for i,(k,f,w,h) in enumerate(L):
    get('https://commons.wikimedia.org/w/index.php?title='+urllib.parse.quote(f)+'&action=raw','fp/%02d.txt'%i); time.sleep(2)
    ok=get('https://commons.wikimedia.org/w/thumb.php?f='+urllib.parse.quote(f[5:])+'&w=1000','im/c_%02d.jpg'%i)
    print(i,k,f[:60],ok,flush=True); time.sleep(18)
print('DONE',flush=True)
