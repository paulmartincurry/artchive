# The Sola Busca tarot: the Albertina's uncolored engravings, from Wikimedia Commons.
SB = 'Sola Busca tarot'
def PD(): return 'Public domain: engraved in Italy about 1490 by an unknown maker (Wikimedia Commons: {lic}). Free to use.'
D.update(mr=EU, region='Italy', mm=PR, sj='GD', emo='Sublime', kind='tarot, tarot card, engraving', museum='Albertina, Vienna', rights=PD(), score=225, gf='Line & Cut',
         an="The Albertina's impressions are uncolored. The date is a placing: the Wikipedia article on the deck gives Hind's reading of about 1490 for the engraving and 1491 for the painted deck in Milan.")
T = 'tarot, tarot card, sola busca, sola-busca tarot, tarocchi, renaissance, engraving, 15th century, occult, divination, albertina'
F = {
 'ILL': W(SB, 'It is also the earliest tarot deck in which all the plain suit cards are illustrated'),
 'NUM': W(SB, 'Unlike the earlier Visconti-Sforza tarot decks, the cards of the Sola Busca are numbered.'),
 'ROM': W(SB, 'The trump cards have Roman numerals while the pips of the plain suits have Arabic numerals.'),
 'ONE': W(SB, 'A single complete hand-painted deck is known to exist, along with 35 uncolored cards held by various museums.'),
 'NIC': W(SB, 'a 2013 study identifying their author as the 15th-century painter Nicola di Maestro Antonio di Ancona, its authorship remains uncertain'),
 'MAR': W(SB, 'The characters depicted in the Sola-Busca cards include Nebuchadnezzar and Gaius Marius, the uncle of Julius Caesar.'),
 'ROME': W(SB, 'Trump cards loosely follow the rise and fall of the Roman Empire'),
 'ALB': W(SB, 'The Albertina museum in Vienna owns 23, including all of the trumps except the first and last, Mato and Nabuchodenasor.'),
 'FRIES': W(SB, 'The 20 trump cards originally belonged to Count Moritz von Fries, while the other three came from the Imperial Court Library.'),
 'PHOTO': W(SB, 'In 1907, the Busca-Serbelloni family donated black-and-white photographs of all 78 cards to the British Museum'),
 'SMITH': W(SB, 'Smith created the art for her deck two years after the acquisition of photographs of the Sola-Busca deck by the British Museum'),
 'BRERA': W(SB, 'The complete painted deck is housed at the Brera Museum in Milan.'),
 'HIND': W(SB, 'supposed that the deck was engraved around 1490 and then hand-painted in 1491'),
 'VEN': W(SB, 'many inscriptions on the cards refer without any doubt to the Republic of Venice'),
 'ALCH': W(SB, 'many images of the Sola Busca deck are related to themes of European alchemy'),
 '78': W(SB, 'The Sola-Busca deck comprises 78 cards including 21 trumps (trionfi) plus the Fool (Matte) and 56 suit cards.'),
}
def SC(k, name, num, desc, fact, factkey, suit=False):
    t = f'{name}, {"" if suit else "Trump "}{num} (Sola Busca tarot)'
    E(k, t, 'Maker unknown', 'ca. 1490', 1490, 'Engraving', T + ', ' + name.lower() + ('' if suit else ', trump, major arcana'), desc + ' ' + fact, [F[factkey]])
SC('C0', 'Panfilio', 'I', "A man in fantastic armor twists away from us, holding a shield lettered with his name, Panfilio.", "It is the earliest tarot in which every plain suit card is illustrated.", 'ILL')
SC('C1', 'Postumio', 'II', "Seen from behind, a soldier carries a great oval shield lettered Postumio past a small tower, a sword lying at his feet.", "Unlike the earlier Visconti-Sforza decks, these cards are numbered.", 'NUM')
SC('C2', 'Lenpio', 'III', "A soldier in a helmet raises a sword and holds out a burning branch, a bow and a bowl at his feet.", "Trumps carry Roman numerals and the suit cards Arabic ones.", 'ROM')
SC('C3', 'Mario', 'IIII', "Mario runs forward in a winged helmet, a round shield on his arm and a pennant on his lance.", "The figures include Nebuchadnezzar and Gaius Marius, uncle of Julius Caesar.", 'MAR')
SC('C6', 'Deotauro', 'VII', "A crowned man rides in a chariot shaped like a great fish, a dagger raised in his hand.", "The trumps loosely follow the rise and fall of the Roman Empire.", 'ROME')
SC('C7', 'Nerone', 'VIII', "Nero, bare-chested, leans on a wheel and lets something fall into the flames below him.", "Only one complete painted deck survives, with 35 uncolored cards in museums.", 'ONE')
SC('C9', 'Venturio', 'X', "A young soldier in a winged cap strides along with a long staff, one hand raised.", "The Albertina in Vienna owns 23 of the uncolored cards, including every trump but the first and last.", 'ALB')
SC('C11', 'Carbone', 'XII', "A bearded man in a pointed hat carries a lamp and a banner lettered S.P.Q.R.", "Many inscriptions on the cards refer to the Republic of Venice.", 'VEN')
SC('C12', 'Catone', 'XIII', "A young warrior lifts his sword, one foot on a severed head on the ground.", "The Albertina's twenty trumps once belonged to Count Moritz von Fries.", 'FRIES')
SC('C14', 'Metelo', 'XV', "A bearded man in armor sits on a wheeled seat beside a column with fire burning on top.", "The complete painted deck is in the Brera in Milan.", 'BRERA')
SC('C15', 'Olivo', 'XVI', "A crowned figure strides under a black sun with spiky rays, a beast curled at his feet.", "Scholars have read many of the pictures in terms of Renaissance alchemy.", 'ALCH')
SC('C16', 'Ipeo', 'XVII', "A bearded figure with bat wings wears a long string of beads, a small winged head floating above.", "A 2013 study named the painter Nicola di Maestro Antonio of Ancona as its maker, but authorship is still uncertain.", 'NIC')
SC('C17', 'Lentulo', 'XVIII', "A hooded, bearded man leans on a block beside a wheel, a burning mace beside him.", "The deck has 78 cards: 21 trumps, the Fool and 56 suit cards.", '78')
SC('C19', 'Nenbroto', 'XX', "Nimrod, in armor, falls headfirst beside his tower as flames sweep down from the sky.", "In 1907 the owners gave photographs of all 78 cards to the British Museum.", 'PHOTO')
SC('C20', 'Elena, Queen of Coins', '', "Elena sits crowned on a carved throne, holding up a large coin beside a vase on a stand.", "Pamela Colman Smith drew her tarot two years after the British Museum acquired photographs of this deck.", 'SMITH', suit=True)
SC('C22', 'Page of Swords', '', "A young man in a cap walks past a tree, a sword at his side.", "Hind thought the deck was engraved around 1490 and painted in 1491.", 'HIND', suit=True)
