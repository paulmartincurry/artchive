# The design collection, round five: design from around the world (19 Dec 2026)

96 works from Wikimedia Commons, chosen by eye from contact sheets of 611 candidates. `grow: 'design5'`,
VAULT-23707 to 23802. Paul's ask (18 Dec 2026): the equivalents of the WPA posters and pattern books from around the
world, "and take their best stuff if it works".

- 36 posters by Leonetto Cappiello (1900 to about 1925), most from the Bibliothèque nationale de France's Gallica scans;
  31 were cut from the scans' color-bar surround and are hosted in `images/crops/design5-<n>.jpg`
- 36 plates of Furuya Kōrin's Shima-Shima (Kyoto, 1904), rawpixel's scans of its own copy (CC BY-SA 4.0)
- 16 plates of the design magazine Shin-Bijutsukai (Kyoto, 1902), the Smithsonian Libraries' copy
- 2 Japanese drink posters (Nippon Shuzō, 1915 to 1917; Akadama Port Wine, 1922)
- 5 prints of the Ravi Varma Press
- Giovanni Maria Mataloni's Auer gaslight poster (1895), plate 72 of Les Maîtres de l'Affiche

## How it is built

Same kit as round two. `picks.json` maps a pick number to its Commons file; `raw/<n>.txt` is the file page as fetched;
`ii.json` holds addresses and sizes; `crops.json` the cut boxes; entries are in `I/*.py`; `build.py [--apply]` checks
evidence, sentence length, house spelling, license tags and title clashes. A note's first sentence describes the sheet
from looking at it. Every other fact is an exact string from the file page (R, RX) or from a fetched Wikipedia article in
`wk/` (W): Leonetto Cappiello, Furuya Kōrin, Shin-Bijutsukai, Kamisaka Sekka, Akadama (wine), Raja Ravi Varma,
Les Maîtres de l'Affiche and the Italian article on Mataloni.

The Kōrin and Shin-Bijutsukai plates carry `designShelf` Pattern and Colour plates. Their notes share a small pool of
facts about the book, the magazine and their editors, so a fact repeats across cards. Poster titles stay in the language
on the sheet. `tools/medgroup.py` reads this round's `mgHint`.

## Held for a rights doubt (left.json)

- Ravi Varma Press: Indira Devi by M. V. Dhurandhar (undated; he died in 1944), Vishnu and Lakshmi on Ananta (undated,
  no artist), Kalki Avatar (undated), Kali (dated only "20th-century"; the press ran until 1972), and Hanuman Fetches
  the Herb-Bearing Mountain (the file is the British Museum's photograph, which the museum offers non-commercially).
- Sugiura Hisui's Mitsukoshi poster: he died in 1965, so it is protected in Europe until 2036. Placard instead.
- Shanghai calendar posters (Zheng Mantuo died in 1961; most sheets are undated): not searched further.

## Left out

- Cappiello posters built on ethnic caricature (Valdespino, Royal Melchior, the Chinese figures for Ricqlès and Docteur
  Pierre) and anything of his from 1931 on (still protected in the US).
- A 1975 reprint photographed in a frame; Bilibin book pages that were only page scans.
- Edward McKnight Kauffer (died 1954) and Hang Zhiying (died 1947) are leads for a later round, not checked here.

## Checks

Repeat check by CLIP against the whole site at 0.88: none (three matches between 0.88 and 0.90, all different works).
Browser test results are in docs/HISTORY.md under this round.
