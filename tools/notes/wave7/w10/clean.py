import os,re,glob
for f in glob.glob('src/*.m.txt'):
    t=open(f).read()
    t2=re.split(r'You may also be interested|Favorite Collections',t)[0].strip()
    if t2!=t: open(f,'w').write(t2)
