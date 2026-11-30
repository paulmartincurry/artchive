import re,json,glob,html
def g(pat,s,flags=re.S):
    m=re.search(pat,s,flags); return html.unescape(m.group(1)).strip() if m else ''
out=[]
for f in sorted(glob.glob('p*.xml'),key=lambda x:int(x[1:-4])):
    t=open(f).read()
    for rec in re.findall(r'<record>(.*?)</record>',t,re.S):
        if 'status="deleted"' in rec: continue
        oid=g(r'<identifier>oai:DE-MUS-048017:([^<]+)</identifier>',rec)
        o=dict(oid=oid)
        o['type']=g(r'<lido:objectWorkType>.*?<lido:term[^>]*xml:lang="en">([^<]*)<',rec)
        o['t_en']=g(r'<lido:appellationValue lido:pref="preferred" xml:lang="en">([^<]*)<',rec)
        o['t_de']=g(r'<lido:appellationValue lido:pref="preferred" xml:lang="de">([^<]*)<',rec)
        ev=g(r'(<lido:eventType>.*?Production.*?</lido:event>)',rec)
        o['actor']=g(r'<lido:displayActorInRole xml:lang="en">([^<]*)<',ev)
        o['actors']=re.findall(r'<lido:displayActorInRole xml:lang="en">([^<]*)<',ev)
        o['death']=g(r'lido:type="deathDate">(\d+)<',ev)
        o['date']=g(r'<lido:displayDate xml:lang="en">([^<]*)<',ev)
        o['mat']=g(r'<lido:displayMaterialsTech xml:lang="en">([^<]*)<',ev)
        o['dims']=g(r'<lido:displayObjectMeasurements xml:lang="en">([^<]*)<',rec)
        o['inv']=g(r'<lido:workID lido:type="Inventarnummer">([^<]*)<',rec)
        o['loc']=g(r'<lido:placeClassification.*?xml:lang="en">([^<]*)<',rec)
        o['acq']=g(r'Acquisition</lido:term>.*?<lido:descriptiveNoteValue xml:lang="en">([^<]*)<',rec)
        o['rights']=re.findall(r'<lido:rightsType>.*?<lido:term[^>]*>([^<]*)<',rec,re.S)
        o['credit']=re.findall(r'<lido:creditLine>([^<]*)<',rec)
        o['imgs']=re.findall(r'<lido:linkResource[^>]*>([^<]*)<',rec)
        o['link']=g(r'<lido:objectWebResource[^>]*>([^<]*)<',rec) or g(r'(https://sammlung\.staedelmuseum\.de/[a-z]{2}/werk/[^<"]*)',rec)
        out.append(o)
json.dump(out,open('all.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['type'] for o in out).most_common(8))
print(collections.Counter(' | '.join(o['rights'][:2]) for o in out).most_common(5))
print(json.dumps(out[0],ensure_ascii=False)[:1200])
