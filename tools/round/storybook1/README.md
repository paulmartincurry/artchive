# Storybook illustration, round one (17 Dec 2026)

From the step-back review: the site had nothing by Tenniel, Beatrix Potter, Howard Pyle or N. C. Wyeth. 107 works by 15 makers, `grow: 'storybook1'`, ids VAULT-22801 to VAULT-22907, every one a Wikimedia Commons file with a note. Log in docs/HISTORY.md.

- Makers: Tenniel 12, Potter 12, Pyle 12, Wyeth 12, Kittelsen 10, Jessie Willcox Smith 7, Denslow 6, Heath Robinson 6, Greenaway 5, Beskow 5, Crane 5, Elizabeth Shippen Green 4, Neill 4, Goble 4, Caldecott 3.
- How: Commons categories for each maker were crawled, about 830 files of 600 px or more were looked at on contact sheets, and the picks were looked at again large before anything was written.
- `build.py` is the engine. The picks are in `I/*.py`; `picks.json` maps a pick number to its Commons file; `ii.json` holds the confirmed image addresses and sizes; `raw/` holds each file page as fetched; `nm/` holds the Nasjonalmuseet's own record pages for eight of the Kittelsens (the Commons pages for those are nearly empty, so date, medium, size and the museum's text come from there, with the medium lines translated from Norwegian).
- Evidence for a note is exact strings from the file page (`R`), the museum page (`N`) or a fetched English Wikipedia article (`W`). The Wikipedia articles are not kept here; the passages used are in `w/src/<id>.txt`.
- Titles: most book pictures have no title of their own, so the title describes the picture or quotes its caption and names the book in brackets.
- Rights: every maker died before 1955 and every work is from before 1926. The one share-alike scan is Heath Robinson's Spring Cleaning in Noah's Ark (State Library of South Australia).

Left out, and why:
- Peter Rabbit himself: the Commons files named Peter-rabbit-albert are Virginia Albert's 1916 pirated edition, not Potter, and Potter's own are too small. The Potter set is from other tales.
- Kipling's Just So Stories: the Commons scans are mostly the 1912 Gleeson and Bransom edition, and the one whale drawing could not be pinned to Kipling's own hand.
- Crane's Peacock Garden wallpaper (Cooper Hewitt): the Commons page gives no maker and the museum's page refused the sandbox.
- Potter's Toads' Tea Party (a visitor's photograph of a V&A drawing), N. C. Wyeth's work after 1930, a Water-Babies plate of nude infants, a Beskow page with caricatured figures.
- Hilma af Klint was rechecked and stays held: her work was unpublished until the 1980s and its US status is unclear until 2047.

`WORK` at the top of build.py needs pointing at wherever the thumbnails (`th/`, named by the md5 of the file title) and the Wikipedia articles (`wk/`) are.
