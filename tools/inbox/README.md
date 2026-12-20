# The inbox watch (20 Dec 2026)

Paul's ask: "can you also monitor our inbox? ... and gmail inbox too." A daily scheduled Claude task, **"Artchive inbox
watch"** (6:41 am Chicago, a fresh thread, Gmail connector), reads the site's mail in Paul's Gmail, sorts it, drafts
replies, and says nothing unless something needs him. It never sends, deletes, archives, marks read or marks spam.

## Where the mail is

- **curator@openartchive.com** (Zoho Mail Lite) keeps every message and forwards a copy to Paul's Gmail. Confirmed
  working 19 Dec 2026 (Pinterest and Website Launches mail to curator@ arrived in Gmail). Replies to the Open Letters
  land here too, because it is Buttondown's reply-to.
- **Paul's Gmail** gets the service mail for the site directly: Search Console, Vercel (and its registrar), Cloudflare,
  Zoho's account notices, Buttondown, GoatCounter, Pinterest, GitHub.
- **curator.theartchive@gmail.com** (retired 19 Dec 2026) does **not** forward: a test sent 19 Dec never arrived. It
  is not watched. To watch it, Paul turns on forwarding in that account's Gmail settings (free; the confirmation code
  arrives in his main Gmail).
- Paul's personal mail is never read: the task only opens threads the search below finds.

## The search

```
newer_than:3d -label:open-artchive (to:curator@openartchive.com OR deliveredto:curator@openartchive.com OR openartchive OR "open artchive" OR artchive OR from:sc-noreply@google.com OR from:vercel.com OR from:cloudflare.com OR from:zoho.com OR from:zohocorp.com OR from:zohoaccounts.com OR from:buttondown.com OR from:buttondown.email OR from:goatcounter.com OR from:pinterest.com OR from:noreply@github.com OR (from:notifications@github.com subject:("run failed" OR "page build" OR security OR dependabot) -subject:"PR run failed"))
```

`-label:open-artchive` skips what an earlier run handled. A thread with a new message after it was labelled still
carries the label, so also run the same search with `label:open-artchive newer_than:1d` and read only messages newer
than the label's last run (look at dates). Nothing found by either: stop at once, silently. That is the normal day.

## Labels (in Paul's Gmail)

Every handled thread gets **Open Artchive** plus one of: **Rights**, **Readers**, **Creations**, **Services**,
**Spam**. Anything that needs Paul also gets **Open Artchive/Needs Paul**; leave that label on, Paul takes it off.
Get the label ids with `list_labels` (names are `Open Artchive/<kind>`).

## Sorting and what to do

1. **Rights** (takedown, copyright, a holder or estate, a person in a picture, "please remove", a wrong credit):
   always **Needs Paul, the same day**. Read rights.html on the site for what we promise ("it will be taken down or
   put right"). Find the work(s) on the site and say which they are (title, maker, holder, its `w/` link) and what
   our record says about its rights (auditNote). Draft a short holding reply from "we": we have it, we are looking,
   we will reply shortly. Never promise an outcome, never take a work down yourself.
2. **Readers** (a question, a correction, a thank-you, a reply to an Open Letter): draft a reply in the site's voice
   (plain, warm, "we", no exclamation marks, short; sign "The Open Artchive"). A correction of fact: check it against
   the work's record and source; if it is right, say so to Paul (a fix goes through a normal pull request, not from
   this task). Needs Paul only if it asks something only he can answer.
3. **Creations** (someone sends work they made with the site): label Creations, draft a thank-you that asks whether
   we may show it in a letter with their name. Tell Paul in one line: they are candidates for the letter's creation
   slot. The Saturday desk reads this label.
4. **Services**: decide whether it needs him. Needs Paul: anything with a deadline or "action required" (domain
   contact verification, payment failed, card expiring, renewal problem, account locked, quota or limit warnings,
   a security notice he didn't cause, a Search Console issue that is new and not explained by the move to
   openartchive.com). Say what it means in plain words, what breaks if ignored and by when, and the one thing to do.
   Not needing him: receipts, welcome mail, codes, confirmations of things he just did, tips, our own test letters.
   Search Console notices for the old www.paulmartincurry.com/artchive/ property (soft 404, page with redirect) are
   expected since the 301 to openartchive.com on 19 Dec 2026; say nothing about them.
5. **Spam** (listing services, SEO and backlink offers, "partnership" pitches, phishing): label Spam only. No draft.

Drafts: `create_draft` with `replyToMessageId`, to the sender's address copied from `get_thread`, never from a search
preview. Never `send_message`, `reply` or `forward`.

## Telling Paul

Silent unless something has Needs Paul from this run. Then one short message (Chicago time, plain words, no file
paths): rights first, then deadlines, then reader mail and creations, one line each, each with the Gmail link, and
"drafts are in your Gmail Drafts" when there are any. Then resolve the thread.
