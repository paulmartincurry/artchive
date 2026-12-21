# New kinds of work (19 Dec 2026)

Paul, 19 Dec 2026, after the click-through shortlist of 18 kinds: add all of them, then check every work still fits the bar in intent and quality, and trim what doesn't.

Twenty rounds, `grow: 'kinds-<round>'`, ids VAULT-23803 to VAULT-24437. 635 built, 5 trimmed, 630 on the site.

| Round | Kind | Works |
|---|---|---|
| data1 | Data art: Du Bois's Paris charts, Bertillon, Walker's and Gannett's statistical atlases, Playfair, Minard, Booth, Haeckel | 85 |
| color1, color2 | Early color photography: Prokudin-Gorsky, Kahn's Archives of the Planet, Lumière and other autochromes | 76 + 50 |
| tarot1 | Tarot and cards: the Cloisters deck, Mantegna Tarocchi, Sola Busca, Pamela Colman Smith (Waite–Smith tarot), Jeu d'Or, Posada | 89 |
| pat1 | Patent drawings (National Archives) | 35 |
| sci1 | Science: Church's flowers, Bentley's snow crystals, Cajal, Millot's Larousse plates | 38 |
| comic1, comic2 | Early comics: Little Nemo, Rarebit Fiend, Krazy Kat, Töpffer | 23 + 14 |
| sky1 | Sky: Urania's Mirror, Luke Howard's clouds, Nasmyth, Trouvelot | 25 |
| arch1 | Imagined buildings: Boullée, Lequeu, Ledoux, Taut, Hablik | 27 |
| make1 | How things are made: Agricola, Ramelli, the Encyclopédie | 25 |
| map1 | Maps, satirical and old: serio-comic war maps, Bünting, Leo Belgicus, Cockaigne, Sleigh's Fairyland | 16 |
| eso1 | Esoteric: Splendor Solis, Khunrath, Rosarium, Lambsprinck | 21 |
| mon1 | Monsters and yōkai: the Night Parade scroll, Rikan Mitsukata | 11 |
| fash1 | Fashion plates: Iribe, Barbier, Martin's Sports et divertissements, the Incroyables | 27 |
| ink1 | Ink blots: Rorschach cards VIII to X, Kerner's Kleksographien, Cozens | 17 |
| lan1 | Magic lanterns: Lemot's La Fontaine slides, Museum Rotterdam slides, Robertson's Fantasmagorie | 11 |
| cut1 | Cut paper: Andersen, Runge, Hauswirth, Edouart, Mughal découpé | 21 |
| mus1 | Music: Cantigas musicians, Cordier, Landini, Codex Manesse | 11 |
| cod1 | Codices: Fouquet's Chevalier leaf, three Qur'an folios, al-Sufi's fixed stars, Hatifi, a Pala palm leaf, a missal leaf | 8 |

Each round folder has `round.json`, `I/*.py` (the entries, notes and evidence), `left.json` (what was looked at and left, with the reason), `picks.json`, `raw/` and `w/` (the fetched record and evidence per work). `fetch.py <round> K...` fetches picks, `build.py <round> [--apply]` checks and writes. The `cand_*.py` scripts made the contact sheets.

**Trimmed in the pass (data/removed.json):** two hidden-silhouette puzzle prints (Napoleon's Tomb, Mount Vernon), the near-blank 1 of Horns pip card, a Rijksmuseum autochrome still life that has darkened to black, and the 1572 Ortelius world map (the same plate as VAULT-1223, found by CLIP at 0.942).

**Renamed:** the ten older Waite–Smith cards (VAULT-2451 to 2460) from "Rider-Waite-Smith Tarot" to "Waite–Smith tarot". Rider-Waite is a US Games trademark; the old name stays in their search tags.

**Held or left out for rights:** Rumsey, V&A, Bodleian, British Museum and Tate scans (non-commercial); Lepape, Erté, Brissaud, Marty after 1921, Ferriss, Chernikhov, Isotype/Arntz, Reiniger (in copyright); Kahn files credited to the Kahn museum; the Met's Bentley prints (not public domain); Olive Edis (NPG scan); restored patent drawings. Rorschach cards I to VII wait for a scan over 600 px. "Rorschach" is a Hogrefe trademark; the rights line uses it only to credit the maker.

**Flags for Paul:** HA441 is a CC BY 4.0 visitor photograph; MP13 is CC BY 2.0; the Museum Rotterdam slides are CC BY-SA 3.0; the balloon fashion plate (JD0) may have retouched color; the Andersen cuts come from a magazine's photographs (originals in Odense); Edouart's "Frank Johnson" (CE878) may be the bandleader Francis Johnson, which the label does not claim; the holder of the monster scroll is not named in its file; Prokudin-Gorsky's heirs once asked for commercial use to be cleared with them (the Library of Congress says no known restrictions).

**Flags settled (21 Dec 2026, Claude's calls; Paul: "decide based on previous conversations and the latest direction").**
- HA441 (VAULT-24264, CC BY 4.0), MP13 (VAULT-24299, CC BY 2.0) and the four Museum Rotterdam slides (CC BY-SA 3.0) stay: the standing rule allows CC BY and BY-SA photographs with `photoCredit`, and all six carry it.
- Prokudin-Gorsky stays: the Library of Congress bought the plates from his heirs in 1948 and marks them No known restrictions on publication; the heirs' old request does not bind the holder's release.
- The Andersen cuts stay: a faithful photograph of a flat paper cut adds no new rights (same reasoning as PD-Art), and Andersen died in 1875.
- Edouart's Frank Johnson (VAULT-24412) stays as the Met labels it; the note does not claim he is the bandleader Francis Johnson.
- The Night Parade sections (VAULT-24330 to 24334) keep an empty holder: Commons files the scan under Nichibunken (Kyoto), which holds an Edo-period copy, but the file page names no holder. The lead is in each auditNote.
- The balloon plate (JD0, VAULT-24366) stays, noted as a probable later reproduction; no museum record of the 1798 plate was found. Swap in an original if one turns up.
- Placards added for the held names with no free work on the site: Georges Lepape, Pierre Brissaud, Yakov Chernikhov, Lotte Reiniger (born 1850 to 1909, so no reason line). Marty, Erté and Ferriss already have free work here; Gerd Arntz had a card already.
