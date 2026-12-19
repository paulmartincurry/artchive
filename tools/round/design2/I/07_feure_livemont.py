# Georges de Feure (Paris) and Henri Privat-Livemont (Brussels).
FE='Georges de Feure'
D.update(mr=EU, region='France (Paris)', emo='Longing', sj='MG', rights=pd('Georges de Feure died in 1943'), score=215,
  kind='poster, art nouveau, belle époque, lithograph, graphic design, 1890s, french poster')
BNF='Bibliothèque nationale de France'
FB=W(FE,'Georges Joseph van Sluijters was born in 1868 in Paris, but in 1870 he moved to The Hague where he would grow up.')
FC=W(FE,'He was however influenced by Jules Chéret in his posters for the café concert'); FBING=W(FE,"became the key designer of Siegfried Bing for L'Art Nouveau")
FP=W(FE,'He died in poverty at the age of 75 years in Paris.'); FCN=W(FE,'created theatre designs for Le Chat Noir cabaret and posters'); FAK=W(FE,'which he did however leave very quickly for Paris in 1889')

E(700,'Casino de Paris: Edmée Lescot, Cosmopolitan Singer (Casino de Paris. Edmée Lescot, chanteuse cosmopolite)',FE,'1890',1890,'Color lithograph',
  'singer, dancers, costumes, spanish dress, medallion portrait, café-concert, casino de paris',
  "The singer Edmée Lescot appears twice in costume, once lifting a red skirt and once in a yellow Spanish dress with a tambourine. A small photograph-like portrait of her sits in a medallion below. The sheet is 130 cm tall.",
  [RX('Casino de Paris. Edmée Lescot chanteuse cosmopolite'),RX(r'date = 1890'),RX(r'Size\|unit=cm\|width=130\|height=9\d')],museum=BNF,orig='Casino de Paris. Edmée Lescot, chanteuse cosmopolite',emo='Whimsy',
  an="The file gives the size with width and height swapped; the sheet is upright, so 130 cm is its height.")

E(702,'Chimeras and Grimaces: Songs by Xavier Privas (Chimères et grimaces, chansons de Xavier Privas)',FE,'1897',1897,'Color lithograph',
  'woman, black hair, flowers, lyre shape, yellow, sheet music, songs',
  "A woman's face looks out from a yellow shape like a lyre, with a mass of black hair and pale flowers piled on her head. The poster sold ten songs by Xavier Privas with a cover and ten lithographs by de Feure.",
  [RX('chansons de Xavier Privas, dix chansons avec couverture et dix lithographies de G. de Feure'),RX(r'date = 1897')],museum=BNF,orig='Chimères et grimaces, chansons de Xavier Privas',dims='80 × 60 cm')

E(705,'Original Lithographs, Album No. 2 (Lithographies originales)',FE,'1896',1896,'Color lithograph',
  'woman, feathered hat, prints, portfolio, bow, green, collector',
  "A woman in a huge black feathered hat and a white bow leans over a table and looks through a portfolio of prints. An ink bottle stands at her elbow. De Feure was born in Paris in 1868 and grew up in The Hague.",
  [RX('Lithographies Originales, Album Nº 2, 1896'),FB],orig='Lithographies originales',score=225)

E(707,'Paris-Almanach',FE,'1894',1894,'Color lithograph',
  'woman, yellow hat, fur trim, reading, crowd, top hats, almanac, bookshop',
  "A woman in a yellow hat and a green coat trimmed with fur holds an open booklet. Behind her a crowd of men in top hats presses up against a shop front. The publisher was Sagot, and the Musée Carnavalet dates it 1894.",
  [RX('En 1894'),RX('musee-carnavalet')],museum='Musée Carnavalet, Paris',score=225,
  an="Sagot is read from the lettering on the sheet (Édité par Sagot).")

E(710,'Jane Derval, Folies-Bergère',FE,'ca. 1900',1900,'Color lithograph',
  'dancer, red dress, butterflies, folies-bergère, black hair, music hall',
  "Jane Derval stands with a hand on her hip in a red dress. Its train spreads across the bottom of the sheet, patterned with butterflies and flowers. Her name and Folies-Bergère are lettered in pale capitals on gray. De Feure's music hall posters owe something to Jules Chéret.",
  [RX('Affiche Jane Derval'),RX(r'date = 1900'),FC],museum=BNF,score=225,emo='Resolve')

E(711,"L'Horloge",FE,'ca. 1900',1900,'Color lithograph',
  'woman, bare shoulders, blue gown, fan, fireworks, café-concert, lettering',
  "A woman with bare shoulders leans back in a blue gown under the name of the café-concert, which is lettered in swollen orange and white capitals. Red light and sparks fill the night behind her.",
  [RX("Affiche L'Horloge"),RX(r'date = 1900')],museum=BNF)

E(712,'La Dépêche',FE,'ca. 1900',1900,'Color lithograph',
  'woman, newspaper, feathered hat, boa, tall format, newspaper poster',
  "A tall woman in a feathered hat and a white boa reads the newspaper, on a very narrow upright sheet. The lettering says the paper will appear from 1 March in six, eight, ten and twelve pages.",
  [RX('Affiche La Dépeche'),RX(r'date = 1900')],museum=BNF,
  an="The lettering is read from the sheet.")

E(713,'Le Diablotin',FE,'ca. 1900',1900,'Color lithograph',
  'woman, devil, feather boa, reeds, orange, magazine poster, brussels',
  "A woman in a black hat and feather boa lifts her orange skirt as she steps through tall reeds, with an orange devil grinning behind her. The lettering advertises an illustrated literary paper sold in Brussels and Paris.",
  [RX('Affiche Le Diablotin'),RX(r'date = 1900')],museum=BNF,emo='Dark Humor',sj='DB',score=225)

E(714,'Léo-Bert, Européen',FE,'ca. 1900',1900,'Color lithograph',
  'man, back view, black suit, silhouette, reaching, music hall, tall format',
  "A man in black is seen from behind, striding away and reaching up to the board that carries his name. He is nearly a silhouette on the pale sheet. De Feure also designed for the Chat Noir cabaret.",
  [RX('Affiche Léo-Bert'),RX(r'date = 1900'),FCN],museum=BNF,score=225)

E(729,'Marjolaine',FE,'1896',1896,'Color lithograph',
  'woman, long dress, flames, night, tall format, cabaret, lettering',
  "A woman in a long pale dress stands with her head turned away, and orange flame streams behind her across a dark blue sky. The sheet is 188 cm tall and only 65 wide. The Bibliothèque nationale files it under cabarets and actresses.",
  [RX('Marjolaine : \\[affiche\\] / De Feure'),RX(r'date = 1896'),RX(r'width=188\|height=65'),RX('Cabarets Actrices')],museum=BNF,dims='188 × 65 cm',
  an="The file gives the size with width and height swapped; the sheet is upright.")

PL='Henri Privat-Livemont'
D.update(mr=EU, region='Belgium (Brussels)', emo='Longing', sj='MG', rights=pd('Henri Privat-Livemont died in 1936'), score=220,
  kind='poster, art nouveau, advertising, lithograph, graphic design, 1890s, belgian poster')
PB=W(PL,'Livemont was born in Schaerbeek, Brussels, on 9 October 1861'); PP=W(PL,'spend time in Paris, where he remained 1883–1889')
PS=W(PL,'returned to Schaarbeek to work as a painter and interior designer, establishing his own studio in 1890'); PA=W(PL,'became better known for his posters in Art Nouveau style')

E(760,'Bitter Oriental',PL,'1897',1897,'Color lithograph',
  'woman, long black hair, pouring, glass, crescent, red disc, liqueur, advertising',
  "A woman with black hair down to her knees pours a drink from a raised flask into a cup. A red disc and a blue arch frame her. The poster was made for the De Schoonen distillery in Brussels. This copy is in the Jenevermuseum in Hasselt.",
  [RX("Affiche 'Bitter Oriental' van Privat Livemont voor stokerij De Schoonen, Brussel, 1897"),RX('Institution:Jenevermuseum')],museum='Jenevermuseum, Hasselt',score=230,shelf=['Labels & packaging'])

E(761,'Biscuits & Chocolat Delacre',PL,'1896',1896,'Color lithograph',
  'woman, golden hair, cup, tiles, vase, green, chocolate, biscuits, advertising',
  "A woman with piled golden hair, seen in profile, stirs a cup at a tiled counter beside a tall yellow vase. The sheet is wider than it is tall. Privat-Livemont was born in Schaerbeek, Brussels, in 1861.",
  [RX('Affiche: Biscuits and Chocolat Delacre'),RX('Date=1896'),PB],score=230)

E(763,'Cacao Van Houten',PL,'1897–1898',1897,'Color lithograph',
  'woman, cup, steam, flowers in hair, pale green, cocoa, tall format, advertising',
  "A woman with flowers in her long hair lifts a steaming cup, and the steam curls up the tall narrow sheet. The French line calls it the best chocolate to drink.",
  [RX('Cacao Van Houten. Le Meilleur Chocolat à consommer liquide'),RX(r'other date\|between\|1897\|1898')],score=225)

E(764,'Luxior Automobile',PL,'ca. 1912',1912,'Color lithograph',
  'motor car, radiator, driver, goggles, woman, red sun, yellow, automobile',
  "The yellow radiator of a motor car fills the sheet head-on. A goggled driver and a waving woman show above it against a red sun. The lithograph is signed in the stone and measures 60 by 39.5 cm.",
  [RX('Lithographie, im Stein signiert. Um 1912. 60 x 39,5 cm')],dims='60 × 39.5 cm',emo='Resolve')

E(773,'J. C. Boldoot, Eau de Cologne, Amsterdam',PL,'ca. 1897',1897,'Color lithograph',
  'woman, smelling flowers, roses, veil, pink, perfume, advertising',
  "A woman in a gauzy white dress holds a spray of pink flowers to her face, against a rose-colored ground. Privat-Livemont had spent 1883 to 1889 working in Paris.",
  [RX('J.C. Boldoot, Eau de Cologne Parfumerie, Amsterdam'),RX(r'other date\|~\|1897'),PP],shelf=['Labels & packaging'])

E(774,'Cercle Artistique de Schaerbeek: Fifth Annual Exhibition',PL,'1900',1900,'Lithograph',
  'woman, profile, orange hair, statuette, leaves, olive, exhibition poster',
  "A woman in profile, with long orange hair bound in leaves, holds up a small white statuette. The text gives the dates of the fifth annual show, 6 to 30 May, at the Galerie Manteau. Privat-Livemont had set up his studio in Schaerbeek in 1890.",
  [RX('Cercle Artistique de Schaerbeek'),RX(r'date = 1900'),PS],score=225)
