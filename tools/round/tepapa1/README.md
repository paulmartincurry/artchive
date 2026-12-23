# Te Papa (23 Dec 2026)

252 works, `grow: 'tepapa1'`, VAULT-24665 to VAULT-24916, from the Museum of New Zealand Te Papa Tongarewa: paintings, prints, watercolors and drawings, Pacific barkcloth and objects, New Zealand and Pacific photographs, book plates, Berlin wool patterns, samplers and war posters. Paul registered the API key on 22 Dec 2026 and said to rely on each image's own licence.

- **Source.** Te Papa Collections API (`https://data.tepapa.govt.nz/collection/`, header `x-api-key`; the key is in the project memory, never here). `records.json` holds only the label facts (title, maker, dates, place, medium, size, credit line, registration number), not the API's text. Clause 7 of the API terms says not to keep what the API returns for more than four weeks, so don't add its descriptions to the repo; go back to the public page (`collections.tepapa.govt.nz/object/<id>`) instead.
- **Rights.** Every image taken is marked No Known Copyright Restrictions; all of them were asked again on the day of landing. Images marked CC BY-NC-ND or All Rights Reserved were never candidates. A second check by date: every maker with a known date of death died in 1955 or earlier. The museum gives no death date for Frederick Bauhof (born 1863, picture ca. 1912), P. George (textile design, ca. 1920), the Messenger sisters (ca. 1857) and four pattern publishers (ca. 1870 to 1900).
- **Entries** are in `I/*.py`: number, title, tags, note, evidence, overrides. Evidence is `T` (the work's Te Papa page), `L` (its label) or `W` (a Wikipedia article). `w/src/<n>.txt` keeps the one sentence each fact rests on. `build.py` refuses to apply when an evidence string is missing. The fetched pages lived in the sandbox, so `--update` needs them fetched again.
- **Pictures** are trimmed to the sheet or canvas and hosted in the bucket: `images/crops/tepapa1-<n>.jpg` and `-full.jpg` (up to 4,000 px). The museum's file stays in `rawImageUrl`. Screen and vault copies are made.
- **Checked by eye.** Every first sentence was read against its picture, and about 55 were corrected. Nothing here matched a work already on the site (CLIP, 0.86 and up looked at).
- **Left out** on the second look: `left.json`.

## Calls
- No portraits of named Māori ancestors are in the round, and no human remains, no objects made with human hair or teeth, and nothing whose record calls it sacred or restricted. Frances Hodgkins's Māori Woman and Child has unnamed sitters; Poedua was from Raʻiātea.
- "Attributed to", "Circle of", "Studio of" and "After" stay as the museum gives them.
- 22 works the museum does not date read "Undated".
- The Columbia Calls poster carries a small swastika in the poem panel, a good-luck sign older than its Nazi use, as the museum's record says. It is in the auditNote.
- Hawaiʻi, Niue and American Samoa: Niue and American Samoa are new lines in `tools/countries.py`.

## Leads not worked
Te Papa's natural history drawings (Clarke's fishes, Hudson's insects: hundreds more), Burton Brothers photographs, James McDonald, the rest of the Rex Nan Kivell gift of British linocuts (check each maker's date of death), and Māori objects, which want their own round and their own care.
