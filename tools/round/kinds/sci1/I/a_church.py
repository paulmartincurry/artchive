# Arthur Harry Church, Types of Floral Mechanism (1908): flowers drawn in section, from Wikimedia Commons scans of the book.
AC = 'Arthur Harry Church'
D.update(mr=EU, region='England (Oxford)', mm=DI, sj='MG', emo='Serenity', kind='botanical illustration, scientific illustration, flower, cross section, diagram', museum='', score=215, gf='Full-Bleed Color',
         rights='Public domain: published in 1908; Church died in 1937 (Wikimedia Commons: {lic}). Free to use.',
         an="A plate from Types of Floral Mechanism (Oxford, 1908), from the copy scanned for the Biodiversity Heritage Library, as the Commons record says. Titled by the species name printed on the plate.")
T = 'botanical illustration, scientific illustration, botany, flower, cross section, section, diagram, plant anatomy, types of floral mechanism, arthur harry church, oxford, 1908, science as art'
F = {
 'OX': W(AC, 'From 1908 to his retirement in 1930 he was a lecturer in botany at Oxford University'),
 'SADDLER': W(AC, 'Church was born in Plymouth, England, the son of a saddler'),
 'ILL': W(AC, 'He was a fine illustrator and photographer, sometimes illustrating his own publications.'),
 'DAUGHT': W(AC, 'Each daughter was given as her middle name the name of a plant in flower at the time of her birth'),
 'HOLLY': W(AC, 'Audrey Althea (hollyhock)'),
 'FIELD': W(AC, 'His particular fields of interest were phyllotaxy, the development and arrangement of parts of the flower'),
 'FRS': W(AC, 'He was elected as a Fellow of the Royal Society in 1921.'),
 'BOOK': R('Types of Floral Mechanism'),
}
def CH(k, sp, en, tags, note, evs, **ov):
    E(k, f'{sp}, flower in section', AC, '1908', 1908, 'Color plate', T + ', ' + en + ', ' + tags, note, [F['BOOK']] + evs, **ov)
CH('CH0', 'Leucojum vernum', 'spring snowflake', 'white, bell',
  "A white bell-shaped flower hangs from its stem, one half cut away to show the parts inside. Church published the plate in Types of Floral Mechanism in 1908. That year he began lecturing in botany at Oxford.", [F['OX']])
CH('CH2', 'Ribes sanguineum', 'flowering currant', 'pink, red, shrub',
  "Pink currant flowers are drawn whole and in half, showing the long tube of each bloom. Church, a saddler's son from Plymouth, drew the plates for his own book.", [F['SADDLER'], F['ILL']])
CH('CH3', 'Galanthus nivalis', 'snowdrop', 'white, winter, bulb',
  "A snowdrop droops from its stalk, drawn whole beside a half cut lengthwise. The arrangement of a flower's parts was the subject Church cared about most.", [F['FIELD']])
CH('CH5', 'Helleborus niger', 'christmas rose, hellebore', 'white, winter, open flower',
  "A wide white hellebore flower lies open, one side sliced away to show the ring of stamens. Church was elected a Fellow of the Royal Society in 1921.", [F['FRS']])
CH('CH6', 'Pyrus Malus', 'apple blossom, apple', 'pink, blossom, fruit tree',
  "A pink-tinged apple blossom is cut down the middle to show the ovary at its base. Church was known as a fine illustrator and photographer.", [F['ILL']])
CH('CH9', 'Crocus vernus', 'crocus', 'purple, spring, bulb',
  "A purple crocus rises on its long tube, with half the cup cut away to show the stamens and stigma. Church gave each of his three daughters a middle name from a plant in flower when she was born.", [F['DAUGHT']], emo='Joy')
CH('CH12', 'Narcissus poeticus', "poet's narcissus, daffodil", 'white, red rim, spring',
  "A white narcissus with a red-rimmed cup is drawn face on and cut in half. Church lectured in botany at Oxford from 1908 until he retired in 1930.", [F['OX']])
CH('CH18', 'Cydonia japonica', 'japanese quince, flowering quince', 'red, shrub',
  "A red quince flower is cut in half to show its cup of stamens. Church's main interests were how leaves and flower parts are arranged and how they develop.", [F['FIELD']])
CH('CH19', 'Nerium Oleander', 'oleander', 'pink, shrub, mediterranean',
  "A pink oleander flower is drawn with its tube split open to show the parts inside. One of Church's daughters was named Audrey Althea, for the hollyhock.", [F['DAUGHT'], F['HOLLY']])
CH('CH20', 'Viola odorata', 'sweet violet, violet', 'purple, blue, spring',
  "A violet is drawn whole and halved, showing the spur that holds its nectar. Church illustrated his own book, Types of Floral Mechanism, published in 1908.", [F['ILL']], emo='Serenity')
CH('CH22', 'Vinca major', 'periwinkle', 'blue, purple, groundcover',
  "A blue periwinkle with five twisted petals sits above a section of its narrow tube. Church was a fine illustrator, and at times drew his own plates.", [F['ILL']])
CH('CH23', 'Narcissus pseudo-narcissus', 'daffodil, wild daffodil', 'yellow, spring, bulb',
  "A yellow daffodil is cut lengthwise through its trumpet. Church was a Plymouth saddler's son who became a lecturer at Oxford.", [F['SADDLER'], F['OX']], emo='Joy')
