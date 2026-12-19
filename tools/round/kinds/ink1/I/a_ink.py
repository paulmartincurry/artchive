# Ink blots: three color cards of Rorschach's test (1921), ten pages of Justinus Kerner's Kleksographien (by 1862, printed 1890), four of Alexander Cozens's blot landscapes.
RT = 'Rorschach test'; HR = 'Hermann Rorschach'; JK = 'Justinus Kerner'; KL = 'Klecksography'; AC = 'Alexander Cozens'
F = {
 'R300': W(RT, 'After studying 300 mental patients and 100 control subjects, in 1921 Hermann Rorschach wrote his book Psychodiagnostik'),
 'RHUND': W(RT, 'After experimenting with several hundred inkblots which he drew himself, he selected a set of ten'),
 'RDIED': W(RT, 'Rorschach died the following year.'),
 'RSCHIZ': W(RT, 'Rorschach never intended the inkblots to be used as a general personality test, but developed them as a tool for the diagnosis of schizophrenia'),
 'RSIZE': W(RT, 'There are ten official inkblots, each printed on a separate white card, approximately'),
 'RPRINT': W(RT, 'The cards were reduced in size, the colors changed'),
 'R8': W(RT, 'the first multi-colored card in the set'),
 'RCHAM': W(RT, 'French subjects often identify a chameleon in card VIII'),
 'RLAST': W(RT, 'Being the last card'),
 'RKERNER': W(RT, 'It has been suggested that Rorschach\'s use of inkblots may have been influenced by German doctor Justinus Kerner'),
 'KLECKS': W(KL, 'his friends nicknamed him "Klecks", meaning "inkblot"'),
 'KEYES': W(KL, 'Justinus Kerner invented this technique when he started accidentally dropping blots of ink onto paper due to failing eyesight'),
 'KCART': W(KL, 'He elaborated these shapes into intricate cartoons and used them to illustrate his poems'),
 'K1857': W(KL, 'Kerner began a collection of klecksographs and poetry in 1857'),
 'KFOLD': W(KL, 'the paper is folded in half, so that the ink will smudge and form a mirror reflection in the two halves'),
 'KBLIND': W(JK, 'In 1851 he was compelled, owing to increasing blindness, to retire from his medical practice'),
 'KSUPER': W(JK, 'a leaning towards the supernatural'),
 'KSCHU': W(JK, "Robert Schumann set Kerner's poems in his Opus 35"),
 'KDIED': W(JK, '21 February 1862'),
 'CMETHOD': W(AC, 'In 1785 Cozens published a pamphlet on this manner of drawing landscapes from blots'),
 'CLEO': W(AC, 'which recommends that artists should look for inspiration in stains or marks on old walls'),
 'CBORN': W(AC, 'was a British landscape painter in watercolours, born in Saint Petersburg, Russia'),
 'CSHIP': W(AC, 'who worked for Peter I as a shipbuilder'),
 'CETON': W(AC, 'From 1763 to 1768 he was drawing-master at Eton College'),
 'CBECK': W(AC, 'Beckford continued to correspond with him for some years'),
 'CSON': W(AC, 'His son was John Robert Cozens'),
 'CREVIVE': W(AC, 'he was not very highly regarded in the 19th century, until interest in him and his writings revived in the 1920s'),
}
IT = 'ink blots, inkblot, blot, chance, accident, symmetry, '
def RO(k, n, note, evs, **ov):
    E(k, f'Card {n} (Rorschach inkblot test)', 'Hermann Rorschach', '1921', 1921, 'Printed card', IT + 'rorschach, rorschach test, inkblot test, psychodiagnostik, psychology, color, card ' + n.lower(), note,
      [R('Rorschach inkblot test'), R('1921'), R('Hermann Rorschach (died 1922)')] + evs,
      **{**dict(mr=EU, region='Switzerland', mm=DW, sj='MG', emo='Wonder', kind='inkblot, psychological test card', museum='', score=240, gf='Full-Bleed Color',
      rights='Public domain: published in 1921; Rorschach died in 1922 (Wikimedia Commons: {lic}). Free to use. "Rorschach" is a registered trademark of the test\'s publisher, Hogrefe; the name here only credits the maker.',
      an="A scan of one of the ten printed cards, from a Commons file whose source is an archived web page; no holder is named. Cards I to VII on Commons are under 600 px and were left out; they wait for better scans."), **ov})
RO('RO27', 'VIII', "Two pink animal shapes climb the sides of a blot of blue, gray, pink and orange. This is the first card in the set to use more than one color. Rorschach drew several hundred blots and kept ten.", [F['R8'], F['RHUND']], titleOriginal='Rorschach blot 08')
RO('RO28', 'IX', "Orange, green and pink wash run into one another in a blot with a pale gap down its middle. Rorschach built the test from 300 patients and 100 controls and published it in 1921. He died the next year, at 37.", [F['R300'], F['RDIED'], W(HR, '1884')], titleOriginal='Rorschach blot 09')
RO('RO30', 'X', "Blue, yellow, pink and green blots scatter across the card like loose creatures around a central pair. It is the last card of the test. Rorschach meant the blots for diagnosing schizophrenia, not as a general personality test.", [F['RLAST'], F['RSCHIZ']], titleOriginal='Rorschach blot 10')

KT = IT + 'justinus kerner, kerner, klecksographien, kleksographien, klecksography, poems, german romanticism, black ink, '
def KE(k, p, t, tags, note, evs, **ov):
    E(k, f'{t} (Kleksographien' + (f', p. {p})' if p else ')'), 'Justinus Kerner', 'by 1862; printed 1890', 1890, 'Inkblot, reproduced in a printed book', KT + tags, note,
      [R('Klesksographien'), R('first published in 1890'), R('kerner1890')] + evs,
      **{**dict(mr=EU, region='Germany', mm=DW, sj='DB', emo='Dark Humor', kind='inkblot, klecksograph, book page', museum='Heidelberg University Library', score=230, gf='Line & Cut',
      rights='Public domain: Kerner died in 1862; printed in 1890 (Wikimedia Commons: {lic}). Free to use.',
      an="A page of the 1890 book edition of Kerner's Kleksographien, from the Heidelberg University Library scan on Commons. Each blot stands over Kerner's verse; the title describes the blot."), **ov})
KE('KE49', '', 'Horned Figure with Spread Arms', 'devil, horns, demon',
  "A black, mirror-image blot rises like a horned figure with arms spread wide, a few lines of verse beneath it. Kerner came to the blots by accident, dropping ink on paper as his eyesight failed.", [F['KEYES']])
KE('KE50', '', 'Skeleton on a Throne', 'skeleton, death, throne, gray',
  "A gray blot takes the shape of a skeleton seated on a scrolled base. Kerner worked his blots up into figures and wrote a poem for each. His verse leaned toward the supernatural.", [F['KCART'], F['KSUPER']], sj='SD')
KE('KE58', '', 'Thin Horned Imp', 'imp, goblin, horns',
  "A narrow blot stands up like a thin imp with horns and long dangling legs. The trick is to fold the paper over wet ink so the two halves mirror each other.", [F['KFOLD']])
KE('KE60', '', 'Swarm of Small Blots', 'insects, bugs, swarm, creatures, page',
  "Fifteen small blots are scattered over the page like insects, bats and winged beasts in flight. Kerner began collecting his blots and poems in 1857.", [F['K1857']])
KE('KE62', '', 'Memento mori', 'memento mori, bat, moth, skull, death',
  "A wide-winged blot with a skull at its center hangs over the printed heading Memento mori! and a long poem. Increasing blindness had forced Kerner to give up his medical practice in 1851.", [F['KBLIND']], sj='SD')
KE('KE64', '', 'Lady in a Dark Gown', 'woman, gown, dress, figure',
  "A blot stands like a woman in a wide dark gown with a stiff collar, her face formed by the fold. Kerner died in 1862. The book of his blots came out in 1890.", [F['KDIED']], emo='Whimsy')
KE('KE66', '', 'Squat Creature', 'creature, monster, eyes, bowed legs',
  "A squat black creature with staring eyes sits on two bowed legs. Robert Schumann set a cycle of Kerner's poems to music in 1840.", [F['KSCHU'], W(JK, 'composed in 1840')])
KE('KE67', '', 'Hooded Saint with a Staff', 'hood, saint, halo, staff, monk',
  "A hooded, bearded figure stands in a halo of letters, a slanting staff in one hand. Here Kerner added drawn lines to the blot itself.", [])
KE('KE71', '', 'Figure in a Peaked Hat', 'peaked hat, face, figure, ghost',
  "A blot with a peaked top and a pale face looks out from the middle of the page. Rorschach may have known Kerner's book when he made his own blots.", [F['RKERNER']])
KE('KE75', '', 'Masked Bust', 'mask, face, bust, ghost',
  "A blot shaped like a bust wears a wide, mask-like face with dark eye holes. As a boy, Rorschach loved making such blots so much his friends called him Klecks.", [F['KLECKS']])

CT = IT + 'alexander cozens, cozens, blot landscape, new method, landscape, brush and ink, 18th century, british art, '
E('CZ78', 'The Fallen Tree (A New Method, Plate 1)', 'Alexander Cozens', 'ca. 1785', 1785, 'Aquatint on paper', CT + 'fallen tree, aquatint, print',
  "A great uprooted tree lies across a slope in dark, rough masses under a pale sky. It is the first of the blot landscapes printed for Cozens's New Method of 1785. That book taught landscape drawing from blots.",
  [R('The Fallen Tree'), R("Plate 1 (‘blot’ landscapes: plates 1-16)"), F['CMETHOD']],
  mr=EU, region='England', mm=PR, sj='MG', emo='Melancholy', kind='blot landscape, aquatint', museum='The Metropolitan Museum of Art', score=235, gf='Line & Cut', dims='22.8 × 30.5 cm (sheet)',
  rights='Public domain (The Met, CC0; Wikimedia Commons: {lic}). Free to use.', an="From the Met's record and its open-access image on Commons.")
E('CZ77', 'A Blot-Lake with Boat, Surrounded by Trees', 'Alexander Cozens', '1735–86', 1760, 'Brush and black ink', CT + 'lake, boat, trees, brush, ink',
  "Heavy brushstrokes of black ink mass into trees around a lake, with a tiny boat at its center. Cozens credited a passage in Leonardo telling painters to find ideas in stains on old walls.",
  [R('A Blot-Lake with Boat, Surrounded by Trees'), R('Brush and black ink'), F['CLEO']],
  mr=EU, region='England', mm=DW, sj='MG', emo='Melancholy', kind='blot drawing', museum='The Metropolitan Museum of Art', score=230, gf='Line & Cut', dims='16.2 × 21 cm (sheet)',
  rights='Public domain (The Met, CC0; Wikimedia Commons: {lic}). Free to use.', an="From the Met's record and its open-access image on Commons.")
E('CZ89', 'The Glade', 'Alexander Cozens', 'ca. 1750', 1750, 'Brushed black ink and orange-brown ground on laid paper', CT + 'glade, forest, trees, brown',
  "Dark brushwork on an orange-brown ground makes a clearing ringed by trees, a small building in the light at its center. Cozens was born in Saint Petersburg. His father built ships for Peter the Great.",
  [R('The Glade'), R('Brushed black ink and orange-brown ground'), R('ca. 1750'), F['CBORN'], F['CSHIP']],
  mr=EU, region='England', mm=DW, sj='MG', emo='Melancholy', kind='blot drawing', museum='Yale Center for British Art', score=230, gf='Line & Cut',
  rights='Public domain (Yale Center for British Art, Paul Mellon Collection; Wikimedia Commons: {lic}). Free to use.', an="From the Yale Center for British Art's record as carried on Commons.")
E('CZ90', 'Tree and Distant Hills', 'Alexander Cozens', 'between 1750 and 1755', 1752, 'Brushed black ink and brown wash on laid paper', CT + 'tree, hills, wind, brown wash',
  "A leaning tree tosses in the wind before a line of low hills, all in loose ink and brown wash. Cozens was drawing master at Eton from 1763 to 1768. His son John Robert became a landscape painter too.",
  [R('Tree and Distant Hills'), R('between 1750 and 1755'), F['CETON'], F['CSON']],
  mr=EU, region='England', mm=DW, sj='MG', emo='Melancholy', kind='blot drawing', museum='Yale Center for British Art', score=225, gf='Line & Cut',
  rights='Public domain (Yale Center for British Art, Paul Mellon Collection; Wikimedia Commons: {lic}). Free to use.', an="From the Yale Center for British Art's record as carried on Commons.")
