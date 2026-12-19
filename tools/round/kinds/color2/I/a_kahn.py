# Autochromes, round one of two: Albert Kahn's Archives of the Planet and other early color photographers, from Wikimedia Commons.
AP = 'The Archives of the Planet'; AK = 'Albert Kahn (banker)'; AC = 'Autochrome Lumière'
KM = 'Musée départemental Albert-Kahn, Boulogne-Billancourt'
KR = 'Archives of the Planet, Musée départemental Albert-Kahn (Wikimedia Commons: {lic}). Free to use.'
T = 'autochrome, early color photography, color photograph, archives of the planet, albert kahn, glass plate'
D.update(mr=EU, mm=PH, sj='MG', emo='Yearning', kind='autochrome, early color photography', museum=KM, rights=KR, score=225, gf='Full-Bleed Color')
F = {
 '72K': W(AP, 'resulted in 183,000 meters of film and 72,000 color photographs from 50 countries'),
 'CRASH': W(AP, 'The project was halted in 1931 after Kahn lost most of his fortune in the stock market crash of 1929.'),
 'BORN': W(AK, 'He was born Abraham Kahn in Marmoutier'),
 'GARD': W(AK, 'In 1893 he acquired a large property in Boulogne-Billancourt'),
 'GSTY': W(AK, 'a variety of garden styles including English, Japanese, a rose garden and a conifer wood'),
 'DIED': W(AK, 'Kahn died at Boulogne-Billancourt, Hauts-de-Seine, France on 14 November 1940 during the Nazi occupation of France.'),
 'PARK': W(AK, 'the garden was turned into a public park in which Kahn would still take walks'),
 'JAPAN': W(AK, 'In 1909, Kahn travelled with his chauffeur and photographer, Alfred Dutertre, to Japan on business'),
 'STARCH': W(AC, 'grains of potato starch dyed red-orange, green, and blue-violet'),
 'EXPO': W(AC, 'Autochrome plates required much longer exposures than black-and-white plates and films'),
 'MOVE': W(AC, 'it was not practical to photograph moving subjects'),
 'GRAIN': W(AC, 'The dyed starch grains were graded to between 5 and 10 micrometers in size'),
 'LIGHT': W(AC, 'When the finished image was viewed by transmitted light'),
 'END': W(AC, 'Alticolor, was introduced in 1952 and discontinued in 1955'),
 'FILM': W(AC, 'first Lumière Filmcolor sheet film in 1931, then Lumicolor roll film in 1933'),
}
def K(k, t, who, dl, y, region, mr, tags, note, keys, **ov):
    E(k, t, who, dl, y, 'Autochrome (color glass plate)', T + ', ' + tags, note, [F[x] if isinstance(x, str) else x for x in keys], region=region, mr=mr, **ov)
SP = 'Stéphane Passet'; AL = 'Auguste Léon'; GC = 'Georges Chevalier'; FG = 'Frédéric Gadmer'
K('C13', "À la Grappe d'Or, Paris", SP, '1914', 1914, 'France (Paris)', EU, 'paris, shop front, cafe, street, belle epoque',
  "A wine shop called À la Grappe d'Or fills the frame, its painted front and windows beside a green street urinal. Kahn's project made 72,000 color photographs in 50 countries.", ['72K'], an="The holder's caption places it, with a question mark, on the rue de Montparnasse.")
K('C29', 'Nandi, Kashi Vishwanath Temple, Benares', SP, '1914', 1914, 'India (Varanasi)', SA, 'varanasi, benares, nandi, bull, shiva, temple, garlands, hinduism',
  "A carved bull, painted orange-red and hung with garlands of carnations, kneels on a plinth. Nandi is the mount of Shiva. The present temple was built in 1780 by Ahilyabai Holkar, queen of Indore.",
  [R('statue of the sacred bull Nandi (or Nandin), mount of Shiva'), W('Kashi Vishwanath Temple', 'The current structure was constructed on an adjacent site by the Maratha ruler Ahilyabai Holkar of Indore in 1780.')], emo='Sublime')
K('C56', "Gateway of Akbar's Tomb, Sikandra", SP, '1913', 1913, 'India (Agra)', SA, 'akbar, mughal, tomb, sikandra, agra, architecture',
  "The great arched gateway of the tomb rises in red sandstone inlaid with white marble patterns. Akbar's son Jahangir built the tomb between 1605 and 1613.", [W('Tomb of Akbar', 'The tomb was built in 1605–1613 by his son, Jahangir')], emo='Sublime')
for k_, t_, n_, ev_ in [
  ('C70', 'Noh Costumes, Kyoto: Two Kosode in Kara-ori', "Two Noh robes woven in gold and colored silk hang on stands, a man in a dark kimono standing beside them. They were shown to the photographer by Kongō Kinnosuke. Noh is Japan's oldest major theater art still regularly performed.", [R('two kosode in kara-ori, presented by Kongô Kinnosuke'), W('Noh', "It is Japan's oldest major theater art that is still regularly performed today.")]),
  ('C71', 'Noh Theater, Kyoto: Benkei Fights Yoshitsune (Hashi-Benkei)', "A masked actor in white swings a halberd at a young warrior in red, in a scene from the play Hashi-Benkei. Benkei went on to serve Yoshitsune. Autochromes needed long exposures, so the actors had to hold still.", [R('fight between Benkei and Minamoto Yoshitsune from the play Hashi-Benkei'), W('Benkei', 'He later came to respect and serve the famous warrior Minamoto no Yoshitsune'), 'EXPO']),
  ('C72', 'Noh Theater, Kyoto: The Shite of Mochizuki', "The lead actor, in a red-and-gold robe and a lion's mane, plays Ozawa-no-Tomofusa in the play Mochizuki. Noh actors use set gestures and masks for ghosts, women, gods and demons.", [R('shite (main actor) of the play Mochizuki, playing Ozawa-no-Tomofusa'), W('Noh', 'the iconic masks represent specific roles such as ghosts, women, deities, and demons')]),
  ('C73', 'Noh Theater, Kyoto: Inari in Kokaji', "The lead actor plays the fox spirit Inari in the play Kokaji, in a long white wig, a green skirt and a fox on his crown. Noh grew out of sarugaku in the mid-1300s.", [R('shite (main actor) playing the character of Inari in the play Kokaji'), W('Noh', 'in the mid 14th century and continues to be performed today')]),
]:
    K(k_, t_, SP, '1912', 1912, 'Japan (Kyoto)', EA, 'noh, japan, kyoto, theater, costume, kimono, mask', n_, ev_, rights=KR, emo='Sublime')
K('C118', 'Mural of Krishna and Radha, Lahore', SP, 'ca. 1914', 1914, 'Pakistan (Lahore)', SA, 'krishna, radha, mural, lahore, temple, painting, hinduism',
  "A painted shrine panel shows Krishna and Radha under a carved arch, framed by patterned walls. Each autochrome plate was coated with grains of potato starch dyed red-orange, green and blue-violet.", ['STARCH'])
K('C122', 'A Convict Wearing the Cangue, Urga', SP, '1913', 1913, 'Mongolia (Ulaanbaatar)', EA, 'cangue, pillory, prisoner, punishment, mongolia, urga',
  "A man stands on open ground with his head through a large wooden board locked around his neck. The holder's caption says he was probably a soldier. Wearers of the cangue relied on passersby for food.",
  [R('A convict (probably a soldier) serving the cangue or pillory'), W('Cangue', 'The offender had to rely on passersby for food.')], emo='Dread', sj='RW')
K('C135', 'The Golden Temple, Amritsar', SP, 'ca. 1914', 1914, 'India (Amritsar)', SA, 'golden temple, harmandir sahib, amritsar, sikh, pool, reflection',
  "The gilded temple sits in the middle of its pool, doubled in the still water. Ranjit Singh rebuilt it in marble and copper in 1809 and covered the sanctum with gold leaf in 1830.",
  [W('Golden Temple', 'rebuilt it in marble and copper in 1809, and overlaid the sanctum with gold leaf in 1830')], emo='Sublime')
K('C140', "Princess Kitashirakawa in Albert Kahn's Garden, Cap-Martin", 'Roger Dumas', '1923', 1923, 'France (Roquebrune-Cap-Martin)', EU, 'princess kitashirakawa, japan, garden, cap-martin, portrait',
  "A woman in a long white coat stands among aloes and red flowers. She is Princess Kitashirakawa Fusako, Kahn's guest at his villa. He first went to Japan on business in 1909.", [R('Princess Kitashirakawa Fusako, a guest of Albert Kahn'), 'JAPAN'], rights=KR)
K('C156', 'A Gate of the Fatima Masumeh Shrine, Qom', FG, '1927', 1927, 'Iran (Qom)', SA, 'qom, shrine, fatima masumeh, iran, persia, minarets, shia',
  "Two tall minarets flank a tiled gateway above a dry riverbed. Millions of Shia Muslims come to Qom every year to honor Fatima Masumeh.", [W('Fatima Masumeh Shrine', 'Every year, millions of Shia Muslims travel to Qom to honor Fatima Masumeh')], emo='Sublime')
K('C187', 'Rue Brise-Miche, Paris', AL, '1914', 1914, 'France (Paris)', EU, 'paris, street, old paris, alley, marais',
  "A narrow street in the 4th arrondissement runs between tall, peeling house fronts toward a patch of light. Kahn began building his garden at Boulogne-Billancourt in 1893.", [R('Rue Brise-Miche (Paris 4e arrond.)'), 'GARD'], emo='Melancholy')
K('C212', 'Hanuman, Lahore', SP, 'ca. 1914', 1914, 'Pakistan (Lahore)', SA, 'hanuman, ramayana, monkey god, lahore, relief, orange',
  "A carved figure of Hanuman, general of the monkey army in the Ramayana, glows bright orange in relief. The starch grains that made the colors were only 5 to 10 micrometers across.", [R('Hanuman, the General of the Monkey Army in the Ramayana'), 'GRAIN'], emo='Fury', sj='GD')
K('C217', 'A Street in Peshawar', SP, 'ca. 1914', 1914, 'Pakistan (Peshawar)', SA, 'peshawar, street, houses, balconies, punjab',
  "Tall houses with wooden balconies lean over a quiet lane, a figure in white at the far end. Moving subjects were hard to catch on an autochrome plate.", [R('Peshawar, Punjab, India. A street in 1914'), 'MOVE'])
K('C218', 'Flower Sellers at the Golden Temple, Amritsar', SP, '1914', 1914, 'India (Amritsar)', SA, 'flowers, marigolds, golden temple, amritsar, sikh, pilgrims',
  "A seller crouches by a heap of yellow marigolds on the marble pavement, under a broad umbrella. The flowers were sold to Sikh pilgrims on 15 January 1914. The Golden Temple is open to people of every faith.",
  [R('Selling flowers to Sikh pilgrims at the Golden Temple'), R('January 15, 1914'), W('Golden Temple', 'The Golden Temple is an open house of worship for all people, from all walks of life and faiths.')])
K('C269', 'Rabindranath Tagore and Anna de Noailles', AL, '1920', 1920, 'France (Paris)', EU, 'tagore, anna de noailles, poets, portrait, nobel',
  "The poet Anna de Noailles, in a feathered hat and green shawl, sits beside Rabindranath Tagore in a dark robe. Tagore was the first non-European to win the Nobel Prize in Literature. She won the Grand Prix of the Académie Française.",
  [R('Mr Rabindranath Tagore et Comtesse de Noailles'), W('Rabindranath Tagore', 'Tagore was the first non-European to receive a Nobel Prize in Literature'), W('Anna de Noailles', 'the Grand Prix of the Académie Française')])
K('C275', 'Rabindranath Tagore', AL, '1920', 1920, 'France (Boulogne-Billancourt)', EU, 'tagore, poet, portrait, india, nobel, bengal',
  "Tagore sits in a blue robe, his white hair and beard against a pale curtain. It was taken at Boulogne on 10 August 1920. Kahn's guests were photographed in his garden there.", [R('Boulogne , Mr Rabindranath Tagore'), 'GARD'])
K('C314', 'Bey Hamam, Thessaloniki', AL, '1913', 1913, 'Greece (Thessaloniki)', EU, 'bath house, hamam, ottoman, thessaloniki, domes',
  "Lead-gray domes rise over the old bath house, a man in a fez standing in the doorway. Sultan Murad II built it in 1444, the first Ottoman bath in the city.", [W('Bey Hamam', 'Built in 1444 by sultan Murad II, it was the first Ottoman bath in Thessaloniki')])
K('C320', 'Bread Merchant at the Market, Sarajevo', AL, '1912', 1912, 'Bosnia and Herzegovina (Sarajevo)', EU, 'bread, market, sarajevo, bosnia, merchant',
  "Round loaves are stacked on a stall while men in fezzes stand behind them. Léon photographed the market on 15 October 1912. Kahn's project was halted in 1931, after he lost his fortune in the crash.", [R('Bread merchant at the market'), 'CRASH'])
K('C326', 'The Sphinx and the Great Pyramid, Giza', AL, '1914', 1914, 'Egypt (Giza)', AF, 'sphinx, pyramid, giza, egypt, desert',
  "The Sphinx sits half-cleared of sand below the Great Pyramid. How it lost its nose is unknown, but it was not Napoleon's cannon.", [R('The great pyramid and the Sphinx in Gizeh'), W('Great Sphinx of Giza', "the nose was not destroyed by cannonfire from Napoleon's troops")], emo='Sublime')
K('C371', 'Serbian Women in Festive Dress, near Prizren', AL, '1913', 1913, 'Kosovo (Prizren)', EU, 'prizren, festive dress, embroidery, women, balkans, kosovo',
  "A row of women and girls in red and white embroidered dress sit and kneel on the grass. Léon photographed them on 9 May 1913. Kahn was born Abraham Kahn in Marmoutier, Alsace, in 1860.", [R('Serbian women in festive dress, near Prizren'), 'BORN'])
K('C377', 'Women from Smilevo', AL, '1913', 1913, 'North Macedonia (Smilevo)', EU, 'smilevo, macedonia, costume, embroidery, red, women',
  "Four figures stand outside a stone house in long red-and-white embroidered dress and white headscarves. The holder's caption calls them children in traditional costume from Macedonia.", [R('in traditional costumes from Macedonia, 1913')])
K('C397', 'Kurdish Girls Carrying Water Jars, Zakho', FG, '1927', 1927, 'Iraq (Zakho)', SA, 'kurdish, zakho, iraq, water jars, women',
  "Two young women in striped and patterned dresses balance clay jars, one on her shoulder. The town lies on the Little Khabur river, on the border between Iraq and Turkey.",
  [R('Deux femmes kurdes à Zakho. Irak, 11 mai 1927'), W('Zakho', 'the Little Khabur river, which flows west through the modern city to form the border between Iraq and Turkey')])
K('C445', 'Bishop Philippus Zhao Huaiyi', GC, '1926', 1926, 'France (Boulogne-Billancourt)', EU, 'bishop, china, catholic, portrait, magenta',
  "A Chinese bishop in a magenta cape and skullcap holds a cross on his chest. Chevalier photographed him at Boulogne on 14 December 1926. Kahn's gardens there mixed English, Japanese, rose and conifer gardens.", [R('Monseignr Philippe Tchao ( Evêque chinois )'), 'GSTY'], emo='Resolve', rights=KR)
K('C446', 'Rabindranath Tagore and Pratima Tagore', GC, '1926', 1926, 'France (Boulogne-Billancourt)', EU, 'tagore, family, portrait, saris, india',
  "Tagore sits in a dark robe while two women in saris stand behind him, one in orange and one in violet. The holder's record names one of them as Madame Tagore.", [R('Rabindranâth Tagore - Mme Tagore')], rights=KR)
K('C492', 'Tsuguharu Foujita', GC, '1930', 1930, 'France (Boulogne-Billancourt)', EU, 'foujita, painter, portrait, japan, montparnasse',
  "The painter sits with folded hands in a gray suit and blue tie, his fringe and round glasses his trademark. He had left Tokyo for Paris in 1913, at 27.", [R('Autochrome of Tsuguharu Fujita'), W('Tsuguharu Foujita', 'Foujita decided to leave in 1913, when he was 27 years old')], rights=KR)
K('C512', 'Béatrice Ephrussi de Rothschild', GC, '1923', 1923, 'France (Boulogne-Billancourt)', EU, 'rothschild, portrait, hat, feathers, villa ephrussi',
  "An older woman in a pink hat with a spray of feathers and a long string of pearls looks out from the frame. At her villa on the Riviera she kept flamingos, monkeys and gazelles. She left it to the Académie des Beaux-Arts.",
  [R('Charlotte-Béatrice Ephrussi, geb. Rothschild'), W('Béatrice Ephrussi de Rothschild', 'flamingos, budgerigars, monkeys, mongooses, antelopes, and gazelles'), W('Béatrice Ephrussi de Rothschild', 'bequeathed Villa Ephrussi and its art collections to the Académie des Beaux Arts')], rights=KR)
K('C547', 'The Gate of the Yellow Palace, Urga', SP, '1913', 1913, 'Mongolia (Ulaanbaatar)', EA, 'urga, ulaanbaatar, mongolia, gate, palace, buddhism',
  "A painted wooden gate with curved roofs stands on a muddy plain, its colors doubled in a puddle. Urga is now Ulaanbaatar.", [R('The gate of the Yellow Palace in Khuree')])
K('C559', 'The Taj Mahal, Agra', SP, '1914', 1914, 'India (Agra)', SA, 'taj mahal, agra, mughal, marble, reflection',
  "The white marble tomb stands at the end of its long pool and cypress avenue. Shah Jahan held the first ceremony there in 1643, on the twelfth anniversary of Mumtaz Mahal's death.", [W('Taj Mahal', 'The first ceremony held at the mausoleum was an observance by Shah Jahan, on 6 February 1643')], emo='Sublime')
K('C560', 'The Marble Causeway to the Golden Temple, Amritsar', SP, '1914', 1914, 'India (Amritsar)', SA, 'golden temple, amritsar, sikh, causeway, arch',
  "Seen through a carved arch, a marble causeway runs across the water to the gilded temple. Guru Arjan placed the Adi Granth there in 1604.", [W('Golden Temple', 'In 1604, Guru Arjan, the fifth Sikh Guru, placed a copy of the Adi Granth in the Golden Temple')], emo='Sublime')
K('C564', 'The Moulin Rouge, Boulevard de Clichy, Paris', SP, '1914', 1914, 'France (Paris)', EU, 'moulin rouge, paris, montmartre, windmill, pigalle',
  "The red windmill stands on the cabaret's roof, its name in big letters above an empty street. The building burned down the next year, in 1915.", [W('Moulin Rouge', 'The original venue was destroyed by fire in 1915')], an='Taken on 24 June 1914, as the Commons record gives it.')
