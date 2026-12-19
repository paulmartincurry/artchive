# Manuel Orazi and Paul Berthon, Paris.
OR='Manuel Orazi'
D.update(mr=EU, region='France (Paris)', emo='Longing', sj='MG', rights=pd('Manuel Orazi died in 1934'), score=220,
  kind='poster, art nouveau, belle époque, lithograph, graphic design, french poster')
OB=W(OR,'He was born in Rome on October 5, 1860.'); OD=W(OR,'He died in Paris on October 28, 1934.')
OMM=W(OR,'Orazi designed one of the best known posters for La Maison Moderne'); OJ=W(OR,'His jewelry designs were also sold at La Maison Moderne.')
BNF='Bibliothèque nationale de France'

E(1006,'Aben-Hamet, Opera with Music by Théodore Dubois',OR,'1890',1890,'Lithograph, black and red',
  'opera, robed man, turban, music notes, red lettering, crescent, poster',
  "A man in a turban and a long robe stands in a gray panel set on a slant, with black musical notes streaming past it. The title is lettered in red at the foot with a star and crescent. Orazi was born in Rome in 1860.",
  [RX('Aben Hamet, opéra de MM Léonce Détroyat & A. Lauziéres. Musique de Théodore Dubois'),RX('Date=1890'),OB],museum=BNF,emo='Resolve')

E(1007,'Ligue Vinicole de France',OR,'1901',1901,'Color lithograph',
  'woman, grapes, wine, cupid, vine leaves, yellow, bowl, temperance',
  "A woman in white crushes grapes in her raised hands, and the juice runs into a wide bowl where a cupid drinks. Vine leaves and bunches fill the yellow ground. The line below quotes Frédéric Passy: to keep a people from alcohol, put natural wine in its way.",
  [RX('Affiche de Manuel Orazi pour la Ligue vinicole de France, 1901'),RX('date=1901')],score=230,
  an="The Passy line is read from the sheet and translated by Claude.")

E(1010,"L'Hippodrome, Boulevard de Clichy",OR,'1905',1905,'Color lithograph',
  'horse, rearing, harness, jewels, rider, circus, ornament, olive green',
  "A black horse rears under a harness of chains and discs that spills down the sheet like jewelry. Riders and animals parade in pale colors behind it. The poster advertised the Hippodrome on the Boulevard de Clichy.",
  [RX("L'Hippodrome'' by Manuel Orazi, 1905|L'Hippodrome by Manuel Orazi, 1905"),RX('Color lithograph poster advertising the theatrical venue on the Boulevard de Clichy')],score=230,sj='DB')

E(1014,'La Maison Moderne',OR,'ca. 1902',1902,'Color lithograph',
  'woman, profile, blue dress, jewelry, vases, shop counter, art nouveau, gallery',
  "A woman in a dark blue dress and a high jeweled collar sits in profile at a counter set out with vases, lamps and ornaments. The lettering gives the shop's address in the rue de la Paix. Orazi's own jewelry designs were sold there.",
  [RX('La Maison moderne », vers 1902|La Maison Moderne'),RX('Date=1902'),OMM,OJ],score=240)

BE='Paul Berthon'
D.update(mr=EU, region='France (Paris)', emo='Stillness', sj='MG', rights=pd('Paul Berthon died in 1909'), score=220,
  kind='poster, art nouveau, decorative panel, lithograph, graphic design, 1890s, french poster')
BB=W(BE,'Paul Louis Joseph Berthon was born in 1872 in Villefranche-sur-Saône in France'); BG=W(BE,'in decorative arts from Eugène Grasset')
BN=W(BE,"The vast majority of Berthon's chromolithographed posters did not include advertisements and were meant to stand on their own.")
BM=W(BE,"His work is included in the poster series Les Maîtres de l'Affiche, for which he also created the cover art.")

E(1028,"Chemins de Fer de l'Ouest: Normandie, Bretagne",BE,'1900',1900,'Color lithograph',
  'mont saint-michel, children, beach, breton piper, blossom, rouen cathedral, railway poster',
  "Small pictures are fitted together like panes: Mont Saint-Michel at sunset, children on a beach, a Breton piper, apple blossom, Rouen cathedral. Banners carry the names Normandie and Bretagne. The railway offered round-trip tickets at 40 percent off.",
  [RX("Chemins de fer de l'Ouest Normandie-Bretagne, 1900")],emo='Whimsy',kind='poster, travel poster, railway, art nouveau, lithograph, graphic design',
  an="The ticket offer is read from the lettering on the sheet.")

E(1032,'Folies-Bergère: Liane de Pougy',BE,'1892',1892,'Color lithograph',
  'dancer, raised arm, long dress, irises, web of lines, tall format, music hall',
  "Liane de Pougy stands with one arm raised in a long patterned dress, against a web of fine lines and a bed of yellow flowers. The sheet is tall and narrow, 160 by 62 cm.",
  [RX('Folies Bergère. Liane de Pougy'),RX(r'date = 1892'),RX(r'width=160\|height=62')],museum=BNF,dims='160 × 62 cm',
  an="The file gives the size with width and height swapped; the sheet is upright.")

E(1044,'Woman with Hydrangeas',BE,'ca. 1900',1900,'Color lithograph',
  'woman, profile, hydrangeas, brown hair, lace collar, sepia, decorative panel',
  "A woman is seen in profile with her eyes lowered and white hydrangea heads pinned in her hair. More hydrangeas fill the brown ground around her. Most of Berthon's prints carried no advertising and were made to stand on their own.",
  [RX('Dessin originel - Paul Berthon'),RX(r'date = 1900'),BN],score=230,mg='Print',
  an="The file has no title of its own; the title here says what the sheet shows.")

E(1047,'Société des Amis des Arts de la Manche',BE,'1899',1899,'Color lithograph',
  'woman, long hair, irises, shore, pale yellow, exhibition poster',
  "A woman with long loose hair walks among irises by a shore, printed in pale yellows and olive so that she nearly fades into the paper. Berthon studied decorative art under Eugène Grasset.",
  [RX('Société des Amis des arts de la Manche'),RX(r'date = 1899'),BG],museum=BNF,dims='88 × 60 cm',
  an="The file gives the size with width and height swapped; the sheet is upright.")

E(1050,'Two Girls at the Printing Press (Salon des Arts Libéraux)',BE,'1900',1900,'Color lithograph',
  'two women, printing press, proof sheet, yellow, orange, patterned dresses, printmaking',
  "Two young women in patterned yellow and orange dresses pull a sheet from a hand press and look at it. Berthon made the print in 1900 for the Salon des Arts Libéraux. It was also printed without lettering for collectors.",
  [RX('in 1900 he made this print for the Salon des Arts Libéraux'),RX('The poster was also printed in editions without letters for collectors')],museum='Royal Albert Memorial Museum, Exeter',score=235)
