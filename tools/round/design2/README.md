# The design collection, round two: free poster names (19 Dec 2026)

190 posters by makers whose work is free everywhere, chosen by eye from contact sheets of their
Wikimedia Commons categories (1,051 candidates, 276 first picks, 233 after a trim, 190 written up).
`grow: 'design2'`, VAULT-23233 to 23422.

By maker: Edward Penfield 34, Alphonse Mucha 22, Louis Rhead 22, Ludwig Hohlwein 20, Dmitry Moor 18, Julius Klinger 18, Ethel Reed 13, Georges de Feure 10, Henri Privat-Livemont 6, Gustav Klutsis 5, Paul Berthon 5, Koloman Moser 4, Manuel Orazi 4, Hans Rudi Erdt 3, Paul Haase 2, Franz von Stuck 1, Johann Vincenz Cissarz 1, Paul Scheurich 1, Ludwig Sütterlin 1.

## How it is built

- `picks.json` maps a pick number to its Commons file; `raw/<n>.txt` is the file page as fetched; `ii.json` holds
  the confirmed addresses and sizes.
- `I/*.py` hold the entries, one file per maker or group. The first sentence of a note says what is on the sheet,
  from looking at it. Every other fact carries evidence: `R()` an exact string from the file page, `RX()` a regular
  expression matched against it, `W()` an exact string from a fetched English Wikipedia article. `w/src/<n>.txt`
  keeps the passages used.
- `build.py` checks all of it (license tags, title clashes, evidence, sentence length, house spelling) and refuses
  to apply if anything is missing. `python3 tools/round/design2/build.py [--apply]`.
- `crops.json`: 18 Library of Congress scans came with a dark scanner surround. They were cut and are hosted in
  `images/crops/design2-<n>.jpg`; the record keeps the Commons files as `rawImageUrl` and `rawHighResUrl`.
- Movements: Erdt, Hohlwein, Klinger and Scheurich are Plakatstil, Privat-Livemont, Berthon and de Feure Art Nouveau,
  Klutsis Constructivism (BYHAND in `tools/movements/label.py`, from the Wikipedia articles). Penfield, Reed, Rhead,
  Moor and Orazi carry no movement: their articles name none.

## Rights

Every maker died before 1956, so life plus 70 has run out. Two extra checks:
- Hohlwein (d. 1949): only work published before 1931 is in, because later work is still protected in the US.
  The Nazi-era work is left out on the site's own line as well.
- Klutsis (d. 1938, rehabilitated 1956): only the five posters from before 1931 are in. His 1931 to 1934 posters had
  their US copyright restored and stay out until 2027 to 2030. Under Russia's own law his term runs to the end of 2026.
- Klinger: many files are a Commons user's brightened scans of Klinger's 1923 book, posted CC BY-SA 4.0; the rights
  line says so.

## Left out while writing (43)

- 275: cropped file, lettering cut off
- 292: scan with color bars, small poster
- 297: scan with color bars
- 329: record title (April) does not match the sheet (July)
- 374: scan with color bars
- 386: scan with color bars
- 601: scan with color bars
- 657: scan with color bars
- 736: Stalin portrait
- 743: Klutsis 1934: US copyright restored, runs to 2030
- 744: Klutsis 1934: US copyright restored, runs to 2030
- 746: Klutsis 1933: US copyright restored, runs to 2029
- 757: Klutsis, about 1931: US copyright runs to 1 Jan 2027
- 758: Stalin portrait
- 767: visitor's photograph with a dark edge
- 770: second copy of the Delacre poster (761)
- 776: cut from its scan it is under 600 px wide
- 780: scan with color bars
- 795: figure reads as a blackface caricature
- 803: murky scan, picture hard to read
- 813: racial caricature
- 837: bookplate: the record does not name Rhead
- 890: mostly a block of small type
- 913: mostly a block of type
- 922: stamped and stained sheet
- 931: scan with color bars; cut out it is under 600 px
- 933: file name and sheet do not match; servant figure reads as caricature
- 936: Hohlwein, about 1933: still protected in the US, and Nazi-era
- 946: small black and white postcard print
- 958: Hohlwein, about 1948: still protected in the US
- 964: Hohlwein, undated 1920s or 1930s travel poster: US status unclear
- 972: Hohlwein, 1930s: still protected in the US
- 991: small book plate
- 995: record does not name Hohlwein
- 998: scan with color bars; the cut clips the lettering
- 1002: cut from its scan it is under 600 px wide
- 1018: scan with color bars
- 1021: scan with color bars
- 1026: dated 1910, after Berthon died (1909): attribution not checked
- 1029: dated 1911, after Berthon died (1909): attribution not checked
- 1034: dated 1911, after Berthon died (1909): attribution not checked
- 1038: faint sheet, little to see
- 1041: Maîtres de l'Affiche plate 9 is not Berthon's poster (it reads as Chéret)

Left out at the picking stage: Nazi-era and Stahlhelm Hohlwein, racial caricatures, Stalin portraits, anti-religious
caricatures, photographs of framed posters, F. H. Ehmcke (d. 1965, still in copyright), and one Mucha already here.

## Flags

- Penfield's Mark Twain poster (Harper's March) is dated 1896 as the Met's record on Commons gives it; the article it
  advertises may be from March 1898. Not checked.
- Three posters catalogued under Paul Berthon are dated after his death in 1909 and were left out, unchecked.
- The two Mucha Arts panels (Music, Painting) are photographed from later re-strikes; the design is Mucha's.
