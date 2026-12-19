# India: prints of the Ravi Varma Press. Italy: Mataloni's Auer gaslight poster, from Les Maîtres de l'Affiche.
D.clear(); D.update(mr=SA, region='India (Maharashtra)', emo='Sublime', sj='GD', mm='Print & Woodcut', mg='Print',
                    kind='chromolithograph, oleograph, print, popular print, calendar art, hindu, india, ravi varma press')
RV = 'Raja Ravi Varma'
P94 = W(RV, 'Ravi Varma started a lithographic printing press in Ghatkopar, Mumbai in 1894 and later shifted it to Malavli near Lonavala, Maharashtra in 1899.')
PAF = W(RV, 'known for making affordable lithographs of his paintings available to the public')
PGD = W(RV, 'produced by the press were mostly of Hindu gods and goddesses in scenes adapted mainly from the Mahabharata, the Ramayana and the Puranas.')
PSC = W(RV, 'in 1901, the press was sold to his printing technician from Germany, Fritz Schleicher')
PNW = W(RV, "Schleicher continued to print Ravi Varma's prints, but later employed other artists to create new designs.")
PFI = W(RV, 'the press continued until the factory was destroyed in a fire in 1972')
PDT = W(RV, '2 October 1906')
RVR = 'Raja Ravi Varma died in 1906'

E(484, "A Swan Telling Damayanti of Nala's Love", 'Raja Ravi Varma', 'undated (the press opened in 1894)', 1900, 'Chromolithograph',
  'raja ravi varma, hamsa damayanti, swan, woman, red sari, lotus pond, mahabharata, nala',
  "A woman in a red sari leans on a stone pedestal and listens to a white swan perched on it, beside a lotus pond. She is Damayanti, hearing of Nala's love from the swan, a story from the Mahabharata. Ravi Varma opened a lithographic press near Mumbai in 1894 to make prints of his paintings affordable. This one is in the Wellcome Collection.",
  [R("A swan telling Damayanti of Nala's love. Chromolithograph by R. Varma."), R('Depiction of scenes from the Mahabharata by Raja Ravi Varma'), P94, PAF, R('Wellcome Collection gallery')],
  museum='Wellcome Collection, London', score=235, emo='Yearning', sj='MG',
  rights=f"The print is public domain: {RVR}. The photograph is the Wellcome Collection's, CC BY 4.0: credit Wellcome Collection.")
E(486, 'Lakshmi and Saraswati (Lakshmi Saraswati Sanyog)', 'Raja Ravi Varma', '1910', 1910, 'Chromolithograph',
  'raja ravi varma, lakshmi, gajalakshmi, saraswati, elephants, lotus, peacock, veena, goddess',
  "Lakshmi stands on a pink lotus between two white elephants that raise their trunks over her. Saraswati sits at the left with a stringed instrument, and a peacock stands in front. The Ravi Varma Press at Malavli issued the print in 1910 as its registered number 736. Varma had died in 1906, and the press had belonged since 1901 to its German technician, Fritz Schleicher.",
  [R('Lakshmi as "Gajalakshmi" is flanked by two elephants, and here she is joined by Sarasvati and her peacock'), R('Registered No. 736'), R('Ravi Varma Press, Malavi'), R('|Date=1910'), PSC, PDT],
  score=230, rights=pd(RVR + ' and the print was published in 1910'))
E(492, 'Matsya, the Fish Avatar of Vishnu', 'Ravi Varma Press', '1910s to 1920s', 1915, 'Chromolithograph',
  'matsya, vishnu, avatar, fish, sea, blue skin, four arms, conch, discus, children',
  "A blue-skinned, four-armed god rises from the mouth of a great fish at sea, holding a discus and a conch while four children cling to him. The print shows Matsya, the fish avatar. It came from the Ravi Varma Press in the 1910s or 1920s. The press's prints were mostly of Hindu gods and goddesses, in scenes from the Mahabharata, the Ramayana and the Puranas.",
  [R('Matsya avatar by Raja Ravi Varma'), RX(r'\{\{other date\|s\|1910\}\}-1920s'), R('Lithograph or Oleograph prints by Raja Ravi Varma Press'), PGD],
  rights=pd('a print published in India by the Ravi Varma Press in the 1910s or 1920s'),
  an="The Commons file credits Ravi Varma himself; he died in 1906 and the press later used other artists, so the label gives the press.")
E(499, 'Chitralekha', 'After Raja Ravi Varma', 'undated (Varma died in 1906)', 1905, 'Chromolithograph',
  'raja ravi varma, chitralekha, usha, aniruddha, two women, portrait, painting, bedroom, red curtain, bhagavata',
  "Two women sit close together in a room hung with a red curtain, a small painted portrait of a prince propped beside them. They are the princess Usha and her companion Chitralekha, from the Bhagavata. Chitralekha painted every prince she knew until Usha recognized Aniruddha, the man from her dream. The Ravi Varma Press made the print from a painting by Varma.",
  [R('Print from the Ravi Varma Press derived from a painting by Raja Ravi Varma depicts an incident in the Bhagavata.'), R('Usha is unable to identify the person in her dream when her companion Chitralekha paints pictures of all the princes known to her.'), R('50 x 35 cm')],
  museum='The Hemamalini and Ganesh Shivaswamy collection, Bengaluru', dims='50 × 35 cm', emo='Yearning', sj='MG', score=225,
  rights=pd(RVR + '; the print reproduces his painting'))
E(504, 'Madri', 'After Raja Ravi Varma', '1910s', 1915, 'Chromolithograph',
  'raja ravi varma, madri, woman, red sari, fruit, tray, oranges, grapes, mahabharata, maharashtrian lady',
  "A woman in a red sari dotted with gold carries a tray of oranges and grapes at her shoulder. The print is titled Madri, after the second wife of King Pandu in the Mahabharata. It was made in the 1910s from Varma's oil painting of a Maharashtrian lady carrying fruit. Varma had died in 1906.",
  [R('A chromolithograph print titled "Madri", who is the second wife of King Pandu in the epic Mahabharata.'), R('is derived from an oil painting titled "Maharashtrian lady carrying fruits"'), R('|date=1910s'), R('The author of the original work died in 1906, and the reproduction was created in the 1910s.')],
  emo='Yearning', sj='MG', score=225, rights=pd(RVR + ' and the print was made in the 1910s'))

D.clear(); D.update(mr=EU, region='Italy (Rome)', emo='Sublime', sj='MG')
GM = 'it:Giovanni Maria Mataloni'
E(497, "Incandescent Gas Light, Auer Patent (Società Anonima per l'Incandescenza a Gas, Brevetto Auer)", 'Giovanni Maria Mataloni', '1895', 1895, 'Color lithograph',
  'mataloni, gas light, auer, mantle, woman, sunflower, rays, street lamp, liberty style, art nouveau, italy, rome',
  "A half-draped woman kneels before a sunflower and holds up a gas mantle that throws rays across the sheet. A lit street lamp stands by the lettering, which promises a saving of 50 percent. Mataloni designed the poster in 1895. This is plate 72 of Les Maîtres de l'Affiche, a series of 256 reduced poster reproductions issued in Paris from 1895 to 1900.",
  [R('Pl 72 - Giovanni Mataloni'), W(GM, "1895 - Società Anonima per l'Incandescenza a Gas - Brevetto Auer"),
   W("Les Maîtres de l'Affiche", 'refers to a series of 256 colour lithographic plates from an art publication (1895-1900)'),
   W("Les Maîtres de l'Affiche", 'The collection contained reproductions from the original works of ninety-seven artists in a smaller')],
  orig="Società Anonima per l'Incandescenza a Gas, Brevetto Auer", score=230, rights=pd('Giovanni Maria Mataloni died in 1944 and the plate was published in the 1890s'))
