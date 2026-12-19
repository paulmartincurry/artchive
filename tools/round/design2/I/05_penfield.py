# Edward Penfield: the Harper's monthly posters and other work, from the Library of Congress, the Met, Boston Public Library and others.
PE='Edward Penfield'
D.update(mr=AM, region='United States (New York)', emo='Whimsy', sj='MG', rights=pd('Edward Penfield died in 1925'), score=215,
  kind='poster, magazine poster, harper\'s, lithograph, graphic design, 1890s, american poster')
LOC='Library of Congress'; BPL='Boston Public Library'; MET='The Metropolitan Museum of Art'
BORN=W(PE,'He was born June 2, 1866, in Brooklyn, New York'); ASL=W(PE,"He first studied at New York's Art Students League."); AD=W(PE,"He first worked for Harper's Weekly and later became art director.")
SAY=W(PE,'A design that needs study is not a poster, no matter how well executed.'); SIMPLE=W(PE,'Penfield utilized simple shapes and a limited palette of colors')
def L(sz): return RX(sz)

E(274,'Every Girl Pulling for Victory',PE,'1918',1918,'Color lithograph',
  'girl, rowing boat, sailor collar, oars, waves, victory girls, first world war, home front',
  "A girl in a sailor collar rows a boat named Victory through blue waves. The poster was made for the Victory Girls of the United War Work Campaign. The file comes from the records of the U.S. Food Administration in the National Archives.",
  [RX(r'Every Girl Pulling For Victory\. Victory Girls\. United War Work Campaign'),RX(r'U\.S\. Food Administration'),RX('Posters by Edward Penfield')],museum='National Archives at College Park',emo='Resolve',sj='SS',kind='poster, war poster, first world war, lithograph, graphic design',
  an="The National Archives record names no artist; the sheet is signed E.P. and Commons files it under Posters by Edward Penfield.",region='United States')

E(277,"Harper's May, 1895",PE,'1895',1895,'Color lithograph',
  'woman, sheep, lambs, meadow, book, orange lettering, magazine',
  "A woman in a gray dress walks through a green field with a small book in her gloved hand, and sheep and lambs graze around her. The word May runs across the picture in orange brush letters. This copy is in the German Museum of Books and Writing in Leipzig.",
  [RX('Deutsche Buch- und Schriftmuseum'),RX(r"Harper's Magazine posters, 1895")],museum='Deutsches Buch- und Schriftmuseum, Leipzig')

E(283,'About Paris, by Richard Harding Davis',PE,'ca. 1895',1895,'Color lithograph',
  'cats, black cats, windmill, red, book poster, paris, moulin rouge',
  "Two black cats sit with their backs to us on either side of a red windmill. The poster advertises a book by Richard Harding Davis from Harper and Brothers. Boston Public Library's sheet is 38 by 25 cm.",
  [RX('Two cats sit beneath a red windmill'),RX(r'lithograph, color ; 38 x 25 cm')],museum=BPL,dims='38 × 25 cm',score=230,sj='DB',
  an="The library dates the sheet 1890 to 1920; the book came out in 1895, which is the year used.")

E(287,'Aetna Dynamite',PE,'1895',1895,'Color lithograph',
  'workman, explosion, pickaxe, cap, mustache, orange blast, advertising',
  "A workman in a cap walks away with a tool over his shoulder while an orange blast goes off behind him. The lettering reads Aetna Dynamite. Penfield said a design that needs study is not a poster.",
  [RX(r'title = Aetna Dynamite'),RX(r'date = 1895'),SAY],museum=MET,dims='47.8 × 36 cm',score=225,emo='Dark Humor')

E(294,"Bicycle Road Maps in Harper's Round Table",PE,'1895',1895,'Color lithograph',
  'bicycle, cyclists, road map, red jacket, cycling, map, magazine',
  "Three cyclists ride toward us in a small framed picture, one in a red jacket. A tall strip of road map fills the left side of the sheet. The lettering gives the price, five cents, on all news stands.",
  [RX(r"Bicycle road maps in Harper's Round Table"),RX('date=1895'),L(r'sheet 47 x 34 cm')],museum=LOC,dims='47 × 34 cm')

E(296,"Harper's January, 1895",PE,'ca. 1895',1895,'Lithograph on wove paper',
  'couple, collision, bowler hat, overcoat, green dress, reading, magazine',
  "A man in a checked overcoat and a woman in green walk into each other, each carrying a copy of the magazine. He lifts his bowler hat. Penfield first worked for Harper's Weekly and later became art director.",
  [RX(r"Harper's Poster - January 1895"),RX(r'Size\|cm\|45\.7\|32\.8'),AD],museum='Brooklyn Museum',dims='45.7 × 32.8 cm',emo='Dark Humor',score=225)

E(302,"Collier's Automobile Number, 17 January 1903",PE,'1903',1903,'Color print',
  'woman, motor car, orange coat, motoring cap, wheel, magazine cover, automobile',
  "A woman in a long orange coat and a motoring cap stands in front of an automobile with red wheels. It is the cover of Collier's automobile number, dated New York, 17 January 1903.",
  [RX('A woman stands in front of an automobile'),RX(r'Date issued: 1903'),RX(r'1 print : color ; 38 x 27 cm')],museum=BPL,dims='38 × 27 cm',kind='magazine cover, collier\'s, graphic design, automobile, 1900s')

E(307,"Collier's X'mas: One Million Copies",PE,'ca. 1900–1910',1905,'Color lithograph',
  'santa claus, orange suit, sacks, sled, christmas, magazine, lettering',
  "Santa Claus in an orange suit sits on a heap of sacks loaded on a sled. The lettering across the sacks promises one million copies of the Christmas Collier's.",
  [RX(r'Collier’s X’mas, one million copies'),RX('Posters by Edward Penfield')],
  an="The file gives only a range of 1890 to 1920; Penfield drew for Collier's in the 1900s, so the label says ca. 1900–1910 as a rough placing.")

E(309,'Cornell (baseball player)',PE,'1908',1908,'Chromolithograph',
  'baseball, batter, bat, cornell, college sport, gray uniform, red socks',
  "A batter in a gray Cornell uniform and red socks waits with the bat on his shoulder, looking back over it. The Library of Congress catalogs it as a chromolithograph of 1908.",
  [RX(r'Print shows a baseball player, from Cornell University, holding bat'),RX('Date=1908')],museum=LOC,sj='BD',emo='Resolve',kind='poster, college sport, baseball, chromolithograph, graphic design',score=225)

E(314,'College Crews',PE,'1908',1908,'Color lithograph',
  'rowers, oars, colleges, yale, harvard, princeton, blades, rowing',
  "Ten oarsmen stand facing us in three rows, each holding an oar with its blade painted in his college colors. They stand for Yale, Harvard, Princeton, Navy, Cornell, Pennsylvania, Columbia, Wisconsin, Georgetown and Syracuse.",
  [RX('Ten men representing members of rowing crews'),RX('Date=1908')],museum=LOC,emo='Order',kind='poster, college sport, rowing, lithograph, graphic design')

E(315,"Harper's August, 1897",PE,'1897',1897,'Color lithograph',
  'woman, beach chair, boardwalk, magazine, navy jacket, seaside, red lettering',
  "A woman in a navy jacket and white skirt walks past a hooded wicker beach chair with the magazine under her arm. Houses on a boardwalk stand behind. It was printed in four colors: yellow, red, blue and green.",
  [RX('Woman with Harper’s Magazine walking by covered beach chair'),RX('Four-color lithograph: yellow, red, blue and green')],museum=LOC,score=225)

E(316,'English Society, by George du Maurier',PE,'1897',1897,'Lithograph',
  'old man, beard, small dog, profile, black, book poster, du maurier',
  "A bearded man in a long coat stands in profile, holding a small rough-haired dog up to his chest. He is drawn in cream on a black sheet, with the lettering beside him. The Met's sheet is 50.3 by 31.7 cm.",
  [RX(r'title = English Society'),RX(r'50\.3 × 31\.7 cm')],museum=MET,dims='50.3 × 31.7 cm',emo='Stillness')

E(335,"Harper's Christmas, 1895",PE,'1895',1895,'Color lithograph',
  'santa claus, woman, wreaths, toast, red, navy, christmas, magazine',
  "Santa Claus in red raises a cup beside a woman in a navy dress and a yellow hat, under three holly wreaths. The contents of the issue are listed in small red type at the left. The sheet is 65 by 52 cm.",
  [RX(r"Harper's \[for\] Christmas"),RX('date=1895'),L(r'65 x 52 cm')],museum=LOC,dims='65 × 52 cm',score=225)

E(337,"Harper's February, 1894",PE,'1894',1894,'Color lithograph',
  'woman, skating, bench, boy, skates, muff, winter, magazine',
  "A woman in black sits on a green bench with an orange muff while a boy kneels to fasten her skate. The magazine lies beside her. Penfield was born in Brooklyn in 1866.",
  [RX(r"Harper's \[for\] February"),RX('date=1894'),BORN],museum=LOC,dims='41 × 29 cm')

E(346,"Harper's July: The German Struggle for Liberty",PE,'1895',1895,'Color lithograph',
  'soldier, spiked helmet, rifle, blackletter, chevrons, german, magazine',
  "A soldier in a spiked helmet stands at ease with his rifle grounded. Beside him the title of the month's feature is set in blackletter on a column of chevrons.",
  [RX(r"Harper's \[for\] July\. The German struggle for liberty"),RX('date=1895'),L(r'sheet 55 x 37 cm')],museum=LOC,dims='55 × 37 cm',emo='Order',sj='RW')

E(347,"Harper's June, 1896",PE,'1896',1896,'Color lithograph',
  'woman, rocking chair, straw hat, reading, green chair, magazine',
  "A woman in a straw boater sits in a green rocking chair with her back half turned, reading the magazine. Penfield built his posters from simple shapes and a few colors.",
  [RX(r"Harper's \[for\] June / Edward Penfield"),RX('date=1896'),SIMPLE],museum=LOC,emo='Stillness',score=225)

E(352,"Harper's March, 1895",PE,'1895',1895,'Color lithograph',
  'woman, wind, white hare, flying magazine, hat, march, red lettering',
  "A woman holds her hat in the wind while her magazine blows away, and a white hare stands up on its hind legs beside her. The word March runs down the left side in red.",
  [RX(r"Harper's \[for\] March"),RX('date=1895'),L(r'sheet 44 x 31 cm')],museum=LOC,dims='44 × 31 cm',score=230)

E(357,"Harper's May, 1899",PE,'1899',1899,'Color lithograph',
  'daffodils, flower pots, row, yellow, green, lettering, magazine',
  "Five pots of yellow daffodils stand in a row under the lettering, with no figure at all. The sheet is small, 27 by 21 cm.",
  [RX(r"Harper's \[for\] May"),RX('date=1899'),L(r'sheet 27 x 21 cm')],museum=LOC,dims='27 × 21 cm',emo='Stillness',score=225)

E(359,"Harper's November, 1893",PE,'1893',1893,'Color lithograph',
  'hansom cab, white horse, driver, newsboy, street, magazine',
  "A hansom cab with a white horse waits at the curb while its passenger buys the magazine from a newsboy. The driver sits up behind in a green coat. Penfield had studied at the Art Students League in New York.",
  [RX(r"Harper's \[for\] November"),RX('date=1893'),L(r'43 x 30 cm'),ASL],museum=LOC,dims='43 × 30 cm')

E(363,"Harper's October, 1894",PE,'1894',1894,'Color lithograph',
  'cyclist, bicycle, yellow coat, autumn, magazine in pocket, tree',
  "A man in a yellow coat and a cap rides a bicycle toward us, with the magazine sticking out of his pocket. An orange tree and a blue hill stand behind him.",
  [RX(r"Harper's \[for\] October"),RX('date=1894'),L(r'sheet 45 x 34 cm')],museum=LOC,dims='45 × 34 cm')

E(367,"Harper's October, 1895",PE,'1895',1895,'Color lithograph',
  'hunter, shotgun, reading, hares, rabbits, plaid stockings, magazine',
  "A hunter in plaid stockings reads the magazine with his gun under his arm. Two hares sit up a few steps away and watch him.",
  [RX(r"Harper's \[for\] October\."),RX('date=1895'),L(r'sheet 39 x 29 cm')],museum=LOC,dims='39 × 29 cm',emo='Dark Humor',score=230)

E(388,"Harper's Christmas, 1894",PE,'1894',1894,'Color lithograph',
  'woman, sofa, cat, reading, orange sofa, holly, christmas, magazine',
  "A woman in a dark dress sits on an orange sofa reading the magazine, with a black and white cat sitting up beside her. Holly hangs along the top. Boston Public Library's sheet is 47 by 32 cm.",
  [RX('A woman sits on a couch reading a magazine next to a cat'),RX(r'1894 \(inferred\)'),RX(r'47 x 32 cm')],museum=BPL,dims='47 × 32 cm',emo='Stillness',score=225)

E(410,"Harper's July, 1898",PE,'1898',1898,'Color lithograph',
  'cats, calico cats, tree, flower pot, frieze, green band, magazine',
  "Two calico cats face each other across a small clipped tree in a pot. The title sits above them in white on a green band. The sheet is wider than it is tall, 24 by 38 cm.",
  [RX('Two cats look at the base of a tree'),RX(r'1898 \(inferred\)'),RX(r'24 x 38 cm')],museum=BPL,dims='24 × 38 cm',sj='DB',score=230)

E(421,"Harper's Magazine: On Snow Shoes to the Barren Grounds",PE,'1896',1896,'Lithograph',
  'man, snowshoes, fur parka, red sash, mittens, arctic, red lettering',
  "A man in a hooded fur coat with a red sash stands on snowshoes, facing us. The red lettering beside him advertises Caspar Whitney's account of 2,600 miles after musk oxen and wood bison.",
  [RX(r'date = 1896'),RX(r'46\.2 × 29\.1 cm'),RX('On Snow Shoes to the Barren Grounds')],museum=MET,dims='46.2 × 29.1 cm',emo='Resolve')

E(462,"Harper's Weekly, Christmas 1894",PE,'1894',1894,'Color lithograph',
  'santa claus, fir branches, snow, orange, forest, christmas, magazine',
  "Santa Claus in an orange coat pushes through snow-laden fir branches and looks straight out. Boston Public Library's sheet is 41 by 29 cm.",
  [RX('Santa Claus stands in a forest'),RX(r'Date issued: 1894'),RX(r'41 x 29 cm')],museum=BPL,dims='41 × 29 cm',score=225)

E(463,"Harper's Weekly, Christmas '98",PE,'1898',1898,'Lithograph',
  'bears, procession, plum pudding, teapot, yellow, christmas, magazine',
  "Three black bears walk upright in single file on a yellow ground, carrying a plum pudding, a dish and a teapot. The Met's sheet is 39.7 by 28.7 cm.",
  [RX(r'date = 1898'),RX(r'39\.7 × 28\.7 cm')],museum=MET,dims='39.7 × 28.7 cm',sj='DB',emo='Dark Humor',score=235)

E(477,"Harper's for March, 1894",PE,'1894',1894,'Color lithograph',
  'lion, lamb, magazine, march, proverb, outline lettering',
  "A lion walks upright with the magazine tucked under its foreleg, and a small lamb stands off to the right. The pair come from the saying that March comes in like a lion and goes out like a lamb.",
  [RX(r"Harper's for March"),RX('date=1894'),L(r'sheet 44 x 34 cm')],museum=LOC,dims='44 × 34 cm',sj='DB',score=230,
  an="The saying about March is common knowledge, not from the record.")

E(532,"Harper's January: In Washington's Day",PE,'1896',1896,'Lithograph',
  'george washington, portrait, blue, uniform, epaulettes, woodrow wilson, howard pyle',
  "George Washington, in a blue and buff uniform, looks out from a deep blue ground. The lettering says In Washington's Day, by Woodrow Wilson, illustrated by Howard Pyle, begins in the January number.",
  [RX("In Washington's Day, January"),RX(r'date = 1896'),RX(r'43\.8 × 28\.7 cm')],museum=MET,dims='43.8 × 28.7 cm',emo='Order')

E(537,"Harper's April: Joan of Arc",PE,'1895',1895,'Lithograph',
  'joan of arc, armor, banner, fleur-de-lis, orange, lettering, magazine',
  "Joan of Arc stands in armor and an orange surcoat, holding the staff of a banner sewn with fleurs-de-lis. The lettering says the story is by the most popular magazine writer and begins in April. It does not name him.",
  [RX('Joan of Arc, April'),RX(r'date = 1895'),RX(r'45\.4 × 32\.3 cm')],museum=MET,dims='45.4 × 32.3 cm',emo='Resolve',sj='RW')

E(556,"Harper's March: Stirring Times in Austria, Described by Mark Twain",PE,'1896',1896,'Lithograph',
  'mark twain, portrait, white hair, mustache, red jacket, lettering, magazine',
  "Mark Twain, white-haired and in a red jacket with a blue bow tie, sits beside a block of yellow lettering. It announces Stirring Times in Austria, described by Mark Twain, in Harper's for March.",
  [RX(r'date = 1896'),RX(r'39\.7 × 31\.7 cm')],museum=MET,dims='39.7 × 31.7 cm',
  an="Date as the Met's record on Commons gives it (1896). Flagged, unchecked: Twain's article may have run in March 1898, which would make the poster two years later.")

E(589,'Join the United States School Garden Army: Enlist Now',PE,'1918',1918,'Color lithograph',
  'girl, plow, straw hat, garden, school garden army, first world war, home front',
  "A girl in a straw hat and bloomers pushes a wheeled hand plow across a garden. The poster recruited schoolchildren for the United States School Garden Army, run by the Bureau of Education. The sheet is 86 by 60 cm.",
  [RX('Poster showing a girl plowing'),RX('date=1918'),RX(r'86 x 60 cm')],museum=LOC,dims='86 × 60 cm',emo='Resolve',kind='poster, war poster, first world war, lithograph, graphic design',region='United States')

E(621,'Ride a Stearns and Be Content',PE,'1896',1896,'Lithograph',
  'woman, bicycle, plaid skirt, boater, orange bicycle, cycling, advertising',
  "A woman in a straw boater, white blouse and plaid skirt rides an orange bicycle across a gray ground. The sheet is very large for Penfield, 141.6 by 107.5 cm.",
  [RX(r'date = 1896'),RX(r'141\.6 × 107\.5 cm')],museum=MET,dims='141.6 × 107.5 cm',score=235)

E(633,'The Martian, by du Maurier',PE,'1897',1897,'Lithograph',
  'man, window, shutters, star, night, beard, book poster, du maurier',
  "A bearded man in shirtsleeves leans out between green shutters and opens his hands toward a star in the corner of the sheet. It advertises George du Maurier's novel The Martian for Harper and Brothers.",
  [RX(r'date = 1897'),RX(r'52 × 32\.7 cm'),RX('The Martian')],museum=MET,dims='52 × 32.7 cm',emo='Longing',sj='GD',score=225)

E(642,"The Girl on the Land Serves the Nation's Need",PE,'1918',1918,'Color lithograph',
  'women, land army, horses, rake, basket, uniforms, ywca, first world war',
  "Four young women in belted khaki coats and brimmed hats walk in step with a rake and a basket of produce. One leads a team of horses. The poster sent applicants to the Y.W.C.A. Land Service Committee.",
  [RX('Poster showing four young women carrying tools and a basket of produce'),RX('date=1918'),RX(r'63 x 76 cm')],museum=LOC,dims='63 × 76 cm',emo='Resolve',kind='poster, war poster, first world war, lithograph, graphic design',region='United States')
