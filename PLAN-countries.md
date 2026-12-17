# Thin countries: the source plan

Paul, 13 Dec 2026: use the country counts to grow the weak countries. Never lower the bar. New sources are welcome, above all holders in that country or holders with a lot of its art. It should become a sizable addition over several rounds.

The counts come from the `country` field (`tools/countries.py`) and show in the back office Places tab. This file says where each thin country can be fed from, what has been tried, and what to do next. Log each round in `docs/HISTORY.md`.

## Where the art stands (artworks per country)

| Country | Before round one | After round one | After round two | After round three | After round four |
|---|---|---|---|---|---|
| Scotland | 38 | 38 | 145 |  |  |
| Korea | 72 | 76 | 136 |  |  |
| Russia | 91 | 132 |  | 184 |  |
| Norway | 66 | 89 |  |  |  |
| Ireland | 22 | 44 |  | 66 |  |
| Hungary | 16 | 41 |  | 79 |  |
| Australia | 3 | 33 | 111 |  |  |
| Canada | 16 | 30 | 77 |  |  |
| Brazil | 6 | 25 | 77 |  |  |
| Portugal | 1 | 21 |  | 36 |  |
| Argentina | 3 | 16 |  |  | 71 |
| New Zealand | 7 | 13 |  |  | 60 |
| Armenia | 9 | 13 |  | 16 |  |
| Estonia | 1 | 11 |  | 15 |  |
| Ukraine | 7 | 11 |  | 36 |  |
| Venezuela | 0 | 8 |  |  | 17 |
| Philippines | 4 | 8 |  |  | 33 |
| Chile | 6 | 8 |  |  | 20 |
| Latvia | 0 | 5 |  | 18 |  |
| Georgia | 0 | 3 |  | 6 |  |
| Uruguay | 0 | 3 |  |  |  |
| Bulgaria | 1 | 3 |  | 9 |  |
| Cuba | 1 | 2 |  |  |  |
| Albania | 0 | 1 |  |  |  |
| Wales |  | 2 |  | 23 |  |
| Czechia | 37 | 44 |  | 71 |  |
| Romania |  | 47 |  | 54 |  |
| Slovenia | 0 | 0 |  | 12 |  |
| Serbia | 0 | 1 |  | 9 |  |
| Croatia | 0 | 1 |  | 7 |  |
| Lithuania |  | 5 |  | 9 |  |
| Belarus | 0 | 0 |  | 3 |  |
| Iceland | 0 | 0 |  | 1 |  |

Also fed, not thin: Spain 310 to 350, Czechia 37 to 44, Poland, Denmark, Greece, Mexico, Peru, Iran, Turkey (a few each).

Still thin after round three: Iceland (1), Belarus (3), Georgia (6), Croatia (7), Serbia, Bulgaria and Lithuania (9 each), Slovenia (12). Commons has little more for them in files big enough, so the next step there is each country's own holders. Not touched yet: Vietnam (11), Thailand, Indonesia beyond the Rijksmuseum photographs, most of sub-Saharan Africa by modern country, Colombia, Ecuador, Bolivia, Finland beyond the Ateneum set, Albania, North Macedonia, Bosnia, Montenegro, Moldova.

Round four also fed, from a low start: Thailand 20 to 71, Vietnam 11 to 36, Colombia 20 to 44, Sri Lanka 2 to 22, Myanmar 10 to 26, Ecuador 6 to 22, Uruguay 3 to 17, Bolivia 6 to 12, Mongolia 4 to 10, Bangladesh 2 to 8, Cuba 2 to 8, Puerto Rico 4 to 9. Still thin after round four: Cuba, Puerto Rico, Bangladesh (under 10), Bolivia, Mongolia, and one work each for Taiwan, Paraguay and El Salvador; nothing at all for Laos, Haiti, Nicaragua. Round five is Africa and the Middle East: by modern country the site has nothing for Kenya, Senegal or Saudi Arabia (an earlier version of this line also named the Democratic Republic of the Congo; that was wrong, the site files it as "DR Congo" and held 33), and under ten for South Africa (3), Lebanon (3), Algeria (3), Tunisia (4), Ghana (6), Israel (9); Egypt, Iran, Turkey, Ethiopia, Iraq, Syria and Nigeria are already well fed.

Round five (14 Dec 2026) fed Africa and the Middle East: DR Congo 33 to 62, Mali 18 to 43, Ghana 6 to 24, Cameroon 7 to 24, Morocco 14 to 30, Côte d'Ivoire 12 to 23, South Africa 3 to 14, Sierra Leone 4 to 13, Algeria 3 to 10, Angola 5 to 12, Tunisia 4 to 11, Gabon 3 to 8, Palestine 5 to 10, Uganda 2 to 6, Lebanon 3 to 6, Yemen 1 to 4, Saudi Arabia 0 to 3. Still thin after round five: Kenya and Senegal (nothing), Liberia, Benin (the republic) and South Sudan (1 each), Madagascar, Mozambique (2), Guinea, Zimbabwe, Saudi Arabia, Azerbaijan (3), Yemen, Tanzania, Republic of the Congo (4), Burkina Faso (5), Lebanon, Uganda (6), Gabon, Sudan (8). Israel, Lebanon, South Africa and Egypt have almost no modern painting here: Commons has little in files big enough, so the next step is their own holders.

Round six (15 Dec 2026) started lap two: Laos 0 to 17, Kenya 0 to 13, Niger 0 to 9, Liberia 1 to 10, Benin 1 to 8, Senegal 0 to 5, Bolivia 12 to 28, Papua New Guinea 11 to 22, Bangladesh 8 to 14, Burkina Faso 5 to 10, Taiwan 1 to 6, Tanzania, Yemen and Somalia up four each, and first works for Haiti, Zambia, Rwanda, Chad, Nicaragua and Malawi.

Round seven (15 Dec 2026) went on with lap two from Minneapolis: Uzbekistan 24 to 42, Bhutan 1 to 15, Guatemala 14 to 26, Afghanistan 31 to 39, Costa Rica 14 to 22, Panama 25 to 30, Fiji 0 to 4, Kyrgyzstan 0 to 4, Kazakhstan 0 to 2, Turkmenistan 3 to 7, Israel 10 to 14, and first works for Botswana, the Cook Islands, Kiribati, New Caledonia, Tonga and Vanuatu.

## Method that works (round one)

1. Wikidata SPARQL (`query.wikidata.org/sparql` answers the sandbox): paintings with an image whose maker was a citizen of the country and died before 1956, best known first (sitelinks). `tools/round/countries1/cand.py`.
2. The Commons file page for each (`index.php?title=File:…&action=raw` answers the sandbox): keep only files with a public-domain tag. `raw.py`.
3. Look at every picture. Wikimedia throttles thumbnails to the sandbox (about one in 20 seconds), so the contact sheets were drawn in Paul's Chrome on a commons.wikimedia.org tab, eight to a screen, and the pipeline's 500 px copies were cut from those screenshots.
4. Second look at full screen size, one line per work in `ann2.txt` (subject, mood, score, what is in the picture, tags, or X and why).
5. CLIP check against the site before building (12 repeats cut), then `build.py`, the usual pipeline, and notes from the English Wikipedia article on that exact painting (`fetchwiki.py`, `mk.py`, `tools/notes/apply.py`).

Rules kept: Commons public-domain tag required; dated 1930 or earlier; no date, no entry; originals under 700 px on the long side are held back for a bigger file; pictures photographed in their frames are held back for a clean file; Mexican makers who died after 1925 stay out (Mexico's term is 100 years); Spain is 80 years after death (Torres-García waits until 2030).

## Round two (13 to 14 Dec 2026): Korea, Canada, Australia, Brazil, Scotland

344 works, `grow: 'countries2'`, kit in `tools/round/countries2/`. Paul's steer for this and later rounds: make thin countries a big focus, keep a list and go round the world, go wide, find new sources, and take nothing that does not merit it. He cares most about countries whose people would expect to find themselves here.

What changed in the method:
- **No Chrome needed.** `https://commons.wikimedia.org/w/thumb.php?f=<file>&w=500` gives the sandbox thumbnails at about 45 a minute (upload.wikimedia.org and Special:FilePath still throttle). Contact sheets are built locally with PIL (`sheet.py`, `mk_sheets.py`) and read as images. `commons.wikimedia.org/w/api.php` imageinfo answers for file sizes if called every six seconds.
- **Korea came from Cleveland**, not Commons: the open-access API with `culture=Korea&cc0=1` (`korea/build_kr.py`), 60 objects with the museum's own text for notes.
- **Sizes first.** Many Scottish pictures on Commons are 600 px copies from Art UK. Check the original's size before looking, or a third of the picks are held.
- **Title clash.** The app folds works that share a title and maker. Generic object titles under "Maker unknown" (Standing Buddha, Jar) need the date added after a comma; do not drop the object.
- **Notes** from Wikipedia in English, Portuguese, French and Spanish: 60 from an article on the painting, 221 from the maker's article (`notes/dig3.py`, `notes/mk2.py`, the notes themselves in `notes/b01..b07.txt`).

## Round three (14 Dec 2026): Russia, Ireland, Wales and Eastern Europe

270 works, `grow: 'countries3'`, kit in `tools/round/countries3/`. Russia 52, Hungary 38, Czechia 27, Ukraine 25, Ireland 22, Wales 21, Portugal 15, Latvia 13, Slovenia 12, Serbia 8, Romania 7, Bulgaria 6, Croatia 6, Lithuania 4, Estonia 4, Armenia 3, Belarus 3, Georgia 3, Iceland 1.

What changed in the method:
- **A higher bar where a country already had a round.** 785 candidates were looked at and 392 marked good. Russia, Hungary, Czechia and Ireland then kept only the top scores (`TRIM` in `build3.py`; 71 good pictures passed over, listed in `trimmed.json`), so the round's weight went to the countries with little or nothing.
- **Sizes from the file page.** `sz3.py` reads the original's size from the Commons HTML page; 39 picks were held for files under 700 px.
- **Repeats at 0.86, not 0.92.** The CLIP check at 0.92 found nothing; at 0.86 it found Grigorescu's Guard at Chailly, already here as The Watchman at Chailly. Check the lower band by eye when a maker is already on the site.
- **Notes from 22 Wikipedias.** `notes/sl.py` asks Wikidata for every article on the work and on the maker, `notes/fw.py` fetches the work's own-language article first. Russian 46, English 43, Hungarian 37, Czech 27, Ukrainian 24, Portuguese 15, Latvian 13, Slovenian 10, Serbian 8, and a few each from Romanian, Bulgarian, Croatian, Lithuanian, Polish, Estonian, Armenian, Belarusian, Georgian, Italian, French, Dutch, German and Icelandic. 105 works have an article of their own; the rest lean on the maker's article, so those notes are the picture plus facts about the maker.

Next rounds: (4) Latin America beyond Brazil, and Asia (Te Papa for New Zealand, the National Museum of Korea, Vietnam and Thailand through objects); (5) Africa and the Middle East. The small countries above need their own holders, not more Commons.

## Round four (14 Dec 2026): Latin America beyond Brazil, and Asia

404 works, `grow: 'countries4'`, kit in `tools/round/countries4/` (paintings at the top level, `cma/` and `met/` for the object picks, `notes/` for the notes kit). Full log in docs/HISTORY.md. What worked: for South-East Asia, Sri Lanka and Mongolia the art that meets the bar is sculpture, ceramics and manuscripts, so the round took objects from Cleveland (`?culture=<country>&cc0=1`) and the Met's Open Access API (search by `geoLocation` and department, public-domain only, picked from contact sheets); painting came from Wikidata and Commons as before.

## Round five (14 Dec 2026): Africa and the Middle East

235 works, `grow: 'countries5'`, kit in `tools/round/countries5/` (paintings at the top level, `cma/` and `met/` for the object picks, `notes/` for the painting notes). Full log in docs/HISTORY.md. What worked: almost everything came from objects, 108 from Cleveland's African Art and Textiles departments (CC0) and 98 from the Met (the Rockefeller Wing and Islamic Art, public domain only); Wikidata and Commons gave only 29 paintings that met the bar, most of them Ottoman and Qajar.

Round nine (15 Dec 2026) took painters from Wikidata and Commons for the countries at nothing or nearly: Slovenia 12 to 35, Croatia 8 to 20, Luxembourg 4 to 12, Malta 2 to 10, Belarus 3 to 8, Georgia 6 to 11, and first works for Trinidad and Tobago, North Macedonia and Moldova.

Round ten (15 Dec 2026) asked the Met by place: Guyana 1 to 8, Paraguay 1 to 6, Kazakhstan 2 to 8, and first works for Montenegro and Bahrain.

## Every nation (Paul, 15 Dec 2026): at least one real work for each

Paul: "if we could get at least one artwork for essentially every nation that would be cool just to do... it's not like we ONLY need one, but at least one". One is the floor, not the cap; same bar; skip a country rather than add something that does not merit it. `python3 tools/round/countries11/nations.py` prints the count against 195 nations (`--all` counts writing too).

**Round eleven (15 Dec 2026), first batch:** 55 works, `grow: 'countries11'`, kit in `tools/round/countries11/`, log in docs/HISTORY.md. 21 of the 39 nations at nothing now have a work: Singapore 9, Libya 7, Dominica 5, Seychelles 5, Marshall Islands 4, Namibia 4, Andorra 3, Saint Lucia, Lesotho, Eswatini, Saint Vincent, the United Arab Emirates and Belize 2 each, Grenada, San Marino, Guinea-Bissau, Liechtenstein, Antigua and Barbuda and the Central African Republic 1 each. 175 of 195.

**Round twelve (15 Dec 2026), second batch:** 17 works, `grow: 'countries12'`, kit in `tools/round/countries12/`. 11 more nations: Mauritius 2, Cabo Verde 2, Timor-Leste 2, Gambia 2, Mauritania 2, Palau 2, São Tomé and Príncipe, Saint Kitts and Nevis, Brunei, Equatorial Guinea and Togo 1 each. 186 of 195.

**Round thirteen (15 Dec 2026), third batch:** 11 works, `grow: 'countries13'`, kit in `tools/round/countries13/`, all from Commons categories by site or museum. Seven more nations: Kuwait 2 (columns on Failaka Island), Nauru 2 (ornaments of 1891 in Munich), Maldives 2 (the Malé Friday Mosque and its coral tombstones), Burundi 2 (an Intore dancer's bracelet and headband in Tervuren), Eritrea 1 (the sphinx of Adi Gramaten in Asmara), Qatar 1 (Al Zubara Fort), Tuvalu 1 (an 1829 Dutch voyage print of Nui). 193 of 195.

**Round fifteen (17 Dec 2026), the last two:** 8 works, `grow: 'countries15'`, kit in `tools/round/countries15/`. Djibouti 6 (an 1893 album of Tadjoura and Obock catalogued under Maurice Maindron, Gallica scans on Commons), Comoros 2 (Sultan Said Ali with dignitaries, before 1916; Gallois's Mutsamudu, 1902 to 1908). 195 of 195. Leads for more: the rest of the Maindron album (37 prints), Gallica's '48 cartes postales des Comores' (registered 1928) and its early-1900s Comoros plantation photographs on Commons, and the Library of Congress Africana postcards if a date can be shown for them. The paragraph below is the state before this round.

**Still at nothing (2):** Comoros and Djibouti. Comoros: Commons has only recent snapshots, and the museums and the Rijksmuseum have nothing. Djibouti: the one good picture, "Rock art at Balho.JPG" on Commons, is a photograph of a printed photograph marked as the uploader's own work, so it was left (the lesson of the Igbo-Ukwu pendant); the Rijksmuseum's Place Ménélik postcard is faded. Both wait for a new holder or a clean photograph of the Abourma or Balho engravings. Held from the earlier search for these nine: Xavier Romero-Frias's photographs of Maldivian lacquer work and mosque ceilings (424 to 712 px), the Tropenmuseum's two Eritrean crosses (465 × 700), the Qohaito rock paintings at Adi Alauti (too faint to read in the files), the Keskese incense burner in Asmara (blurred through glass), a Tuvalu canoe model in Otago (a modern museum model, undated), old photographs of Nauruans (colonial type pictures, one with unclothed children).

**Round fourteen (16 Dec 2026), top-up:** 59 works, `grow: 'countries14'`, kit in `tools/round/countries14/`, Rijksmuseum by place name and Commons by site, museum or maker. Sixteen nations moved past three: Iceland, Monaco, Tonga, Montenegro, Nicaragua, Botswana, Kiribati, Madagascar, Micronesia, Barbados, Saudi Arabia, Belize, South Sudan, Bosnia and Herzegovina, Samoa and Chad.

**Still at one to three (40, after round fourteen):** Brunei, Equatorial Guinea, Eritrea, Guinea-Bissau, Qatar, Saint Kitts and Nevis, San Marino, São Tomé and Príncipe, Togo, Tuvalu, Vatican City (1); Bahamas, Burundi, Cabo Verde, Eswatini, Gambia, Grenada, Kuwait, Lesotho, Liechtenstein, Malawi, Maldives, Mauritania, Mauritius, Nauru, Rwanda, Timor-Leste, United Arab Emirates (2); Andorra, Antigua and Barbuda, Bahrain, Central African Republic, Moldova, Mozambique, North Macedonia, Oman, Palau, Saint Lucia, Saint Vincent and the Grenadines, Vanuatu (3). Looked for in round fourteen and not found at the bar: San Marino (the Palazzo Pubblico mural is by Emilio Retrosi, 1894; find his death year), Brunei (the 1958 mosque is too recent), Togo (colon figures undated), Guinea-Bissau (Bijogo pieces are shrine figures or dated only '20th century'), Bahrain (museum shots too dim; the Louvre's Dilmun seal was found in Luristan). Not yet searched in this pass: the Gulf states, the African nations at one or two, Vatican City, Andorra, Moldova, North Macedonia.

### Leads and limits from round eleven

- Pools that worked: the Rijksmuseum's photographs and postcards by place name (data and `iiif.micr.io` reach the sandbox; IIIF v3 will not upscale, so ask for `max` when a crop is under 960 px wide); Commons categories by findspot or site (category pages and file pages answer; the API mostly refuses); Commons paintings made in or for a country.
- Leads not yet used: Rijksmuseum postcards for Saint Kitts ("A Carib inscription, Wingfield", "The Circus, Basseterre") and Djibouti (Place Ménélik), its Mauritius lithographs; Commons categories already listed in the working folder for Palau (bai gables), Mauritania (Walata house fronts), Timor-Leste (tais), Qatar (Al Jassasiya carvings), Kuwait (Failaka finds).
- Held: the British Museum's Bijagós buffalo mask (Commons photograph), dated only "20th century" and acquired 1960; it needs a date. More Brunias for Dominica and Saint Vincent is on Commons from the Yale Center for British Art.
- Refused the sandbox: Yale, Auckland Museum, Brooklyn, the Walters, MFA Houston. Te Papa and Harvard need keys.
- Passed over: Brunias's A Family of Charaibes (nude children), a Chatoyer print with a library banner across the file.

## Round ten (15 Dec 2026): the Met by place

34 objects, `grow: 'countries10'`, kit in `tools/round/countries10/`. Full log in docs/HISTORY.md. Montenegro 0 to 1, Guyana 1 to 8, Paraguay 1 to 6, Kazakhstan 2 to 8, Bahrain 0 to 3, and one or two each for Malawi, Chad, Moldova, Bosnia and Herzegovina, Greenland, Samoa, El Salvador, Nicaragua, Honduras.

### Leads and limits from round ten

- The Met's search lives at `collectionapi.metmuseum.org/public/collection/v1.1/search` (the v1 search was retired on 1 Oct 2026 and answers 410). It takes `geoLocation=<place>&hasImages=true&q=*&limit=100&offset=0`. Object records are still at `/public/collection/v1/objects/<id>`. The Met's web pages refuse the sandbox, so there is no curator text: notes come from the record alone.
- All 51 places in `q.py` have been looked at. Nothing public domain for Togo (31 records), Namibia, Senegal (83), Iceland (18), Rwanda, Zambia, Suriname, Mauritania, Guinea-Bissau, Kuwait; nothing at all for Libya, Oman, Martinique, Trinidad, Botswana, the Central African Republic.
- Still at nothing: Libya, Togo, Namibia, the Central African Republic. One each: Montenegro, Martinique, Oman, Iceland, Bahamas. These wait for a new holder; every open source reachable from the sandbox has been asked.
- More of the same, looked at and left: nine more Guyana instruments (plainer, or old black-and-white shots), three more Kazakh plaques (near twins), four Saudi instruments (black-and-white), 110 sherds from Dhahran.
- Held: the Cloisters' silver drinking bowl (hanap) of 1350 to 1375, 'Eastern European or Bosnian or Serbian (?)': a fine object, but it would be filed on a question mark.

## Round nine (15 Dec 2026): painters for the countries at nothing or one

78 paintings, `grow: 'countries9'`, kit in `tools/round/countries9/`, from Wikidata and Commons by maker. Full log in docs/HISTORY.md. Slovenia 12 to 35, Croatia 8 to 20, Luxembourg 4 to 12, Malta 2 to 10, Belarus 3 to 8, Georgia 6 to 11, Trinidad and Tobago 0 to 4, North Macedonia 0 to 3, Moldova 0 to 2, Latvia 18 to 21, Azerbaijan 5 to 8, Bosnia and Herzegovina 1 to 2, Lithuania 9 to 10.

### Leads and limits from round nine

- Wikidata by maker's country (died before 1956, has a Commons file) is now looked through for: Trinidad and Tobago, Bosnia, North Macedonia, Montenegro, Moldova, Luxembourg, Malta, Iceland, Belarus, Armenia, Georgia, Slovenia, Croatia, Lithuania, Latvia, Azerbaijan, Paraguay, Libya, Namibia, Togo. The pool (`pool.json`, 413) has nothing more that clears the bar at a usable size.
- Still at nothing: Montenegro, Libya, Togo, Namibia, the Central African Republic. Wikidata and Commons have no painter for them with a file big enough; the open-access museums were asked in rounds six to eight. They wait for a new holder. Still one each: Guyana, Martinique, Oman, Malawi, Iceland, Paraguay, Bahamas.
- Held for a bigger file (under about 600 px on the short side): Dimitar Zografski (North Macedonia), Špiro Bocarić (Montenegro), Juan Samudio (Paraguay), most of Stanisław Żukowski and Apollinary Goravsky, the Armenian picks, a Milman portrait at 547 px. Iceland's painters (Þórarinn B. Þorláksson, Ásgrímur Jónsson) have only small or post-1930 files.
- Left out, do not re-pick: Laga's Bursa picture (a Turkish painter, not Libya); a Gabashvili with no date or holder; Bukovac files with thin records or a date conflict; Rusiecki's earlier version of VAULT-21301; a Khrutsky scan with a colour card; a framed Pirosmani photograph; Ažbe's half-nude of a sitter of unclear age; Seydel's genre piece; Medović's unnamed subject; the nude children by Walter-Kurau, Rozentāls and Bukovac.
- Filing: Wańkowicz, Ruszczyc, Smokowski and Żukowski stay under Poland, Žabota under Slovakia, by the site's earlier calls; Rusiecki is on the site as Kanutas Ruseckas under Lithuania; Georgi Donev as Gjorgji Andonov.

## Round eight (15 Dec 2026): the Caribbean, Greenland, Luxembourg, small countries

59 works, `grow: 'countries8'`, kit in `tools/round/countries8/`: 37 from the Smithsonian's open-access art and history museums (asked by place), 22 from Cleveland (asked by culture). Full log in docs/HISTORY.md. Haiti 2 to 8, Jamaica 13 to 20, Luxembourg 0 to 4, Greenland 0 to 3, Barbados 0 to 2; first works for Guyana, Martinique, Oman, Bosnia and Herzegovina.

### Leads and limits from round eight

- The Smithsonian query that works: `place:"X" AND online_media_type:Images AND media_usage:CC0 AND unit_code:(SAAM OR NMAI OR CHNDM OR NMAfA OR NPG OR NMAH OR ACM OR HMSG OR FSG OR NMAAHC OR NPM OR AAA)`. All 68 places in `siq.py`'s two runs have been looked at; Cleveland by culture is used up too. Neither has anything usable for Togo, Trinidad and Tobago, North Macedonia, Montenegro, Moldova, Libya, Namibia, Iceland, Rwanda, Chad, Malawi, Saudi Arabia or Senegal.
- Still at nothing: Togo, Trinidad and Tobago, North Macedonia, Montenegro, Moldova, Libya, Namibia, the Central African Republic. One each: Bosnia and Herzegovina, Guyana, Martinique, Oman, Malawi, Iceland, Paraguay, Bahamas. Two or three: Barbados, Rwanda, Chad, Nicaragua, Kazakhstan, Malta, Samoa, Saudi Arabia, El Salvador, Greenland.
- What is left is mostly painting by named makers, so the next rounds are Commons by maker with death years checked from a fetched source first: Trinidad (Cazabon), Iceland, Bosnia, North Macedonia, Montenegro, Moldova, Namibia and Libya through their national galleries or Wikidata lists. The Met's search API has not been retried since it refused the sandbox on 15 Dec.
- More of the same, looked at and left: many more Church sketches of Jamaica at Cooper Hewitt (Jamaica is no longer thin), dozens more Muybridge views of Guatemala and Panama at the Smithsonian American Art Museum, more AEF war sketches of Luxembourg.
- Left out, do not re-pick: Muybridge's "Laundry, Guatemala" and the colonial type postcards of the Caribbean; Blazys (died 1963); Cleveland's Fijian tapa "before 1971"; the Samoan panel with a queried origin; Cleveland's "Macedonia" coins (Greek Macedonia).

## Round seven (15 Dec 2026): Central Asia, the Pacific, Central America, Bhutan

119 works, `grow: 'countries7'`, kit in `tools/round/countries7/`, all from the Minneapolis Institute of Art. Full log in docs/HISTORY.md.

### Leads and limits from round seven

- Minneapolis is now used up for every thin country: both rounds' lists are in the two `mia/mia.py` files. It had nothing usable for the Caribbean, Saudi Arabia and the Gulf, Iceland, the Baltics, Belarus, Georgia, Slovenia, Rwanda, Chad or Malawi. It still holds more Uzbek suzanis and ikats (about 140 looked at and left), Guatemalan weavings (about 95) and Bhutanese cloths (35): good, but those countries are no longer thin.
- Still at nothing: Togo (Minneapolis's Togo records are Ewe twin figures and a power figure, passed over), Trinidad and Tobago, Barbados, North Macedonia, Bosnia and Herzegovina, Montenegro, Moldova, Luxembourg, Oman, Libya, Namibia, the Central African Republic (no entry in `tools/countries.py` yet; the Nzakara harp files under DR Congo). Still under five: Saudi Arabia (3), Haiti, Rwanda, Chad, Nicaragua, Kazakhstan, Malta, Samoa, Albania (2 each), Malawi, Iceland, Bahamas, Paraguay, El Salvador (1 each).
- Next places to look: Cleveland's open-access API by culture has a few each for Bulgaria (11), Lithuania (9), Hawaii (7), Serbia (6), Belarus (4), Albania (4), Fiji (3). The Met's search API refused the sandbox on 15 Dec; try again for the Caribbean (Taíno objects in the Rockefeller Wing) and Oceania. For the Caribbean's painting (Haiti, Cuba, Jamaica, Puerto Rico) look for a holder with open images: the Museo de Arte de Ponce, the Smithsonian American Art Museum, and Commons for Puerto Rico's Oller and Campeche, Cuban painters on Commons by maker. Makers and death years here are leads from memory, not checked.
- For the small European countries the way is still their own national galleries and Commons by maker, as the per-country list further down says. Check every maker's death year from a fetched source before picking; none were checked in this round.
- Left out, do not re-pick: the Ewe figures 4476 and 28111, the Solomon Islands bonito-society bowl 95061, the Togo power figure, the Tairona earring filed under Ecuador (90790), the "Macedonia" panel 12560, the Bhutanese Tara painting 90698.

## Round six (15 Dec 2026): lap two, the countries at nothing or nearly

147 works, `grow: 'countries6'`, kit in `tools/round/countries6/` (`mia/` for the Minneapolis objects, `ph/` for the Kenya and Senegal pictures). Full log in docs/HISTORY.md. What worked: the Minneapolis Institute of Art's search API takes a country (`country:"Kenya" rights_type:"Public Domain" image:valid`) and holds free objects for most of the thin list: Laos 0 to 17, Kenya 0 to 13 (with ten 1936 Matson photographs from the Library of Congress), Niger 0 to 9, Liberia 1 to 10, Benin 1 to 8, Bolivia 12 to 28, Papua New Guinea 11 to 22, Senegal 0 to 5 (with three pictures from the New York Public Library).

### Leads and limits from round six

- Minneapolis is now used up for the 36 countries searched (the list is in `mia/mia.py`); every record it returned was looked at. Other thin countries have not been asked of it yet: the smallest European ones, the Caribbean, Central Asia, the Pacific beyond Papua New Guinea.
- The date rule for unnamed makers: take what the museum marks Public Domain, drop anything dated 1960 or later or whose record or materials point that late. Works dated only "20th century" say in their auditNote that the free tier rests on the museum's mark.
- Kenya and Senegal dead ends, do not retry: the Smithsonian's National Museum of African Art (113 open-access records, none from either), Natural History anthropology (pictures not CC0), the Met (not public domain or no picture), Wikidata and Commons painters (in copyright).
- Senegal is still thin (5). NYPL has more Senegal prints and Fortier postcards, but its online files stop at 760 px; each record carries a `highResLink` to a full TIFF, which would need hosting (the R2 bucket could hold them). The Library of Congress's Africana Historic Postcard Collection has Fortier's Dakar cards at full size, but the Library says some of that collection may be rights-restricted: usable where the maker and date settle it (Fortier died in 1928).
- The Matson collection has about 180 more Kenya negatives from the same 1936 trip, and the same for Uganda, Tanzania and Sudan; ten were taken, the rest looked at and left.
- Still at nothing: Saudi Arabia, and most of the smallest European countries' modern painting. Still under five: Haiti (2), Zambia, Rwanda, Chad (2 each), Nicaragua, Malawi (1 each).
- Left out on the standing calls, do not re-pick: Kenyan vigango, Sande and Poro helmet masks, the Makonde mask with hair, Lobi shrine figures, vodun power figures, the Egungun headdress, Ewe twin figures, the Asa mask.

### Leads from round five

- Held (`held.json`): Al Rassam's Watermelon Sellers (dated only "1930s", maker died 1952: US copyright unclear); Osman Hamdi Bey's Lilac Collecting Girl and A Young Emir Studying (files under 600 px on the short side).
- No free-licence tag on Commons: Gibran's paintings (the Gibran Museum's files) and a Corm portrait; one South African picture is CC BY-SA from a private uploader with no source.
- A Commons category crawl of South African, Turkish and Egyptian painters was started and not looked at (the lists sat in the round's working folder, not the kit); redo it by maker and pick by eye. Check each maker's death year first.
- Kenya and Senegal: nothing from this round's Cleveland and Met picks carried either country. Round six filled both from Minneapolis, the Library of Congress and NYPL; the Smithsonian was tried then and has nothing free.
- Left out on the standing calls, do not re-pick: Cleveland's Lobi shrine figure and Ogboni onílé, objects with human hair or teeth, one with a restricted picture.
- Holders not yet checked for the Middle East and South Africa: the Sakıp Sabancı and Pera museums (their Google Art Project files on Commons carried this round's Osman Hamdi pictures), the Israel Museum, the Sursock Museum in Beirut, Iziko in Cape Town.

### Held from round four: find a bigger file, a date or a clean attribution

- About 25 New Zealand pictures whose only Commons file is a 480 px Auckland Art Gallery copy (Goldie, Lindauer, Van der Velden, Hodgkins and others; listed in `held.json`). Te Papa has an API with "No known copyright restrictions" images, but it needs a key: ask Paul before registering.
- No date on record: Luna's Una Chula II, Hidalgo's After the Typhoon and A Lady in the Moonlight, Holguín's Virgin of the Rosary, works by Morel and Lira, Pueyrredón's Assassination of Maza, Villalpando's Annunciation.
- Lindauer's Ana Rupene and Child (Pitt Rivers): record date "1860s" is impossible; other versions exist with real dates.
- Doña Mariana Belsunse (Bermejo or Díaz: attribution unsettled). Barradas and Figari: files too small.
- Puerto Rico: the Smithsonian American Art Museum's Teodoro Vidal Collection (Campeche and santos) through the Smithsonian API; needs the key from Paul's private memory.
- Commons category crawls not yet done for Oller, Andrés de Santa María, Epifanio Garay, Juan Francisco González, Reverón, Romañach.
- Trimmed for Mexico and Peru (good, under the score floor for countries that are not thin): 27 in `trimmed.json`, including a casta painting.

### Held from round three (good pictures, file under 700 px): find a bigger file

Vrubel, Girl Against a Persian Carpet; Vereshchagin, Suppression of the Indian Revolt by the English; Bakst, Zinaida Gippius; Serov, Maria Akimova; Żukowski, Winter Landscape, Vyatka; Orpen, Winston Churchill and Homage to Manet; Barry, Philoctetes on the Island of Lemnos; O'Conor, Glade; Osborne, Apple Gathering, Quimperlé; Trevor, The Fisherman's Mother; Gwen John, The Pilgrim; Amadeo de Souza-Cardoso, Carnation Girl and Canção Popular; Columbano, Maria Cristina Bordalo Pinheiro, Teófilo Braga and The Old Man of the Restelo; Sousa Lopes, At the Park and O cinzelador; Roque Gameiro, self-portrait; Mucha, Woman in the Wilderness; Grigorescu, Cheerful Peasant; Novakivsky, self-portrait; Tadevosyan, Genius and the Crowd and Mount Ararat from Ejmiadzin; Sureniants, Women Leaving the Church at Ani and Serenade; Bashinjaghian, Aragats, Rainy Day in Sevan and the House of Abovyan; Drazdovich, Vseslav of Polotsk in the Dungeon; Mitov, Male Head; Petrov, The Church of St Sofia; Angelov, Harvest in Chepinsko; Mrkvička, Rachenitsa; Benković, Hagar and Ishmael; Hollósy, Head of a Girl in a Kerchief; Mägi, Kasaritsa Landscape; Laikmaa, Marie Under.

No dependable date: Bashinjaghian, Armenian Village at Sunrise; Pirosmani, The White Restaurant; Kobilca, self-portrait; Ažbe, Bearded Old Man. Dated past 1930: Krychevsky's self-portrait in a white coat (1926 to 1932), Novakivsky's Flood (1930 to 1931).

Clean file needed (frame or border in the photograph): Shevchenko, Kramskoi and Bryullov self-portraits; Munkácsy, The Condemned Cell II; several Osborne, Kavanagh and Jack Yeats pictures; Vasnetsov, The Frog Tsarevna; Manievich; Khrutsky's still lifes; Gabashvili.

### Held from round two (good pictures, file under 700 px): find a bigger file

Frederick Arthur Verner, Buffalo in Combat; Emily Carr, Guyasdoms D'Sonoqua; Paul Kane, Assiniboine Hunting Buffalo; Paul Kane, Scalp Dance by the Chualpays Indians; Cornelius Krieghoff, The Passing Storm, Saint-Ferréol; Cornelius Krieghoff, The Ice Bridge at Longue-Pointe; Cornelius Krieghoff, The Toll Gate; Cornelius Krieghoff, The Blizzard; James Wilson Morrice, Blanche Baume; Antoine Plamondon, Julie Papineau (née Bruneau) and her Daughter Ezilda; Tom Thomson, Burnt Land; Tom Thomson, Petawawa Gorges (Early Spring); Tom Thomson, Canadian Wildflowers; Henry Sandham, Hunters Returning with their Spoil; Ozias Leduc, Boy with Bread; David Milne, The Blue Rocker; David Milne, Black; William Cruikshank, Breaking a Road; Frederic Marlett Bell-Smith, The Artist Painting Queen Victoria; Paul Kane, Big Snake, Chief of the Blackfoot Indians, Recounting his War Exploits to Five Subordinate Chiefs; Emily Carr, Breton church; James Wilson Morrice, Quai des Grands-Augustins; John George Howard, Curling on the Don River, Toronto.; Lily Osman Adams, Trilliums; George Washington Lambert, The sonnet; George Washington Lambert, Self portrait with gladioli; E. Phillips Fox, The arbour; E. Phillips Fox, The lesson; Hugh Ramsay, Jeanne; Elioth Gruner, Bondi Beach; William Duke, Portrait of Hohepa Te Umuroa; Jane Sutherland, Field naturalists; Clarice Beckett, Beaumaris Foreshore; Clarice Beckett, Evening Return; Lucílio de Albuquerque, The Awakening of Icarus; Ismael Nery, Self-portrait; Eliseu Visconti, Retrato da escultora Nicolina Vaz de Assis; Eliseu Visconti, Autorretrato c.1910; Aurélio de Figueiredo, The last Ball; Lucílio de Albuquerque, Anchieta Writing a Poem to the Virgin; Giovanni Battista Castagneto, Backyard; Henry Raeburn, Portrait of Sir Walter Scott; William Allan, The Murder of David Rizzio; David Roberts, Mont St Michel; Allan Ramsay, Lady Susan Fox-Strangways; Alexander Ignatius Roche, A Newhaven Fishwife; William McTaggart, The Storm; William McTaggart, Cornfield, Sandy Dean; Arthur Melville, Christmas Eve: 'And there was no room for them in the inn' (unfinished); Thomas Millie Dow, The Hudson River; Joseph Noel Paton, The Bluidie Tryste; George Leslie Hunter, Cottages, Fife; George Leslie Hunter, Stubble Field; George Henry, Barr, Ayrshire; David Allan, Jean Duff (1746–1805), Lady Grant; William Brymner, Early Moonrise in September; William Strang, The Red Fez: Self Portrait; James Paterson, The German fleet after surrender, Firth of Forth, 21 November 1918; Samuel Peploe, Pink Roses, Chinese Vase; Samuel Peploe, Barra; Samuel Peploe, Etaples; Samuel Peploe, On the French Coast; Samuel Peploe, Île de Bréhat; Francis Cadell, Iona Croft; John Pettie, Sir David Murray, 1849 - 1933. Artist; Alexander Runciman, The Death of Dido; Jacob More, The Falls of Clyde (Corra Linn); Jacob More, Mount Vesuvius in Eruption; John Runciman, King Lear in the Storm; Horatio McCulloch, Inverlochy Castle; Elizabeth MacNicol, Under the Apple Tree; David Young Cameron, The Hill of the Winds; John Quinton Pringle, Poultry Yard, Gartcosh; George Henry, Felicity; Joseph Farquharson, The Hour of Prayer - Interior of the Mosque Sultan Hassan, Cairo; George Henry, Spring in the Birch Wood.

No date on the record: James Wilson Morrice, Market Scene; Oscar Pereira da Silva, Nau Capitania de Cabral, Índios a Bordo da Capitania de Cabral.

### Left out on judgment (round two)

Under the children line: Paul Peel's Venetian Bather, John Duncan's Angus Og. Framed or white-bordered photographs: Hunter's Reflections, Balloch and his Dahlias, Paton's Home. Unnamed portraits of Aboriginal people, anything dated after 1930, and black-and-white photographs of paintings. Two Korean objects that were near-twins of pieces already here, and Roberts's Israelites Leaving Egypt (already on the site as VAULT-9301).

## Holders, country by country

Checked and NOT usable as free art: Nasjonalmuseet Oslo (CC BY-NC), National Gallery Prague (commercial use by request).

Worth wiring next (terms to confirm on each holder's own page before the first pick):
- **Korea:** National Museum of Korea (KOGL Type 1 on many objects, commercial use allowed with credit). Also the Cleveland, Met and LACMA Korean rooms, already reachable.
- **New Zealand:** Te Papa (API, many images "No known copyright restrictions"); Auckland Art Gallery.
- **Slovakia, Czechia:** webumenia.sk (already used; public-domain works downloadable), Moravian Gallery.
- **Hungary:** Hungarian National Gallery through Commons (deeper pool than round one took: Rippl-Rónai, Ferenczy, Mednyánszky, Gulácsy, Vaszary).
- **Portugal:** MNAA and Chiado through Commons and Google Art Project files (Nuno Gonçalves's Saint Vincent panels, Josefa de Óbidos, Domingos Sequeira, Henrique Pousão, Silva Porto).
- **Australia:** National Gallery of Victoria, Art Gallery of NSW and the State Library of NSW (many out-of-copyright images; check each holder's reuse line). Aboriginal work stays under the standing call: nothing a community restricts.
- **Canada:** National Gallery of Canada and the McMichael through Commons (Group of Seven members who died before 1956: MacDonald, Varley's early work is not free yet, Milne d. 1953, Morrice, Suzor-Coté, Krieghoff, Paul Kane).
- **Latin America:** Museu Paulista and Pinacoteca de São Paulo (large Wikimedia partnerships, public-domain tags), MNBA Buenos Aires through Commons, Museo de Arte de Lima, Museo Nacional de Colombia.
- **Europeana:** one search across many national holders with a rights filter (public domain, CC0, CC BY); the key-less portal search is reachable, the API needs a key.
- **Scotland and Wales:** National Galleries of Scotland (CC BY-NC on most: check), so use Commons for Raeburn, Ramsay, Wilkie, Nasmyth, McTaggart, the Glasgow Boys, and Richard Wilson, Augustus and Gwen John (d. 1939) for Wales.
- **Ukraine, Armenia, Georgia:** Commons by maker (Pymonenko's safer subjects, Murashko, Vasylkivsky, Trush, Novakivsky; Aivazovsky's Armenian subjects, Bashinjaghian, more Sureniants; more Pirosmani in bigger files, Gudiashvili is not free).
- **Vietnam, Thailand, Indonesia, the Philippines:** Hidalgo and more Luna on Commons; Raden Saleh (Rijksmuseum and Commons); Vietnamese painting before 1930 is mostly not free yet, so look to objects (Cleveland, the Met, the Walters) instead.

## Leads held from round one (good pictures, wrong file)

Bigger file needed: Malevich's Black Circle and Black Cross, Roberts's Bailed Up, McCubbin's Down on His Luck, Goldie and Steele's Arrival of the Maoris, Romero de Torres's La Fuensanta, Michelena's Bolívar portraits, Bryullov's Fortune-teller Svetlana, and the others marked "file too small" in `ann2.txt`.

Clean file needed (frame or border in the photograph): Casas's tandem self-portrait with Pere Romeu, Kandinsky's Yellow-Red-Blue, Vasnetsov's Knight at the Crossroads, Tom Thomson's Spring Ice, Pueyrredón's Manuelita Rosas, Basawan.

Licence tag to settle: Surikov's Morning of the Streltsy Execution, Kandinsky's Composition VIII, Fortuny's Odalisque, Barabás's Liszt, Hamel, Zacharie Vincent's self-portrait, Barradas's Atocha, Herrán's Tehuana and El gallero, Arrieta, Jara's The Wake, Segal's View from the Window, Chae Yong-sin's Unnangjasang, Cano's Horizontes, Mãe Preta, Parra, Ralli, Rizos.

Bad Wikidata dates to fix by hand before they can come in: Astrup's Midsummer Eve Bonfire, Moholy-Nagy's Z VIII; della Valle's Game of Pato and Figari's Pericón carry no date at all.

## Left out on judgment (round one)

Under the children line: Sorolla's naked boys on the beach, Munch's Puberty, Hamilton's Cupid and Psyche, Baca-Flor's Abel. Under the hate line: Brocos's Ham's Redemption (a painting made to argue for racial whitening), Čapek's African King, a Landaluze caricature. As needless risk: one Pymonenko, one Grigorescu, Osman Hamdi's Mihrab. Kept: Sorolla's Sad Inheritance, Lycett's Corroboree at Newcastle, Orpen's war dead.

## Open questions for Paul

- Region follows the maker's own country in this round (Krøyer under Denmark, Pirosmani under Georgia, Luna under the Philippines even when painted in Paris), except Kandinsky (Germany) and Juan Gris (France), who keep the place the site already files them under. Three older Sittow works still read Netherlands while the two new ones read Estonia.
- Answered 13 Dec 2026: Paul said yes to notes from Wikipedia in other languages, and all 372 round-one works now carry a note.
- Round two: three works are label only because no article says anything about them (VAULT-21053, 21125, 21126). Parreiras's The End of Romance is 1915 on Wikidata and 1912 in the Portuguese article's list; the label keeps 1915. The English article calls The Skating Minister "attributed to" Raeburn while the holder and Wikidata give it to him; the label follows the holder.
- Round three, where things are filed. Makers born in what is now Ukraine went to Ukraine where the candidate list had them there (Kuindzhi, Kuznetsov, Bashkirtseff), while Repin, Malevich, Aivazovsky, Levitsky and Borovikovsky stay under Russia as the site already had them. Lavery and Orpen are under Ireland. Gwen John and Richard Wilson are under Wales, though one older Gwen John still reads England. Pascin is under Bulgaria, Yehuda Pen under Belarus, Arthur Segal under Romania. Say if any of these should move.
- Round three: one work is label only (VAULT-21550, Ženíšek's Oldřich and Božena; no article found). Thirteen have no holder on the label (VAULT-21410, 21411, 21449, 21458, 21485, 21490, 21511, 21561 to 21566) and 72 no medium, because neither Wikidata nor Commons states one. Levitan's Above Eternal Peace takes its holder (Tretyakov Gallery) from the Russian article.
- Closed 15 Dec 2026 (Paul left the open questions to Claude): Goldie's and Lindauer's portraits of named Māori sitters (VAULT-21894, 21895, 21912, 21913) stay on the site and are kept off the Print room (`noPrint: true`; the icon is hidden and Studio will not open in Print for them), out of respect for the sitters as taonga. Any later portrait of a named Māori ancestor gets the same flag.
- Closed 15 Dec 2026: pre-1930 works by makers who died 1947 to 1952 stay (Hodgkins d. 1947, Sabbagh d. 1951, Al Rassam d. 1952): life plus 70 has run out for all three, and the works are before 1930. "Angola or Democratic Republic of the Congo" records file under the first country named.
- Round four filing: Gil de Castro's Isabel Riquelme is under Chile (painted there, of a Chilean sitter) though he was Peruvian; Frances Hodgkins (d. 1947) is in on Commons public-domain tags for works before 1930.
