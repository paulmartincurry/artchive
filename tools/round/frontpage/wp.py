import subprocess,sys,os,time,urllib.parse,re
def wp(t,lang='en'):
    fn='/home/claude/r193/wp/'+lang+'_'+re.sub(r'[^A-Za-z0-9]+','_',t)+'.txt'
    if not os.path.exists(fn) or os.path.getsize(fn)<50:
        u=f'https://{lang}.wikipedia.org/w/index.php?title='+urllib.parse.quote(t.replace(' ','_'))+'&action=raw'
        subprocess.run(['curl','-s','-L','-m','40','-A','ArtchiveBot/1.0 (paulmartincurry.com/artchive; research)',u,'-o',fn]); time.sleep(1.2)
    return open(fn,encoding='utf8',errors='replace').read()
if __name__=='__main__':
    for t in sys.argv[1:]:
        x=wp(t); print('==',t,len(x),x[:150].replace('\n',' '))
