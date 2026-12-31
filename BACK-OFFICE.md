# The back office

A hidden page for running the Artchive. Five sections across the top, with the time beside them:

- **Today:** a clock (and when the weekly image check runs next), visitors this week with the most opened works and most searched words, the letters list, the site's last change and size, and the health summary (with how many limits need a look).
- **Letters:** the newsletter builder, and the letters you've already made. Two kinds, picked at the top: **Color of the Week** (pick a colour, name it, Find) and the second letter, which rotates **Theme**, **Nation** and **Year** (a theme: type it and Find, which runs the site's own search; a nation: pick it on the map; a year: drag the timeline, then tap a year; Find pulls up candidates and you click the ones that go in; a creation goes at the bottom, from a link or Upload, with an invitation to send one in). After you send one, the desk moves to the next. Works you've already sent carry a small **Used · No. 3** mark so you don't repeat yourself.
- **Posts:** the kit for the two series. *Colour of the Week* picks a colour, pulls the closest works one per maker, and makes a collage (Story, Post or Square, dark or paper) plus a zip of the pictures and a `#c=` link that opens the wall on that colour. *Look closer* takes one work, lets you draw boxes on it, and turns each box into a slide for a carousel.
- **Health:** one button that checks every image host the site uses, the pages and the services, and says what is down.
- **Settings:** your keys (kept only in this browser) and Count my visits.

**How to open it:** on the site, click **THE OPEN ARTCHIVE** (the name at top left) five times quickly. Or go straight to `openartchive.com/office.html`.

**What "secret" means here.** The door is hidden and the page asks for a password (your own; only a scrambled check of it is in the code, never the password). Once it opens in a browser it stays open there. The site's files are public on GitHub, so treat the password as a curtain, not a vault: the page still holds nothing private, no keys and no subscriber list. The real locks are the logins on each service below. Your Buttondown key is kept only in your own browser, never on the site.

Two accounts, about ten minutes in all. Both are free.

## Numbers (our own counts, 31 Dec 2026)

Nothing to set up. The **Numbers** page opens with the GoatCounter token you already pasted into Settings. Open the back office once on each phone or computer you use, and that browser's visits are left out as ours. What it counts and what it can't tell you: tools/numbers/README.md.

## 1. Visitors (GoatCounter)

Counts visits and which works people open. No cookies, no banner needed.

1. Go to **goatcounter.com** and click **Sign up**.
2. For "Code", pick a short name, for example `artchive`. Your dashboard will live at `artchive.goatcounter.com`.
3. Enter your email and a password. Skip "Site domain" or put `openartchive.com`.
4. Confirm the email they send you.
5. **Send Claude the code you picked** (just the word, like `artchive`). That's all it needs; it switches the counting on.

Afterwards, the Visitors card in the back office links straight to your dashboard. To keep your own visits out of the count, press **Count my visits: on** in **Settings**, on each browser you use.

To see the numbers inside the back office (visits, top works, top searches):

6. In GoatCounter, click your email at the top right (not the Settings link), open the **API** tab, and make a new token with **Read statistics** ticked. The direct address is artchive.goatcounter.com/user/api.
7. Open the back office, go to **Settings**, paste it under **GoatCounter token**, and press **Keep here**.

Same rule as the Buttondown key: it stays in that one browser, never in the repo.

## 2. Letters (Buttondown)

Holds the list, takes signups from the site, and sends the emails. It handles the confirm-your-email step and the unsubscribe link for you.

1. Go to **buttondown.com** and click **Sign up**.
2. Pick a username, for example `artchive`. Your public page will be `buttondown.com/artchive`.
3. Name the newsletter (The Open Letter) and confirm your email.
4. **Send Claude the username.** That switches on the signup line in the site's welcome card.

Then, so drafts can go straight from the builder to Buttondown:

5. In Buttondown, open **Settings**, then **API** (sometimes under "Programming"), and copy the **API key**.
6. Open the back office, go to **Settings**, paste the key under **Buttondown API key**, and press **Keep here**.

**Don't send the API key to anyone, Claude included, and never put it in the repo.** It stays in that one browser. On a new computer, paste it again.

Buttondown's free plan has a cap on subscribers (about 100 when this was written). If the list grows past it, they'll ask you to upgrade.

**Dry run, 17 Dec 2026.** Both kinds of letter went to the real account as drafts, with test copies to Paul's inbox. What it showed: Buttondown's default template wraps the letter in its own heading (the subject and the newsletter's name), a white card and its own blue on every link, so drafts now go up with the **classic** template (the letter, then a short unsubscribe footer); the **naked** template, which drops even that, is a paid plan. Link colours are carried in spans, since Buttondown's blue is forced. Uploading the creation works, and signups from the welcome card arrive unconfirmed with the `artchive-site` tag until the person clicks the confirmation email. The newsletter's name shows in the footer of every letter, the confirmation email and the subscribe page.

**Branding, 18 Dec 2026 (Paul's pick).** The newsletter is **The Open Letter** (Paul, 19 Dec 2026; it was Notes from The Artchive): the subject of a Theme, Nation or Year letter reads "The Open Letter: Cats", Color of the Week keeps its own name, the issue line names the letter, and the close signs off "The Artchivist" in small italics. Before that,: the arch as its icon, the welcome line as its description, oxblood (#8c2419) for links in the letter's footer, and replies go to curator@openartchive.com. Since 19 Dec 2026 (brand book, Paul's pick) it was sent as **The Open Artchive**; now as **The Open Letter** ("we"), and its description is the brand line: Iconic art and short, powerful writing for creative people. The Subscribe buttons on Buttondown's own page stay blue: their colour and any custom CSS need a paid plan.

## Making a newsletter

1. Open the back office and click **Letters**.
2. Write a subject and a few opening lines in your own words.
3. Add works: search by title, maker or word, or paste a work's link; or press **A picture, at random** / **A line, at random**; or pick a colour and press **Works in this colour** (good for Colour of the Week).
4. Tick **Note** on a picture to include its museum note. Reorder with the arrows.
5. Press **Send to Buttondown as a draft**. Nothing goes out yet.
6. In Buttondown, open the draft, send yourself a test, look at it on your phone, then send.

No key yet? **Copy the email** and paste it into Buttondown's editor, or **Download .html**.

Your work in progress is saved in the browser, so you can close the page and come back.
