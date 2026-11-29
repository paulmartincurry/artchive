import json,urllib.request,urllib.parse,sys
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
def q(**k):
    u='https://jpsearch.go.jp/api/item/search/jps-cross?'+urllib.parse.urlencode(k)
    return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())
if __name__=='__main__':
    for t in ['paint','daw','lacquer','sculpture','arts','craft','ceramic','metal']:
        a=q(**{'f-db':'cobas','f-type':t,'f-contents':'thumb','size':1})['hit']; b=q(**{'f-db':'cobas','f-type':t,'f-contents':'description','size':1})['hit']
        print(t,a,b)
    j=q(**{'f-db':'cobas','f-type':'paint','f-contents':'thumb','size':100,'from':100}); print(len(j['list']), j['list'][0]['common'].get('titleEn'))
