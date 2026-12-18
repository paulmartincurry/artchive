# Missing voices, round one (18 Dec 2026)

Two asks from the review: the science writers the "who made it" search found missing, and a real attempt at African writing that is not colonial retelling. 25 pieces, `grow: 'voices1'`, LIT-5232 to LIT-5256, every one with a note (`WAVE=voices1`, evidence in `data/wavevoices1-notes-1.json`). Log in docs/HISTORY.md.

- Science (13): Newton, Principia (Motte, three) and Opticks (1730); Galileo, The Sidereal Messenger (Carlos, three); Marie Curie, Pierre Curie (Kellogg) and her Vassar address of 1921; Ada Lovelace, her notes to the Menabrea translation (three); Tesla, the 1892 London lecture.
- Africa and the African diaspora (12): Ignatius Sancho's letters (two); Omar ibn Said's life, written in Arabic in 1831 (two); Sol Plaatje, Native Life in South Africa; Ottobah Cugoano, Thoughts and Sentiments (1787, two); Edward Wilmot Blyden's Liberia College address; J. E. Casely Hayford, Ethiopia Unbound (1911); Leo Africanus on Timbuktu (Pory, 1600); the Great Hymn to the Aten (Breasted); and Tesla's My Inventions (1919) sits with the science.
- `build.py` (copied from world1) cuts Gutenberg texts by start and end phrase. Archive.org scans are typed by hand (`text=`) and every sentence must match the scan's OCR at 0.9 or better (`scans=`); the long s and f are folded first. `notes.py` writes the notes from the edition or the Wikipedia article (cleaned wikitext, `MK_WK`).

Flagged, not smoothed over:
- Sancho's letter to Sterne is dated 1766; the edition used is the 1782 collection.
- Leo Africanus probably did not see every place he describes; the note does not claim he wrote from Timbuktu itself beyond his own words.
- The Aten hymn is "Attributed to Akhenaten": it was found in the tomb of the courtier Ay.

Not taken, and leads:
- Thomas Mofolo's Chaka (Dutton, 1931) is free in the US from 1 January 2027: the best next African text.
- Sol Plaatje's Mhudi (1930): no free scan found.
- Placards for modern African writers whose work is in copyright: Okigbo, Mariama Bâ, Ama Ata Aidoo, Ben Okri, Tayeb Salih, Amos Tutuola, Bessie Head, Nawal El Saadawi, Camara Laye, Mofolo, Kofi Awoonor, Marechera, Senghor (Achebe, Soyinka, Ngũgĩ, Mahfouz already had one). The Beats too: Corso, di Prima, Snyder, Kaufman, Ferlinghetti.
