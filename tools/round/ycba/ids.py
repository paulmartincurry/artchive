import urllib.request,re,json,time
base='https://harvester-bl.britishart.yale.edu/oaicatmuseum/OAIHandler?verb=ListIdentifiers'
u=base+'&metadataPrefix=lido&set=ycba:ps'; ids=[]
while True:
    s=urllib.request.urlopen(u,timeout=60).read().decode()
    ids+=re.findall(r'<identifier>oai:tms.ycba.yale.edu:(\d+)</identifier>',s)
    m=re.search(r'<resumptionToken[^>]*>([^<]+)</resumptionToken>',s)
    if not m: break
    u=base+'&resumptionToken='+m.group(1); time.sleep(0.5)
json.dump(ids,open('ids.json','w')); print(len(ids))
