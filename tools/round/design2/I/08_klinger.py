# Julius Klinger: Berlin work for Hollerbaum & Schmidt, then Vienna. Many files are a Commons user's brightened scans
# of Klinger's own book Poster Art in Vienna (Chicago, about 1923), posted CC BY-SA 4.0.
KG='Julius Klinger'
KPD=pd('Julius Klinger died in 1942')
KSA="The design is public domain: Julius Klinger died in 1942. This cleaned-up scan was posted on Wikimedia Commons under CC BY-SA 4.0: credit Wikimedia Commons and share changed versions under the same license."
def kr(n): return KSA if 'cc-by-sa' in open(f'{HERE}/raw/{n}.txt', encoding='utf8').read().lower() else KPD
D.update(mr=EU, region='Austria (Vienna)', emo='Order', sj='MG', score=220,
  kind='poster, plakatstil, advertising, lithograph, graphic design, trademark, flat color, viennese poster')
BOOK=RX('Poster art in Vienna'); WOLF='The Wolfsonian–FIU, Miami Beach'
KB=W(KG,'Klinger was born in Dornbach near Vienna.'); KBER=W(KG,'In 1897 he relocated to Berlin, where he worked extensively as a commercial graphic artist until 1915.')
KHS=W(KG,'Together with the printing house Hollerbaum und Schmidt, he developed a new fashion of functional poster design')
KTABU=W(KG,'that was advertised all over Vienna in 1918/19'); KMOS=W(KG,'Here he made acquaintance with Koloman Moser, who later would be his teacher')
KMINSK=W(KG,'he and his wife Emilie were registered as "Moved to Minsk" on 2 June 1942'); KJ=W(KG,'Klinger was persecuted by the National Socialists because he was Jewish.')
KLB=W(KG,'In Berlin he also contributed to Das kleine Witzblatt, Lustige Blätter and Das Narrenschiff humorous magazines.'); KWM=W(KG,'In 1895, he found his first employment with the Vienna fashion magazine Wiener Mode.')
BER=dict(region='Germany (Berlin)')

E(777,'Constancy: Underground',KG,'1929',1929,'Color lithograph',
  'london underground, roundel, magnet, black and red, lettering, transport poster',
  "A black shape like a horseshoe magnet with red tips grips the red and white Underground roundel. One word sits above it and one below. The poster is 1,016 by 635 mm and belongs to the London Transport Museum.",
  [RX('London Underground\\]\\] poster by Julius Klinger. 1016x635 mm'),RX('date=1929'),RX('London Transport Museum collection')],rights=kr(777),museum='London Transport Museum',dims='101.6 × 63.5 cm',region='United Kingdom (London)',score=230)

E(781,'Berlin-Johannisthal Airfield (Flugplatz Berlin Johannisthal)',KG,'1908, printed 1924',1908,'Two-color lithograph',
  'guards, policemen, red collars, sabres, black and red, airfield, row of figures',
  "Four stout guards in black coats and red collars stand in a row with their sabres, noses in the air. The name of the airfield is lettered in white on the black block under their feet. This is a small two-color reprint of 1924.",
  [RX('1924 two-color lithograph of a poster, designed by'),RX('in 1908')],rights=kr(781),orig='Flugplatz Berlin Johannisthal',emo='Dark Humor',score=235,**BER)

E(783,'A. Krampolek, Vienna: Printing Blocks (A. Krampolek, Wien, Klischees)',KG,'ca. 1923',1923,'Printed advertisement',
  'horses, red and black, rearing, gold disc, printer, trademark',
  "Three rearing horses, two black and one red, overlap on a black mound in front of a gold disc. The mound carries the printer's name and its trade: blocks for printing in one or more colors.",
  [RX('A. Krampolek, Wien, Klischees für ein- und mehr-farbigen Druck'),BOOK],rights=kr(783),orig='A. Krampolek, Wien, Klischees für ein- und mehrfarbigen Druck',sj='DB')

E(784,'AHIGA: Buy Now, Values Hold Firm (AHIGA. Einkauf, Werte bleiben fest!)',KG,'1921',1921,'Color lithograph in red and black',
  'barometer, thermometer, currency, krone, dollar, cities, red and black, inflation',
  "A red dial marked krone and dollar works as a currency barometer beside a tall thermometer whose scale lists cities from New York to Vienna. The poster is about 180 by 126 cm and was printed in red and black.",
  [RX('AHIGA Einkauf Werte bleiben fest'),RX('color lithographic poster in red and black, approx. 180 x 126 cm')],rights=kr(784),museum=WOLF,dims='ca. 180 × 126 cm',orig='AHIGA. Einkauf, Werte bleiben fest!',score=225)

E(786,'Chwala Druck, Vienna',KG,'1923',1923,'Printed advertisement',
  'ornament, birds, scrolls, red blue black, printer, lettering',
  "A column of curling ornaments in black, red and blue, each with a ringed eye like a bird's, runs down the middle of the sheet. The lettering names a book and art printer in Vienna's seventh district.",
  [RX('Chwala Druck Buch- und Kunstdruckerei, Wien VII. Zieglergasse 61'),BOOK],rights=kr(786),shelf=['Ornament'])

E(788,'Elida Toilet Soaps (Elida Toilette-Seifen)',KG,'1921',1921,'Printed advertisement',
  'letter e, blackletter, butterfly, black, red, soap, lettering',
  "A huge black letter E in a broken, angular script tilts across the sheet, and a red butterfly has landed on its tip. The brand name is spelled out in thin spaced capitals below.",
  [RX('Elida Toilette-Seifen'),RX('1921'),BOOK],rights=kr(788),orig='Elida Toilette-Seifen',shelf=['Type & lettering'],score=230)

E(789,'Hellex Trade Mark',KG,'1923',1923,'Printed trademark',
  'head, winged helmet, yellow, black, trademark, mercury, logo',
  "A square yellow face wears a black helmet with a striped wing sweeping back from it. The words trade mark curve around the helmet. Klinger was born in Dornbach, near Vienna.",
  [RX('Hellex Trademark'),BOOK,KB],rights=kr(789),shelf=['Labels & packaging'])

E(790,'Hollerbaum & Schmidt: Bernhard, Deutsch, Gipkens, Klinger, Scheurich Posters',KG,'1909',1909,'Color lithograph',
  'monsters, furry creatures, blue red black, eyes, printer, poster artists',
  "Five spiky, furry creatures in blue, red and black crowd together and stare out with round eyes. Each stands for one of the printer's poster artists, whose names are listed below: Bernhard, Deutsch, Gipkens, Klinger and Scheurich.",
  [RX('Hollerbaum & Schmidt, Berlin N 65'),RX('1909'),KHS],rights=kr(790),emo='Dark Humor',sj='DB',score=235,
  an="That the five creatures stand for the five names is read from the sheet: five figures, five names.",**BER)

E(791,'Lustige Blätter',KG,'1909',1909,'Color lithograph',
  'centaur, striped bathing suit, woman, fishing rod, sea, humor magazine',
  "A centaur with a blue-green body and a striped yellow bathing costume wades in the sea, fishing. A woman in a sun hat rides on his back. The poster is for a Berlin humor magazine and was printed by Hollerbaum and Schmidt.",
  [RX('Lustige Blätter'),RX('colour lithograph, approx. 71 x 95 cm'),RX('Published: 1909'),KLB],rights=kr(791),museum=WOLF,dims='ca. 71 × 95 cm',emo='Whimsy',sj='SS',score=230,**BER)

E(793,'No. 111, Best Quality Cigar, Eduard Palm, Berlin',KG,'1911',1911,'Color lithograph',
  'numerals, 111, red, cigar, lettering, black band, berlin',
  "Three tall red ones stand side by side like a row of cigars, with a red No. beside them. A black band underneath calls it the best quality cigar, from Eduard Palm's twenty Berlin shops.",
  [RX('No 111 beste Qualitäts Cigarre Eduard Palm Berlin'),RX('1911'),KBER],rights=kr(793),shelf=['Type & lettering'],orig='No. 111, beste Qualitäts-Cigarre, Eduard Palm, Berlin',**BER)

E(794,'Upper Austrian Hydroelectric Company (Oberösterreichische Wasserkraft-Elektrizitäts-Aktiengesellschaft)',KG,'1922',1922,'Printed advertisement',
  'lightning, wave, red, black, electricity, water power, trademark',
  "A red lightning bolt shoots up out of a curling black wave with a single eye. The company's long name is lettered in white on the black block below.",
  [RX('Oberösterreichische Wasserkraft-Elektrizitäts-Aktiengesellschaft'),RX('1922'),BOOK],rights=kr(794),orig='Oberösterreichische Wasserkraft-Elektrizitäts-Aktiengesellschaft',emo='Resolve',score=225)

E(797,'S. Pessl Perfume Factory, Vienna (Parfümeriefabrik Pessl)',KG,'ca. 1923',1923,'Printed advertisement',
  'harlequins, diamonds, red and black, pattern, perfume, frame',
  "Two figures built entirely from red and black diamonds bow to each other inside a red frame. The firm's name is spaced out in white capitals on a black band.",
  [RX('S. Pessel, Wien'),BOOK],rights=kr(797),orig='Parfümeriefabrik Pessl',shelf=['Pattern'],emo='Whimsy')

E(800,'Tabu Antinicotin: Cigarette Tubes and Paper',KG,'1919',1919,'Printed advertisement',
  'lettering, tabu, red lines, black letters, cigarette paper, construction lines',
  "The word Tabu is set in heavy black letters on a slant, inside a web of thin red lines and red outline capitals. The campaign for Tabu cigarette paper was posted all over Vienna in 1918 and 1919.",
  [RX('TABU Antinicotin Cigarettenhülsen Cigarettenpapier'),RX('1919'),KTABU],rights=kr(800),shelf=['Type & lettering'])

E(801,'Tabu',KG,'1919',1919,'Color lithograph',
  'face, letters, tabu, black and white, typography, cigarette paper, mask',
  "The four letters of Tabu are stacked in white on black. The T becomes a scowling brow and eyes, and the letters below it a nose and mouth. The sheet is 83.5 by 52.4 cm.",
  [RX('Commerical advertising poster, 83,5 x 52,4 cm'),RX('Published: 1919')],rights=kr(801),museum=WOLF,dims='83.5 × 52.4 cm',shelf=['Type & lettering'],score=240,emo='Dread')

E(806,'Wiener Lombard und Eskompte Bank',KG,'1922',1922,'Printed advertisement',
  'monogram, letters, red, black hexagon, bank, trademark, logo',
  "The bank's initials are stacked into a red column like a tower, set against a black six-sided block that carries its name in white. Klinger first met Koloman Moser, later his teacher, at the magazine Wiener Mode.",
  [RX('Wiener Lombard und Eskompte Bank'),RX('1922'),KMOS],rights=kr(806),shelf=['Type & lettering'])

E(807,'Wiener Mode, No. 10, 1928',KG,'1928',1928,'Magazine cover',
  'woman, face, cloche hat, red lips, gray ornament, red border, fashion magazine',
  "A woman's face with red lips looks out from a gray panel of fine geometric ornament, framed in red. A red disc carries the magazine's name. Klinger's first job, in 1895, had been with the same Vienna fashion magazine.",
  [RX('Magazine cover No 10 1928'),KWM],rights=kr(807),museum=WOLF,kind='magazine cover, fashion magazine, graphic design, art deco, viennese design',score=225)

E(809,"Caricaturists' Ball at the Admiralspalast, 17 January 1914 (Karikaturisten-Ball im Admiralspalast)",KG,'1914',1914,'Color lithograph',
  'dragon, red monster, bald head, bite, caricature, ball, berlin',
  "A red monster with a hooked beak and a row of teeth clamps down on a man's bald head. He peers over a black hill. The lithograph is 70 by 95 cm.",
  [RX('Karikaturisten-Ball im Admiralspalast; 1914. Farblithographie, 700 mm x 950 mm')],rights=kr(809),dims='70 × 95 cm',orig='Karikaturisten-Ball im Admiralspalast',emo='Dark Humor',sj='DB',score=235,**BER)

E(812,'Mocca, March 1930',KG,'1930',1930,'Magazine cover',
  'waitress, tray, toy birds, red apron, black dress, magazine cover, vienna',
  "A waitress in a black dress and red apron stands square to us and holds out a long tray of small toy birds and figures. The cover is for the March 1930 number of the Viennese magazine. In June 1942 the Vienna police registered Klinger and his wife as moved to Minsk.",
  [RX('Cover of of the Viennese magazine'),RX('date=1930-03'),KMINSK],rights=kr(812),museum='Österreichische Nationalbibliothek',kind='magazine cover, graphic design, art deco, viennese design',
  an="The library's stamp shows at the top of the scan.")
