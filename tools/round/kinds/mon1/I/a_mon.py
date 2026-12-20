# Monsters: five sections cut from a Hyakki Yagyō (night parade of demons) handscroll, and six pages of the Kaibutsu Gahon (1881).
HY = 'Hyakki Yagyō'
HYF = {'PARADE': W(HY, 'it refers to a parade of thousands of supernatural creatures known as oni and yōkai that march through the streets of Japan at night'),
       'PERISH': W(HY, 'Anyone who comes across the procession would perish or be spirited away by the yōkai'),
       'SHINJU': W(HY, 'One of the oldest and most famous examples is the 16th-century handscroll Hyakki Yagyō Zu'),
       'THEME': W(HY, 'The night parade was a popular theme in Japanese visual art.')}
YT = 'monsters, yokai, yōkai, oni, demons, night parade of one hundred demons, hyakki yagyo, hyakki yako, handscroll, emaki, japanese painting, '
def HYE(k, part, tags, note, evs, **ov):
    E(k, f'Night Parade of One Hundred Demons, section {part} (Hyakki yagyō emaki)', 'Maker unknown (Japan)', '16th or 17th century', 1600, 'Ink and color on paper, handscroll', YT + tags, note,
      [R('Night Parade With One Hundred Demons scroll'), R('precision1=century')] + evs,
      **{**dict(mr=EA, region='Japan', mm=PA, sj='DB', emo='Whimsy', kind='handscroll, yokai', museum='', score=230, gf='Full-Bleed Color',
      rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
      an="A section cut from a Commons file of the whole handscroll (Hyakki Yako 1.jpg), which names no holder and dates it to the 16th or 17th century; the full file is kept as rawHighResUrl. Creatures are described as seen, not named."), **ov})
HYE('SC3a', 'I', 'staff, bird, monster with a staff, ritual staff',
  "A shaggy monster with a beak strides along shouldering a ringed Buddhist staff, while a bright bird flies overhead and a blue goblin dances behind. The night parade is a procession of thousands of demons through the streets.", [HYF['PARADE']])
HYE('SC3b', 'II', 'biwa, koto, lute monster, musical instruments, tsukumogami, hedgehog',
  "A lute with a face walks on clawed feet, dragging a long zither that has grown legs of its own. A bristling beast and a lion-dog follow. Anyone who met the parade, the stories said, would die or be carried off.", [HYF['PERISH']])
HYE('SC3c', 'III', 'bowl, women, ghosts, white robes, monsters',
  "Pale figures in white rise behind a crouching blue creature with long hair. A bronze bowl crawls along the ground on spiny legs. The night parade was a popular subject in Japanese painting.", [HYF['THEME']])
HYE('SC3d', 'IV', 'oni, demons, red blob, mallet',
  "A knot of thin demons scrambles along, one raising a mallet, beside a round red creature with a single staring eye. The oldest known scroll of the parade, in a Kyoto temple, dates from the 16th century.", [HYF['SHINJU']], emo='Dark Humor')
HYE('SC3e', 'V', 'oni, demon with a spear, red mouth',
  "A demon with a red mouth and a black cap runs flat out at the end of the procession, a long spear over its shoulder.", [], emo='Tension')
KG = 'kaibutsu gahon, monster picture book, monsters, yokai, yōkai, japanese woodblock book, meiji, rikan mitsukata, nabeta gyokuei, '
def KGE(k, fol, t, tags, note, evs, **ov):
    E(k, f'{t} (Kaibutsu gahon, folio {fol})', 'Rikan Mitsukata (drawing); copied by Nabeta Gyokuei', '1881', 1881, 'Woodblock-printed book, color', KG + tags, note, [R('Kaibutsu Gahon'), R('1881'), R(f'fol. {fol}')] + evs,
      **{**dict(mr=EA, region='Japan', mm=PR, sj='DB', emo='Dread', kind='woodblock book, yokai', museum='', score=225, gf='Full-Bleed Color',
      rights='Public domain: printed in 1881 (Wikimedia Commons: {lic}). Free to use.',
      an="A page of the Kaibutsu Gahon (1881), from its Commons file; the record names the drawing as Rikan Mitsukata's, copied by Nabeta Gyokuei. The yokai is named from the record."), **ov})
KGE('SC6', '16b', 'Kiyohime', 'kiyohime, serpent, dragon, bell, dojoji, flames, jealousy',
  "A woman turning into a serpent wraps herself round a temple bell, red flames licking up her coils. In the story she loved a monk named Anchin, who rejected her. He hid under the bell at Dōjō-ji, and she coiled round it.",
  [R('Kiyohime'), W('Kiyohime', 'she fell in love with a Buddhist monk named Anchin'), W('Kiyohime', 'they hid him under the bonshō bell of the temple'), W('Kiyohime', 'started to coil around it')])
KGE('SC7', '16a', 'The Snake Hag (Hebi babā)', 'snake hag, hebi baba, jakotsu baba, snake, old woman, river',
  "A wild-haired old woman stands by a stream with a snake wound round her body, its red tongue flicking. The page names her the snake hag.",
  [R('snake hag')])
KGE('SC8', '20a', 'The Kasha', 'kasha, corpse stealer, cat monster, flames, coffin',
  "A spotted, cat-faced demon wreathed in red flames climbs over a fence. The kasha was said to steal corpses from coffins at funerals. It is now usually thought of as a cat.",
  [R('20a'), W('Kasha (folklore)', 'She supposedly stole corpses from coffins at funerals'), W('Kasha (folklore)', 'It is now generally regarded to be a monster in cat-form')])
KGE('SC9', '17a', 'Kuri babā', 'kuri baba, old woman, temple kitchen, cat, interior',
  "An old woman with long gray hair hunches in a kitchen beside a tub and a cat. Bundles and a sandal lie on the floor before her.",
  [R('17a')], emo='Dread')
KGE('SC10', '15b', 'Fox Fire (Kitsunebi)', 'kitsunebi, fox fire, foxes, will-o-the-wisp, flames, night',
  "Three foxes breathe out red flames among the grasses, and small fires float up into the sky above them. Fox fires were said to lead travelers off the road.",
  [R('kitsunebi'), W('Kitsunebi', 'the kitsunebi would light up places where there are no roads and make the humans lose their way')], emo='Wonder')
KGE('SC11', '19b', 'The Living Ghost (Ikiryō)', 'ikiryo, living ghost, woman, lantern, letter, jealousy, spirit',
  "A woman reads a letter by a paper lamp stand, a censer and a box set beside her. An ikiryō is the spirit of a living person. It was believed to leave the body to harm someone it held a grudge against.",
  [R('ikiryō'), W('Ikiryō', "all or part of the perpetrator's soul leaves the body, appearing in front of the victim to harm or curse them")], emo='Yearning')
