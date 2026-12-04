# Open-access holders: the standing plan

Paul, 28 Nov 2026, after the Minneapolis round: "make a plan to give yourself permission and a plan to do all of it vs having to stop each time."

## The permission

Claude works through the list below without checking in between holders. Each holder is one round: pick, merge, test, push, one short note to Paul, then the next. Claude makes the calls and logs them in CLAUDE.md and AUDIT.md. Paul can stop or redirect it at any point with one message.

## The list, in order

1. National Palace Museum, Taipei (credit line: `photoCredit`)
2. ColBase, Japan's national museums (credit line: `photoCredit`)
3. Walters Art Museum (CC0)
4. Finnish National Gallery (CC0)
5. Yale Center for British Art (public domain)
6. Paris Musées (CC0; needs a free API key: if there is none, skip and list it for Paul)
7. Birmingham Museums Trust (CC0)
8. Barnes Foundation (public domain works only)
9. Nationalmuseum Stockholm (public-domain files on Commons)

Then the bench, each only after its own rights page has been read and says free to reuse, commercial use included: Yale University Art Gallery, Wien Museum, MKG Hamburg, Slovak National Gallery, National Museum in Warsaw, Indianapolis, Philadelphia, Princeton, RISD, Harvard. Parked: Te Papa (key), Belvedere (blocked), Nasjonalmuseet (its pages disagree).

## Overnight queue (Paul, 29 Nov 2026, 21:03: "do that and all the others on your list", then went to sleep)

Work down this list, one round each, no check-ins. Keys are in ~/.config/artchive (from private project memory `areas/artchive-keys.md` if the workspace is new). Paul plugged in his laptop and kept Chrome awake, so Chrome may answer; if it does not, skip the Chrome holders and go on.

1. Paris Musées (key `parismusees_key`, quota 1,000 calls a day: page wide, fetch few records). Read the CC0 terms page first.
2. Harvard Art Museums (key `harvard_key`). Read the image rights terms first: only objects the museum marks free for any use.
3. Europeana providers, through the `api2demo` key, each rights page read first: Mauritshuis, National Museum of Art of Romania, Brukenthal, Athens School of Fine Arts (National Gallery collection), MOMus.
4. Chrome holders, if Chrome answers: Wien Museum (read terms; its API may not be reused, so the website only), MKG Hamburg, the Stockholm undated leads (dates from the museum's own database).
5. Mine the Open GLAM Survey (survey.glamelab.org, CC0 data with an API): list the art holders not yet tapped whose terms allow any use, commercial included, ranked by size; write the shortlist into this file and start rounds on the strongest that clear the bar.

Stop conditions as above. Smaller rounds are fine; a holder that is thin gets none.

## The bar, every round

- Chosen by eye from contact sheets, then looked at again larger. Colour and full-bleed first. The image has to show the work: no gallery snapshots, frames and mounts cropped off.
- No quota. A holder that is thin for this site gets a small round or none, and the note says so. Rough ceiling: 200 per holder.
- Watchout, not a target (Paul, 29 Nov 2026: don't overcorrect): keep an eye on Europe's share and on walls of portraits, but take the best work wherever it is. European holders get the drama, the Symbolists and the names people search for.
- Free to use, proven per object by the holder's own mark. Credit-line holders carry `photoCredit`. Where the free tier rests on the holder's mark alone for a maker with an active estate, the auditNote says so. After 1930 with an active estate: leave it out.
- The standing calls hold (provenance line changed 30 Nov 2026, see CLAUDE.md: museum-owned and released is in; returned, seized or Kapoor/Koh Ker is out): no human remains, no images of the Prophet, nothing a community restricts as secret or sacred, nothing that sexualises children, nothing whose point is hate, no ads. No imitators, "after" copies or undated works. Attributed, workshop and "school of" works are fine (Paul, 29 Nov 2026), labelled as the holder labels them.
- Titles, makers, dates and mediums are the holder's. Label only unless the holder's record has a fact worth a note. Makers' names match the site's spellings.
- Dedupe twice: by title and maker, and by picture against the whole site.
- No writing rounds. That stop stands.

## The round, step by step

Pool from the holder's own API or data file; thumbnails; measure colour; contact sheets; pick; larger sheets; tags and hidden descriptions; crops; build; colour, embeddings, vectors, hubs, pairs, placards, pages; the headless pre-push pass plus four new works opened with real images; commit; push; update CLAUDE.md, AUDIT.md and the project brief. The scripts from the Minneapolis round are in `tools/round/` as the starting kit.

## When Claude stops and asks

- Anything that deletes or changes existing content, or changes the site's direction.
- A holder that needs a sign-in, a payment, a key Paul has to request, or Paul's own Chrome: skip it, list it, go on to the next.
- A holder whose terms turn out not to allow free reuse: skip it and say why.
- A test that fails and cannot be fixed without touching how the site works.
- Never route around a holder's limits. Slow down or skip.

## Open, for Paul to overrule any time

- The Minneapolis Matisses, Derain and Parrish stay, flagged, unless he says cut.
- After the list: deep cuts round B and the art leads are still parked.

## Log

- 28 Nov 2026: Minneapolis done, 165 works.
- 28 Nov 2026: National Palace Museum, Taipei done, 95 works (CC BY 4.0, credit on each). Next: ColBase (its own site is a JavaScript shell from the sandbox; Japan Search's API answers).
- 29 Nov 2026: ColBase done, 125 works (credit on each; images hosted). Flagged for Paul: Kanzan and Taikan. Next: the Walters.
- 29 Nov 2026: The Walters skipped: every Walters host answers 403 from the sandbox, so it needs Paul's Chrome.
- 29 Nov 2026: Finnish National Gallery done, 99 works (CC0; all European, taken for the Symbolists and the Kalevala). Flagged for Paul: thirteen Schjerfbecks and other makers who died after 1930. Next: Yale Center for British Art.
- 29 Nov 2026: Yale Center for British Art done, 144 paintings (public domain, no credit). Flagged for Paul: Fry, Hornel, Nash, Ginner. Paul has said to use his Chrome when needed, so the Walters is back on: next, through Chrome. Then Paris Musées (key), Birmingham, Barnes, Stockholm.
- 29 Nov 2026: The Walters tried through Chrome: the extension was not connected. Still waiting. Paris Musées skipped (API key needed; Paul would have to request one).
- 29 Nov 2026: Birmingham Museums Trust done, 51 works (CC0; small on purpose, the Pre-Raphaelites and the Birmingham School; images hosted). Flagged: Southall and five others who died after 1930. Next: Barnes Foundation, then Nationalmuseum Stockholm through Commons.
- 29 Nov 2026: Barnes Foundation done, 132 works (Cézanne 20, Rousseau 10, Modigliani 9, Renoir 9, Van Gogh 6, Matisse 4, Soutine 5, retablos, fraktur, Navajo weavings). Flagged: Matisse, Soutine, Maurer, Demuth, Kane and others who died after 1930. Chrome still not connected, so the Walters waits. Next: Nationalmuseum Stockholm through Commons.
- 29 Nov 2026: Nationalmuseum Stockholm done through Commons, 140 works (Strindberg, Jansson, Liljefors, Larsson, Zorn, Hill, Claudius Civilis, La Grenouillère). About sixty good picks left out as undated on Commons (La Tour, El Greco, Goya): leads for a pass with the museum's own database in Chrome. Flagged: Liljefors and others who died after 1930. The list is done except the Walters (Chrome) and Paris Musées (key). Next: the bench, each rights page read first.
- 29 Nov 2026: Yale University Art Gallery done (bench), 136 works: the Trumbulls, Hicks, Eakins, Stella, Malevich's Knife Grinder, Millet's Starry Night, Bosch, and 26 from outside Europe and America (Indian pages, Indonesian textiles). Rights page read first: Yale Open-Access Policy, per-object statement. Flagged: Stella, Stettheimer, Vuillard and others who died after 1930. Next on the bench: Indianapolis (Newfields), then Princeton, RISD, Harvard, Philadelphia, Wien Museum, MKG Hamburg, Slovak National Gallery, Warsaw.
- 29 Nov 2026: Indianapolis Museum of Art at Newfields done (bench), 204 works: Seurat's Gravelines, Van Gogh's Saint-Rémy, Cézanne, the Pont-Aven and Neo-Impressionist rooms, Turner's Fifth Plague, Japanese screens, quilts, Qing badges, suzanis. Rights page read first: Open Access, no restrictions, credit line on each work. Flagged: Émile Bernard (5), Higgins, Hartley and others who died after 1930 (42 works). Chrome still not connected. Next on the bench: Princeton, then RISD, Harvard, Philadelphia, Wien Museum, MKG Hamburg, Slovak National Gallery, Warsaw.
- 29 Nov 2026: Princeton skipped (its image page never says commercial use is allowed). RISD Museum done (bench), 171 works, two-thirds from outside Europe: Persian and Indian pages, Chinese ancestor portraits and embroideries, Nō robes and kesa, Diné blankets, quilts; plus Manet's Repose, Tissot, Monet, Homer, Blake. Rights: CC0 per object in the download dialog, any use. Flagged: Matisse, Carles, Miller, Tanner, Callot Soeurs. Chrome answered at last. Next: the Walters through Chrome, then Harvard, Philadelphia, Wien Museum, MKG Hamburg, Slovak National Gallery, Warsaw.
- 29 Nov 2026: Harvard skipped (API key Paul would have to request), Philadelphia skipped (legal page: fair use and personal use only). Walters Art Museum done in Paul's Chrome, 151 works, two-thirds manuscripts and Asia (Mughal Khamsa and Baburnama pages, Shahnama leaves, Piri Reis, T'oros Roslin, de Brailes, Eishin, Kishi Ganku, Thai Vessantara paintings, Limoges enamels) plus Manet, Monet, Gérôme, El Greco, Antonello, Lieferinxe, Sofonisba. Ethiopian picks all left out on provenance. The image host rate-limits (429 after ~770 loads): pace sheets. Next: Wien Museum (Open Content CC0/CC BY; its API is not for reuse, so browse its pages), MKG Hamburg, Slovak National Gallery (open API v1, credit asked), Warsaw.
- 29 Nov 2026, evening: Wien Museum started in Paul's Chrome (search renders by JS; its API is not for reuse; object pages are server-rendered and readable from the sandbox, people ids: Klimt p5, Schiele p11373, Gerstl p11372, Moser p3, Makart p10788, Waldmüller p11018, Rudolf von Alt p10749, Kurzweil p4, Wiener Werkstätte p1074; paintings classification 105184; images /images/objects/<id>/<img>_default.webp 992 px, _full.jpg, _preview.jpg; open-content paintings 1,740). Chrome dropped mid-listing: Wien and MKG wait for Chrome. Paul's list for tonight: Slovak National Gallery, Warsaw, Kunsthalle Karlsruhe, Auckland Art Gallery, Europeana's strongest free holders (rights page first each). **Then (Paul, 29 Nov 2026): look at the full collection and make sure we didn't overcorrect: everything in it should deserve to be there, and nothing got in to diversify by lowering the bar.** Review on contact sheets round by round, newest holders first; produce a cut list with reasons; delete nothing without Paul's yes.
- 29 Nov 2026, evening: Slovak National Gallery (Web umenia) done, 170 paintings: Mednyánszky, Galanda, Mallý, Palugyay, Schiller, Bauer, Straka, Csontváry, Hanula, late Gothic panels, and the foreign masters in the national collection. Rights read first: public domain per item, credit artist, title, owner and webumenia.sk. Attributions by role dropped (13). About thirty post-1930 deaths flagged. Next: National Museum in Warsaw.
- 29 Nov 2026, evening: National Museum in Warsaw done, 157 paintings: Malczewski, Witkacy, Wyspiański, Gierymski, Siemiradzki, Kossak, the formists, old masters. Rights: Public Domain Mark per object; no terms page found, flagged to Paul. 120 framed shots cropped and hosted. Next: Kunsthalle Karlsruhe.
- 29 Nov 2026, evening: Staatliche Kunsthalle Karlsruhe done, 146 paintings (Grünewald, Baldung, Cranach, Dürer, the Meßkirch and Karlsruhe Passion masters, Rubens, Claude, Feuerbach, Thoma, Marc, Kirchner, Kandinsky, Beckmann, Schwitters, Scholz). Rights read first: CC0 page plus per-record Public Domain Mark. German-only labels. 32 post-1930 deaths flagged. Next: Auckland Art Gallery.
- 29 Nov 2026, evening: Auckland Art Gallery skipped: its copyright page says works marked No known copyright restrictions may be copied and reused in New Zealand, with a default of no reproduction without written permission and a bar on portraits as commercial items; not a worldwide free grant. Next: Europeana's strongest free holders (Belvedere comes through Europeana as CC BY-SA 4.0 and its image server now answers the sandbox; its own terms page needs reading).
- 29 Nov 2026, evening: Belvedere done through Europeana, 166 paintings (Klimt, Schiele, Gerstl, Segantini, Hodler, Munch, Van Gogh, the Viennese 19th century). Rights: Belvedere's CC0 page, Europeana's CC BY-SA 4.0 credit carried. Other strong open painting providers on Europeana, not yet done: National Museum of Art of Romania, Brukenthal, Athens School of Fine Arts, MOMus, Mauritshuis. Then the collection review.
- 30 Nov 2026, night: MKG Hamburg done through Europeana, 89 works (Secession and Hagenbund posters, Mackintosh, Mucha, Loïe Fuller, Tiffany, Gallé, Lalique, Bugatti, Frida Hansen's Milky Way, the Lüne Easter carpet). Harvard skipped (non-commercial), Mauritshuis skipped (its own pages say non-commercial), Paris Musées waiting (token refused from the sandbox), Čiurlionis museum skipped (photographs only).
- 30 Nov 2026, night: National Museum of Art of Romania done through Europeana, 42 works (Grigorescu, Luchian, Andreescu, Aman's Vlad the Impaler, Rosenthal's Romania breaking her chains, the El Greco). Blanket CC BY-SA mark, so only dated works by makers dead before 1931. Brukenthal, Athens School of Fine Arts and MOMus skipped.
- 30 Nov 2026, night: **Open GLAM Survey mined** (Wikidata: 1,727 institutions carry P1343 = Q73357989). Art holders not yet tapped, by Wikipedia reach, each rights page to read before a round: Bavarian State Painting Collections (Pinakothek; CC BY-SA 4.0 on public-domain works, credit "© Bayerische Staatsgemäldesammlungen" with a link; open JSON at `/api/search?phrase=*`; next), Lenbachhaus, Städel, Staatliche Kunstsammlungen Dresden, Albertina, National Gallery Prague and Moravian Gallery Brno (both on Web umenia's platform), National Museum in Kraków, Art in Flanders (Groeningemuseum, KMSKA Antwerp, MSK Ghent), LACMA, Brooklyn Museum, Munch Museum, Herzog Anton Ulrich Museum, National Gallery of Ireland, National Museum of Ancient Art (Lisbon), Art Museum of Estonia, National Gallery of Slovenia, Saint Louis, Clark, Worcester, Portland, Skagens, Hirschsprung, Thiel, Hallwyl, Benaki, National Gallery of Athens, Sorolla Museum, Museum of Far Eastern Antiquities (Stockholm). Paris Musées' other houses (Cernuschi, Cognacq-Jay, Vie romantique) wait on its API.
- 30 Nov 2026, night: Bayerische Staatsgemäldesammlungen (Pinakothek) done, 218 paintings (Dürer's 1500 self-portrait, Altdorfer's Alexanderschlacht, Bruegel's Cockaigne, Leonardo, Raphael, Rubens, Rembrandt, Van Gogh's Sunflowers, Manet, Klimt, Spitzweg, Böcklin, Marc, Kandinsky). CC BY-SA 4.0 with credit; images hosted. Next from the survey list: Städel, Dresden (SKD), Lenbachhaus, Art in Flanders, National Gallery Prague.
- 30 Nov 2026, early morning: Städel done, 173 works (Little Garden of Paradise, Simonetta, Lucca Madonna, Flémalle panels, Bosch, Baldung's Two Witches, Goethe in the Campagna, Kirchner and Beckmann). LIDO OAI feed, CC BY-SA 4.0 with credit, nothing hosted. Next: Dresden (SKD), Lenbachhaus, Art in Flanders, National Gallery Prague.
- 30 Nov 2026, morning: Dresden (SKD) skipped: every record checked carries "Freier Zugang – Rechte vorbehalten" (InC). Art in Flanders skipped: free reuse, but every download goes through a form asking for an email; screen images are 640 px. National Gallery Prague: its host does not answer the sandbox. National Museum in Kraków done, 94 paintings (Szał, Nero's Torches, Matejko, Rembrandt's Good Samaritan landscape, Chełmoński, Wyspiański, Witkacy). Per-object CC0. Lenbachhaus next (per-work CC0, Blue Rider; its server is slow, about 15 s a page).
- 30 Nov 2026, morning: Lenbachhaus done, 69 paintings (the Blue Rider: Kandinsky 21, Marc, Macke, Jawlensky, Werefkin; Corinth, Stuck). Per-work CC0, images hosted. LACMA's FAQ offers public-domain downloads but never says commercial use is allowed: not taken until its download terms are read.
- 30 Nov 2026, afternoon: **provenance round** (Paul's new line: museum-owned and released is in, returned/seized/criminal-case out). Cleveland's on-view world departments re-pulled: 245 objects, Benin brasses with a plain note from the holder's provenance. Next: Pinakothek II from the leftover pool; the Met and Walters provenance picks, Wien Museum and the undated Stockholm works wait on Paul's Chrome.
- 30 Nov 2026, afternoon: Pinakothek II done, 152 paintings from the leftover pool (Böcklin, Spitzweg, Feuerbach, Kirchner, Friedrich, Klee; Dürer's Four Apostles, Antonello's Annunciate). Waiting on Paul's Chrome: Wien Museum, the undated Stockholm works, the Met and Walters provenance picks.
- 30 Nov 2026, afternoon: Stockholm leads done (11 works dated from the museum's own catalogue, which answers the sandbox). Wien Museum done, 63 paintings (Klimt, Schiele, Gerstl, Kurzweil, Moser, Waldmüller), CC BY 4.0 with photographer credit, frames cropped, images hosted; listing through Paul's Chrome, object pages from the sandbox. Still open: the Met and Walters provenance picks (Chrome).
- 30 Nov 2026, evening: **provenance re-pull for every holder** (Paul: make sure we didn't miss anything good). 693 works from Chicago, Minneapolis, the Getty, the Smithsonian, Newfields, RISD, Yale and the Walters. The Met (195 picks built, provenance read half done) waits on Paul's Chrome, which froze mid-read.
- 30 Nov 2026, afternoon: the Met's provenance picks done, 192 works (provenance read in Chrome for every page; screen clean). The provenance re-pull is finished: 885 works across nine holders.
- 4 Dec 2026, overnight: **Paris Musées round one** done through the public site (the API refuses the token): 109 works, Petit Palais paintings and icons, Carnavalet posters, Victor Hugo drawings. 19 picks not fetched (server down at night) are leads in tools/round/parismusees/picks.json. Next from Paris: Cernuschi, Atget, Galliera, Carnavalet paintings, Vie romantique, Cognacq-Jay.
