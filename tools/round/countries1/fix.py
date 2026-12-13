# record corrections found while reading the English Wikipedia articles for the notes
import json
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b]); by={w['id']:w for w in d}
D={'20629':('1860',1860),'20625':('1650s',1650),'20639':('1884–88',1884),'20676':('1827–28',1827),'20782':('1914–15',1914),'20879':('1899',1899),'20880':('1891',1891),'20778':('1893',1893)}
for k,(dl,y) in D.items():
    w=by['VAULT-'+k]; old=w['dateLabel']; w['dateLabel']=dl; w['yearNum']=y
    w['auditNote']+=f" Date changed from Wikidata's {old} to {dl}, as the English Wikipedia article on the painting gives it."
w=by['VAULT-20669']; w['museum']=''; w['medium']='Tempera and gouache on canvas'; w['searchTags']=w['searchTags'].replace(' lenbachhaus, munich','')
w['auditNote']+=" Holder and medium changed after reading the English Wikipedia article: the painting left the Lenbachhaus in 2023, returned to the heirs of Emanuel Lewenstein, and was later sold; it is tempera and gouache, not oil."
w=by['VAULT-20762']; w['medium']='Gouache on paper'; w['auditNote']+=" Medium as the English Wikipedia article gives it (gouache on paper)."
w=by['VAULT-20781']; w['title']='Church at Yuquot Village (The Indian Church)'; w['searchTags']=(w['searchTags']+' church at yuquot village')[:400]
w['auditNote']+=" The Art Gallery of Ontario renamed the painting Church at Yuquot Village in 2018 (English Wikipedia article); the holder's title leads and the older one follows in brackets."
w=by['VAULT-20809']; w['museum']=''; w['auditNote']+=" No holder shown: the English Wikipedia article says the painting is privately owned and was on loan to the National Gallery of Australia from 2017 to 2020."
w=by['VAULT-20863']; w['museum']='Miguel Urrutia Art Museum, Bogotá'; w['auditNote']=w['auditNote'].replace(' No public holder is shown: the record gives a private or unknown collection.','')+" Holder from the English Wikipedia article on the painting (Bank of the Republic collection, Bogotá)."
w=by['VAULT-20934']; w['auditNote']+=" The date is uncertain: Wikidata says 1885, the English Wikipedia article 1899."
open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:]); print('fixed')
