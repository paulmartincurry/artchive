# Anton Seder, Das Thier in der decorativen Kunst (1896)
D.clear(); D.update(region='Germany', mr=EU, shelf=['Ornament', 'Colour plates'], emo='Dread', sj='DB',
    kind='art nouveau, jugendstil, ornament, design plate, pattern book, chromolithograph, animals, decorative art',
    rights=pd('Anton Seder died in 1916 and the book was published in 1896'))
AS = 'Anton Seder'
SF = {
 1: ("In 1889 Seder was chosen over thirty-nine other candidates to direct the new school of decorative arts in Strasbourg.", [W(AS, 'In 1889, he was appointed Director of the new École supérieure des arts décoratifs de Strasbourg, winning out over thirty-nine other candidates.')]),
 2: ("Seder was born in Munich in 1850 and enrolled at its Academy of Fine Arts at nineteen.", [W(AS, '(11 January 1850, Munich - 1 December 1916, Strasbourg)'), W(AS, 'At the age of nineteen, he enrolled at the Academy of Fine Arts, Munich.')]),
 3: ("Seder published at least ten books on drawing and painting between 1882 and 1903.", [W(AS, 'he published at least ten books on drawing and painting between 1882 and 1903')]),
 4: ("As director of the Strasbourg school, Seder put the workshop ahead of the classroom.", [W(AS, 'his emphasis on the workshop over the classroom')]),
 5: ("Seder also made decorative panels for the Institute of Zoology in Strasbourg.", [W(AS, 'he created decorative panels for the entrance hall and stairwell at the Institute of Zoology')]),
 6: ("Seder also worked in goldsmithing and ironwork.", [W(AS, 'He was also involved in goldsmithing and ironwork.')]),
}
def S(n, what, no, rx, tags, see, f, **ov):
    t = f"{what}, Plate {no} (Das Thier in der decorativen Kunst)" if no else f"{what} (Das Thier in der decorativen Kunst)"
    E(n, t, AS, '1896', 1896, 'Chromolithograph', 'anton seder, animal in decorative art, ' + tags, see + ' ' + SF[f][0], [R('date=1896'), RX(rx)] + SF[f][1], **ov)
S(598, 'Cover with a Sea Dragon', '', r'Cover illustration of', 'book cover, dragon, sea serpent, lettering, jugendstil lettering', "A long-necked sea dragon with a spiny crest rears up in front of a green disc, its scaly body coiling down the page. The title is lettered beside it.", 1, shelf=['Ornament', 'Type & lettering'], orig='Das Thier in der decorativen Kunst')
S(600, 'Dragons', 1, r'Illustration no\. 1 of', 'dragons, monsters, fantasy, lizard, serpent, green', "A dozen dragons in green and brown crawl, coil and fly over the sheet, drawn from different sides.", 3)
S(601, 'Crab and Fish Heads', 10, r'Illustration no\. 10 of', 'crab, fish, sea creatures, grotesque heads, red, orange', "A large orange crab raises its claws at the top of the sheet. Spiny fish heads with gaping mouths are scattered below it.", 2)
S(603, 'Dragons in Roundels', 12, r'Illustration no\. 12 of', 'dragons, monsters, fantasy, roundel, red, brown, wings', "Dragons fill round, arched and upright panels. The largest, a brown one with spread wings, crouches among plants in a half-circle at the foot.", 4)
S(605, 'Sea Serpents and Dragons', 14, r'Illustration no\. 14 of', 'dragons, sea serpent, monsters, fantasy, green, rocks', "A pale serpent with a long neck coils around a rock at the left. Green dragons fight and climb in the panels beside it.", 5)
S(606, 'Owls', 15, r'Illustration no\. 15 of', 'owls, birds, night, books, frieze, brown', "Four owls sit in a row across the top, and three more huddle on a branch at the lower right. Between them an owl flies through pines and a pale owl perches on a stack of books.", 6)
S(608, 'Marabou Storks', 17, r'Illustration no\. 17 of', 'marabou, stork, birds, dark blue, friezes, lettering', "Dark storks with heavy bills stand in rows and spread their wings in front of a pale sun. One fills the lower half of the sheet, lying along its width.", 1)
S(612, 'Feathers', 20, r'various bird feathers', 'feathers, bird feathers, pattern, red, blue, borders, peacock', "Feathers in red, blue and brown are worked into borders, repeats and fan shapes, with single feathers drawn between them.", 3)
S(613, 'Eagles', 21, r'large birds of prey', 'eagles, birds of prey, wings, heraldic eagle, brown', "Brown eagles are drawn in flight, perched and landing. At the lower left one faces front with wings raised, like an eagle on a coat of arms.", 2)
S(614, 'Pheasants', 22, r'of pheasants', 'pheasants, birds, red, pattern, tail feathers, borders', "Pheasants with long tails perch along the top border. Below, panels in red and olive repeat the birds, and two fan their tails face to face.", 4)
