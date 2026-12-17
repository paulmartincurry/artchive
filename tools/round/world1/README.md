# Writing from outside Europe and North America, round one (17 Dec 2026)

From the step-back review: 88% of the writing was from Europe and the Americas. 26 pieces, `grow: 'world1'`, LIT-5206 to LIT-5231, cut from ten Project Gutenberg editions by start and end phrase. 13 have a note, each fact an exact string from the edition's own commentary. Log in docs/HISTORY.md.

- Hafiz, four ghazals (Gertrude Bell, 1897); Sadi, three stories from the Bustan (Edwards, 1911); Ghalib, Zafar (two) and Mir Dard (Hindustani Lyrics, 1919); Shanfará (two) and the Song of Vengeance attributed to Ta’abbaṭa Sharran (Nicholson, 1907); Bāqī, Mihrī and Zeyneb (Gibb's Ottoman Poems, 1901 reprint); Tourian, Toumanian and Kouchak (Boyajian, 1916); Judah Halevi and Ibn Gabirol (Halper, 1921); Vidyāpati, two songs (Coomaraswamy and Sen, 1915); the Egyptian man tired of life (Budge, 1914); a Hawaiian chant (Emerson, 1909).
- `build.py` is the engine; `meta.py` holds the makers and the editions; picks are in `I/*.py`; `notes.py` writes the notes and the evidence paragraphs for `tools/notes/apply.py`. `WORLD_G` points at a folder of the Gutenberg files named `<id>.txt` (fetch `https://www.gutenberg.org/cache/epub/<id>/pg<id>.txt`). The whole Gutenberg catalogue is one file, `https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz`, and can be searched locally by subject and class (PJ, PK, PL, PM); gutendex does not answer the sandbox.
- These are the old public-domain translations, since they are what can be cut from a fetched edition. Rule 4's modern pull quote can be added to any of them later.

Flagged in the auditNote, not smoothed over:
- Where an edition gives no date for a poet (Sadi, Ghalib, Zafar, Dard, Shanfará, the Ottoman poets, Vidyāpati), the century on the label is the standard reference date, not from the edition.
- Kouchak: the book's poem heading says fifteenth century, its essay says seventeenth.
- Hindustani Lyrics is loose with attributions (a poem headed Mir Taqi signs itself Momin, one headed Ghalib signs itself Asif), so only poems that sign themselves, or are well known as the poet's, were taken.

Left out, and why:
- The Water of Kane (already on the site). Ghalib's thousand desires (already here in a modern translation).
- African writing: what Gutenberg holds is mostly folk tales retold by colonial collectors, and nothing read so far met the bar. Still the biggest hole.
- Not yet read: Korean Folk Tales (Gale), Malay Magic's pantuns, Brazilian Tales, the Gulistan (Ross), Jami, Arabian Wisdom, the altar prayers in Emerson (sacred, passed over).
- E. Powys Mathers's Garden of Bright Waters: some of its "translations" are doubted as his own inventions.
