NGA notes (stage 4, second half). Build the sources from NGA's open data
(git clone https://github.com/NationalGalleryOfArt/opendata ~/src/nga):
objects.csv (provenancetext, inscription) plus objects_text_entries.csv
(exhibition_history, lifetime_exhibition, documentary_labels_inscriptions;
skip bibliography). The build script is the first block in the session
notes: for each label-only NGA work write src/<VAULT-id>.m.txt with those
sections, then list by taste, skipping ids in w8/done.json. Batches g1, g2
are done (VAULT-3397 .. VAULT-6153 in taste order); carry on from
VAULT-6268. pc.py's P() matches evidence across whitespace changes.
Progress: g1–g11 done (143–153); continue list.txt after VAULT-5462 (next: VAULT-5605).
Progress: g12–g21 done (154–163). Remaining entries are in keep_tail.txt (sandbox) after VAULT-6079; thin woodcut/Garbisch entries were skipped in bulk (sk_tail.json).
NGA pass complete (g1–g26, 143–168).
