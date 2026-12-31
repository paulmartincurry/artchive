# Numbers: our own visit counts

Paul, 31 Dec 2026: "as much kind of analyticsy tools and data as possible that we can build natively for free ... top
notch and actionable ... varied and wide." And, of the first numbers: "Let's not use this to do anything real." So this
measures and reports. **Nothing on the site changes by itself because of a number**, and a finding is for Paul to act on.

Where he reads it: the back office, **Numbers** (`office-numbers.js`). GoatCounter still runs beside it, for the
history before 31 Dec 2026 and as a second opinion.

## The parts

| Part | What it does |
|---|---|
| `numbers.js` | On every page, loaded by `site-config.js`. Watches what the app does (its own state, once a second) and sends the visit so far when the page is hidden, and now and then before that. |
| `tools/numbers/worker.js` | A Cloudflare Worker, `artchive-numbers`, on `openartchive.com/_n/*`. Saves a visit, hands visits back to whoever holds the key. A daily run at 07:20 UTC forgets yesterday's salt and visits older than 395 days. |
| `schema.sql` | The D1 database `artchive-numbers`: `v` (one row a page opened), `salt`, `extra` (Robots, Saturday's read). |
| `office-numbers.js` | All the reading: what is said in words, the lists, the filters. Everything is worked out in the browser from the raw visits. |
| `robots.js` | Cloudflare's own count of robots and assistants, run weekly by the Saturday desk through the Cloudflare connector. |
| `read.py` | The same visits from a script; `--say` leaves Saturday's read. |

Both Cloudflare parts are on the free plan, which cannot bill: 100,000 requests a day, 5 million rows read and 100,000
written. Past a limit the counting stops until midnight UTC; the site is not affected, because pages only send and
never wait for an answer. Watched in `tools/ops/limits.json` (row `numbers`).

## What a visit holds

Day, time, country, kind of device, browser, system, language, the site it came from, a letter or `utm_source` tag, the
page, seconds in use, how far it went, loading times, and a list of events, `[second, kind, …]`:

`o` opened a work (id, from where, seconds open) · `v` saved · `s` search (words, results, 1 if answered by a placard) ·
`f` filter (which, value) · `t` Studio tool · `d` download · `b` button (share, print, source, full size) · `x` link out ·
`n` letter signup · `e` script error · `i` a picture that failed (host, how many).

`k` is who: 0 a person (touched the page), 1 can't tell (never touched it), 2 robot (says so, is driven by a script, or
comes from a server farm), 3 ours. Ours is a browser that has opened the back office, any one with
`localStorage.artchiveMine = '1'`. A test sets `artchiveNoCount` instead and is not counted at all.

## Privacy: the lines not to cross

- No cookie and nothing stored on a visitor's device, so no banner.
- No name, address or IP is kept. `who` is a hash of the day's random salt, the IP and the browser string; the salt is
  deleted the next day, so the same person cannot be followed from one day to the next. Don't change that.
- A browser that asks not to be tracked (Global Privacy Control, Do Not Track) is not counted.
- A search that looks like an email address or a phone number is saved as "(left out)".
- Audience counts only: never shared, never joined to the newsletter list. The rights page says all this to visitors
  ("Do you track me?"); if the counting changes, change that paragraph in the same pull request.

## What it cannot say

Who anyone is. Whether someone came back another day. What they typed into Google (only Search Console knows). Why they
left. Anything about people who opt out. Where someone came from when an app hides it. Some people on a VPN look like
robots. Under about 100 visits a percentage means nothing, and the page says so; keep that floor when adding a finding.

## The key

Reading needs a key made from the GoatCounter token (`sha256("artchive-numbers:" + token)`), so the one token Paul
already pasted into Settings opens this too. The Worker holds only a hash of the key. A new GoatCounter token needs a
new `KEY_HASH` (sha256 of the new key) on the Worker.

## Changing it

- `node tools/numbers/test_worker.mjs` (the Worker alone, a second) and `node tools/numbers/test_page.mjs [folder]`
  (the real pages, the Worker and the Numbers page together, about a minute, with screenshots).
- After editing `numbers.js`, raise its `?v=` in `site-config.js`.
- Deploy the Worker through the Cloudflare connector: `PUT /accounts/{account}/workers/scripts/artchive-numbers`,
  multipart, `worker.js` as `application/javascript+module`, metadata with `main_module: "worker.js"`, the D1 binding
  `DB` and the text binding `KEY_HASH` (`keep_bindings` keeps both). Then fetch the script back and compare it.
- A new event: send it in `numbers.js`, name it here, show it in `office-numbers.js`.

## Turning it off

Remove the loader at the end of `site-config.js`. To take it all away as well: delete the route `openartchive.com/_n/*`,
the Worker and the database in Cloudflare (this loses the counts), the Numbers section in `office.html`, and the
paragraph on the rights page.
