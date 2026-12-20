# Pamela Colman Smith's tarot, the first printing of 1909 (Roses & Lilies backs), from Wikimedia Commons.
# Labelled as Smith's work, the Waite-Smith tarot; "Rider-Waite" is a US Games trademark and is not used.
PCS = 'Pamela Colman Smith'; RW = 'Rider–Waite Tarot'
D.update(mr=EU, region='England (London)', mm=LE, sj='GD', emo='Yearning', kind='tarot, tarot card, occult, divination', museum='', score=240, gf='Full-Bleed Color',
         rights='Public domain: Pamela Colman Smith died in 1951 and the deck was published in 1909 (Wikimedia Commons: {lic}). Free to use.',
         an="Scanned from a 1909 first printing with Roses & Lilies backs, from a private collection, as the Commons page says. Titled as the Waite–Smith tarot, a name the deck also goes by; the publisher's later trademark name is not used.")
T = 'tarot, tarot card, waite-smith tarot, rider-waite-smith, pamela colman smith, 1909, occult, divination, golden dawn, illustration'
F = {
 'COMM': W(PCS, 'In 1909, Waite commissioned Smith to produce a tarot deck with appeal to the world of art'),
 'PIPS': W(PCS, 'The innovative cards depict full scenes with figures and symbols on all of the cards including the pips'),
 'PRATT': W(PCS, 'at the age of 15, she enrolled at the Pratt Institute'),
 'DOW': W(PCS, 'There she studied art under Arthur Wesley Dow'),
 '291': W(PCS, "making Smith the first painter to have a show at what had been until then a gallery devoted exclusively to the photographic avant-garde"),
 'MUSIC': W(PCS, 'Smith would paint visions that came to her while listening to music'),
 'WORM': W(PCS, "She illustrated Bram Stoker's last novel, The Lair of the White Worm in 1911"),
 'JAM': W(PCS, 'Smith wrote and illustrated two books about Jamaican folklore'),
 'PIXIE': W(PCS, "who is said to have given her the nickname 'Pixie'"),
 'PRESS': W(PCS, 'In 1904, she established The Green Sheaf Press'),
 'VOTE': W(PCS, 'Smith supported the struggle for the right to vote'),
 'CATH': W(PCS, 'In 1911, Smith converted to Roman Catholicism.'),
 'DIED': W(PCS, 'Smith died in her apartment at the Bencoolen House in Bude on 18 September 1951.'),
 'DEBT': W(PCS, 'Her possessions were auctioned off to pay her debts.'),
 'GRAVE': W(PCS, 'it is likely that she was buried in an unmarked grave'),
 'BOOKS': W(PCS, 'Smith also illustrated over 20 books'),
 'WIDE': W(PCS, 'This tarot deck became the standard among tarot card readers, and remains the most widely used today.'),
 'BORN': W(PCS, 'She was the only child of a merchant from Brooklyn'),
 'JAM2': W(PCS, 'In 1889, they moved to Jamaica'),
 'RED': W(PCS, 'Smith also donated her services for poster designs and toys to the Red Cross during World War I.'),
 'MOM': W(PCS, 'In 1896, while Smith was in art school, her mother died in Jamaica.'),
 'KEY': W(RW, 'The first version of this guide was published during 1909 and was titled The Key to the Tarot.'),
 'THEA': W(PCS, 'branching out into theatrical design for a miniature theatre'),
 'R&L': W(RW, 'The first printing was extremely limited and featured card backs with a roses and lilies pattern.'),
 '100M': W(RW, 'Estimates suggest over 100 million copies of the deck circulate across over 20 countries.'),
 'LEO': W(RW, 'He switched the order of the Strength and Justice cards so that Strength corresponded with Leo and Justice corresponded with Libra.'),
 'EDEN': W(RW, 'was changed to a depiction of the naked Adam and Eve in the Garden of Eden'),
 'DOVE': W(RW, 'the ace of cups featuring a dove carrying Sacramental bread'),
 'MINOR': W(RW, 'The Minor Arcana are illustrated with allegorical scenes by Smith, where earlier decks, with a few rare exceptions, had simple designs for the Minor Arcana.'),
 'US66': W(RW, 'In the United States, the deck became part of the public domain in 1966'),
 'GD': W(RW, 'both members of the Hermetic Order of the Golden Dawn'),
 'LEVI': W(RW, 'influenced by the 19th-century magician and occultist Eliphas Levi'),
 'CHR': W(RW, 'Christian imagery was removed from some cards, and added to others.'),
 'MUD': W(RW, 'In March 1910, a much larger printing featured better quality card stock and a "cracked mud" card back design.'),
 'SBSIM': W(SB, 'Notable similarities include the Three of Swords and the Ten of Wands in the Rider deck'),
 'SBSTR': W(SB, 'It also adopted the same idiosyncratic position for Strength, in its Major Arcana.'),
 'NAME': W(RW, 'some contemporary tarot readers call the original deck and its various iterations the "Smith–Waite deck"'),
}
def PC(k, name, num, desc, fact, keys, emo=None):
    t = f'{name}{(", " + num) if num else ""} (Waite–Smith tarot)'
    ov = {'emo': emo} if emo else {}
    E(k, t, 'Pamela Colman Smith', '1909', 1909, 'Color lithograph, card', T + ', ' + name.lower() + (', major arcana' if num else ', minor arcana'), desc + ' ' + fact, [F[x] for x in keys], **ov)
PC('C36', 'The Empress', 'III', "A crowned woman sits on cushions in a field of ripe wheat, a heart-shaped shield at her side and a waterfall behind.", "Waite commissioned the deck from Smith in 1909, wanting it to appeal to the art world.", ['COMM'])
PC('C37', 'The Emperor', 'IIII', "A bearded ruler in red sits on a stone throne carved with rams' heads, an ankh in one hand and an orb in the other.", "Smith and Waite were both members of the Hermetic Order of the Golden Dawn.", ['GD'], emo='Resolve')
PC('C38', 'The Hierophant', 'V', "A priest in a triple crown sits between two pillars, blessing two kneeling monks, crossed keys at his feet.", "Christian imagery was taken out of some cards and added to others.", ['CHR'])
PC('C39', 'The Lovers', 'VI', "A naked man and woman stand below an angel in the sun. A serpent winds round the fruit tree behind her, and a tree of flames stands behind him.", "Older decks showed a clothed couple blessed by a noble or cleric; this one makes them Adam and Eve in Eden.", ['EDEN'])
PC('C40', 'The Chariot', 'VII', "A crowned man in armor rides under a starry canopy, a black sphinx and a white sphinx lying before him.", "The symbols owe much to the nineteenth-century occultist Eliphas Levi.", ['LEVI'], emo='Resolve')
PC('C41', 'Strength', 'VIII', "A woman in white with a garland of flowers closes a lion's jaws, an infinity sign over her head.", "Waite moved Strength to eight and Justice to eleven, to fit astrology; the Sola Busca deck also puts Strength there.", ['LEO', 'SBSTR'], emo='Resolve')
PC('C42', 'The Hermit', 'VIIII', "An old man in a gray cloak stands on a snowy peak, holding up a lantern with a star inside.", "At 15 Smith enrolled at the Pratt Institute in Brooklyn.", ['PRATT'], emo='Melancholy')
PC('C44', 'Justice', 'XI', "A crowned figure in red sits between two pillars, a sword upright in one hand and scales in the other.", "Smith studied at Pratt under Arthur Wesley Dow.", ['DOW'], emo='Resolve')
PC('C47', 'Temperance', 'XIIII', "A winged angel with one foot in a pool pours water between two cups, a path running to a crown of light in the hills.", "In New York Smith sometimes painted visions that came to her while she listened to music.", ['MUSIC'])
PC('C52', 'The Sun', 'XVIIII', "A naked child rides a white horse under a red banner, sunflowers over the wall behind and a sun with a face above.", "The deck became the standard among tarot readers and is still the most widely used.", ['WIDE'], emo='Whimsy')
PC('C53', 'Judgement', 'XX', "An angel blows a trumpet from the clouds as naked figures rise from coffins floating on water, arms raised.", "An estimated 100 million copies circulate in more than 20 countries.", ['100M'], emo='Dread')
PC('C85', 'Three of Swords', '', "Three swords pierce a red heart under gray clouds and slanting rain.", "Scholars have noted how close this card is to the Sola Busca deck of about 1490.", ['SBSIM'], emo='Melancholy')
PC('C92', 'Ten of Swords', '', "A man lies face down by dark water with ten swords in his back, under a black sky.", "Smith died in Bude in Cornwall on 18 September 1951. Her possessions were auctioned to pay her debts.", ['DIED', 'DEBT'], emo='Dread')
PC('C59', 'Five of Cups', '', "A figure in a black cloak looks down at three spilled cups, two still standing behind, a bridge across the river.", "Her grave is unknown; she was probably buried in an unmarked one.", ['GRAVE'], emo='Melancholy')
PC('C64', 'Ten of Cups', '', "A couple raise their arms to a rainbow of ten cups while two children dance beside them.", "Earlier decks mostly gave the minor cards plain designs; Smith gave every one a scene.", ['MINOR'], emo='Whimsy')
PC('C91', 'Nine of Swords', '', "A woman sits up in bed with her face in her hands, nine swords on the dark wall above her.", "Smith's mother died in Jamaica in 1896, while Smith was still at art school.", ['MOM'], emo='Dread')
PC('C62', 'Eight of Cups', '', "A figure in red walks away with a staff toward the mountains under an eclipsed moon, eight cups left stacked behind.", "In 1889 her family moved to Jamaica.", ['JAM2'], emo='Yearning')
PC('C86', 'Four of Swords', '', "A knight's effigy lies on a tomb with hands together, three swords on the wall above and one along the base.", "She converted to Roman Catholicism in 1911.", ['CATH'], emo='Melancholy')
PC('C88', 'Six of Swords', '', "A ferryman poles a boat carrying a hooded woman and a child, six swords standing upright in the bow.", "She was the only child of a merchant from Brooklyn.", ['BORN'], emo='Melancholy')
PC('C56', 'Two of Cups', '', "A young man and woman pledge cups to each other beneath a winged lion's head over a caduceus.", "Ellen Terry is said to have nicknamed her Pixie.", ['PIXIE'])
PC('C57', 'Three of Cups', '', "Three women raise their cups in a dance among pumpkins and grapes.", "In 1904 she set up the Green Sheaf Press, which mostly published women writers.", ['PRESS'], emo='Whimsy')
PC('C78', 'Ten of Pentacles', '', "An old man in a patterned robe sits with two dogs by a gateway, a couple and a child beyond, ten coins spread over the scene.", "The first printing, in 1909, was very small and had backs patterned with roses and lilies.", ['R&L'])
PC('C94', 'Knight of Swords', '', "A knight charges on a white horse with his sword raised, trees bent and clouds torn by the wind.", "Smith worked on costumes and stage design, including for a miniature theater.", ['THEA'], emo='Fury')
PC('C108', 'Knight of Wands', '', "A knight in a yellow tunic patterned with salamanders reins in a rearing horse, pyramids behind.", "She illustrated Bram Stoker's last novel, The Lair of the White Worm, in 1911.", ['WORM'], emo='Fury')
PC('C67', 'Queen of Cups', '', "A queen on a throne by the shore gazes at an ornate lidded cup in her hands.", "Smith wrote and illustrated two books of Jamaican folk tales.", ['JAM'], emo='Yearning')
PC('C55', 'Ace of Cups', '', "A hand from a cloud holds a cup spilling five streams into a pond of water lilies, a dove above with a wafer.", "The dove with the sacramental bread was new to this deck.", ['DOVE'], emo='Sublime')
PC('C83', 'Ace of Swords', '', "A hand from a cloud holds up a sword crowned with a wreath and a palm branch, above bare mountains.", "In 1907 Alfred Stieglitz showed her paintings at his gallery 291, making her the first painter to show there.", ['291'], emo='Resolve')
PC('C97', 'Ace of Wands', '', "A hand from a cloud holds a budding wand, leaves falling, a castle on a hill below.", "Every card, the numbered suit cards included, shows a full scene.", ['PIPS'], emo='Resolve')
PC('C69', 'Ace of Pentacles', '', "A hand from a cloud holds a gold coin over a garden of lilies, a hedge arch opening onto mountains.", "The deck entered the public domain in the United States in 1966.", ['US66'], emo='Sublime')
PC('C90', 'Eight of Swords', '', "A bound and blindfolded woman stands in a ring of eight swords in the mud, a castle on the cliff behind.", "She supported the fight for women's votes.", ['VOTE'], emo='Dread')
PC('C73', 'Five of Pentacles', '', "Two beggars, one on crutches, pass through the snow beneath a lit window of five coins.", "In the First World War she gave poster designs and toys to the Red Cross.", ['RED'], emo='Melancholy')
PC('C77', 'Nine of Pentacles', '', "A woman in a robe of flowers stands in a vineyard, a hooded falcon on her gloved hand.", "Smith illustrated more than 20 books.", ['BOOKS'])
PC('C65', 'Page of Cups', '', "A young man in a flowered tunic holds a cup from which a fish looks out at him.", "Some readers now call the deck the Smith–Waite, to give her credit.", ['NAME'], emo='Whimsy')
PC('C61', 'Seven of Cups', '', "A dark figure faces seven cups floating in clouds, holding a head, a veiled figure, a snake, a castle, jewels, a wreath and a dragon.", "A much larger printing followed in March 1910, with a cracked mud pattern on the backs.", ['MUD'], emo='Dark Humor')
PC('C71', 'Three of Pentacles', '', "A stonemason on a bench in a church turns to a monk and a man holding plans, three coins carved in the arch.", "The Minor Arcana became allegorical scenes in her hands.", ['MINOR'])
PC('C106', 'Ten of Wands', '', "A man bends under a bundle of ten wands, carrying them toward a town.", "Scholars see the Sola Busca's Ten of Swords behind this card.", ['SBSIM'], emo='Melancholy')
PC('C84', 'Two of Swords', '', "A blindfolded woman sits by the sea under a crescent moon, two swords crossed over her chest.", "Waite wrote The Key to the Tarot in 1909 to go with the deck.", ['KEY'], emo='Melancholy')
