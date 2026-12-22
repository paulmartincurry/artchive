# Diptych: pairing words and pictures (plan, 9 Dec 2026)

**Closed 21 Dec 2026: Paul had the Pair tool removed. Kept as a record.**

Paul, 9 Dec 2026: build a tool that sets a line of writing beside a picture as a diptych (picture on one side, line on the other, credits under both). The pairing decides whether people use it or ignore it. His gut, and the plan: the "secret sauce" is a mix of signals, a fingerprint, not one label. "Don't forget we need that kind of nuance around the written works too": art and writing get the same fingerprint, so they can be compared directly.

## Why the current data isn't enough
- `emotionShort` is one word out of seven, and a third of the art is Sublime.
- `data/pairs.json` comes from the meaning vectors, which mix subject and feeling, so every pair comes out as an Echo (same subject). The Scream and Saturn got no pairs at all.

## The fingerprint (hidden, never shown; tagging, not authoring)
For every work, art and writing alike:
1. **Feeling mix**: weights over roughly 24 feelings (dread, grief, longing, tenderness, awe, rage, irony, calm, ecstasy, defiance, loneliness, play, menace, devotion, etc.), not a single winner.
2. **Three dials**: pleasant to unpleasant, calm to charged, weak to powerful (valence, arousal, dominance).
3. **Look or texture**: for art, darkness, saturation, crowded or empty (from `colour.json` and the image); for writing, length, form and how short the lines are.
4. **Motifs**: sea, skull, night, mother, fire, crowd, animal, and so on, from seeText and the text.
5. **Energy scale**: a whisper or a shout.
6. **Moment**: year, place, maker.

How it's built:
- Art: CLIP image embeddings (already cached in `tools/search/cache/clip.bin`) scored against text anchor prompts for each feeling, motif and dial pole.
- Writing: the same CLIP text model on the pull quote (so words and pictures sit in one space), plus bge on the pull quote and full text for nuance.
- Every score is z-scored within its modality, so a picture's "dread" and a line's "dread" mean the same thing.
- A **feeling vector with subject taken out**, so Mood can match a stormy sea to a line about grief.
- Fallback if the models can't load: anchor directions built from the existing bge vectors, using centroids of works whose seeText "Feel:" line holds the feeling word.
- Reference only (research licences, learn from them, don't ship): ArtEmis (art emotions), the NRC VAD lexicon.

Output: `data/feel.bin` plus ids (int8), loaded only when the diptych opens.

## Lanes
- **Echo**: same motif or subject.
- **Mood**: close on feeling, far on subject.
- **Clash**: similar energy, opposite valence.
- **Same moment**: same years, place or circle, plus a hand-sourced list of real ties (Hokusai's Hundred Poets prints and their verses, Whitman and the Civil War photographs, Hugo's drawings and his books, Blake). Only ties a source states.
- **Chance**: random, filtered by taste.
- **Your hand**: the visitor picks both.
In the diptych: lock one side, spin the other; choose a lane; save to a board; share as an image with credits added automatically; a quiet flag on lines under non-commercial licences.

## Tuning
A test sheet of about 40 pairs (eight per lane) for Paul to score hit, meh or miss. Weights per lane are fitted to his scores, then a fresh sheet checks them. His ratings are the moat; keep them in `tools/pairs/ratings.json`.

## Steps
1. Fingerprint for every work (art and writing).
2. Test sheet, Paul scores it.
3. Tune.
4. Build the diptych in the open work.
5. Headless test, push.

## Log
- 9 Dec 2026: plan written; huggingface.co allowed in the environment so the models can load.

## Tuned and built (9 Dec 2026)

- Paul scored the 46-pair sheet (`tools/pairs/ratings.json`). Averages: Clash 0.88, Mood 0.75, Echo 0.69, Same moment 0.62, Chance 0.56; the old site pairs, as a control, 0.33. Most misses had no shared feeling, so Same moment now needs feeling at or above the 80th percentile and Chance draws only above the 85th.
- Paul: most people will want Echo, then Clash and Mood, and plain, concrete lines read easiest. Echo is the default lane; every lane but Chance adds `0.4*(plain-1)` (archaic and abstract words lower a line) and `0.25*q` for well-known works.
- Shipped as precomputed lists, not the fingerprint: `tools/pairs/build_diptych.py` writes `data/diptych.json` (ten candidates per lane per work, from the other kind, never the same maker; 2.6 MB gzipped, fetched only when a diptych opens; about 5 minutes to build). The version stamp covers it. Rebuild after any round, after `lanes.py`'s inputs change.
- The scoring page (pairs-test.html) is gone.
