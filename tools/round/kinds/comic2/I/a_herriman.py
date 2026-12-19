# George Herriman's Krazy Kat Sunday pages, 1916-1922, from Wikimedia Commons (printed pages and scans of the original art).
GH = 'George Herriman'; KK = 'Krazy Kat'
D.update(mr=AM, region='United States (New York)', mm=PR, sj='MG', emo='Whimsy', kind='comic strip, comics, sunday comics, newspaper comic, cartoon', museum='', score=230, gf='Line & Cut',
         rights='Public domain: published in a US newspaper before 1931 (Wikimedia Commons: {lic}). Free to use.',
         an="The date is the Sunday the page ran, from the Commons record.")
T = 'comic strip, comics, sunday comics, newspaper comics, krazy kat, george herriman, ignatz mouse, offissa pupp, brick, coconino county, arizona, desert, cartoon, sequential art, hearst'
F = {
 'LOVE': W(KK, 'Krazy nurses an unrequited love for the mouse, but Ignatz despises Krazy and constantly throws bricks at Krazy\'s head'),
 'PUPP': W(KK, 'A third principal character, Officer Bull Pupp, often appears and attempts to protect Krazy by thwarting Ignatz\'s attempts and imprisoning him.'),
 'COCO': W(KK, 'Krazy Kat takes place in a heavily stylized version of Coconino County, Arizona'),
 'LAYOUT': W(KK, 'Herriman was also fond of experimenting with unconventional page layouts in his Sunday strips'),
 'HEARST': W(KK, 'publishing magnate William Randolph Hearst loved Krazy Kat, and it continued to appear in his papers throughout its run, sometimes only by his direct order'),
 'SUNDAY': W(GH, 'A Krazy Kat daily strip began in 1913, and from 1916 the strip also appeared on Sundays.'),
 'NOLA': W(GH, 'Herriman was born in New Orleans, Louisiana, to mixed-race Creole parents, and grew up in Los Angeles.'),
 'NAVAJO': W(GH, 'Herriman lived most of his life in Los Angeles, but made frequent trips to the Navajo deserts in the Southwestern United States.'),
 'MESA': W(GH, 'The Enchanted Mesa of New Mexico first appeared in Krazy Kat in the summer of 1916.'),
 'TAG': W(KK, 'mistakes the dog\'s frequent imprisonment of the mouse for an innocent game of tag'),
}
def DT(d): return RX(r'date\s*=\s*' + d)
def KP(k, d, dl, y, med, tags, note, evs, **ov):
    E(k, f'Krazy Kat, {dl}', GH, str(y), y, med, T + ', ' + tags, note, [DT(d)] + evs, **ov)
PG = 'Newspaper comic page'; OA = 'Ink on paper, original art for a newspaper page'
KP('KK62', '1916-04-30', '30 April 1916', 1916, PG, 'balloon, desert, trees',
  "Ignatz drifts across the desert hanging from a balloon while Krazy follows below, panel after panel. The strip had first run on Sundays that year, in 1916.", [F['SUNDAY']])
KP('KK63', '1916-05-14', '14 May 1916', 1916, PG, 'cave, tunnel, river, waterfall',
  "Krazy and Ignatz pass through tunnels, rivers and a waterfall in panels of every size. Herriman liked to break the Sunday page into panels of different shapes and sizes.", [F['LAYOUT']])
KP('KK66', '1916-07-09', '9 July 1916', 1916, PG, 'circles, round panels, night, balloon',
  "Three round panels set in a black band frame Krazy, Ignatz and a floating balloon. Herriman arranged his Sunday panels however he thought best told the story.", [F['LAYOUT']])
KP('KK68', '1916-08-06', '6 August 1916', 1916, OA, 'original art, night, train, desert',
  "Krazy and Ignatz cross a desert at night, a train running along the horizon, in Herriman's own ink drawing for the page. Herriman, born in New Orleans to Creole parents, grew up in Los Angeles.", [R('original art'), F['NOLA']])
KP('KK72', '1917-12-30', '30 December 1917', 1917, OA, 'original art, swamp, night, moon, lantern',
  "Krazy wanders a moonlit swamp of black ink and dense hatching in the original drawing for the page. The strip is set in a stylized Coconino County, Arizona.", [R('original'), F['COCO']], emo='Melancholy')
KP('KK77', '1918-10-13', '13 October 1918', 1918, OA, 'original art, chase, brick, desert',
  "A small figure chases a rolling ball across an open desert, step by numbered step, in Herriman's ink drawing for the page. Ignatz throws bricks at Krazy, who takes them as love.", [R('original'), F['LOVE']])
KP('KK78', '1918-12-17', '17 December 1918', 1918, OA, 'original art, birthday, cake, candles',
  "A birthday cake crowded with candles glows in the dark at the foot of the page, ringed by the strip's animals. Herriman often visited the Navajo deserts of the Southwest.", [R('original'), F['NAVAJO']])
KP('KK79', '1919-12-21', '21 December 1919', 1919, OA, 'original art, stove, winter, christmas',
  "Krazy and Ignatz meet in rooms and doorways across the page, a stove glowing at the bottom right. Officer Pupp tries to protect Krazy by jailing Ignatz.", [R('original'), F['PUPP']])
KP('KK84', '1922-04-02', '2 April 1922', 1922, OA, 'original art, trees, desert, mesa',
  "Bare trees and a mesa rise behind small figures crossing the desert in Herriman's drawing for the page. William Randolph Hearst loved the strip and kept it in his papers, sometimes by direct order.", [R('original'), F['HEARST']])
KP('KK85', '1922-06-25', '25 June 1922', 1922, 'Ink and watercolor on paper, original art for a newspaper page', 'original art, hand-colored, color, moon, desert, sunset',
  "A crescent moon and a red desert sunset fill the page, which Herriman colored by hand. The desert setting is a stylized Coconino County, Arizona.", [R('Hand-colored original'), F['COCO']], gf='Full-Bleed Color', emo='Sublime')
KP('KK86', '1922-10-08', '8 October 1922', 1922, OA, 'original art, jail, halt, brickyard',
  "A black panel marked Halt sits in the middle of the page, with small figures around it in the desert. Krazy takes Pupp's jailing of Ignatz for a game of tag.", [R('original'), F['TAG']])
