# Imagined buildings: Boullée and Lequeu (BnF drawings), Ledoux's eye, Taut's Alpine Architecture, Hablik's crystal visions.
EB = 'Étienne-Louis Boullée'; JL = 'Jean-Jacques Lequeu'; CL = 'Claude Nicolas Ledoux'; WH = 'Wenzel Hablik'; BT = 'Bruno Taut'
BNF = 'Bibliothèque nationale de France, Paris'
F = {
 'GEOM': W(EB, 'His work was characterised by the removal of all unnecessary ornamentation, the inflation of geometric forms to a huge scale, and the repetition of elements such as columns in huge ranges.'),
 'RULES': W(EB, 'For Boullée, regularity, symmetry and variety were the golden rules of architecture.'),
 'TEACH': W(EB, 'Boullée made his biggest impact as a teacher and theorist at the École Nationale des Ponts et Chaussées between 1778 and 1788'),
 'LEDOUX': W(EB, 'Together with Claude Nicolas Ledoux, he was one of the most influential figures of French neoclassical architecture.'),
 'SPHERE': W(EB, 'he claims that the most beautiful and perfect natural body is the sphere'),
 'NEVER': W(EB, 'Though the structure was never built, Boullée had many ink and wash drawings engraved and circulated widely within professional circles in 1784.'),
 'SARC': W(EB, 'The small sarcophagus for Newton would have been placed at the lower pole of the sphere.'),
 'NIGHT': W(EB, 'The night effect would have occurred when the sarcophagus is illuminated by the sunlight coming through the holes in the vaulting, giving the illusion of stars in the night sky.'),
 'DAY': W(EB, 'The day effect would have been provided via an armillary sphere hanging in the center that gives off a mysterious glow.'),
 'NEWTON50': W(EB, 'for the English scientist Isaac Newton, who 50 years after his death became a symbol of Enlightenment ideas'),
 'LIGHT': W(EB, 'His early designs included a lighthouse with a cryptic "saturation chamber" (possibly a ventilation room).'),
 'PRUSSIA': W(EB, 'became chief architect to Frederick II of Prussia, a largely honorary title'),
}
BT_ = 'imagined architecture, visionary architecture, paper architecture, utopian architecture, unbuilt, neoclassical, revolutionary architecture, architectural drawing, ink and wash'
def BO(k, t, dl, y, tags, note, evs, **ov):
    E(k, t, EB, dl, y, 'Ink and wash on paper', BT_ + ', boullee, étienne-louis boullée, ' + tags, note, evs, **{**dict(mr=EU, region='France (Paris)', mm=DW, sj='GD', emo='Sublime', kind='architectural drawing, imagined building',
      museum=BNF, score=230, gf='Line & Cut', rights='Public domain: Boullée died in 1799 (Bibliothèque nationale de France; Wikimedia Commons: {lic}). Free to use.',
      an="The BnF's own scan of the drawing, from Gallica. The medium follows the Wikipedia account of Boullée's ink and wash drawings; the BnF record gives none."), **ov})
NT = "isaac newton, newton's cenotaph, cenotaph for newton, sphere, dome, stars, night sky, enlightenment"
BO('BO146', "Cenotaph for Newton, Elevation by Day", '1784', 1784, NT + ', elevation, daylight',
  "A vast smooth sphere sits in a stepped base ringed with rows of cypress trees, tiny figures at its door. Boullée believed the sphere was the most perfect body in nature. Newton, dead some fifty years, had become a symbol of the Enlightenment.", [R('Cénotaphe de Newton'), R('1784'), F['SPHERE'], F['NEWTON50']])
BO('BO147', "Cenotaph for Newton, Section by Night", '1784', 1784, NT + ', section, night, holes in the vault',
  "The sphere is cut open to show its inside as a night sky, stars pricked through the dark vault above a tiny tomb. Daylight through holes in the shell was to make those stars.", [R('Cénotaphe de Newton'), R('1784'), F['NIGHT']], emo='Sublime')
BO('BO148', "Cenotaph for Newton, Section by Day", '1784', 1784, NT + ', section, armillary sphere, light',
  "The same sphere cut open shows a great glowing armillary sphere hung at its center, light pouring out over the floor. By night the effect was to reverse, the room becoming a sky of stars.", [R('Cénotaphe de Newton'), R('1784'), F['DAY'], F['NIGHT']])
BO('BO149', "Cenotaph for Newton, Interior", '1784', 1784, NT + ', interior, stars, moon',
  "Seen from inside, the dome is a black sky full of stars and a bright moon over a tiny lit sarcophagus at the bottom. Newton's small sarcophagus was to sit at the lowest point of the sphere.", [R('Cénotaphe de Newton'), R('1784'), F['SARC']])
BO('BO144', "Cenotaph for Newton, Plan", '1784', 1784, NT + ', plan, circle, rings',
  "The plan is a set of rings: a dark circle at the center, with tiers of trees drawn as dots around it. The design was never built, but Boullée had his drawings engraved and passed round among architects in 1784.", [R('Cénotaphe de Newton'), R('1784'), F['NEVER']], emo='Serenity')
BO('BO25', 'Cenotaph in the Egyptian Style, Perspective', 'ca. 1781–1793', 1787, 'pyramid, egypt, cenotaph, tomb, monument, clouds',
  "A huge pyramid rises out of flat ground under a heavy sky, with smaller pyramids far off. Boullée stripped away ornament and blew simple shapes up to enormous scale.", [R('Cénotaphe dans le genre égyptien'), F['GEOM']])
BO('BO26', 'Cenotaph in the Shape of a Truncated Pyramid', 'ca. 1781–1793', 1787, 'pyramid, truncated pyramid, cenotaph, tomb, monument, obelisks',
  "A pyramid with its tip cut off fills the sheet, two thin obelisks standing against its face. Regularity, symmetry and variety were Boullée's three rules of architecture.", [R('Cénotaphe en forme de pyramide tronquée'), F['RULES']])
BO('BO15', 'Circus, First Project', 'ca. 1781–1793', 1787, 'circus, arena, amphitheater, colonnade, columns, arches',
  "A long low arena of arches stretches across the sheet, two tall columns standing before it. Boullée taught at the École des Ponts et Chaussées from 1778 to 1788.", [R('Cirque 1er projet'), F['TEACH']])
BO('BO35', 'Lighthouse', 'ca. 1781–1793', 1787, 'lighthouse, tower, smoke, sea, cone',
  "A ringed tower tapers up from a broad base, smoke pouring from its top under dark clouds. Boullée had designed a lighthouse among his first projects.", [R('Fanal'), F['LIGHT']], sj='SS')
BO('BO44', 'Monument to the Supreme Being', 'ca. 1781–1793', 1787, 'mountain, landscape, monument, temple, supreme being',
  "A long low temple stretches along a plain at the foot of a vast mountain. With Ledoux, Boullée was one of the leading figures of French neoclassical architecture.", [R("Monument destiné aux hommages dus à l'Être Suprème"), F['LEDOUX']])
BO('BO113', 'Basilica, Plan', 'ca. 1781–1782', 1781, 'basilica, church, plan, cross, columns, floor plan',
  "The plan of a cross-shaped basilica is packed with rows of columns drawn as dots. Boullée repeated columns in vast ranges. He held the mostly honorary title of chief architect to Frederick II of Prussia.", [R('Basilique'), F['GEOM'], F['PRUSSIA']], emo='Serenity')
L = {
 'ROUEN': W(JL, 'Lequeu was born in Rouen, and won a scholarship to go to Paris.'),
 'CIVILE': W(JL, 'He spent time preparing the Architecture Civile, a book intended for publication, but which was never published.'),
 'SURVEY': W(JL, 'He became a civil servant working as a surveyor and a cartographer until his retirement in 1815.'),
 'BNF': W(JL, 'Most of his drawings can be found at the Bibliothèque nationale de France.'),
 'COW': W(JL, 'They include a cow barn in the shape of an Assyrian bovine'),
 'KAUF': W(JL, 'It was only at the middle of the 20th century that he was rediscovered by the Viennese historian Emil Kaufmann.'),
 'PAPER': W(JL, 'This resulted in scores of designs for vast and impressive buildings which had little connection with the real world and remained "paper architecture".'),
 'CAREER': W(JL, 'Following the French Revolution, his architectural career never took off.'),
 'HOAX': W(JL, 'American art historian and art critic James Elkins considers that this is a deliberate hoax.'),
 'SURR': W(JL, "A kind of retrospective illusion could lead us to see several of Lequeu's drawings through the prism of the paintings by De Chirico, Magritte or Delvaux."),
}
LT = 'jean-jacques lequeu, lequeu, architecture civile, imagined architecture, visionary architecture, paper architecture, folly, garden folly, unbuilt, architectural drawing, watercolor'
def LQ(k, t, dl, y, tags, note, evs, **ov):
    E(k, t, JL, dl, y, 'Pen, ink and watercolor on paper', LT + ', ' + tags, note, evs, **{**dict(mr=EU, region='France (Paris)', mm=DW, sj='MG', emo='Whimsy', kind='architectural drawing, imagined building',
      museum=BNF, score=220, gf='Full-Bleed Color', rights='Public domain: Lequeu died in 1826 (Bibliothèque nationale de France; Wikimedia Commons: {lic}). Free to use.',
      an="The BnF's scan of a plate from Lequeu's Architecture civile, from Gallica. Titled in English from the first words of Lequeu's long caption; the medium is read from the sheet."), **ov})
LQ('LQ586', 'The Cow Barn Facing South (Architecture civile, plate 74)', 'ca. 1777–1825', 1795, 'cow, cow barn, stable, animal-shaped building, gate',
  "A barn shaped like a giant standing cow, its door between the forelegs, sits in a meadow below a gateway of rocks and trees. Its form is that of an Assyrian bovine.", [R("L'étable à vache tournée au midi"), L['COW']], sj='DB')
LQ('LQ587', 'Gate of the Parisis (Architecture civile, plate 74)', '1794', 1794, 'gate, arch, triumphal arch, statue, people, plan',
  "A giant seated figure tops an arched gateway, with a half-plan in red and chimney stacks drawn above. Lequeu called it the people's arch. He drew it in 1794, after the Revolution had stalled his career.", [R('Porte du Parisis'), R('1794'), L['CAREER']], sj='RW')
LQ('LQ562', 'The Gothic House, Called the Magicians\' Lair (Architecture civile, plate 59)', 'ca. 1777–1825', 1795, 'gothic house, magicians, house, ravine, section',
  "A tall house with a steep roof and pointed doorway stands beside a cut-away view of a shaft and stairs going down. Lequeu prepared Architecture civile as a book, but it was never published.", [R('La maison gothique appellée Repaire des Magiciens'), L['CIVILE']], emo='Dread')
LQ('LQ581', 'Temple of the Earth (Architecture civile, plate 72)', '1794', 1794, 'temple of the earth, globe, sphere, dome, temple, section',
  "A round temple ringed with columns is shown outside and in section, its dome a globe painted inside with the stars. Lequeu was born in Rouen and won a scholarship to study in Paris.", [R('Elévation géométrale du temple de la Terre'), R('1794'), L['ROUEN']], sj='GD', emo='Sublime')
LQ('LQ569', 'Temple of Divination (Architecture civile, plate 63)', 'ca. 1777–1825', 1795, 'temple, divination, grotto, rocks, forest, elysium',
  "A small classical temple sits on top of a rough rock arch, deep in a dark wood. Lequeu was forgotten until the Viennese historian Emil Kaufmann found his work in the mid-20th century.", [R('Temple de la devination'), L['KAUF']], sj='GD')
LQ('LQ576', 'Cenotaph in the Shepherds\' Valley, to Nicolas Poussin (Architecture civile, plate 69)', 'ca. 1777–1825', 1795, 'cenotaph, nicolas poussin, pierre corneille, monument, tomb',
  "Two pale tomb monuments are drawn one above the other, the upper with a portrait medallion. They honor the painter Nicolas Poussin and the playwright Pierre Corneille. Most of Lequeu's drawings are now at the Bibliothèque nationale de France.", [R('Le cénotaphe du valon des pasteurs'), R('A Nicolas Poussin'), R('A Pierre Corneille'), L['BNF']], sj='SD', emo='Melancholy')
LQ('LQ545', 'The Wondrous Three-Story Grotto of the Oceanids (Architecture civile, plate 51)', 'ca. 1777–1825', 1795, 'grotto, cave, fountain, water, oceanids, section',
  "A grotto is cut open to show three stories of arches under a mossy rock ceiling, with jets of water falling through them. Lequeu belongs with Boullée and Ledoux among the makers of paper architecture, never meant to meet a budget.", [R('La merveilleuse grote océanitides'), L['PAPER']], sj='SS')
LQ('LQ573', 'Porch Leading to the Underground Places and the Dwelling of Pluto (Architecture civile, plate 67)', 'ca. 1777–1825', 1795, 'underworld, pluto, porch, temple, crypt, stairs',
  "A crypt with a hanging lamp sits above a pillared temple front set into a rough wall. Lequeu ended up working as a surveyor and mapmaker until he retired in 1815.", [R('demeure de Pluton'), L['SURVEY']], emo='Dread', sj='SD')
LQ('LQ585', 'The Isle of Love and Fishing Retreat (Architecture civile, plate 73)', 'ca. 1777–1825', 1795, 'island, isle of love, lake, terraces, garden, pavilion',
  "Terraced gardens rise in steps over a long arcade at the water's edge, under a soft pink and blue sky. Some see Lequeu's sheets through later Surrealist painters like De Chirico and Magritte.", [R("L'île d'amour"), L['SURR']], emo='Serenity')
LQ('LQ627', 'Main Entrance and Interior of the Convent Church', '1788', 1788, 'church, interior, colonnade, columns, convent, dark',
  "A dim church interior opens through rows of heavy columns toward a lit altar far off, small figures in the aisles. Lequeu dated the sheet 1788, the year before the Revolution.", [R("Aspect de l'entrée principale et de l'intérieur de l'église conventuelle"), R('1788')], emo='Melancholy', gf='Line & Cut',
  an="The BnF's scan of the drawing, from Gallica. Titled in English from Lequeu's caption; the medium is read from the sheet.")
E('LE1229', 'Coup d\'œil du théâtre de Besançon (The Theatre of Besançon Reflected in an Eye)', CL, 'ca. 1800', 1800, 'Engraving', 'claude nicolas ledoux, ledoux, eye, theatre, theater, besançon, auditorium, visionary architecture, engraving, l\'architecture considérée',
  "A huge eye fills the sheet, and in its pupil sits the curved auditorium of Ledoux's theater at Besançon. Ledoux published his designs as a book in 1804. His plan for an ideal city at Chaux made him known as a utopian.",
  [R('seen in the mirror of an eye'), W(CL, 'In 1804, he published a collection of his designs under the title'), W(CL, 'as a consequence of his visionary plan for the Ideal City of Chaux, he became known as a utopian')],
  mr=EU, region='France', mm=PR, sj='MG', emo='Sublime', kind='engraving, imagined building', museum='', score=240, gf='Line & Cut',
  rights='Public domain: Ledoux died in 1806 (Wikimedia Commons: {lic}). Free to use.', an="Scanned from the 1970 Baden-Baden catalogue Revolutionsarchitektur, as the Commons record says. The engraving's own title is the label; the English is a gloss.")
E('TA166', 'Alpine Architecture (sheet from the 1919 book)', BT, '1919', 1919, 'Printed drawing', 'bruno taut, alpine architecture, alpine architektur, expressionist architecture, crystal, glass, mountains, utopia, imagined architecture, visionary architecture, glass chain',
  "Crystal spires rise from mountain peaks above a valley of trees, with handwritten notes along the edges. Taut drew these sheets as an open utopian. He also built the prismatic Glass Pavilion for the 1914 Werkbund Exhibition in Cologne.",
  [R('Bruno Taut Alpine Architektur 1919'), W(BT, 'His sketches for the publication "Alpine Architecture" (1917) are the work of an unabashed utopian visionary'), W(BT, 'the prismatic dome of the Glass Pavilion, which he built for the association of the German glass industry for the 1914 Werkbund Exhibition in Cologne')],
  mr=EU, region='Germany (Berlin)', mm=DW, sj='GD', emo='Sublime', kind='architectural drawing, imagined building', museum='', score=215, gf='Line & Cut',
  rights='Public domain: published in 1919; Taut died in 1938 (Wikimedia Commons: {lic}). Free to use.', an="Scanned from W. L. Guttsman's Art for the Workers (1997), as the Commons record says. The sheets were drawn from 1917 and printed as a book in 1919.")
H = {
 'SIX': W(WH, 'at the age of six, he found a specimen of crystal, and saw in it "magical castles and mountains" that would later appear in his art'),
 'CRYST': W(WH, 'Hablik maintained a strong lifelong interest in crystals and geological forms generally.'),
 'FLY': W(WH, 'he created depictions of temples, flying cities, and crystal chasms'),
 'CABINET': W(WH, 'he trained as a master cabinetmaker in Teplice, Vienna, and Prague'),
 'GLASS': W(WH, 'the Arbeitsrat für Kunst (English: Workers Council for Art) and the Glass Chain movement'),
 'ITZ': W(WH, 'He settled in Itzehoe, Germany, in 1907'),
 'STARRY': W(WH, 'Some of his paintings include Where from?'),
}
HD = dict(mr=EU, region='Germany (Itzehoe)', mm=PA, sj='GD', emo='Sublime', kind='painting, imagined building, expressionism', score=225, gf='Full-Bleed Color')
HT = 'wenzel hablik, hablik, crystal, utopian, visionary architecture, expressionism, glass chain, itzehoe'
E('HA458', 'Crystal Castle in the Sea', WH, '1914', 1914, 'Oil on canvas', HT + ', crystal castle, sea, blue, quartz, glass',
  "A castle of clear crystal points rises out of a deep blue sea, lit from within. At six, Hablik found a crystal and saw magic castles and mountains in it, which later came into his art.",
  [R('Crystal Castle in the Sea'), R('1914'), H['SIX']], museum='National Gallery Prague', rights='Public domain: Hablik died in 1934 (Wikimedia Commons: {lic}). Free to use.', **HD)
E('HA441', 'Firmament', WH, '1913', 1913, 'Oil on canvas', HT + ', firmament, cosmos, galaxy, planets, stars, blue, space',
  "Planets, comets and swirling stars wheel around a bright center in a deep blue cosmos. Hablik painted temples, flying cities and crystal chasms. He kept a lifelong interest in crystals and rocks.",
  [R('Firmament (1913) by Wenzel Hablik'), H['FLY'], H['CRYST']], museum='National M. K. Čiurlionis Museum of Art, Kaunas',
  rights="Public domain: Hablik died in 1934. The photograph is Rob Oo's, under {lic}; free to use with credit.", an="A visitor's photograph of the painting in the Kaunas museum (taken 11 September 2025), shared by Rob Oo under CC BY 4.0.", **HD)
E('HA453', 'Large Colorful Utopian Buildings', WH, '1922', 1922, 'Oil on canvas', HT + ', utopian buildings, color, abstraction, city, rainbow',
  "Towers, arches and stepped blocks in bright reds, blues and greens crowd together under rainbow arcs. Hablik belonged to the Workers Council for Art and the Glass Chain, groups of Expressionist architects.",
  [R('1922'), R('Oil on canvas'), H['GLASS']], museum='', rights='Public domain: Hablik died in 1934 (Wikimedia Commons: {lic}). Free to use.', **HD)
E('HA445', 'Glowing Algae, Aquarium in Naples', WH, '1911', 1911, 'Colored inks on paper', HT + ', algae, aquarium, naples, sea life, octopus, blue, ink',
  "Blue fronds of algae curl up through dark water, with an octopus and small fish among them. Hablik trained as a master cabinetmaker in Teplice, Vienna and Prague before he settled in Itzehoe in 1907.",
  [R('Světélkující řasy. Akvárium v Neapoli (1911), barevné tuše'), H['CABINET'], H['ITZ']], museum='National Gallery Prague', rights='Public domain: Hablik died in 1934 (Wikimedia Commons: {lic}). Free to use.',
  **{**HD, 'mm': DW, 'sj': 'SS', 'kind': 'drawing, sea life'})
