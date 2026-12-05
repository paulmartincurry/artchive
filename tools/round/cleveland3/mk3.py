import json
N={}
def n(i,note,*ev): N[i]={'note':note,'ev':list(ev),'src':'clevelandart.org'}
n('VAULT-13649',"The page once belonged to the Maharaja of Datia. The dealer Nasli Heeramaneck later sold it to the Cleveland Museum of Art.","Maharaja of Datia","(Nasli Heeramaneck, New York, NY, sold to the Cleveland Museum of Art)")
n('VAULT-13685',"The page was in the collection of Hagop Kevorkian in New York before 1962, and was sold at Sotheby's in London in 1977 with the manuscripts and miniatures of the Kevorkian Foundation.","Collection of Hagop Kevorkian (1872–1962), New York, before 1962","Sotheby’s, London, Highly Important Oriental Manuscripts and Miniatures: The Property of the Kevorkian Foundation, 2 May 1977")
n('VAULT-13724',"The painting was in the collection of Paul Périer in Paris and was sold at his sale on 19 December 1846. Mr. and Mrs. Noah L. Butkin of Cleveland later owned it and left it to the museum in 1980.","Paul Périer, Paris. His collection sale, Paris, 19 December 1846 (lot 2), Le bon Samaritain","Mr. and Mrs. Noah L. Butkin, Cleveland. Bequeathed to the CMA in 1980.")
n('VAULT-13745',"The painting was sold to the Cleveland Museum of Art by Ananda K. Coomaraswamy.","Ananda K. Coomaraswamy [1877-1947], Boston, MA, sold to the Cleveland Museum of Art")
n('VAULT-13671',"The painting was once owned by O. C. Gangoly, and was later sold to the Cleveland Museum of Art by John D. MacDonald of Cambridge, Massachusetts.","O.C. [Ordhendra Coomar] Gangoly [1881-1974]","(John D. MacDonald, Cambridge, MA, sold to the Cleveland Museum of Art)")
n('VAULT-13687',"The woman in the foreground is making sandalwood paste.","The woman in the foreground is making sandalwood paste.")
n('VAULT-13679',"Balarama and Krishna, the divine brothers, are painted as mirror images of each other.","Here a divine sibling pair, Balarama and Krishna, are portrayed as mirror images of one another.")
n('VAULT-13789',"The print was in the collection of Charles B. Eddy and passed through Yamanaka & Co.","Charles B. Eddy Collection / Yamanaka & Co.")
json.dump(N,open('notes/n3.json','w'),ensure_ascii=False,indent=0);print(len(N))
