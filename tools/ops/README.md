# The ops watch

Built 20 Dec 2026, after the published site was found at 1.3 GB against GitHub Pages' 1 GB and nothing had
warned. One list, three watchers, one screen.

- **The list:** `limits.json`. Every limit, quota, bill and renewal the site depends on, with the limit, the
  share at which it warns (0.8 unless said), who bills, the page the limit was read from and the date it was
  checked. Add a row here when the project starts depending on something new (a host, a plan, a key, a domain).
- **Nightly, free, no keys:** `nightly.py`, run by `.github/workflows/nightly-hosts.yml` after the host and redraw
  checks. Writes `ops.json` on the `health-log` branch (latest state plus 90 days of numbers). Measures: published
  site size, repo size, biggest file, repo still public, days since the last change (GitHub switches scheduled
  workflows off after 60 idle days), workflows on and green, last Pages deploy, CLAUDE.md length and the files it
  names, the addresses and redirects, the certificate, the Zoho mail records, the three domains' renewal dates
  (RDAP) and Zoho's renewal date. Run by hand: `python3 tools/ops/nightly.py tools/ops/limits.json /tmp/ops.json`.
- **Weekly, with keys:** `weekly.py`, run by the Claude scheduled task "Artchive ops watch" (Mondays 4:19 am
  Chicago). Measures R2 storage, whether each API key is still accepted, Buttondown subscribers and, from
  GoatCounter pageviews, an estimate of GitHub Pages and Vercel bandwidth. Writes `desk/ops.json` only when a
  state changed (so most weeks there is no commit). The numbers that are Paul's business (subscribers, visitors)
  are not written there; the office counts them live with the keys in his browser.
- **The screen:** the office Health tab (`office-ops.js`), problems first; Today's Health card says how many
  limits need a look.

The Guard separately fails a pull request that makes the published site bigger while it is over the limit
(`tools/guard/size.py`). The ops watch does not repeat that; it reports the same number nightly.

## Clearing changed work pages

Cloudflare holds everything under `/w/` for 7 days (30 Dec 2026, so the site stays under Vercel's free requests).
Whoever changes an existing `w/` page clears it once the change is live:

1. Note main's commit before the merge and after it. Wait for the GitHub Pages deploy of the merge to finish:
   `gh api 'repos/paulmartincurry/artchive/actions/runs?branch=main&per_page=5'` shows "pages build and deployment"
   completed with success for that commit.
2. Wait 5 minutes more: Vercel holds a page that long, and clearing sooner stores the old page for another 7 days.
3. `python3 tools/ops/purge.py <before> <after>` prints the changed and removed pages, 100 to a line. Send each line as
   the body of `POST /zones/55ab4195849a5d34ef81b3fb99fdc584/purge_cache` with the Cloudflare connector's `execute`.
   No connector in the run: tell Paul in one line which pages will be up to 7 days late.
4. Ask for one of the pages with `curl -s` and check that the edit is there.

New pages need nothing. Never purge everything or all of `/w/`: refilling about 29,000 pages costs that many Vercel
requests. A change to thousands of pages ages out over the 7 days, except the ones whose edit matters right away.

## The weekly task, step by step

1. Keys: copy `buttondown_key`, `goatcounter_token`, `r2_account`, `r2_key_id`, `r2_secret`, `si_key`,
   `harvard_key`, `nypl_token`, `bhl_key` from project memory (`imported/files/areas/artchive-keys.md`) to
   `~/.config/artchive/` (chmod 600). Never into the repo. `pip install -q boto3`.
2. Last night's free check: `gh api 'repos/paulmartincurry/artchive/contents/ops.json?ref=health-log' -H 'Accept: application/vnd.github.raw'`.
   If its `at` is more than two days old, the nightly Action has stopped: that is itself a finding.
3. Scheduled tasks: list this project's scheduled tasks. A finding is one that is disabled or suspended, whose
   last run failed, that has not fired when its schedule says it should have, or whose stored instructions
   contradict CLAUDE.md (an old site address, "push to main" where the Guard requires a pull request, a step or
   file that no longer exists). One-shot tasks whose date has passed and did their job are fine. Never edit or
   delete a task here; say what is wrong.
4. `python3 tools/ops/weekly.py --write --tasks "ok"` (or `--tasks "warn: <what is wrong>"`).
5. Drift the scripts can't see, five minutes at most: read the top of CLAUDE.md against `limits.json`. A new
   service, plan, key, domain or paid thing named there with no row? A row whose `checked` date is over six
   months old: look its limit up on the page in `src` and update the row and the date.
6. If `weekly.py` wrote `desk/ops.json` or you changed `limits.json`: commit, pull request, wait for Guard, merge.
7. **Stay silent unless something needs Paul.** Nothing at warn or over in either file, no task finding, no drift:
   end without a message and resolve the thread. Otherwise one short message in plain words: what is close to or
   over its limit, by how much, what it costs or breaks, and the one thing to do. Known items already told to
   him (they sit in `told.json`, by row id and state) are not repeated; add what you tell him to that file in the
   same pull request, and drop a row from it when it goes back to ok.

**Vercel's real usage** has no API on the Hobby plan (the connector's billing and observability calls answer "Pro required"). The only source is
https://vercel.com/paulmartincurry-1545s-projects/~/usage read through Paul's browser (Fast Data Transfer of 100 GB,
CDN Requests of 1M, both over the last 30 days, rolling, for every project on the team). A thread with his browser
writes what it reads into the `reading` of the two Vercel rows in `limits.json` (`at`, `used`); a reading up to 30
days old beats the visitor estimate, which undercounts badly (20 Dec 2026: estimate under 1 GB, page 33 GB). The
weekly task has no browser: when the reading is over 14 days old, or the estimate has doubled since it was taken,
say so in the message and ask Paul for a fresh look.

Never spend money, change a plan, or touch DNS from this task. Those are Paul's calls.
