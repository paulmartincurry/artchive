P=$(python3 -c "import json;print(' '.join(map(str,json.load(open('picks.json')))))")
for i in $P; do
 [ -s obj/$i.json ] || curl -s -o obj/$i.json "https://api-zbiory.mnk.pl/api/object/$i"
 [ -s objen/$i.json ] || curl -s -H 'Accept-Language: en' -o objen/$i.json "https://api-zbiory.mnk.pl/api/object/$i"
 fp=$(python3 -c "import json;w=json.load(open('obj/$i.json'))['data']['image'];print(w['filePath']+'.'+w['extension'])")
 [ -s big/$i.jpg ] || curl -s -o big/$i.jpg "https://cdn-zbiory.mnk.pl/upload/cache/multimedia_big/$fp"
done; echo done
