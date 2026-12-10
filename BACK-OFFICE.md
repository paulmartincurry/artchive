# The back office

A hidden page for running the Artchive: visitor numbers, the email list, and a newsletter builder that pulls straight from the archive.

**How to open it:** on the site, click **THE ARTCHIVE** (the name at top left) five times quickly. Or go straight to `paulmartincurry.com/artchive/office.html`.

**What "secret" means here.** The door is hidden and the page asks for a password (your own; only a scrambled check of it is in the code, never the password). Once it opens in a browser it stays open there. The site's files are public on GitHub, so treat the password as a curtain, not a vault: the page still holds nothing private, no keys and no subscriber list. The real locks are the logins on each service below. Your Buttondown key is kept only in your own browser, never on the site.

Two accounts, about ten minutes in all. Both are free.

## 1. Visitors (GoatCounter)

Counts visits and which works people open. No cookies, no banner needed.

1. Go to **goatcounter.com** and click **Sign up**.
2. For "Code", pick a short name, for example `artchive`. Your dashboard will live at `artchive.goatcounter.com`.
3. Enter your email and a password. Skip "Site domain" or put `www.paulmartincurry.com`.
4. Confirm the email they send you.
5. **Send Claude the code you picked** (just the word, like `artchive`). That's all it needs; it switches the counting on.

Afterwards, the Visitors card in the back office links straight to your dashboard. To keep your own visits out of the count, press **Count my visits: on** in the back office on each browser you use.

## 2. Letters (Buttondown)

Holds the list, takes signups from the site, and sends the emails. It handles the confirm-your-email step and the unsubscribe link for you.

1. Go to **buttondown.com** and click **Sign up**.
2. Pick a username, for example `artchive`. Your public page will be `buttondown.com/artchive`.
3. Name the newsletter (The Artchive) and confirm your email.
4. **Send Claude the username.** That switches on the signup line in the site's welcome card.

Then, so drafts can go straight from the builder to Buttondown:

5. In Buttondown, open **Settings**, then **API** (sometimes under "Programming"), and copy the **API key**.
6. Open the back office, paste the key under **This browser → Buttondown API key**, and press **Keep here**.

**Don't send the API key to anyone, Claude included, and never put it in the repo.** It stays in that one browser. On a new computer, paste it again.

Buttondown's free plan has a cap on subscribers (about 100 when this was written). If the list grows past it, they'll ask you to upgrade.

## Making a newsletter

1. Open the back office and scroll to **Newsletter**.
2. Write a subject and a few opening lines in your own words.
3. Add works: search by title, maker or word, or paste a work's link; or press **A picture, at random** / **A line, at random**; or pick a colour and press **Works in this colour** (good for Colour of the Week).
4. Tick **Note** on a picture to include its museum note. Reorder with the arrows.
5. Press **Send to Buttondown as a draft**. Nothing goes out yet.
6. In Buttondown, open the draft, send yourself a test, look at it on your phone, then send.

No key yet? **Copy the email** and paste it into Buttondown's editor, or **Download .html**.

Your work in progress is saved in the browser, so you can close the page and come back.
