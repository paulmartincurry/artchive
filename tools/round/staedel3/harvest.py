import urllib.request,urllib.parse,re,time,os
tok=None;n=0
while True:
    u='https://sammlung.staedelmuseum.de/api/oai?verb=ListRecords&'+(urllib.parse.urlencode({'resumptionToken':tok}) if tok else 'metadataPrefix=lido&set=scope:graphics')
    for k in range(4):
        try: t=urllib.request.urlopen(u,timeout=180).read().decode(); break
        except Exception as e: time.sleep(10)
    open(f'g{n}.xml','w').write(t); n+=1
    m=re.search(r'<resumptionToken[^>]*>([^<]+)<',t)
    if not m: break
    tok=m.group(1); time.sleep(1)
print('pages',n)
