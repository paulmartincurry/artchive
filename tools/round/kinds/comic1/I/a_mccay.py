# Winsor McCay's Sunday pages: Little Nemo in Slumberland (New York Herald, 1905-1911) and Dream of the Rarebit Fiend (Evening Telegram, 1905), from Wikimedia Commons scans.
MC = 'Winsor McCay'; LN = 'Little Nemo'; WM = 'Winsor McCay'; RB = 'Dream of the Rarebit Fiend'
D.update(mr=AM, region='United States (New York)', mm=PR, sj='MG', emo='Whimsy', kind='comic strip, comics, sunday comics, newspaper comic, cartoon', museum='', score=235, gf='Full-Bleed Color',
         rights='Public domain: published in a US newspaper before 1931 (Wikimedia Commons: {lic}). Free to use.',
         an="Scanned from the newspaper page as printed; the date is the Sunday it ran, from the Commons record.")
T = 'comic strip, comics, sunday comics, newspaper comics, winsor mccay, little nemo, little nemo in slumberland, dream, dreams, slumberland, new york herald, art nouveau, cartoon, sequential art'
F = {
 'RUN': W(LN, 'Little Nemo in Slumberland ran in the New York Herald from October 15, 1905 until July 23, 1911.'),
 'SLUMB': W(LN, 'However, Nemo did not get into Slumberland until March 4, 1906.'),
 'PRINC': W(LN, "Due to Flip's interfering, Nemo did not get to see the Princess until July 8."),
 'HOME': W(LN, "After this, Nemo's dreams take place in his home town"),
 'JULY08': W(LN, 'On July 12, 1908, McCay made a major change of direction'),
 'BACK': W(LN, 'Slumberland continued to make sporadic appearances until it returned for good on December 26, 1909.'),
 'HEARST': W(LN, "The strip was renamed In the Land of Wonderful Dreams when McCay brought it to William Randolph Hearst's New York American"),
 'ARCH': W(WM, "The architecture he drew was inspired by that of carnivals, the 1893 World's Columbian Exposition in Chicago"),
 'PERSP': W(WM, 'In his drawing, McCay made bold, prodigious use of linear perspective, particularly in detailed architecture and cityscapes.'),
 'COLOR': W(WM, 'made color a central element in Little Nemo'),
 'NOUV': W(WM, 'a fantasy strip in an Art Nouveau style about a young boy and his adventurous dreams'),
 'SENDAK': W(LN, 'Maurice Sendak said that this strip inspired his book In the Night Kitchen'),
}
def DT(d): return R(f'Date={d}') if False else RX(r'date\s*=\s*' + d)
def NM(k, d, dl, y, tags, note, evs, **ov):
    E(k, f'Little Nemo in Slumberland, {dl}', MC, str(y), y, 'Color newspaper comic page', T + ', ' + tags, note, [DT(d)] + evs, **ov)
NM('NE21', '1905-11-26', '26 November 1905 (five panels)', 1905, 'turkey, giant, thanksgiving, moon, city',
  "A giant turkey fills a round panel, towering over city rooftops under the moon. The strip had started six weeks earlier, on 15 October 1905, in the New York Herald.", [F['RUN']])
NM('NE25', '1905-12-17', '17 December 1905 (panel nine)', 1905, 'santa claus, christmas, palace, golden city, spires',
  "Santa Claus and Nemo look out from a rooftop over a city of gold domes and spires. In these first weeks Nemo had not yet reached Slumberland. He got there on 4 March 1906.", [F['SLUMB']], small_ok=True, emo='Joy')
NM('NE57', '1906-04-29', '29 April 1906', 1906, 'birds, flight, condor, city, sky',
  "Nemo and his companions ride across the sky on enormous birds, a city spread out far below. McCay's cities drew on carnival buildings and on the 1893 World's Columbian Exposition in Chicago.", [F['ARCH']])
NM('NE70', '1906-07-29', '29 July 1906', 1906, 'dragon, jungle, princess, green, monster',
  "A huge green dragon carries Nemo and the Princess through a jungle, a canopy fixed to its back. Flip's meddling had kept Nemo from meeting the Princess until 8 July 1906, three weeks earlier.", [F['PRINC']], sj='DB')
NM('NE79', '1906-09-30', '30 September 1906', 1906, 'elephant, palace, hall, chase',
  "An elephant in a painted harness lumbers through a hall, tusks lowered, while a small figure runs ahead of it. McCay drew in steep linear perspective, above all in buildings and cityscapes.", [F['PERSP']], sj='DB')
NM('NE80', '1906-10-07', '7 October 1906', 1906, 'car, automobile, loop, moon, princess',
  "A red open car carrying Nemo and the Princess drives round a looping track under a watching moon. Maurice Sendak said the strip inspired his book In the Night Kitchen.", [F['SENDAK']], emo='Joy')
NM('NE105', '1907-01-27', '27 January 1907', 1907, 'ice palace, icicles, winter, moon, stairs',
  "Nemo and his party climb the stairs of a palace hung with icicles, lit by a full moon. McCay made color a central part of the strip.", [F['COLOR']], emo='Sublime')
NM('NE108', '1907-02-17', '17 February 1907', 1907, 'snow, toboggan, sled, winter, flip',
  "Nemo, Flip and a companion in a striped coat hurtle down a snowy slope on a toboggan, then tumble off. The last panel, as on every page, shows Nemo awake in bed.", [F['NOUV']])
NM('NE116', '1907-04-14', '14 April 1907', 1907, 'battleship, navy, cannon, sailors, royalty',
  "Nemo stands among royal guests on a battleship's deck as its guns fire out to sea. McCay drew it in an Art Nouveau style, a fantasy of a young boy's dreams.", [F['NOUV']], sj='SS')
NM('NE140', '1907-09-29', '29 September 1907', 1907, 'skyscrapers, city, new york, climbing, perspective',
  "Figures climb and leap across the faces of skyscrapers, high over the city's streets. McCay drew in bold linear perspective, above all in buildings and cityscapes.", [F['PERSP']], emo='Sublime')
NM('NE172', '1908-02-02', '2 February 1908', 1908, 'stretched, tall, legs, distortion, stilts',
  "Nemo and his companions are stretched tall and thin, their legs running the full height of the page. The panels grow with them, each one a narrow column.", [])
NM('NE175', '1908-02-23', '23 February 1908', 1908, 'palace, stairs, colonnade, architecture, perspective',
  "Nemo and two companions wander a vast palace of stone stairs and colonnades, drawn from high above. The buildings McCay drew owed much to the 1893 World's Columbian Exposition in Chicago.", [F['ARCH']], emo='Sublime')
NM('NE257', '1909-07-04', '4 July 1909', 1909, 'fireworks, fourth of july, independence day, night, rockets',
  "Rockets and fireworks burst over a dark town as Nemo and his friends watch. In this stretch of the strip Nemo dreamed in his home town. Slumberland returned for good on 26 December 1909.", [F['HOME'], F['BACK']], emo='Joy')
NM('NE288', '1910-01-02', '2 January 1910', 1910, 'crowd, doctor, palace, speech balloons',
  "The panels fill with crowds and outsize speech balloons as a whole palace calls for its doctor. Slumberland had returned for good the week before, on 26 December 1909.", [F['BACK']])
NM('NE289', '1910-09-25', '25 September 1910', 1910, 'airship, dirigible, night, town',
  "A great airship rises from a billowing shed above a town at night, Nemo's party aboard. The Herald ran the strip until 23 July 1911.", [F['RUN']])
NM('NE290', '1910-10-02', '2 October 1910', 1910, 'airship, dirigible, flags, night, landscape',
  "Nemo's party sails over a dark landscape in an airship hung with American flags. McCay made color a central part of the strip.", [F['COLOR']])
NM('NE291', '1910-10-09', '9 October 1910', 1910, 'airship, niagara falls, waterfall, spray',
  "An airship flies into the spray of a great waterfall, with Nemo's party crowding its rails. McCay drew in steep linear perspective, above all in landscapes and cities.", [F['PERSP']], emo='Sublime', sj='SS')
NM('NE294', '1910-10-30', '30 October 1910', 1910, 'airship, lighthouse, sea, fish, net',
  "An airship lowers a net into the sea beside a lighthouse and hauls up a load of fish. The strip had moved its dreams back to Slumberland at the end of 1909.", [F['BACK']], sj='SS')
NM('NE313', '1911-02-26', '26 February 1911', 1911, 'pittsburgh, steel mills, smokestacks, industry, city',
  "Nemo's airship arrives over the mills and smokestacks of Pittsburgh, and the city turns out to greet him. Later that year McCay took the strip to William Randolph Hearst's New York American.", [F['HEARST']])
NM('NE317', '1911-03-26', '26 March 1911', 1911, 'city, skyline, airship, crowd, parade',
  "The airship crosses a city skyline, then sets down among crowds and officials. Four months later, on 23 July 1911, the Herald ran its last Little Nemo page.", [F['RUN']])
NM('NE322', '1911-04-30', '30 April 1911', 1911, 'planets, space, cosmos, falling, stars',
  "Figures float and tumble among orange planets in a black sky. The Herald strip had less than three months left. It ended on 23 July 1911.", [F['RUN']], sj='GD', emo='Sublime')
RT = 'comic strip, comics, newspaper comics, winsor mccay, dream of the rarebit fiend, rarebit, nightmare, dream, silas, evening telegram, black and white, ink, cartoon'
G2 = {
 'SILAS': W(RB, 'For contractual reasons, McCay signed the strip with the pen name "Silas".'),
 'TEL': W(RB, 'Rarebit Fiend appeared in the Evening Telegram, a newspaper published by the Herald.'),
 'WAKE': W(RB, 'The character awakens in the closing panel and regrets having eaten the rarebit.'),
 'CHEESE': W(RB, 'usually after eating a Welsh rarebit—a cheese-on-toast dish'),
 'PORTER': W(RB, 'Porter produced a seven-minute live-action film adaptation called The Dream of a Rarebit Fiend in 1906 for the Edison Company.'),
 'NEMO': W(RB, 'Rarebit Fiend set up a formula which McCay was to use in the better-known Little Nemo.'),
}
def RF(k, d, dl, y, tags, note, evs, **ov):
    E(k, f'Dream of the Rarebit Fiend, {dl}', MC, str(y), y, 'Newspaper comic strip', RT + ', ' + tags, note, [DT(d)] + evs, mm=PR, gf='Line & Cut', **ov)
RF('RF384', '1905-01-07', '7 January 1905', 1905, 'giant, new york, skyline, harbor, statue of liberty',
  "A man grows to giant size and strides through New York, past its towers and the harbor. McCay signed the strip \"Silas\" for contractual reasons. It ran in the Evening Telegram, a paper published by the Herald.", [G2['SILAS'], G2['TEL']])
RF('RF387', '1905-01-28', '28 January 1905', 1905, 'bed, falling, space, weathervane, flight',
  "A man's bed tips and throws him out into the night, and he falls through the dark onto a weathervane. In the closing panel the dreamer wakes and regrets the Welsh rarebit, a cheese-on-toast dish. The same formula drove Little Nemo.", [G2['WAKE'], G2['CHEESE'], G2['NEMO']], emo='Dread')
RF('RF392', '1905-02-25', '25 February 1905', 1905, 'funeral, burial, coffin, grave, death',
  "A man lies in his coffin and hears the mourners speak over him as he is lowered into the grave. In 1906 Edwin S. Porter made a seven-minute live-action film of the strip for the Edison Company.", [G2['PORTER']], emo='Dread', sj='SD')
