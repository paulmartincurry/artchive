# Vienna (design collection, round six, 23 Dec 2026)

225 works, `grow: 'vienna1'`: 79 cards of the Wiener Werkstätte and 56 posters from the Wien Museum, 90 posters, pattern-book plates and design drawings from the MAK. Paul picked Vienna on 22 Dec 2026.

- **Sources.** Wien Museum online collection (every image taken is CC0). MAK, Museum of Applied Arts (only objects it marks Public Domain; the rest of its site is CC BY-NC-ND and out). `records.json` holds each museum record as fetched.
- **Entries** are in `I/*.py`, the shared evidence strings in `facts.py`, the crop boxes in `crops.json`, the passages behind each note in `w/src/`. `build.py` refuses to apply if an evidence string is missing. `build.py --update` writes later label or note changes onto the landed records.
- **Pictures** are trimmed to the sheet and hosted in the bucket: `images/crops/vienna1-<n>.jpg` (about 1,300 px) and `-full.jpg` (up to 4,000 px). The museum's file stays in `rawImageUrl`.
- **Left out**, with reasons: `left.json`. The 15th Secession poster was a repeat the picture check found at 0.927 after the records were written, so VAULT-24523 is an unused id.

## Rights calls
- Bertold Löffler and Carl Otto Czeschka died in 1960 and Julius Diez in 1957: free in the US, `euFree` 2031 and 2028.
- Makers with no date of death found (Alois Zapletal, Heinrich Comploj, Alice Korvin-Müller, Franziska Esser-Reynier, Hugo Scheyrer, Kurt Libesny, Hans Pfaff, Hans Schulze) rest on the museum's own CC0 or Public Domain mark. All are before 1931, so free in the US.
- Ferdinand Schultz-Wettel's Concours Hippique is held for the same reason in reverse: a long career, no date found.
- Josef Hoffmann is not in this round. He enters the public domain on 1 January 2027 and lands with the Class of 2027 (`tools/round/pd2027/`).

## Corrections to the museums' records (each is in the work's auditNote)
- The Schnitzler reading poster is dated 1907 at the museum; the play was first performed on 28 Nov 1912, a Thursday, the day on the poster. Dated 1912 here.
- The Aeropegasus card reads "Der Aeroplegasus".
- Height and width are swapped back where the record had them reversed, and left off where the size cannot be the sheet's (the rose wrapping paper, the tall armchair).
- The MAK's English record says "carbon print" where its German one says Autotypie: halftone here.

## Leads not worked
More Wiener Werkstätte cards at the Wien Museum (Mela Koehler died in 1960, so hers would need `euFree` 2031), the MAK's Wiener Werkstätte archive drawings, and its Wiener Werkstätte fabric samples where marked Public Domain.
