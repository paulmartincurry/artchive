from pc import P,skip
P('sc1',{
'VAULT-3666':("The canvas is stamped on the back with the name of its maker, Charles Robertson of Long Acre, London. Louis P. Church gave it to the Cooper Hewitt.",["verso: Canvas stamped with maker's name: [Charl] es Robertson / [Lon]g Acre, London","Gift of Louis P. Church"]),
'VAULT-3667':("It is inscribed on the back \"Presented 1917 / by Mr. LP Church\".",["Inscribed in graphite, verso lower center: Presented 1917 / by Mr. LP Church 386"]),
'VAULT-3646':("This is the central panel of the design, signed \"Copyright 1887 By E. VEDDER\". The American Academy of Arts and Letters gave it to the Cooper Hewitt.",["Central panel.","Signed in pastel crayon, lower center: Copyright 1887 By E. VEDDER","Gift of the American Academy of Arts and Letters"]),
'VAULT-3769':("On the back an Italian inscription describes the fight, citing Pliny, book 8, chapter 12.",["Verso: Italian inscription relating to the recto.","L(ibr)o. 8 cap. 12 – Plinio"]),
'VAULT-3492':("The selvedge is printed \"THE PEACOCK RD Nº 276170 ALSO FOR FABRICS\".",["Printed in right selvedge: \"THE PEACOCK RD Nº 276170 ALSO FOR FABRICS\"."]),
'VAULT-3488':("The base is impressed with the Rookwood cipher with fourteen flames over XV, and the shape number 2108.",["Impressed on base: Rockwood cipher with 14 flames over XV; 2108"]),
'VAULT-3689':("The scene takes in the Doge's Palace, the library, the campanile of St. Mark's and the Mint. The sections are taped along one edge to a folding card mount.",["Palace of the Doges on right, library on left. Also the campanile of St. Marks, the Mint, and a church. Right edge of each section taped to folding cardboard mount"]),
'VAULT-4176':("The ribbon below the picture is inscribed in gold ink \"Sanctus Josephus\".",["Below, an inscriptional ribbon, inscribed (in gold ink): ''Sanctus Josephus''."]),
'VAULT-4127':("The Republic of France gave it to the Smithsonian American Art Museum.",["Smithsonian American Art Museum, Gift of the Republic of France"]),
'VAULT-3493':("Laura Dreyfus Barney and Natalie Clifford Barney gave it in memory of their mother, Alice Pike Barney.",["Gift of Laura Dreyfus Barney and Natalie Clifford Barney in memory of their mother, Alice Pike Barney"]),
'VAULT-4201':("The publisher's seal, Hoyeido, is at the upper left.",["Seal, upper left: Hoyeido."]),
})
import json,os
L=json.load(open('lab.json'))
done=set(json.load(open('/home/claude/w8/done.json')))
skip([v for v,u,*_ in L if ('si.edu' in u or 'cooperhewitt' in u) and v not in done and v not in ('VAULT-3666','VAULT-3667','VAULT-3646','VAULT-3769','VAULT-3492','VAULT-3488','VAULT-3689','VAULT-4176','VAULT-4127','VAULT-3493','VAULT-4201')])
