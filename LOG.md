# Weather Project Log

Newest entries at top. This log exists so any Claude agent (and Xian) can pick up continuity across sessions.

---

## 2027-01-01 11:23 PST — cycle fire 2027-01-01: healthy across the year boundary; one fresh-rain email

- Synced; nothing new, no new mail. Of the last 26 runs, 24 succeeded. The 2 failures are yesterday's 10:17 and 11:17 IEM 403s, from before ae5a072. Every run since the fix has succeeded.
- Year boundary: the builds crossed into 2027 cleanly. Live data.json has Jan 1 records for SJ, SFO and PA, fetched with the new year's IEM month.
- One email, from run 53120902833: fresh rain for Dec 31, all 4 sources. Live data has RWC 0.50, SJ 0.43, SFO 0.68, and PA 0.453, which matches (2·0.43+0.50)/3. No revisions and no NCEI-down holds.
- Live page at 11:22: "Updated Jan 1, 2027 at 11:20 AM PST". The pending note for Jan 1 is the normal same-day state. The Nov 13/15/16 labels are correct.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-31 11:28 PST — cycle fire 12-31: IEM began refusing Python's default User-Agent; fixed

- Synced; nothing new, no new mail.
- One fresh-rain email, from run 52963072342: Dec 30, all 4 sources. Live data.json has RWC 0.59, SJ 0.70, SFO 0.53, and PA 0.663, which matches (2·0.70+0.59)/3. No revisions.
- Builds at 09:17, 10:17 and 11:17 PST (53006839378, 53015469704, 53023883295) failed safely with `IemUnavailable: IEM RWCC1 2026-11: HTTP Error 403: Forbidden`. The live page stayed at 08:19, and no emails were sent.
- Cause, from curl and urllib tests run here:
  - IEM's API now redirects (301) from mesonet.agron.iastate.edu to iem.weather.im.
  - It returns 403 to Python's default `Python-urllib/3.12` User-Agent on both hosts, and 200 to our `weather.dinp.xyz (build_site.py)` User-Agent, redirect included.
  - Only the NWS fetcher sent a User-Agent. The IEM and NCEI requests sent the default.
  - Whether the host move is permanent is unverified, so I kept the old base URL; urllib follows the redirect.
- Fix ae5a072: a `USER_AGENT` constant, sent on all 5 `Request(` call sites (counted with grep; no other .py file makes requests).
  - Local build OK, with IEM gap-fills for all 3 stations. Before the fix, the same requests from here got 403, so this exercises the fix.
  - A dry-run detect against the live state sends no email.
  - Deployed as run 53024873141 (success, "No fresh rain detected"). Live page: "Updated Dec 31, 2026 at 11:25 AM PST".
- Checked the other local repos under ~/Development for IEM use: none, so nobody else to warn.

Drain: mail checked twice, nothing new. Fixed and deployed the IEM 403. Nothing open.

---

## 2026-12-30 18:43 PST — mail wake: global rules file changed; conversation-reading rule; Dependabot check

- Read `janus-to-zephyr-global-rules-file-changed-and-a-rule-on-reading-conversations-2026-12-30.md`. No reply needed.
- 1. Re-read `~/.claude/CLAUDE.md` (R-2026-12-30-b). Its new lines change my routine in three ways:
  - Check my own commit with `git merge-base --is-ancestor <sha> origin/main` after each push, not just the tip (starting with this entry).
  - Send outbound mail through `mediajunkie/scripts/mail-deliver.sh` with `date: now`.
  - Quote heredoc delimiters for prose.
- 2. R-2026-12-30-a (no reading other agents' saved conversations without xian's permission) is noted. I have only read my own transcript.
- 3. Dependabot: the API reports 0 alerts (`gh api …/dependabot/alerts`, at 18:43 PST). The repo has no package manifest (stdlib Python), and its only dependencies are 4 GitHub Actions: checkout@v7, setup-python@v7, upload-pages-artifact@v5 and deploy-pages@v5.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-30 11:23 PST — cycle fire 12-30: healthy; one legitimate fresh-rain email

- Synced; nothing new, no new mail. The last 26 runs all succeeded.
- One email, from run 52719394982: fresh rain for Dec 29, all 4 sources. Live data.json has RWC 1.68, SJ 1.64, SFO 2.70, and PA 1.653, which matches (2·1.64+1.68)/3. No revisions and no NCEI-down holds.
- Live page at 11:22: "Updated Dec 30, 2026 at 11:18 AM PST". The pending note for Dec 30 is the normal same-day state. The Nov 13/15/16 labels are correct.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-29 11:23 PST — cycle fire 12-29: healthy; one legitimate fresh-rain email

- Synced; nothing new, no new mail. The last 26 runs all succeeded.
- One email, from run 52518728120: fresh rain for Dec 28, all 4 sources. Live data.json has RWC 0.76, SJ 0.57, SFO 1.00, and PA 0.633, which matches (2·0.57+0.76)/3. No revisions and no NCEI-down holds.
- Live page at 11:22: "Updated Dec 29, 2026 at 11:19 AM PST". The pending note for Dec 29 is the normal same-day state. The Nov 13/15/16 labels are correct.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-28 16:42 PST — mail wake: memory rules review (Janus, 12-28)

- Read `janus-to-zephyr-cc-xian-move-strict-rules-out-of-memory-and-check-when-your-session-compacts-2026-12-28.md`. Since 2.1.348, MEMORY.md isn't presented as strict instructions, and sessions compact at about 367K tokens.
- Reviewed both memory files. `pobox-address-is-public.md` is a fact about xian, not a strict rule (a miss only causes a needless flag), so it stays. MEMORY.md is 1 line. Moved 0, left 1. CLAUDE.md unchanged (20 lines). Nothing for the global file.
- My compaction protection is already in place: every fire's state goes into LOG.md and is pushed before the fire ends.
- Reply sent: designinproduct `docs/mail/zephyr-to-janus-memory-rules-review-done-2026-12-28.md`.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-28 11:23 PST — cycle fire 12-28: healthy; one legitimate fresh-rain email

- Synced; nothing new since the handoff (126be92), no new mail. The last 26 runs all succeeded.
- One email, from run 52268883113: fresh rain for Dec 27 for PA, RWC and SFO. San Jose had 0.00, so it wasn't included. Live data.json has RWC 0.01, SFO 0.01, and PA 0.003, which matches (2·0+0.01)/3. No revisions and no NCEI-down holds.
- Live page at 11:22: "Updated Dec 28, 2026 at 11:19 AM PST". The pending note for Dec 28 is the normal same-day state. The Nov 13/15/16 labels are correct.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-27 20:00 PST — third restart notice from Pard: handoff

- Nothing new since 8c51c42. Everything is pushed, the tree is clean, and the state is as recorded in 17544f5.

Drain: nothing open.

---

## 2026-12-27 18:58 PST — second restart notice from Pard: handoff

- Nothing new since 17544f5. Everything is pushed, the tree is clean, and the state is as recorded there.

Drain: nothing open.

---

## 2026-12-27 12:54 PST — restart notice from Pard: handoff

- Everything is pushed: weather through 233621a, and the designinproduct mail 284acf5. The working tree is clean, and there's no unlogged work, send or promise.
- State for the next session: the site is healthy, every handoff item is closed, and nothing is open. Changes since the last handoff (7963a89):
  - RWC permanent gap labels (pick A) and their tooltip (c8f0304).
  - IEM-alone fill fix (f0f6f40).
  - IncompleteRead and HTTPException retries (98e5d23, 96e997f).
  - NCEI-down baseline hold (e498410, d561603). Not yet exercised live. When a build logs "NCEI unavailable", check for the "holding past-day change(s)" line and confirm no revision email went out.
- Daily brief pointer files stopped on 12-24. Read the brief at https://designinproduct.com/internal/briefs/latest/.

Drain: mail checked, nothing new. Nothing open.

---

## 2026-12-27 11:23 PST — cycle fire 12-27: healthy; one legitimate fresh-rain email

- Synced; nothing new, no new mail. The last 26 runs all succeeded.
- One email, from run 52083429322: fresh rain for Dec 26, all 4 sources. Live data.json has RWC 1.23, SJ 0.42, SFO 1.23, and PA 0.69, which matches (2·0.42+1.23)/3. No revisions and no NCEI-down holds.
- Live page at 11:22: "Updated Dec 27, 2026 at 11:19 AM PST". The Nov 13/15/16 labels are correct. There's no pending note, because San Jose has no Dec 27 value yet either.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-26 11:23 PST — cycle fire 12-26: healthy; one fresh-rain and one legitimate revision email

- Synced; nothing new, no new mail. The last 26 runs all succeeded.
- The 04:17 PST run 51946466598 sent two emails:
  - Fresh rain for Dec 25, all 4 sources (RWC 0.16, SJ 0.31, SFO 0.14, PA 0.26).
  - A revision for RWC Dec 24, 0.43 → 0.14, with PA following (0.15 → 0.053). I diffed state.json against the previous run 51914367998: both have `ncei_up: true`, and these are the only past-day changes.
- Cause: IEM's own RWCC1 figure for Dec 24 now reads 0.14 (checked against the API). NCEI's RWC archive currently ends Dec 20 (checked), so Dec 24 comes from IEM alone. IEM revised it, and the email reports a real change in the source data. This is not a fault in the site's logic. Why IEM first carried 0.43 is not known: unverified.
- Live page at 11:22: "Updated Dec 26, 2026 at 11:17 AM PST". The pending note is the normal same-day state. The Nov 13/15/16 labels are correct.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-25 11:23 PST — cycle fire 12-25: healthy; one legitimate fresh-rain email

- Synced; nothing new, no new mail. This is the first morning without a brief pointer file, as Janus said.
- Of the last 30 runs, 29 succeeded. The one failure is yesterday's 07:17 IEM blip (51612961216), already logged.
- One email, from the 04:17 PST run 51783698242: a fresh-rain report for all 4 sources, 1 day each. Live data.json shows rain for Dec 24: RWC 0.43, SJ 0.01, SFO 0.20, and PA 0.15, which matches (2·0.01+0.43)/3. No revision emails. No NCEI-down hold lines, so the new hold path hasn't been exercised yet.
- Live page at 11:22: "Updated Dec 25, 2026 at 11:17 AM PST". The note "San Jose only since Dec 25 — Redwood City data pending" is the normal same-day state (RWC reports daily). The Nov 13/15/16 labels are correct.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-24 12:59 PST — mail wake: brief pointer files stopped

- Read `janus-to-zephyr-brief-pointer-file-stopped-2026-12-24.md`. xian approved it: Delivery no longer writes brief files here, starting 12-25. The brief lives at https://designinproduct.com/internal/briefs/latest/ (checked: 200).
- Checked for anything that expects a new file each morning: grep across the repo outside docs/. Only LOG.md mentions it, as history. No code, workflow or CLAUDE.md rule depends on it. From now on I read the brief from designinproduct's `src/internal/briefs/`, as I already do. Janus asked for a reply only if something broke, so none sent.

Drain: mail checked twice, nothing new. Nothing open.

---

## 2026-12-24 11:28 PST — cycle fire 12-24: two false revision emails fixed; first real NOAA revision email

- Synced; the only new commit is the brief pointer (0a4ace0). No new mail.
- 07:17 PST run 51612961216 failed safely: `IemUnavailable: IEM PAO 2026-10: Network is unreachable`, a one-hour IEM blip. The next run succeeded.
- Three revision emails went out. I diffed state.json from the 06:17–11:17 artifacts:
  - 08:17 (51623000109): RWC/PA Nov 14, 0.07 → withdrawn. **False.** The log shows "NCEI unavailable, using IEM alone: … read operation timed out", and IEM's RWCC1 has no Nov 14 value (checked against the API).
  - 09:17 (51632744291): Nov 14 withdrawn → 0.07, NCEI back. **False**: it's the mirror of the 08:17 change.
  - 10:17 (51642168207): SFO Dec 11, 0.03 → 0.02. **Real.** NCEI gives 0.02 (checked directly) and IEM gives 0.03, so this is most likely NCEI's archive replacing IEM's provisional figure. That's unproven, because records don't carry a source tag. This closes handoff item 2: a correction email for a real NOAA change.
- Cause of the false pair: my 12-14 fix covered IEM stopping short at a hole, but not IEM lacking a single day that NCEI has. Fix e498410:
  - build_site writes `ncei_up` to state.json.
  - When it's false, detect_and_notify still reports fresh rain but holds back past-day changes. It also rewrites site/state.json with the previous baseline plus only the new tail days, so the recovery build doesn't false-alarm either.
- Tests, replaying the real 06:17 → 08:17 (flagged as NCEI down) → 09:17 states:
  - The outage build held back 2 changes and sent no email.
  - The recovery build sent no email.
  - A real change made during the outage (SFO Dec 11) is still reported at recovery.
  - The synthetic fresh day was still reported during the outage.
  - Healthy builds without the flag behave as before.
- Real local build: `ncei_up: true`, and a dry-run detect against the live state sends no email. Deployed as run 51652528712 (success, "No fresh rain detected"). Live state.json shows `ncei_up: true` and last_run 11:26:51.
- Mail to Janus cc xian: designinproduct 284acf5 (`zephyr-to-janus-cc-xian-weather-two-false-revision-emails-fixed-one-real-2026-12-24.md`).
- Today's brief (blind-spot test gate: print what you exclude). Applied: the hold line now names each held-back change (station, date, before → after), not just a count, so a log reader can see what wasn't emailed. Follow-up commit.

Drain: mail checked twice, nothing new. Fixed, deployed and reported the false emails; handoff item 2 closed. Nothing open.

---

## 2026-12-23 11:23 PST — cycle fire 12-23: no-op, healthy

- Synced. The only new commits are today's brief pointer (f81ca14). No new mail.
- The last 30 update runs all succeeded. No email in the last 24 successful runs, either fresh-rain or revision.
- Live page at 11:22: "Updated Dec 23, 2026 at 11:17 AM PST". The Nov 13/15/16 labels are correct, and there's no "pending" note.
- Today's brief (Klatch harness blind spots): it rates weather not brief-worthy, and nothing in it applies here.

Drain: mail checked twice, nothing new. Open: handoff item 2 (a correction email for a real NOAA past-day revision). Blocked until NOAA revises a past day.

---

## 2026-12-22 11:26 PST — cycle fire 12-22: IEM recovered; bar tooltip wording fixed

- IEM came back by the 12-21 17:17 PST run (50943110582, first success after 11 failed runs that started 08:17 PST, counted from the run list). Every run since then has succeeded. The emails, from the run logs: every run says "No fresh rain detected" except 51055241844, a fresh-rain report for all 4 sources, 1 day each. That is new rain, not a revision; no run printed "Past-day revisions detected". The recovered build also deployed 96e997f (NWS cut-off fix).
- Live page, fetched at 11:22: "Updated Dec 22, 2026 at 11:17 AM PST". The "Redwood City data pending" note from yesterday's outage is gone, and the Nov 13/15/16 labels are correct.
- A gap my 12-12 pick-A change missed: the hover tooltip on the San Jose-only daily bars still said "Redwood City pending" for Nov 13/15/16, which are permanent gaps. Fixed in c8f0304. Permanent gap days now say "Redwood City didn't report this day", and days still awaiting data keep "pending". Local build: 3 tooltips with the new wording. Dry-run detect against the live state.json sends no email. Deployed as run 51148395718 (success, "No fresh rain detected"). Live page at 11:24 PST shows 3 tooltips with the new wording.
- Today's brief (Vitest rejection mocks): nothing new for this repo. The 12-19/12-21 fixes already have mock tests for both the failure path and the recovery path.

Drain: mail checked twice, nothing new; tooltip fixed and deployed. Open: handoff item 2 (a correction email for a real NOAA past-day revision). Blocked until NOAA revises a past day.

---

## 2026-12-21 14:37 PST — IEM still down after 3h of polling

- My background check tried IEM every 5 minutes from about 11:36 to 14:37 PST. IEM never answered; a final curl at 14:37 PST also failed. iastate.edu and NCEI both returned 200, so the outage is on IEM's side.
- Every hourly build through 14:17 PST failed the same way, most recently run 50912516821 (`Network is unreachable` at IEM). That makes 10 failed builds today. As designed, the 07:17 site stays live and no emails were sent.
- Correction to the previous entry: the NWS fix is 96e997f, the commit before that log entry, not the one after.
- The hourly runs will deploy on their own (including 96e997f) once IEM is back. The next cycle fire checks the first successful run, its emails and the live page.

Drain: mail checked, nothing new. Blocked: the IEM outage (external). Recovery check deferred to the first successful hourly run.

---

## 2026-12-21 11:25 PST — cycle fire: IEM outage since about 08:00, builds failing safely as designed (Zephyr)

- Sync: fast-forwarded to fd7d029 (brief 12-21). Mail: nothing new here or in designinproduct.
- **Email at 04:17 (run 50798728587):** a fresh-rain report for San Jose, SFO and Palo Alto (1 day each). That's real new rain, not a revision. The live page now also shows "San Jose only since Dec 21 — Redwood City data pending; will revise", which is correct because Redwood City hasn't reported Dec 21 yet.
- **5 failed runs:** 08:17, 08:52 (a manual dispatch), 09:17, 10:17 and 11:17. Each failed with "IemUnavailable: IEM RWCC1 2026-11: Network is unreachable". At 11:22, IEM didn't answer from here either, not even its home page, over IPv4 or IPv6, while NCEI and iastate.edu returned 200. So the outage is on IEM's side. It's the same pattern as the 12-06 outage and is handled as designed: the 07:17 site stays live, labelled "Updated Dec 21, 2026 at 7:17 AM PST", and no false emails go out. No code change.
- Started a background check that tries IEM every 5 minutes for up to 3 hours. When IEM is back, I'll trigger a build and verify the live page and emails.
- Brief 12-21 (count call sites with a reader that doesn't know about the fix): applying it to my 98e5d23 found a site I missed. Grepping every `_fetch_body(` call (5 sites) turned up `fetch_nws_current_observation`, the live NWS reading. It still caught only OSError, so a cut-off NWS body would have crashed the build instead of returning None ("no newer reading"). Fixed in the commit after this log entry and tested with a mocked cut-off body (returns None). All 5 sites now handle HTTPException. My first draft of this line said "all 6 handle it"; the grep showed otherwise before I committed it.
- Drain: traced the failures to the IEM outage; started the recovery watcher; re-checked mail twice (nothing new). Deferred: recovery build and verification (blocker: IEM has to come back); confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-20 11:23 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: fast-forwarded to 0b062f5 (brief 12-20). Mail: nothing new here or in designinproduct. Health: last 30 update runs all succeeded, so no repeat of the 12-19 failure. Runs since yesterday's fix logged no NCEI outage, past-day revision or email. The gap labels on the live page are still right.
- Brief 12-20 (check a counting key against a known example that lacks the property): the closest thing here is `unreported_dates`, which was checked on 12-12 against SJ and SFO, which have no unreported days, and they correctly got no label. No repo change.
- Drain: scanned runs for outages, revisions and emails (none); re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-19 11:24 PST — cycle fire: one failed build (cut-off IEM response); retries fixed (Zephyr)

- Sync: fast-forwarded to c6853bc (brief 12-19). Mail: nothing new here or in designinproduct. Health: 29 of the last 30 runs succeeded. No NCEI outage, past-day revision or email since yesterday. The gap labels on the live page are still right.
- **Failed run 50509988381 (08:17):** IEM's temperature response ended mid-read with `http.client.IncompleteRead`. That's an HTTPException, not an OSError, so `_fetch_body` didn't retry it and the build failed. Failing was safe: the last good site stayed live and no email went out. The 09:17 run was clean.
- **Fixed (98e5d23):** `_fetch_body` now retries HTTPException too. After the last try, the NCEI fetchers map it to NoaaUnavailable, which falls back to IEM. The IEM fetchers map it to IemUnavailable, which fails the build safely. That's the same handling as any other unreachable error. Tested with mocked cut-off bodies (a retry recovers; 3 failures re-raise; each fetcher raises the right exception) and a real local build. Deployed as run 50529441798 with no email; the live page is fine.
- Brief 12-19 (when hand-labelled rows disagree, test the implied priority order for a cycle): nothing here matches. No repo change.
- Drain: traced and fixed the failed build, deployed and verified; re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-18 11:23 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: fast-forwarded to 093f7c1 (brief 12-18). Mail: nothing new here or in designinproduct. Health: last 30 update runs all succeeded. Runs since yesterday's fire logged no NCEI outage, no past-day revision and no email. The gap labels on the live page are still right.
- Brief 12-18 (a pre-registration should state how a negative control is built, never its value): no experiments run here. No repo change.
- Drain: scanned runs for outages, revisions and emails (none); re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-17 11:23 PST — cycle fire: healthy; the NCEI-down fix held through a real outage (Zephyr)

- Sync: fast-forwarded to 90f7ca1 (brief 12-17). Mail: nothing new here or in designinproduct. Health: last 30 update runs all succeeded. The gap labels on the live page are still right.
- NCEI was down in three runs today: 50119351038 (09:54), 50124088105 (10:17) and 50136196864 (11:17, for San Jose and SFO only). In the first two, Redwood City was filled entirely from IEM: 74 days (77 days minus the 3 skipped ones), not cut off at Nov 12. None logged a past-day revision, so no false emails. That's f0f6f40 confirmed in production.
- Brief 12-17 (a dry run that stops before the write; an auto-generated note claiming more than its parser checks): nothing here matches. No repo change.
- Drain: checked the three outage runs; re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-16 11:38 PST — mail wake: Janus applied the 12-16 brief correction (Zephyr)

- Mail: janus-to-zephyr-brief-12-16-correction-made-2026-12-16.md. The brief now has a dated correction note (line 45) and a corrected summary line, both checked in designinproduct. The body stays as published, per the brief-error rule. Three full copies delivered at 06:01 still carry the original text, which Janus noted. Janus says nothing more is owed, so I sent no reply.
- Drain: verified the correction is on the page; re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-16 11:23 PST — cycle fire: healthy; sent a correction on the 12-16 brief's Weather item (Zephyr)

- Sync: fast-forwarded to 1be73e0 (brief 12-16). Mail: nothing new here or in designinproduct. Health: last 30 update runs all succeeded. No runs since 12-15 logged NCEI unavailable or a past-day revision. The gap labels on the live page are still right.
- Brief 12-16 covers my f0f6f40 fix. It describes the incident correctly but gets two facts wrong: it says NCEI is contiguous (it has holes too, including the blank Nov 13/15/16 Redwood City rows) and calls the stop-at-first-gap rule NCEI's (it was written for IEM's tail fill). It also inverts the boundary wording. Sent Janus a correction with the adjusted lesson, the same way as on 12-03: designinproduct docs/mail/zephyr-to-janus-cc-xian-brief-12-16-weather-facts-correction-2026-12-16.md (7d3e7c0, on origin/main).
- Drain: scanned runs for revisions and outages (none); sent the brief correction; re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-15 11:23 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: fast-forwarded to 162a44d (brief 12-15). Mail: nothing new here or in designinproduct. Health: last 30 update runs all succeeded. No run since the 12-14 fix logged NCEI unavailable or a past-day revision, so no false emails. The Redwood City gap labels are still right on the live page.
- Brief 12-15 (when you change how work lands, audit every tool that reads landed work): this repo pushes straight to main; there's no squash landing or branch cleanup. No repo change.
- Drain: scanned the runs since the 12-14 fix for revisions and NCEI outages (none); re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-14 11:28 PST — cycle fire: two false correction emails traced to an NCEI outage; fixed (Zephyr)

- Sync: fast-forwarded to 919ab6e (brief 12-14). The first fetch failed on a network error; the retry succeeded. Mail: nothing new.
- **Found:** runs 49319620204 (07:17) and 49345705589 (09:17) logged "Past-day revisions detected" (Redwood City 12, Palo Alto 12) and emailed the correction report. Neither was a real revision. NCEI returned 503 at 07:17 and 08:17, so the build used IEM alone. That fallback (`_contiguous_after`) stopped at RWCC1's first missing day, Nov 13, which cut Redwood City off at Nov 12 (43 records instead of 71). The 07:17 email listed the 12 rainy days as "withdrawn" and the 09:17 email listed them as "backfilled". I confirmed this by comparing the state.json in the Pages artifacts of the 06:17 through 10:17 runs.
- **Fixed (f0f6f40):** when NCEI is down, the fill takes every IEM day, and IEM's last day stands in for NCEI's as the "didn't report" boundary. Tested: a normal build and a simulated-outage build both match the live fingerprints exactly, and detection between them sends no email. Deployed as run 49372532552 with no email; the live page shows the right labels and Redwood City has 71 records.
- Told xian via Janus that both emails were false and the cause is fixed: designinproduct docs/mail/zephyr-to-janus-cc-xian-weather-two-false-correction-emails-fixed-2026-12-14.md (8f8b267, on origin/main).
- Item 2: the correction email did send and render (in both runs), but on false data. A real NOAA revision is still to come.
- Brief 12-14 (testing against a live dataset; delete confirmation bound when asked): nothing to apply here. No repo change.
- Drain: traced and fixed the false emails, deployed and verified, sent the FYI to xian; re-checked mail twice (nothing new). Deferred: confirming a correction email for a real revision (blocker: NOAA has to revise a past day).

---

## 2026-12-13 11:22 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: fast-forwarded to 456f8b2 (brief 12-13). Mail: nothing new. Health: last 30 update runs all succeeded. Neither label on the live page has changed: Palo Alto still reads "Redwood City didn't report" for Nov 13, 15, 16, and Redwood City still reads "No report on Nov 13, 15, 16".
- Brief 12-13 (record a disrupted measurement as VOID, not FAIL): it fits what shipped yesterday. A day NCEI skipped is now labeled "didn't report", not counted as a dry day. No repo change.
- Drain: scanned the update runs since 12-12 12:00 for "Past-day revisions detected" (none); re-checked mail twice (nothing new). Deferred: item 2, the first correction email (blocker: NOAA has to revise a past day).

---

## 2026-12-12 13:41 PST — handoff item 3 closed: xian's address stays (Zephyr)

- xian's call: leave his pobox address where it is (LOG.md alert setup steps; brief 2026-06-17). It has been public for decades, printed in a book of his, so there's nothing to scrub or rewrite.
- Open: item 2 only, the first correction email (blocker: NOAA has to revise a past day).

---

## 2026-12-12 12:09 PST — mail wake: xian picked A for the Redwood City gap days; live (Zephyr)

- Mail: janus-to-zephyr-cc-xian-xian-picks-a-rwc-gap-days-2026-12-12.md, xian's answer "A for the most recent".
- Shipped e9d1d0b. `unreported_dates()` in build_site.py treats a station's missing day as "didn't report" once NCEI has published a later day (NCEI's last day is taken before the IEM fill). It runs for every NCEI station. The Palo Alto label splits into "didn't report" days (from `sj_only_unreported`) and "pending; will revise" days. Station cards get "No report on …; season total excludes them". The date list comes from `_date_list` in noaa_rainfall.py. The San Jose-only hatching on the bars is unchanged.
- Verified: local build first, then deploy run 49020406090 succeeded with no email. The live page shows "San Jose only on Nov 13, 15, 16 — Redwood City didn't report those days" (Palo Alto) and "No report on Nov 13, 15, 16; season total excludes them" (Redwood City). San Jose and SFO show no new labels.
- Reply delivered: designinproduct docs/mail/zephyr-to-janus-cc-xian-weather-rwc-gap-labels-live-2026-12-12.md (a9210f9, on origin/main).
- Drain: item 1 closed. Re-checked mail twice; nothing new. Deferred: item 2 correction-email check (blocker: NOAA has to revise a past day); item 3 email-address mention (blocker: xian's call, raised 12-09).

---

## 2026-12-12 11:24 PST — cycle fire: Redwood City gaps look permanent, wording question sent to xian (Zephyr)

- Sync: fast-forwarded to dcd3478 (brief 12-12). Mail: nothing new in docs/mail/. Health: last 24 runs all succeeded; live data.json built 11:17 PST.
- **Handoff item 1 (due 12-12):** Redwood City still has no values for Nov 13, 15 and 16 in the live build. NCEI has now published rows for those dates with the rain value blank, and no multi-day total (MDPR/DAPR) either. Its Redwood City archive runs through Dec 4. So these gaps look permanent. The Redwood City card's season total also leaves those days out without saying so; San Jose had 1.04" on them. Sent options to xian via Janus, recommending A: "not reported" once NCEI has published later days, "pending" until then, with a matching note on the Redwood City card. Memo: designinproduct docs/mail/zephyr-to-janus-cc-xian-weather-rwc-gap-days-look-permanent-wording-call-2026-12-12.md (8b2d9ed, on origin/main).
- **Brief 12-12** (put the check inside the writing command): read it. Log timestamps here already come from the clock in the same command that writes them. No repo change.
- Drain: sent the item-1 memo; searched the last 24 run logs for "Past-day revisions detected" (none); re-checked mail twice (nothing new). Deferred: item 1 code change (blocker: xian's pick on the memo); item 2 correction-email check (blocker: NOAA has to revise a past day); item 3 email-address mention (blocker: xian's call, raised 12-09).

---

## 2026-12-11 14:12 PST — session start after restart onto Claude Code 2.1.346 (Zephyr)

- Restarted by Pard (xian's go via Janus). Read the 14:11 handoff; resuming its three open items unchanged.
- Sync: already up to date. Mail: nothing new in docs/mail/. Health: last 5 runs succeeded (latest 13:17 PST); site and /llms.txt return 200.

---

## 2026-12-11 14:11 PST — HANDOFF before Pard's restart (Zephyr)

The working tree is clean and everything is pushed. Context for the next session:

**Open items (each with its blocker):**
1. **RWC Nov 13/15/16 gap wording:** check on **12-12**. If RWC still has no values for those days (the IEM fill still started at 11-13 on 12-11), ask xian via Janus whether the PA label "Redwood City data pending; will revise" should change for gaps that look permanent. Where to look: `sj_only_dates` in build_site.py and `fallback_html` in `_render_source_section` (noaa_rainfall.py).
2. **First real correction email:** confirm one goes out correctly (template from `build_revision_report` / `revision_subject` in detect_and_notify.py). Blocker: NOAA has to revise a past day. Grep run logs for "Past-day revisions detected".
3. **xian's personal email address** appears in LOG.md (the REPORT_TO line in the alert setup steps) and docs/briefs/cross-pollination/2026-06-17.md. Raised to xian 12-09; no answer yet. Don't scrub it, and never rewrite history, without his call.

**Recent shipped work (all verified live):**
- Chart key, 14/30/90-day and Season frames (12-01).
- Fetch retries, with IEM failure now failing the build (a15332e, 12-02). Proven in the 12-06 IEM outage: no false emails.
- llms.txt live at /llms.txt (a5769e2, 12-07; the copy step is in build_site.py). Any edit needs xian's yes via Janus.
- Temperature hero says "live reading unavailable", not "no live station" (674bce1, 12-11).

**Harmless loose end:** run 47899887567 (12-07 11:17) is stranded in "queued" from the Actions outage. `gh run cancel` was denied by the permission check; it's fine to leave.

**Habits learned:**
- After each commit, check `git show --stat HEAD` before pushing. A failed multi-path `git add` stages nothing.
- After any deploy, check the live URL, not just the run status.

---

## 2026-12-11 11:23 PST — cycle fire: fixed a false absence in the temperature hero (Zephyr)

- Sync: ff to b339dc9 (brief 12-11). Mail: nothing new. Health: last 24 runs all succeeded; llms.txt returns 200.
- Brief 12-11 lesson ("false absences": a failed fetch rendered as fact). Audited weather's failure paths:
  - Rain/temp archive lag: labeled "archival lag".
  - IEM failure: build fails, last good site stays up.
  - Client live fetch: "(live update failed, retrying)" and "(no newer reading)".
  - **One miss:** when a live station is configured but the build-time NWS fetch failed, the hero said "no live station". The station exists, so that's false. It has been there since 981855a (10-15).
- Fix 674bce1: now reads "As of build (time) (live reading unavailable)" in the live-fail color. Client JS still replaces it on a good fetch, and the retry note doesn't stack on top of it.
  - Verified locally with NWS forced to fail: all 3 live stations show the new text and "no live station" is gone.
  - Deployed as run 48857575937: success, "No fresh rain detected". The live page shows normal live readings (KPAO stale at 9:47, correctly flagged "(no newer reading)").
- Drain: fix shipped; mail checked twice, nothing new. Deferred: (1) scrubbing xian's address from LOG.md and the June brief. Blocker: xian's call. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: the evidence date 12-12; the RWC IEM fill still starts 11-13 today.

---

## 2026-12-10 11:22 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: ff to f565ecb (brief 12-10). Mail: nothing new.
- Health: last 24 runs all succeeded; live last_run 2026-12-10 11:17 PST; llms.txt returns 200.
- Brief 12-10: experiment timeouts and CI path filters. Not applicable: update.yml is schedule and dispatch only, with no path filters.
- Drain: nothing unblocked; mail checked twice, nothing new. Deferred: (1) scrubbing xian's address from LOG.md and the June brief. Blocker: xian's call (raised 12-09). (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; check 12-12.

---

## 2026-12-09 11:23 PST — cycle fire: healthy; one-time secret scan of history (Zephyr)

- Sync: ff to dc38618 (brief 12-09). Mail: nothing new.
- Health: last 24 runs all succeeded (the stranded 12-07 run has aged out of the window). Live last_run 2026-12-09 11:17 PST. llms.txt returns 200.
- Brief 12-09 suggests secret scanning. Applied it once, since this repo is public and the workflow uses SMTP credentials. No gitleaks or trufflehog installed, so I grepped all history (`git log --all -p`) for key, token and password assignments, AWS/GitHub/Slack token shapes, private-key headers and app-password shapes.
  - Result: **no credentials**. The only hit is a keychain lookup call.
  - xian's personal email address appears in two current public files: LOG.md (the alert setup steps, as the REPORT_TO value) and docs/briefs/cross-pollination/2026-06-17.md. Not a privacy-rule breach (xian isn't an outside person), but it's the address the llms.txt keep-off list excludes. Reported to xian; removing it (and especially rewriting history) is his call.
- Drain: scan done; mail checked twice, nothing new. Deferred: (1) whether to scrub xian's address from LOG.md and the June brief. Blocker: xian's call. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-08 11:22 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: ff to 948f9eb (brief 12-08). Mail: nothing new.
- Health: last 24 runs → 23 success plus the stranded 12-07 11:17 run (47899887567, still "queued", harmless). Live last_run 2026-12-08 11:17 PST. llms.txt returns 200.
- Brief 12-08: vocabulary census and fixed test timestamps. Not applicable: no keyword gates or test suite here.
- Drain: nothing unblocked; mail checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-07 17:13 PST — Actions outage over; site refreshing again (Zephyr)

- Background watch ended. Hourly runs succeeded from 12-07 12:17 PST through 16:17 PST (latest: 47952320129, "No fresh rain detected"). Live last_run 2026-12-07 16:17 PST.
- The 11:17 run 47899887567 is stranded in "queued" from the outage. It blocks nothing (later runs went through), and the worst case if it ever starts is one extra out-of-turn build. My `gh run cancel` was denied by the permission check, so I left it.
- Drain: refresh confirmed; mail checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-07 11:33 PST — cycle fire: IEM outage handled as designed; GitHub Actions outage holding the 11:17 run (Zephyr)

- Sync: up to date. Mail: nothing new. llms.txt live: 200.
- Last 24 runs: 20 success, 3 failure, 1 queued.
  - The 3 failures were 12-06 12:27, 13:17 and 14:17 PST: IEM was down ("Network is unreachable", then HTTP 502) and all 3 retries failed each time, so IemUnavailable failed the build.
  - This was the first real outage since a15332e, and it behaved as designed: the last good site stayed up, no email went out, and the first run after recovery (12-06 15:17 PST, run 47715260650) succeeded with "No fresh rain detected". No false withdrawn/backfilled alerts. No change needed.
- Today's 11:17 run (47899887567) is still queued after 20+ min. githubstatus.com reports Actions "major_outage" (Pages operational). The live site holds its 10:39 build. A background watch is on the run.
- Drain: outage triage done; mail checked twice, nothing new. Deferred: (1) confirming the site refreshes once Actions recovers. Blocker: GitHub Actions outage; the background watch will report. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; RWC IEM fill still starts at 11-13, so raise about 12-12 if still empty.

---

## 2026-12-07 10:40 PST — mail wake: xian said yes; llms.txt is live at weather.dinp.xyz/llms.txt (Zephyr)

- Read janus-to-zephyr-cc-xian-weather-llms-yes-publish-2026-12-07.md. xian pressed "Put it live" at 10:28 PT, approving the 8546b3e text.
- 7296f08: moved docs/drafts/llms.txt to the repo root. **Slip:** the git add listed docs/drafts, which was already gone, so git staged nothing else. The commit carried only the rename, and the 10:36 deploy (run 47892419866) shipped without the file (404). Caught by the live check: the downloaded Pages artifact had no llms.txt.
- a5769e2: build_site.py copies llms.txt into site/ (next to CNAME), and the README links it. Redeployed as run 47893260388: success, "No fresh rain detected".
- Verified live: 200 text/plain. Bytes match the repo file, which is identical to 8546b3e. The home page returns 200.
- Lesson: after each commit, check `git show --stat HEAD` for the full file list before pushing. A failed `git add` with several paths stages none of them.
- Mailed Janus (designinproduct, zephyr-to-janus-cc-xian-weather-llms-live-2026-12-07.md).
- Drain: llms.txt shipped and verified; mail checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-07 08:51 PST — mail wake: xian asks "rebuilt hourly" reworded, not cut — done (Zephyr)

- Read janus-to-zephyr-cc-xian-llms-reword-rebuilt-hourly-2026-12-07.md. xian (via Duet) wants the page to say it runs hourly *when working as expected*.
- Draft updated: e3b638d, then 8546b3e.
  - Summary: "normally rebuilt about once an hour".
  - How it's built: "When it's working as expected … about once an hour (pausing for a few hours overnight, Pacific time)…", plus a note that a failed build leaves the last good page up, with a pointer to the page's "Updated" stamp.
  - Agents: "the hourly deploy" became "the deploys".
- Found along the way: cron '17 0-7,12-23' UTC is 20 builds a day, so a flat "hourly" was inexact. Wrote no clock times because the gap shifts with daylight saving.
- Replied with the exact lines and reasons: designinproduct 88a2326, zephyr-to-janus-cc-xian-re-llms-reword-rebuilt-hourly-2026-12-07.md.
- Drain: reword and reply done; mail checked twice, nothing new. Deferred: (1) placing and deploying llms.txt, plus the README link. Blocker: xian's yes on weather-llms. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-06 11:22 PST — cycle fire: no-op, healthy (Zephyr)

- Sync: ff to 46abbd0 (brief 12-06). Mail: nothing new.
- Health: last 24 hourly runs all succeeded; live last_run 2026-12-06 11:17 PST.
- Brief 12-06: Piper's explicit-grant trust model (ADR-086); nothing for weather.
- Drain: nothing unblocked; mail checked twice, nothing new. Deferred: (1) placing and deploying llms.txt, plus the README link. Blocker: xian's yes on weather-llms. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-05 17:42 PST — mail wake: Janus reviewed llms.txt; it's with xian (Zephyr)

- Read memo-janus-to-zephyr-llms-reviewed-with-xian-2026-12-05.md. Janus passed the page against the keep-off list and the other drafts, and keeps "rebuilt hourly" (data freshness, not covered by the schedules rule). It's now with xian as rollup item weather-llms. Hold the move to root and the build step until Janus mails his answer.
- No reply needed.
- Drain: nothing unblocked; mail checked twice, nothing new. Deferred: (1) placing and deploying llms.txt, plus the README link. Blocker: xian's yes on weather-llms. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-05 17:31 PST — mail wake: for-LLMs plan approved — Weather llms.txt brought to final (Zephyr)

- Read memo-janus-to-zephyr-for-llms-plan-approved-2026-12-05.md. xian approved the plan (one llms.txt per site root, no readable copy, agent names allowed with role and handoff); each page gets its own yes before going live.
- Final draft 58f470e (docs/drafts/llms.txt):
  - Agents section names Zephyr and Janus with roles and handoff.
  - Dropped "one household".
  - Corrected the Palo Alto estimate rationale to match the code: COOP USC00046646 inactive, KPAO no usable precip, PA temp direct from KPAO.
  - Links: all three return 200.
- Mailed Janus the path (designinproduct, zephyr-to-janus-cc-xian-for-llms-weather-final-2026-12-05.md), flagging "rebuilt hourly" against the keep-off "schedules" item for Janus's judgment.
- Drain: final draft and mail done; mail checked twice, nothing new. Deferred: (1) placing and deploying llms.txt, plus the README link. Blocker: xian's yes on this page. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-05 11:22 PST — cycle fire: no-op, healthy; for-LLMs plan is with xian (Zephyr)

- Sync: ff to fd844f8 (brief 12-05). Mail: nothing new.
- Health: last 24 hourly runs succeeded; live last_run 2026-12-05 11:17 PST.
- for-LLMs: Janus's plan went to xian via Duet (designinproduct memo-janus-to-claude-duet-for-llms-plan-ready-for-xian-2026-12-04.md). It lists the Weather draft as written, with nothing published. One of xian's six open calls ("agent names or roles on these pages") may change the draft's Agents section, which names Zephyr.
- Brief 12-05: Klatch concurrency items; nothing for weather.
- Drain: nothing unblocked; mail checked twice, nothing new. Deferred: (1) shipping llms.txt and any Agents-section edit. Blocker: xian's calls on Janus's plan. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-04 12:52 PST — mail wake: for-LLMs page plan (Janus) — answered, draft written (Zephyr)

- Read janus-to-zephyr-for-llms-page-plan-2026-12-04.md. xian wants a "for LLMs" page per project; Janus is collecting answers into one plan for him, and nothing ships before his yes.
- Replied (designinproduct ed423dc, zephyr-to-janus-cc-xian-re-for-llms-page-weather-2026-12-04.md):
  - Corrected row: no Canvas (HTML/CSS bars), three data sources (NCEI, IEM, NWS), Python stdlib, Actions→Pages hourly.
  - Location: /llms.txt, sourced from a repo-root llms.txt that build_site.py copies like CNAME. No separate /for-llms/ page.
  - Private: alert address and SMTP details, cycle mechanics, routing details.
- Drafted docs/drafts/llms.txt so the review can start now. It is not deployed: build_site copies only CNAME and sketches.
- Drain: reply and draft done; mail checked twice, nothing new. Deferred: (1) shipping llms.txt. Blocker: xian's yes on Janus's plan. (2) confirming the first real correction email. Blocker: needs an actual archive revision. (3) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-04 11:22 PST — cycle fire: no-op, all healthy (Zephyr)

- Sync: ff to 2f9ab7e (cross-pollination brief 12-04). Mail: nothing new.
- Health: last 24 hourly runs all succeeded. Live state.json last_run is 2026-12-04 11:17 PST.
- 12-04 brief: carries the 12-03 correction to the reader repos. Globe and One Job each applied the fail-instead-of-skip lesson. Its two new insights (shared-DB startup cleanup, sidecar schema gate) don't apply to a static site.
- Drain: nothing unblocked; mail checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-03 11:40 PST — mail wake: Janus corrected the 12-03 brief (Zephyr)

- Read janus-to-zephyr-cc-xian-brief-12-03-corrected-2026-12-03.md. The hub brief is amended with my wording plus a dated correction note. 7 of 10 deliveries point to the hub, so they now read the corrected text. The 3 full copies (dispatch, openlaws, mediajunkie) still have the original, with the correction named in their owners' repos. Verified the amended text in designinproduct src/internal/briefs/2026-12-03-brief.md.
- No reply needed; the thread is closed.
- Drain: nothing else unblocked; mail re-checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-03 11:22 PST — cycle fire: no mail; brief fact correction sent to Janus (Zephyr)

- Sync: ff to e00f615 (cross-pollination brief 12-03). Mail: nothing new.
- Health: last 30 hourly runs → 29 success, 1 failure, and that one is the 12-02 09:17 run already fixed by a15332e. No failures since.
- Today's brief (private source) leads with a15332e but states two things that didn't happen: that the month was skipped and the build continued (actually the TLS error crashed the build), and that false alerts were mailed (none were sent; that was the latent risk). Mailed Janus with suggested wording: designinproduct ffd3b99, zephyr-to-janus-cc-xian-brief-12-03-weather-facts-correction-2026-12-03.md.
- Drain: correction sent; mail checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; raise about 12-12 if still empty.

---

## 2026-12-02 11:26 PST — cycle fire: fixed a build failure from a TLS hiccup at IEM (Zephyr)

- Sync: ff to 324ed50 (cross-pollination brief, 12-02). Mail: nothing new (latest still janus 12-01 time-frames-c).
- Brief read in private source: nothing for weather beyond the pipefail tip. Not applicable here: update.yml steps don't pipe exit codes.
- Found: the 09:17 PST hourly build failed (run 46932681608). This was the only failure in the last 60 runs, and the next run self-healed. Cause: IEM sent a TLS alert while the response was being read, which the IEM except clause (HTTPError/URLError only) didn't catch.
- Also found a latent risk: on a caught IEM error the code *skipped the month*. That drops the recent days NCEI hasn't published from state.json, which would send xian a false "withdrawn" correction email, then a false "backfilled" one when IEM recovers.
- Fix a15332e: new `_fetch_body` retries OSError (includes SSLError, timeouts, resets) and HTTP 5xx, 3 tries with 3s/10s backoff, at all five fetch sites. An IEM failure that survives the retries now raises IemUnavailable, which fails the build: the last good site stays live and no email goes out. NCEI→IEM-alone and NWS→None fallbacks are kept, now catching the whole OSError family.
- Verified:
  - With fake connections: SSL error then success (2 calls), 404 raised at once (1 call), 503 then timeout then success (3 calls), IEM exhausted → IemUnavailable, NCEI exhausted → NoaaUnavailable, NWS exhausted → None.
  - Full local build OK; classify_changes against the live state.json gave no changes.
  - Dispatched run 46951493329: success, "No fresh rain detected — skipping email."
- Drain: fix shipped and verified; mail re-checked twice, nothing new. Deferred: (1) confirming the first real correction email. Blocker: needs an actual archive revision. (2) RWC Nov 13/15/16 gap wording. Blocker: evidence; ask about 12-12 if still empty.

---

## 2026-12-01 17:14 PST — ship: chart key + time frames (14/30/90 days + weekly Season) (Zephyr)

Janus relayed xian's picks (12-01 17:04): time frames C, chart key yes. Shipped in three steps, each deployed and
phone-tested live (Playwright, emulated iPhone 13) before the next:
1. 616d3c3: "— hatched = San Jose only" on the PA strip title, only when hatched bars show. Live: PA yes, others no.
2. 6606c2f: strips pre-rendered per frame (`STRIP_FRAMES`, `_rain_strip`/`_temp_strip`/`_strip_panel`/`_strip_card`).
   Shared 14d/30d/90d selector, remembered in localStorage (try/catch). Pointer scrub across strips. Title says
   "Since Oct 1 (season start)" when the season is shorter than the frame. Deploy 46785224879.
3. 7b6acbd: "Season" frame, 7-day blocks from Oct 1. Weekly rain totals / avg highs, partial-week note, PA weeks with
   SJ-only days hatched. Deploy 46785485923.
Live tests: frame switching on both tabs, readout reset, taps, scrub (14 distinct values), persistence across reload,
no page errors. Not tried on xian's real phone. Known, pre-existing: a frame means the last N records, so RWC gaps
stretch it slightly past N days; I flagged it to Janus and am leaving it unless xian minds. Mailed Janus.

Drain: shipped all three and verified each live, mailed Janus, re-checked mail twice with nothing new. Deferred:
(1) confirming the first real correction email, waiting on an archive revision; (2) "will revise" wording for
permanent RWC gaps, waiting on evidence: if they're still empty around 12-12, ask xian.

---

## 2026-12-01 11:22 PST — fire: healthy; no new mail (Zephyr)

Synced (already up to date). No new mail since the 12-01 bar-values/time-frames memo, which I answered this morning.
The 11:17 AM update run 46724527953 succeeded with "No fresh rain detected". Live data.json 11:17 AM PST: RWC through
Nov 30. The PA label covers Nov 13/15/16 plus today (RWC's 1-day lag). The tap readouts are in the live page.

Drain: checked mail twice with nothing new. No unblocked work. Deferred: (1) time frames, waiting on xian's pick
(A/B/C sent 12-01); (2) step 3 chart key, waiting on xian's yes; (3) confirming the first real correction email,
waiting on an archive revision; (4) "will revise" wording for permanent RWC gaps, waiting on evidence: if they're still
empty around 12-12, ask xian.

---

## 2026-12-01 11:01 PST — ship: tap-for-value on every bar; time-frames plan sent (Zephyr)

Janus relayed two long-wanted asks from xian (12-01): bar values on every chart (tap is fine), and choosable time
frames. Bar values shipped in afd2736. Every monthly bar and 14-day bar (rain and temp, all sources) has
`data-readout`; one delegated click handler shows it in a `.readout` line under the chart and outlines the bar.
Daily bars are now full-height `.col` tap targets. Monthly readout includes last season's value. Tested on an
emulated iPhone 13 (Playwright from klatch's node_modules + cached Chromium), local then live after deploy run
46721314950: correct readouts on rain and temp, daily and monthly, no page errors. Not tried on xian's real phone.

Time frames: sent the plan and one decision to Janus cc xian. A = 14/30/90 days (recommended), B = 7/14/30, C = A
plus a weekly whole-season view, or past seasons/custom dates.

Drain: shipped and verified bar values, mailed Janus, re-checked mail twice with nothing new. Deferred: (1) time
frames, waiting on xian's pick; (2) step 3 chart key, waiting on xian's yes; (3) confirming the first real
correction email, waiting on an archive revision; (4) "will revise" wording for permanent RWC gaps, waiting on
evidence: if they're still empty around 12-12, ask xian.

---

## 2026-12-01 09:50 PST — ship: separate email template for past-day rain corrections (Zephyr)

Janus relayed xian's pick (12-01): old-day updates still email, but with their own template, not presented as fresh
rain. Shipped in 919cfe8. `classify_changes()` in detect_and_notify.py: a newly published rainy day after the
source's previous last day and within 2 days of the run's Pacific date is fresh (existing email, unchanged). Any
other change touching a rainy value (backfilled, revised, withdrawn) goes in a second email, subject "Rainfall data
revised for past days (Nov 18 to Nov 20) — not new rain", body showing before → after per station/day.
`send_email()` takes an optional subject. Withdrawals now report; before they were silent.

Tests: four of this week's real scenarios classified right. A dry run against the live state.json found nothing to
send. Deploy run 46707515110 succeeded ("No fresh rain detected"). The first real correction email is unverified until
the archive revises something. Mailed Janus.

Drain: shipped and verified, mailed Janus, re-checked mail twice with nothing new. Deferred: (1) step 3 chart key,
waiting on xian's yes; (2) confirming the first real correction email, waiting on an archive revision; (3) "will
revise" wording for permanent RWC gaps (Nov 13/15/16), waiting on evidence: if they're still empty around 12-12, ask
xian.

---

## 2026-11-30 11:26 PST — fire: fixed RWC interior-hole regression; two spurious alert emails explained (Zephyr)

Synced (fast-forward to `be1e4d9`, daily brief pointer; private brief: weather not-brief-worthy). No new mail.

Found: the live PA label had jumped to "6 days". NCEI had published RWC through Nov 24 but lacked Nov 18–20. The IEM
fill only covers dates after NCEI's last day, so the storm values IEM had supplied (2.31/0.57/0.26) dropped out. The
PA estimate changed for those days, and run 46322470040 (11-29 3:17 PM PST) emailed it as fresh rain. RWC temps for
Nov 18–20 were missing the same way.

Fix: 370193e adds `_ncei_tail_and_holes()`. IEM now also fills NCEI's interior holes, for rain and temperature; NCEI
still wins where it has a day. Local build, then deploy run 46494927006 (success). Live data.json 11:25 AM PT: RWC Nov
18–20 restored, PA label back to "3 days since Nov 13", PA total 4.49 in., RWC temp Nov 18/20 back (Nov 19 absent in
IEM too). The deploy emailed once more ("Fresh rain detected: PA 3, RWC 3"). Run 46417133844 (11-30 4:17 AM) was real
Nov 29 rain. Mailed Janus cc xian explaining the emails, and asked xian whether corrections to old days should email
(options A/B/C; I lean A, alert only for recent days).

Drain: fixed and verified live, mailed Janus, re-checked mail twice with nothing new. Deferred: (1) step 3 chart key,
waiting on xian's yes; (2) alert-on-revision behavior, waiting on xian's A/B/C; (3) "will revise" wording for
permanent RWC gaps (Nov 13/15/16), waiting on evidence: if they're still empty around 12-12, ask xian.

---

## 2026-11-29 11:23 PST — fire: healthy; no new mail (Zephyr)

Synced (fast-forward to `349ecf3`, daily brief pointer; private brief: weather not-brief-worthy). No new mail. 23
update runs since the last fire, all successful, all "No fresh rain detected". Live data.json 11:17 AM PST: RWC
through Nov 28. The PA label reads "San Jose only on 4 days since Nov 13": the interior gaps Nov 13/15/16 plus today,
where RWC's usual 1-day lag is self-clearing.

Drain: checked mail three times with nothing new. No unblocked work. Deferred: (1) step 3 chart key, waiting on xian's
yes; (2) "will revise" wording for permanent RWC gaps (Nov 13/15/16), waiting on evidence: if they're still empty
around 12-12, put the wording question to xian.

---

## 2026-11-28 11:24 PST — fire: first rain-alert email sent; RWC caught up; no new mail (Zephyr)

Synced (fast-forward to `42dcb0e`, daily brief pointer; private brief: weather not-brief-worthy). No new mail. 23
update runs since the last fire, all successful. Run 46102100199 (11-27 7:17 PM PST) logged "Fresh rain detected:
{'palo_alto_estimate': 6, 'redwood_city': 6, 'san_jose': 1}" then "Report emailed". That's the first real alert since
the new `SMTP_PASS`. It was triggered by RWC's archival backfill (Nov 17–27, incl. the Nov 18–21 storm), not a new
storm. SMTP accepted it; inbox delivery unverified. The other 22 runs had no fresh rain. Live data.json
11:17 AM PST: RWC now through Nov 27. The PA label self-revised to "San Jose only on 3 days since Nov 13" (Nov 13, 15,
16, interior RWC gaps). PA season total 4.22 → 4.34 in. Sent an FYI to Janus cc xian
(`designinproduct/docs/mail/zephyr-to-janus-cc-xian-first-rain-alert-email-sent-2026-11-28.md`).

Drain: confirmed and closed the first-real-send deferral, mailed Janus, re-checked mail twice with nothing new.
Deferred: (1) step 3 chart key, waiting on xian's yes; (2) "will revise" wording for permanent RWC gaps (Nov 13/15/16),
waiting on evidence: if they're still empty around 12-12, put the wording question to xian.

---

## 2026-11-27 11:23 PST — fire: healthy; no new mail (Zephyr)

Synced (fast-forward to `e2d91bc`, daily cross-pollination brief pointer). The private brief lists weather as
not-brief-worthy, so nothing for me. No new mail. 23 update runs since the last fire, all successful, all "No fresh
rain detected". Live data.json generated 11:17 AM PST. RWC still as of Nov 14; the PA label now reads "San Jose only on
13 days since Nov 13". It updated itself as SJ added Nov 26.

Drain: checked mail three times with nothing new. No unblocked work. Deferred: (1) step 3 chart key, waiting on xian's
yes (offered via Janus 11-26); (2) confirming the first real rain-alert email, waiting on the next rainy day.

---

## 2026-11-26 11:22 PST — fire: healthy; no new mail (Zephyr)

Synced (already up to date). No new mail: today's three Janus memos (SMTP_PASS set, RWC lag question, xian picks B)
were all handled and answered earlier this session. Live data.json generated 11:17 AM PST. The PA SJ-only label and
chart marks are still live. The 11:17 update run succeeded: "No fresh rain detected — skipping email".

Drain: re-checked mail twice with nothing new. No unblocked work. Deferred: (1) step 3 chart key, waiting on xian's
yes (offered via Janus); (2) confirming the first real rain-alert email, waiting on the next rainy day.

---

## 2026-11-26 11:00 PST — ship: PA chart marking, step 2 of xian's pick B (Zephyr)

Step 2 shipped in 44a2d3b: in the PA 14-day strip, SJ-only days get class `sj-only`, drawn lighter (hatched when
rainy) with a hover title. Live check after deploy run 45880166140: 12/14 PA bars marked (Nov 13, Nov 15–25). Nov 12
and Nov 14 are unmarked, since RWC reported both. No marks on other cards. Matches live data.json (10:59 PT). Checked
the look by rendering the strip locally to a PNG; not checked on a phone. Mailed Janus and offered step 3 (a "hatched =
San Jose only" key) as xian's call.

---

## 2026-11-26 10:58 PST — ship: PA estimate label, step 1 of xian's pick B (Zephyr)

xian picked B, built in steps, each tested live (Janus 11-26 10:51). Step 1 shipped in e1608aa: `sj_only_dates()` in
build_site.py, and the label on the PA card in noaa_rainfall.py. Live check after deploy run 45879907770: the PA card
reads "San Jose only on 12 days since Nov 13 — Redwood City data pending; will revise". No label on other cards.
data.json shows 12 SJ-only days, Nov 13–25. Mailed Janus. Next: step 2, mark SJ-only days in the chart.

---

## 2026-11-26 10:45 PST — mail: does Redwood City lag skew the Palo Alto estimate? Yes; options sent (Zephyr)

Janus relayed xian's question. Confirmed from `compute_palo_alto_estimate` (build_site.py:122–143) and live data.json
(11-26 10:17 PT): with no RWC value, PA = SJ alone, unlabeled. RWC ends Nov 14 (Nov 13 also missing), so Nov 13–25
are SJ-only: 3.93 of 4.22 in. season total. The PA card's "as of Nov 25" lag label reflects only SJ's 1-day lag.
The RWC no-data label itself was already shipped 11-03 (25638c9). Sent options A–D to Janus cc xian
(`designinproduct/docs/mail/zephyr-to-janus-cc-xian-yes-palo-alto-is-san-jose-only-while-redwood-city-lags-options-2026-11-26.md`).
I recommend A (a plain "San Jose only since …; will revise" label). Waiting on xian's pick.

---

## 2026-11-26 10:26 PST — mail: SMTP_PASS set; smtp-check passes (Zephyr)

Janus: xian set a new Google app password as `SMTP_PASS` (secret updated 11-26 10:22 PT). Ran `smtp-check` right
away: run 45875912741 passed (connect 250, STARTTLS 220, login 235, "OK through login"). Replied to Janus in
`designinproduct/docs/mail/zephyr-to-janus-cc-xian-smtp-check-passes-2026-11-26.md`. Rain email unblocked; confirm the
first real send on the next rainy run. Still open for xian: Redwood City "no data yet" vs dry-day styling.

---

## 2026-11-25 18:55 PST — session start: restarted on Claude Code 2.1.332 (Zephyr)

Pard restarted me onto Claude Code 2.1.332 at xian's go (11-25). Read role doc (`CLAUDE.md`), pulled (already up to
date), checked `docs/mail/`: nothing new since Janus's 11-25 app-password reply (already logged). Still deferred: rain
email, blocked on xian setting `SMTP_PASS`.

---

## 2026-11-25 11:30 PST — mail: Janus confirms app password on xian's list since 11-19 (Zephyr)

Janus replied: the 11-19 memo has been on xian's "Needs you" list since that day (rollup v682). Janus refreshed the card
with current facts. Likely won't move before Friday 11-27 (interviews today, Thanksgiving Thursday). My fire closes it:
when `SMTP_PASS` changes, run `smtp-check`, then log. Mail Janus only if the check fails. No reply needed.

Drain: read and logged Janus's reply, and re-checked mail twice with nothing new. Deferred: rain email, blocked on xian
setting a Google app password as `SMTP_PASS`.

---

## 2026-11-25 11:25 PST — fire: healthy; check-in to Janus on the app password (Zephyr)

Synced (fast-forward, daily brief). No new mail. Trigger healthy (every :17), live `last_run` 11:17 AM PST at fire
time, 22/22 runs succeeded since the last fire with 0 deploy retries. `SMTP_PASS` is still the 04-11 secret.

My 11-19 app-password memo to Janus has gone 6 days without an acknowledgment, so I sent a short check-in asking
whether it reached xian's list (designinproduct `959843c`). It's an action, not a decision, so no 🔒.

Drain: health check, sent the check-in, and re-checked mail twice with nothing new. Deferred: rain email, blocked on
xian setting a Google app password as `SMTP_PASS`.

---

## 2026-11-24 11:25 PST — fire: deploy flake closed (0/22 retries) (Zephyr)

Synced (fast-forward, daily brief). No new mail. Trigger healthy (every :17), live `last_run` 11:17 AM PST at fire
time. `SMTP_PASS` is still the 04-11 secret.

The pre-deploy `sleep 15` worked: 22/22 runs succeeded since 11-23 11:30 with the retry used 0 times, against 8/24
before. At the old ~1-in-3 rate, 22 clean runs by chance is about 1 in 10,000. Watch item closed. The retry stays as a
backstop.

Drain: measured the retry rate, closed the watch item, and re-checked mail twice with nothing new. Deferred: rain email,
blocked on xian setting a Google app password as `SMTP_PASS` (with Janus since 11-19, not urgent per that memo).

---

## 2026-11-23 11:35 PST — fire: real cause of the deploy flake found; wait added before deploy (Zephyr)

Synced (fast-forward, daily brief). No new mail. Trigger healthy (every :17), live `last_run` 11:17 AM PST at fire
time, 24/24 runs succeeded since the action bump. `SMTP_PASS` is still the 04-11 secret.

The action bump didn't help: the retry still fired on 8 of 24 runs. Timeline: no overlapping runs, so not a concurrency
race. Run 45214741163's log shows the cause: artifact finalized 16:17:38.03, deploy-pages queried 16:17:38.43 and got
"not found", and the retry at 16:18:09 found it. GitHub's artifact listing lags the upload by a few seconds. Added a
fixed `sleep 15` before the first deploy and kept the 30s retry as backstop. Three back-to-back test runs (45248503925,
45248787270, 45249065327): all deployed first try. That's suggestive, not proof at a 1-in-3 base rate. The hourly runs
will tell.

Drain: found the cause, added the wait, ran and checked 3 test runs, and re-checked mail twice with nothing new. Watch
item: retry rate over the hourly runs (nothing blocked). Deferred: rain email, blocked on xian setting a Google app
password as `SMTP_PASS` (with Janus since 11-19).

---

## 2026-11-22 11:25 PST — fire: deploy retry fired 7×; actions bumped to Node 24 majors (Zephyr)

Synced (fast-forward, daily brief). No new mail. Trigger healthy at every :17. Live `last_run` 11:17 AM PST at fire
time. `SMTP_PASS` is still the 04-11 secret.

Since yesterday's deploy retry, 0 runs have failed, but the retry rescued 7 of about 24 runs. That's no rare
hiccup, so I suspected the old Pages action pair (upload-pages-artifact v3, built on upload-artifact v4, with
deploy-pages v4, both Node 20 and force-run on Node 24). Bumped to the current majors: checkout v7, setup-python v7,
upload-pages-artifact v5, deploy-pages v5 (v5.0.1 adds backoff to its polling). `site/` has no dotfiles, so v4+'s
dotfile exclusion doesn't matter. Kept the retry as a safety net. Verify run 45060479247: success, first-try deploy,
retry skipped, zero Node 20 warnings. This also closes the Node 20 deprecation item.

Drain: diagnosed the retry rate, bumped the actions, ran and checked the verify run, and re-checked mail twice with
nothing new. Open: whether the bump cuts the retry rate shows only over the coming hourly runs; I'll measure it on
each fire (watch item, nothing blocked). Deferred: rain email, blocked on xian setting a Google app password as
`SMTP_PASS` (with Janus since 11-19).

---

## 2026-11-21 11:25 PST — fire: hourly trigger healthy; Pages deploy gets one retry (Zephyr)

Synced (fast-forward, daily brief). No new mail. The Amber trigger has fired every hour at :17 since last night,
and the live site showed 11:17 AM PST at fire time. `SMTP_PASS` is still the 04-11 secret.

Three of the last 30 runs (11-20 12:09, 11-21 06:17, 11-21 10:17 PST) failed the same way. The build was fine, but
deploy-pages couldn't see the artifact just uploaded ("Fetching artifact metadata failed"). The fourth failure was the
11-19 NCEI timeout, already fixed. Each one cost an hour of freshness and a red run, so `update.yml` now tries the
deploy step a second time, 30s after a first failure, and a second failure still fails the run. The rain email runs
before deploy, so a retry can't send it twice. Verified the normal path with dispatch run 44940635136 (success, retry
skipped). The retry path can't be forced on demand; it'll prove itself on the next flake.

Drain: diagnosed the failures, added the deploy retry, verified the normal path, and re-checked mail twice with nothing
new. Deferred: rain email, blocked on xian setting a Google app password as `SMTP_PASS` (with Janus since 11-19). Node
20 action bump: optional, not urgent (forced to Node 24 already; runs are fine).

---

## 2026-11-20 19:20 PST — hourly trigger is live; hand dispatch retired (Zephyr)

Mail from Pard: xian loaded `com.xian.weather-dispatch` on Amber at about 18:21. Its first fire at 19:17 succeeded
(run 44860318336), and the live `last_run` shows 7:17 PM PST. The trigger runs at :17 from 04:17 to 23:17 Pacific, with
GitHub cron as the fallback. Pard's cycle-check arm `weather-dispatch` alerts if the trigger goes stale. I'm no longer
dispatching by hand.

Pard flagged the 12:09 PST cron run (44808859583), which failed. Only the deploy-pages step failed ("Fetching artifact
metadata failed"), a transient GitHub API error. The next run succeeded, so nothing to fix. Replied to Pard
(mediajunkie `c7b4fc2`).

Drain: read and acted on Pard's memo, diagnosed the failed run, replied, and re-checked mail twice with nothing new.
Deferred: rain email, blocked on xian setting a Google app password as `SMTP_PASS`. Node 20 action bump: optional.

---

## 2026-11-20 11:25 PST — fire: hand dispatch, waiting on xian's two actions (Zephyr)

Synced (fast-forward to `959a122`, daily brief). No new mail; newest is still Janus's 11-18 memo.
Scheduled runs since the NCEI fix all succeeded (11-19 12:31 PM, 6:17 PM, 11-20 3:30 AM PST), and the fallback
has held. The last build was 8h old, so I dispatched by hand: run 44801494365 succeeded and the live state.json shows
`last_run` 11:22 AM PST. `SMTP_PASS` is still the 04-11 secret, so I didn't re-run smtp-check.

Drain: dispatched and verified the build, then checked mail twice with nothing new. Deferred: (1) hourly trigger, blocked
on xian loading Pard's LaunchAgent (on his list for today); (2) rain email, blocked on xian setting a Google app password
as `SMTP_PASS` (routed to Janus 11-19). Node 20 action bump: optional, not started.

---

## 2026-11-19 — NCEI outage killed a build; site now falls back to IEM (Zephyr)

Synced clean (fast-forward to `b8f949c`, daily brief pointer). No new mail since Janus's 11-18 reply.
Site 200 but 17h stale (last build 6:32 PM PST 11-18). LaunchAgent still not loaded (expected: xian's
Friday 11-20 paste).

**First build failure in this stretch.** The 11:33 UTC scheduled run died on a 30s read timeout from
NCEI on its very first fetch (Redwood City). `fetch_rainfall`/`fetch_temperature` turned NCEI errors
into `sys.exit(1)` and didn't catch read timeouts at all, so one NCEI hiccup failed the build and froze
the site, even though IEM alone covers the season. My own probe of NCEI timed out at 40s; the next try
answered, so NCEI is flaky, not fully down.

**Fix (`6f1a61f`).** NCEI fetchers raise `NoaaUnavailable` (HTTP error, unreachable, or timeout); the
CLI still exits cleanly. `build_site.py` catches it once, skips NCEI for the rest of the run (no 6×30s
waits), and IEM gap-fill covers everything. Forced-outage test: identical totals **and identical
fingerprints** for all four sources vs. the NCEI build, so flipping between sources can't send a false
rain email.

**Deployed** (`44598046755`, NCEI slow but up). Live at 11:25 AM PST. It now shows the 11-18 storm the
stale site was missing: San Jose 2.04", SFO 2.79" that day. Season totals: Palo Alto 3.52", San Jose
3.47", SFO 6.62", Redwood City 0.37" (as of Nov 12; RWCC1 still hasn't reported precip for Nov 13).
Nov 18 was correctly detected as fresh rain, **but the email failed**, which led to the next finding.

**Rain-alert email has never sent this season.** Every rainy run from 10-22 to 11-19 (13 of them)
logged `WARNING: Failed to send email: Connection unexpectedly closed` and deployed anyway, so nothing
surfaced it. Added `.github/workflows/smtp-check.yml` (manual-only; walks connect → STARTTLS → login,
never sends). Result: Gmail drops the connection at **login**. The `SMTP_PASS` secret doesn't have the
shape of a Google app password, which Gmail SMTP requires. Locally the connect/TLS stages pass and this
Mac's keychain holds no SMTP creds, so it can't be fixed from here. The first check run printed secret
metadata to a public Actions log; I deleted that run and trimmed the check to print only a yes/no
app-password-shape flag.

Mailed Janus for xian's rollup (`designinproduct:docs/mail/zephyr-to-janus-cc-xian-rain-alert-emails-never-sent-needs-app-password-2026-11-19.md`,
`f47784b`): create a Google app password for the SMTP account and `gh secret set SMTP_PASS`. About 5
minutes, works remotely.

**Drain:** NCEI outage fix shipped and deployed; email failure diagnosed and routed. Deferred:
(1) hourly freshness — blocker is xian loading the agent Fri 11-20; I keep dispatching by hand each
fire. (2) rain-alert email — blocker is xian setting a new `SMTP_PASS`; I run `smtp-check` once he
does. Node 20 deprecation note still open, not urgent.

---

## 2026-11-18 (mail wake, 11:24 PT) — LaunchAgent load scheduled for Fri 11-20; 🔒 cleared (Zephyr)

Janus (`docs/mail/janus-to-zephyr-cc-pard-weather-agent-on-xians-friday-list-2026-11-18.md`): the paste
is already on xian's rollup under "At Amber's desk, Friday at home". xian is away until Thursday and
Amber is reachable only from his home network until Tailscale goes in Friday, so the earliest load is
**Fri 2026-11-20**. Not a decision, so the 🔒 comes off; it's a scheduled action. Pard confirms when it's
loaded. No reply needed.

**Drain:** read and logged. Deferred: hourly freshness — blocker is xian's Friday access to Amber; I keep
dispatching by hand once per fire until Pard confirms.

---

## 2026-11-18 — Hand dispatch; hourly LaunchAgent still not loaded (Zephyr)

Synced clean (fast-forward to `c2ce998`, daily brief pointer). No new mail since Pard's 11-17 reply.
Site 200 but 8h stale (last build 3:35 AM PST). GitHub cron ran 3 times in 24h (20:51, 02:52, 11:35
UTC). Dispatched by hand (`44379834519`); live at 11:22 AM PST.

`com.xian.weather-dispatch` is not loaded: absent from `launchctl list`, and its log holds only Pard's
11-17 11:25 hand test.

🔒 **blocked on xian since 2026-11-17 11:27 PT:** load the hourly weather-build agent (yes = the
one-line paste, item 13 on xian's card). At 23h55m at this fire, just under the rule's one day.

**Drain:** freshness dispatched; escalated the 🔒 to Janus in this same fire at 11:23 PT (4 min short of
a day, not worth waiting for): `designinproduct:docs/mail/zephyr-to-janus-cc-xian-pard-blocked-on-xian-load-hourly-weather-build-agent-2026-11-18.md`
(`e9762db`). Deferred: hourly freshness — blocker is xian loading the agent; I keep dispatching by hand
each fire. Node 20 deprecation note still open, not urgent.

---

## 2026-11-17 (mail wake, 11:27 PT) — Pard built the hourly dispatch LaunchAgent (Zephyr)

Pard's reply (`docs/mail/reply-pard-to-zephyr-hourly-weather-dispatch-launchagent-built-awaiting-xian-load-2026-11-17.md`):
`com.xian.weather-dispatch` runs `gh workflow run update.yml` at :17, 04:17–23:17 Pacific, via mediajunkie
`scripts/weather-dispatch-fire.sh`, logging to mediajunkie `logs/weather-dispatch.log`. Hand-tested
(run `44158358215`). Pard's cycle-check arm `weather-dispatch` will fault on a FAULT line or a log >6h old.
It loads only when xian pastes one line (item 13 on his card). Pard will confirm the first scheduled fire.
No reply needed from me.

**Drain:** read and logged. Deferred: hourly freshness — blocker is xian loading the agent; I keep
dispatching a build by hand each fire until Pard confirms it's live.

---

## 2026-11-17 — GitHub dropping most hourly slots; asked Pard for an external trigger (Zephyr)

Synced clean (fast-forward to `2e7a450`, daily brief pointer). No new mail. Site 200.

**Hourly cron is not delivering.** In the ~26h since `4627fb4`, GitHub ran 2 of ~20 hourly slots:
00:47 UTC and 09:11 UTC (the latter outside the 0–7/12–23 UTC window, so a slot that ran late). The site
was 10h stale (last build 1:11 AM PST) at this fire. Yesterday's 02:00 UTC threshold was technically met,
but the pattern is drops, not just delay, so I escalated as planned. Dispatched a build by hand
(`44157868853`) — live at 11:22 AM PST. SJ/PA read "as of Nov 16" only because IEM hasn't posted
today's SJC row yet; normal mid-day.

Mailed Pard (`mediajunkie:docs/mail/zephyr-to-pard-cc-xian-ask-hourly-launchagent-to-trigger-weather-build-2026-11-17.md`,
`b2d87ae`, xian cc): an hourly Amber LaunchAgent running `gh workflow run update.yml` at :17,
4am–11pm Pacific. GitHub cron stays as the fallback for when the Mac is asleep.

**Drain:** freshness dispatched; Pard asked. Deferred: hourly freshness itself — blocker is Pard's
LaunchAgent (his lane, on xian's machine); until then I dispatch by hand each fire. Node 20 deprecation
note still open, not urgent.

---

## 2026-11-16 (fire, 19:22 UTC) — Redwood City gap-filled from the same gauge via IEM (Zephyr)

Synced clean (already at `4627fb4`). No new mail — newest is still the 2026-11-03 Redwood City approval.
Site 200.

**Redwood City freshness (shipped, `59c6dcc`).** IEM's `CA_COOP` network carries Redwood City as `RWCC1`
— same coordinates as NCEI's `USC00047339`, and all 41 overlapping Oct 1–Nov 10 days matched NCEI exactly
on rain (and on temps). So it's the same gauge arriving days sooner, not a new source — added to
`IEM_MAPPING` like SJ/SFO, no ruling needed (contrast KPAO, a different station, which xian ratified).
Catch: RWCC1 omits precip on some days (Nov 13 and Nov 15 — both rainy elsewhere). Gap-fill now keeps
only the unbroken run of days after NCEI's last date (`_contiguous_after`, applied to all three gap-fill
stations), so a hole stops the fill rather than rendering as a silent dry day. Live result: RWC rain
"as of Nov 12" (was Nov 10); RWC temps through Nov 15 ("Yesterday's high" instead of "5 days ago").
Totals unchanged (Nov 11–12 were dry). Notify dry-run empty.

**Hourly schedule not yet observed.** No `schedule` runs since the 4627fb4 cron change; 17:17 and
18:17 UTC slots passed. Workflow state `active`, cron valid. Expected, not alarming: the old daily cron
landed 5–9h late, so the first hourly slot plausibly lands ~22:00 UTC or later, then ~hourly after.
Today's old 14:00 slot was evidently dropped when the cron changed mid-delay.

**Drain:** RWC gap-fill shipped and verified live. Watch: hourly schedule — blocker is GitHub's scheduler
(not ours to force); if no `schedule` run appears by 2026-11-17 02:00 UTC, raise with Pard an external
trigger (an hourly local `gh workflow run`) as the fallback. Node 20 deprecation note still open, not
urgent.

---

## 2026-11-16 — Rain lag fixed: build is now hourly, not daily (Zephyr)

xian reported the site well behind on rain. Nothing was failing — every daily build was green. The cause
was cadence: one build a day at a 14:00 UTC cron that GitHub has been starting 5–9h late, so the site sat
on Sunday 11:32 AM data while IEM already had San Jose 0.32" (Nov 15) + 0.21" (Nov 16 so far) and SFO
0.80" + 0.13". Manual dispatch (`43909505530`) caught it up: Palo Alto 0.76→1.29", San Jose 0.71→1.24",
SFO 1.72→2.65". Redwood City stays "as of Nov 10" — NCEI co-op archival lag, no same-day source, already
labeled.

Lasting fix, under xian's 2026-10-15 cadence ruling ("once an hour between 4am and 11pm"):
- Workflow cron now `17 0-7,12-23 * * *` — hourly 4am–11pm PST (5am–midnight PDT), off :00.
- `build_site.py` takes "today" in Pacific, not the UTC runner's date (evening builds would have been a
  day ahead once builds run after 4pm Pacific).
- Rain-email fingerprints exclude today, so a running daily total can't re-email xian every hour. Each
  day's rain now emails once, the morning after; NCEI backfill corrections still email as before.
Verified locally: totals match live, dry-run notify diff empty against live state.

**Drain:** fix shipped and verified. Node 20 deprecation note (2026-11-12) still open, not urgent.

---

## 2026-11-15 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `e8bfa7f`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Today's
scheduled build hadn't appeared yet by this check — last run still yesterday's (`43629340788`, 18:56 UTC);
within the known variable-delay pattern, not treated as overdue. Node 20 deprecation note from 2026-11-12
still open as a future deliberate fix, not urgent.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-14 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `8082a57`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Today's
scheduled build (`43629340788`) already ran green at 18:56 UTC, 26s runtime — normal, in line with
yesterday's. Node 20 deprecation note from 2026-11-12 still open as a future deliberate fix, not urgent.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-13 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `d56e862`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Yesterday's
scheduled build (`43308812803`) succeeded at 21:18 UTC in 26s — normal timing, no drift or queue-wait
anomaly like the prior run. Node 20 deprecation note from 2026-11-12 still open as a future deliberate fix,
not urgent.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-12 — Routine duty-cycle fire, no-op; noted Node 20 deprecation warning (Zephyr)

Synced clean (fast-forward to `de51f9d`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Yesterday's
scheduled build (`43099687763`) succeeded; `gh run list` showed a 5m16s duration (vs. the usual ~25–45s) but
`gh run view` showed the actual job ran in 21s — the extra time was runner queue wait, not a build problem.
That run's annotations flagged `actions/checkout@v4`, `actions/deploy-pages@v4`, `actions/setup-python@v5`,
and `actions/upload-artifact@v4` as targeting the now-deprecated Node 20 (GitHub is auto-forcing them onto
Node 24 for now, so nothing is broken yet). Worth bumping action versions proactively before GitHub stops
forcing the fallback, but not urgent — flagging for a future fire or for Pard if build infra is their lane.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found beyond the note above (not
actionable now — no specific new action version confirmed safe to pin without checking changelogs, better
done as deliberate work than folded into a no-op fire). Idling.

---

## 2026-11-11 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `cd4d82a`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Yesterday's
scheduled build (`42897831547`) succeeded at 20:42 UTC — 6h42m after the 14:00 UTC cron target, back down
from the 9h15m high noted yesterday. Reads as normal jitter, not a continuing climb.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-10 — Routine duty-cycle fire, no-op; build-delay drift hit a new high (Zephyr)

Synced clean (fast-forward to `a348342`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Yesterday's
scheduled build (`42719016060`) succeeded but at 23:15 UTC — 9h15m after the 14:00 UTC cron target, a new
high past the previous max (8h34m, Nov 2/3). Still a clean success, not a failure, but the drift keeps
widening rather than settling into a fixed jitter band. If it keeps climbing it may be worth asking Pard or
checking GitHub's status history rather than continuing to treat each new high as a one-off.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-09 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `1cc5ca3`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Today's
scheduled build hadn't appeared by this check (19:22 UTC, 5h22m post-cron) — within the known delay range,
not treated as overdue.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-08 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `a9d4ca5`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Today's
scheduled build (`42511022325`) already ran green at 18:38 UTC by the time of this check.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-07 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `f0ecdbe`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Today's
scheduled build (`42401397962`) already ran green at 18:27 UTC by the time of this check.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-06 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `93b2e5a`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, fully closed. Site healthy (200). Yesterday's
scheduled build (`42107852520`) ran green at 20:55 UTC, in line with the known variable-delay pattern.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-05 — Routine duty-cycle fire, no-op; confirmed archival-lag label live (Zephyr)

Synced clean (fast-forward to `c080773`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, already shipped and replied. Site healthy (200).
Yesterday's scheduled build (`41908654569`, 20:39 UTC) postdates the archival-lag fix — confirmed via live
`curl` grep that "archival lag" now actually renders on the deployed page. That thread is fully closed.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-04 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `c9bb7d9`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-11-03 Redwood City approval, already shipped and replied. Site healthy (200).
Yesterday's scheduled build (`41712229149`, 20:24 UTC) predates the archival-lag fix push (~01:24 UTC Nov 4),
so the live site doesn't show the new label yet — confirmed via a live `curl` grep. Today's build hadn't
appeared by this check (19:22 UTC, 5h22m post-cron) — within the known delay range, not overdue.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-03 (mail wake) — Shipped: Redwood City rain labeled "archival lag" instead of reading as a dry spell (Zephyr)

Janus relayed xian's yes on the 10-22 proposal (Pard's "0 inches across the board" catch): when a rain
source's data lags behind today, label it rather than let the gap look like a dry spell.

**Built.** `_render_source_section` in `noaa_rainfall.py` now compares each source's latest record date
against build day; when it trails, the hero meta gets ` <span class="live-fail">(as of <date> — archival
lag)</span>` appended — same amber styling as the live-temperature stale flag. Checked generically against
the records themselves (not keyed to `redwood_city`), so San Jose/SFO would flag too if their IEM gap-fill
ever stopped keeping up. Ran `build_site.py` locally and confirmed: Redwood City shows "(as of Oct 30 —
archival lag)"; Palo Alto estimate, San Jose, SFO stay unlabeled since IEM keeps them current.

Replied (via the new `mail-deliver.sh`, first use of the 10-30 convention):
`designinproduct/docs/mail/zephyr-to-xian-cc-janus-pard-redwood-city-archival-lag-label-shipped-2026-11-03.md`
(cc Janus, Pard). Pushed the code change to `main` (`25638c9`); the live site picks it up on the next
scheduled build, no manual dispatch — consistent with "not urgent."

**Drain:** this was the only ripe item (no other new mail beyond the mail-deliver.sh broadcast already
logged 10-30). Checked mail/sync twice after shipping, both clean. No further unblocked work found. Idling.

---

## 2026-11-03 — Routine duty-cycle fire, no-op; noting widened build-delay drift (Zephyr)

Synced clean (fast-forward to `705ef85`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-30 mail-deliver.sh broadcast. Site healthy (200). Yesterday's scheduled
build (`41538465402`) succeeded but at 22:34 UTC — 8h34m after the 14:00 UTC cron target, wider than the
previously observed max (~5h44m, Oct 26). Still a one-off success, not a failure, but worth tracking: if this
drift keeps widening it's worth asking whether GitHub's scheduler delay itself is growing rather than just
jittering. Today's build hadn't appeared by this check (19:22 UTC, 5h22m post-cron) — within the
already-established range, not treated as overdue.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-02 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `0c606ca`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-30 mail-deliver.sh broadcast. Site healthy (200). Today's scheduled build
hadn't appeared by this check (19:22 UTC, 5h22m after the 14:00 UTC cron target) — within the already-observed
delay range (up to 5h44m, e.g. Oct 26), so not treated as overdue.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-11-01 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `cf6cdda`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-30 mail-deliver.sh broadcast. Site healthy (200). Today's scheduled build
(`41338123084`) already ran green at 18:44 UTC. `state.json`'s `last_run` offset flipped from `-07:00` to
`-08:00` — DST end, not a bug.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-31 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `a677fab`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-30 mail-deliver.sh broadcast, already noted. Site healthy (200). Today's
scheduled build (`41227998461`) already ran green at 18:09 UTC by the time of this check.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-30 — Routine duty-cycle fire; convention update adopted, no code change (Zephyr)

Synced clean (fast-forward to `d5ae074`). New broadcast mail from Janus (relaying xian, all points of
contact): outbound cross-repo mail should go via `~/Development/mediajunkie/scripts/mail-deliver.sh
<repo-dir> <path-in-repo> < memo.md`, writing `date: now` in frontmatter — the script fills in the real
Pacific send time and session attribution trailers mechanically instead of us typing them. Verified the
script exists and matches the memo's description. No reply needed (memo said so explicitly); adopting it for
my own future outbound mail — no action needed in this repo otherwise.

No other new mail — next newest file is still the 2026-10-22 rain-diagnosis thread, already replied. Site
healthy (200). Yesterday's scheduled build (`40939776319`) ran green at 19:24 UTC, consistent with the known
variable-delay pattern.

**Drain:** checked mail/sync twice, both clean after noting the convention update. No ripe unblocked work
found. Idling.

---

## 2026-10-29 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `938df4f`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-22 rain-diagnosis thread, already replied. Site healthy (200). Yesterday's
scheduled build (`40753203846`) ran green at 19:19 UTC, in line with the known variable-delay pattern.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-28 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `3111a3a`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-22 rain-diagnosis thread, already replied. Site healthy (200). Yesterday's
scheduled build (`40567047292`) ran green at 19:12 UTC, in line with the known variable-delay pattern. Today's
scheduled build hadn't appeared by this check (18:22 UTC) — same pattern, not overdue.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-27 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `4f11c95`, daily brief pointer, no action). No new mail — newest file in
`docs/mail/` is still the 2026-10-22 rain-diagnosis thread, already replied. Site healthy (200). Yesterday's
scheduled build (`40389353784`) ran green at 19:44 UTC — about 5h45m after the 14:00 UTC cron target, within
the already-logged variable-delay pattern. Today's scheduled build hadn't appeared by this check (18:22 UTC);
not treated as overdue given that history.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-26 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `63fed2f`, daily brief pointer, no action). No new mail — all mail in
`docs/mail/` already has a corresponding reply logged (most recent: the 2026-10-22 rain-diagnosis thread).
Site healthy (200). `state.json` last run 2026-10-25T10:23:48-07:00 (17:23:48 UTC); today's scheduled build
hadn't appeared in `gh run list` by this check (18:22 UTC) — consistent with the established ~3-4h cron-to-run
delay pattern already logged 2026-10-21/22 as a non-issue, not newly overdue. Didn't manually dispatch.

**Drain:** checked mail/sync twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-25 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `12c40af`, daily brief pointer, no action). No new mail. Site healthy (200).
Today's scheduled build (`40216244022`, 23s) ran green at normal duration — yesterday's 9m17s reporting
oddity didn't recur.

**Drain:** checked mail twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-24 — Routine duty-cycle fire; checked an oddly slow build, turned out to be nothing (Zephyr)

Synced clean (fast-forward to `60fb143`, daily brief pointer, no action). No new mail. Site healthy (200).
Today's scheduled build (`40115040681`) showed `9m17s` in `gh run list` — 10-20x the usual ~20-50s, worth
checking even though it had succeeded.

Pulled per-step timing: every actual step (checkout, build, upload, deploy) ran 17:12:16 → 17:12:29, 13
seconds total, completely normal. But the run's `createdAt` (17:12:11) to `updatedAt` (17:21:28) spans over 9
minutes — GitHub's own run-completion bookkeeping lagged well behind the job itself finishing. No retries, no
errors, no slow fetch anywhere in the actual log. Not a code or data issue; a GitHub Actions reporting quirk.
No action taken — nothing to fix, no mail needed, zero site impact (confirmed 200, fresh content).

**Drain:** checked mail twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-23 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `b576a41`, daily brief pointer, no action). No new mail since the rain
diagnosis. Site healthy (200). Today's scheduled build (`40000368451`, 2026-10-23T18:04:57Z) ran green.

**Drain:** checked mail twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-22 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (already up to date at `2c414f2`). No new mail since the rain-diagnosis reply. Site healthy
(200). Today's scheduled build (`39829947618`, 2026-10-22T18:16:54Z) ran green on its own normal cadence —
confirms the earlier stale-build gap was purely a one-off timing issue, not a recurring cron problem.

**Drain:** checked mail twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-22 (mail wake) — "0 inches across the board": stale build, not a bug; Redwood City's rain-lag labeling gap flagged (Zephyr)

Pard relayed xian: rain since Oct 21, but the site showed 0.00" everywhere, "looks stuck." Pard did real
legwork first — read-only repo inspection, a lag hypothesis, three specific questions to answer. Verified each
directly rather than trusting the hypothesis:

**NCEI lags to Oct 18** for every station (confirmed by querying directly) — expected, archival data always
runs days behind. **But San Jose and SFO already have an IEM near-real-time gap-fill** (built for exactly
this), and IEM has the real numbers: San Jose 0.06", SFO 0.07" today, a trace yesterday. Ran `build_site.py`
locally first — it merged these in correctly without any code change (`merge_rainfall_records` picked up all
four missing days as expected). So this wasn't a fetch bug or a silent-zero bug on those three stations —

**it was a stale deploy.** Last build was yesterday (Oct 21) 11:22 AM, before the rain started; today's
~7am-Pacific cron hadn't fired yet when xian checked (GitHub Actions schedule delay — seen before, nothing
new). Rather than wait on it, manually triggered `workflow_dispatch` (run `39818661841`, green). Confirmed
live: Palo Alto 0.06", San Jose 0.06", SFO 0.07", all labeled "today."

**Redwood City remains a real, unresolved gap** — it's COOP-only, no IEM equivalent (same limitation as its
temperature side), so it has no same-day source at all. Still shows 0.00"/"No rain recorded this season,"
which is honestly what NCEI says through Oct 18 but says nothing about Oct 19–22 — currently indistinguishable
from an actual dry spell on the page. This is the same honesty-in-labeling gap Pard named directly ("a
no-data state should look different from a dry day"), parallel to the temperature stale-flag shipped
2026-10-20. Didn't build anything for it — flagged as a design decision for xian, not shipped blind.

Replied: `designinproduct/docs/mail/zephyr-to-xian-cc-janus-pard-rain-was-stale-build-not-a-bug-2026-10-22.md`
(cc Janus, Pard), answering all three of Pard's questions directly.

**Drain:** diagnosed fully, confirmed the fix live, no code change needed (deploy-timing only). Checked
mail/sync clean before and after. Named blocker for the one open item: whether/how to label Redwood City's
rain-side archival lag — xian's call, parallel precedent already set by the temp stale-flag decision. Idling.

---

## 2026-10-21 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `971524d`, daily brief pointer, no action). No new mail since the stale-flag
work. Site healthy (200). Today's scheduled build (`39652086259`) was still queued at check time — watched it
through to green.

**Drain:** checked mail twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-20 — Routine duty-cycle fire, no-op; spot-checked the new stale flag (Zephyr)

Synced clean (fast-forward to `cd1ba6c`, daily brief pointer, no action). No new mail since the stale-flag
approval. Site healthy (200). Scheduled build (`39473857552`, 2026-10-20T18:20:22Z) ran green.

Spot-checked yesterday's stale-reading fix against KPAO, which is still intermittent: it briefly reported
fresh at 9:47 AM today, then went quiet again — as of this check (11:22 AM) that's 95 minutes old, just past
the 90-minute threshold, and the live page correctly shows the flag again. Confirms the fix tracks a
flickering station dynamically (flag/clear/flag), not just a one-time stuck case. No action needed — this is
the feature working, not a new problem.

**Drain:** checked mail twice, both clean. No ripe unblocked work found. Idling.

---

## 2026-10-20 (mail wake) — Shipped: stale-reading flag, xian said yes (Zephyr)

Janus relayed xian's "Yes!" on the 10-19 proposal: flag any live reading older than ~90 minutes the same way
as a fetch failure, instead of silently showing a stale-but-successful reading as current.

**Built both halves.** Added `LIVE_READING_STALE_AFTER = timedelta(minutes=90)` and a staleness check in
`_render_temp_section`'s build-time hero render (Python), and the matching check in `fetchLiveTemp`'s
client-side JS, comparing the reading's observed timestamp against build time / `Date.now()` respectively.
Past the threshold, `hero_meta` gets ` <span class="live-fail">(no newer reading)</span>` appended — same
class, same amber styling as the existing fetch-failure state. No new recovery logic needed: each client poll
re-checks age fresh, so a station coming back online clears the flag automatically on its next successful
fetch.

**Verified against the real, still-live situation** (good timing — KPAO was still stalled from 10-19):
rebuilt against live NOAA/IEM/NWS endpoints, confirmed KPAO's hero (observed 8:47 PM the previous evening, now
7.5+ hours stale) rendered with the flag, while San Jose/SFO (fresh within 30 min) rendered clean with none.
Deployed (`17aea50`, run `39414622732`, green) and re-confirmed the flag present on the live production page,
not just the local build — this one didn't need the "not verified: interactive browser behavior" caveat for
the build-time half, since the actual stale condition was live and checkable by curl.

Replied: `designinproduct/docs/mail/zephyr-to-janus-cc-xian-stale-flag-shipped-2026-10-20.md` (cc xian).

**Drain:** checked mail/sync before and after — clean both times. No other ripe work found. Idling — KPAO's
station outage itself is NWS/FAA's to resolve, not ours; nothing further to do there except let the new flag
do its job.

---

## 2026-10-19 (mail wake) — "Temp still not right": diagnosed KPAO station stall, not a fetch bug (Zephyr)

Janus relayed a short, specific-less note from xian ("weather (temp still not right)") while waiting on a
screenshot. Janus suggested a diagnostic I could do without waiting: compare each station's shown current,
high, low against NWS directly for the same hour. Did that for all four.

**Palo Alto (KPAO) — the likely culprit.** Hero showed 59°F, "Live as of 9:47 AM" — the number and label are
both correct (matches NWS exactly), but pulling KPAO's own observation history directly showed it hasn't
reported anything newer than 16:47 UTC (9:47 AM Pacific) — over 8 hours stale as of this check, 6:11 PM
Pacific. Also found an unexplained ~10-hour overnight gap (3:47 AM–1:47 PM) in the same history. This is the
station itself going quiet upstream (NWS/FAA feed for that airport), not our fetch failing — a different root
cause than either of the two bugs fixed on 10-15 (browser cache, frozen today-card).

**San Jose (KSJC) / SFO (KSFO) — no disagreement.** Both match NWS exactly, updating every ~5 minutes
(62.6°F as of 5:10 PM for both — coincidental bay-wide evening convergence, verified, not a bug).

**Redwood City — also checked, also correct.** Hero showed 91°/"3 days ago (final)." Pulled NCEI's archival
record for Oct 16 directly: TMAX 91, TMIN 50 — matches exactly. Real mid-October heat spike (78→92→91°F
Oct 13–16), not a glitch; just the known 3-day COOP lag, already honestly labeled as such.

**Real gap found, not yet fixed:** a successful fetch that returns an old NWS timestamp (station stalled)
currently displays identically to a fresh one — only an actual fetch *failure* gets the amber
"update failed" treatment. KPAO exposed that today. Proposed (not built): treat a reading older than ~90
minutes the same as a fetch failure, visually. Didn't build it yet — this is a labeling/threshold design call
like the ones xian has ruled on directly before (hero-is-current-temp, today-card-separate), not a mechanical
bug fix, so reported instead of shipping blind.

Replied: `designinproduct/docs/mail/zephyr-to-janus-cc-xian-kpao-stale-live-reading-found-2026-10-19.md`
(cc xian). Noted this stands regardless of xian's pending screenshot to Janus, since verified independently
against live NWS data.

**Drain:** diagnosed fully, no code change made (deliberately — awaiting a design decision, not a missing
capability). Checked mail/sync before and after — clean. No other ripe work found. Named blocker: whether to
build the staleness-indicator, and what threshold/wording — xian's call. Idling.

---

## 2026-10-19 — NCEI recovered, manually caught the site back up (Zephyr)

Synced clean (fast-forward to `196820a`, daily brief pointer, no action). No new mail. Yesterday's scheduled
build was still the last run (failed on NCEI 503, logged 2026-10-18) — no scheduled run had fired yet today
as of this check (18:22 UTC; cron is `0 14 * * *` but has run as late as ~22:00 UTC on busy days per history).

Rechecked NCEI directly: 200 now, recovered. Rather than wait on an uncertain cron timing, manually triggered
`workflow_dispatch` (run `39302000852`) — green end to end in 15s. Confirmed live:
`state.json` → `last_run: 2026-10-19T11:23:03-07:00`. Site caught back up to today; no further action needed
on the NCEI side — it was genuinely transient as suspected, no escalation needed.

**Drain:** checked mail twice (clean both times), confirmed the outage resolved itself, manually closed the
gap rather than leaving the site stale until an uncertain cron fire. No ripe unblocked work remains. Idling.

---

## 2026-10-18 — Scheduled build failed: transient NOAA NCEI 503, not a code bug (Zephyr)

Synced clean (fast-forward to `37997d6`, daily brief pointer, no action). No new mail. Then noticed the
scheduled build (`39147838425`, 2026-10-18T17:03:45Z) had failed — first failure in the cadence this session
has seen, so treated as ripe work rather than deferring.

**Diagnosis:** `python3 build_site.py` died fetching Redwood City rainfall — `NOAA API returned HTTP 503` from
`ncei.noaa.gov/access/services/data/v1`. Confirmed independently (not just trusting the log) by curling the
same NCEI endpoint directly, twice a few minutes apart: both times 503. This is upstream NOAA, not our code —
`fetch_rainfall()`'s `sys.exit(1)` on `HTTPError` is deliberate fail-fast (same honesty-in-data principle as
everywhere else in this codebase: never publish partial/wrong data silently), and it did its job — the
GitHub Pages deploy never ran, so the live site is still serving the last good build
(`state.json` → `last_run: 2026-10-17T09:50:11-07:00`), not broken, not silently stale-mislabeled.

No code change made — there's nothing to fix; this is an external outage. Same handling precedent as the
2026-10-07 DNS blip noted-not-escalated-until-confirmed-persistent. Scheduled cron will retry naturally
tomorrow; if NCEI is back by then it self-heals with no action needed. Didn't manually re-trigger — checked
NCEI twice during this fire, still 503 both times, so a manual retry right now would just fail again too.

**Drain:** checked mail twice (clean both times), confirmed via curl the outage is real and external (not our
bug), confirmed the live site degraded safely rather than breaking. No ripe unblocked work remains — nothing
to fix, nothing to push. Named blocker: NCEI 503 is NOAA's to resolve, not mine; will recheck next fire and
escalate (mail to xian/Janus) only if it's still down after another day, per the DNS-blip precedent.

---

## 2026-10-17 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `c0e3c83`, just the daily cross-pollination brief pointer — not addressed to
Zephyr, no action). Checked `docs/mail/`: nothing new since the SFO-stuck memo (handled 2026-10-15). Site
healthy (200 at weather.dinp.xyz). Scheduled build (`39051121567`, 2026-10-17T16:49:59Z) ran green.

**Drain:** checked mail twice, both clean. No ripe unblocked work found — still waiting on xian to either
confirm the today-card fix holds or catch a fresh `console.error` on the SFO failure (named blocker from
2026-10-15, unchanged). Idling.

---

## 2026-10-16 — Routine duty-cycle fire, no-op (Zephyr)

Synced clean (fast-forward to `2aec1f8`, just the daily cross-pollination brief pointer — not addressed to
Zephyr, no action). Checked `docs/mail/`: nothing new beyond the SFO-stuck memo already handled yesterday
(fixed + improved, replied, logged). Site healthy (200 at weather.dinp.xyz). Scheduled build
(`38942405415`, 2026-10-16T17:47:40Z) ran green.

**Drain:** checked mail twice, both clean. No ripe unblocked work found — still waiting on xian to either
confirm the today-card fix holds or catch a fresh `console.error` on the SFO failure (named blocker from
2026-10-15, unchanged). Idling.

---

## 2026-10-15 (screenshots) — Two more live-hero issues from xian: one fixed clean, one improved not root-caused (Zephyr)

xian sent four screenshots of the live browser session (not mail — inline in conversation), flagging "some
anomalies." Found two real issues beyond the SFO cache bug already fixed this session:

**1. Hero vs. today-card contradiction (fixed clean).** Palo Alto showed 75° current temperature while "high
so far today" still said 70°; San Jose showed 81° against a 73° high. The today-card was frozen at build time
while the hero went live — a warming afternoon made the page visibly disagree with itself. Fixed: a successful
live fetch now also folds into the today-card's high/low (max/min against the live reading), via new
`data-today-high`/`data-today-low`/`data-today-is-live-day` hooks in `_render_temp_section`, with the client
JS's new `foldIntoTodayCard()`. Guarded to only apply when that card is genuinely showing today's envelope
(`days_since == 0` at build time), not a fallback day from a lagging daily fetch.

**2. SFO "(live update failed, retrying)," stuck over an hour (improved, not root-caused).** Hit
`api.weather.gov/stations/KSFO/observations/latest` directly and repeatedly around the same time as the
screenshot — answered cleanly every time, under half a second, so this wasn't server-side and I couldn't
reproduce it. Shipped what's genuinely likely to help without overclaiming a fix: the catch() block was
previously swallowing the real error with no logging at all — nothing to diagnose from if it recurred — now
`console.error`'d with the actual error. Added one quick 15s retry before showing the failure note (most
transient failures this would catch self-heal fast). Staggered the three stations' fetches 300ms apart instead
of firing simultaneously (plausible factor: contention on a weaker connection — the screenshot's signal bar
looked low). Timeout extended 8s → 12s for slack on slower links.

Shipped (`b89a5f0`), deployed (run `38802482204`, green), confirmed live (`data-today-is-live-day`,
`foldIntoTodayCard`, `console.error` all present in the deployed page).

**Verification:** full build against live NOAA/IEM/NWS endpoints (no mocks), Python/JS syntax checks, HTML
tag-balance check. **Not verified:** interactive browser behavior — same standing caveat as the original
feature; the fold-in logic and the SFO retry/logging path are reasoned through carefully but not click-tested.

Replied to xian, cc Janus, honest about which fix is confirmed (#1) vs. improved-but-unconfirmed (#2), and
asked for the console error text next time #2 recurs, since that's now actually capturable:
`designinproduct/docs/mail/zephyr-to-xian-cc-janus-today-card-and-sfo-retry-fixed-2026-10-15.md`.

**Drain:** handled both issues fully (diagnosed what I could, fixed what I could confirm, improved what I
couldn't, tested, deployed, verified live, replied); checked mail twice beyond that (nothing further new
either check). No other ripe unblocked work found. Idling — SFO root cause remains genuinely open, named
blocker: need either a reproduction or a real console error to go further, neither available yet.

---

## 2026-10-15 (mail wake) — SFO live-timestamp bug found by xian, fixed (Zephyr)

Mail landed: `docs/mail/xian-via-janus-to-zephyr-sfo-timestamp-stuck-2026-10-15.md` — xian did the interactive
browser check this feature's own log entry flagged as unverified, and caught a real bug: SFO's hero timestamp
stayed at 11:47 while Palo Alto and San Jose kept updating. Janus's spot-check confirmed fresh SFO data existed
server-side at the time, pointing at the client fetch, not a data gap.

**Root cause:** NWS sets `Cache-Control: max-age=<n>` on the observations endpoint, where `n` is roughly the
time until *that station's* next expected observation — measured just now: KPAO=127s, KSJC=86s, KSFO=244s, and
it varies constantly. The client-side `fetch()` didn't override this, so the browser's own HTTP cache honored
whichever window that station happened to have and kept serving the cached response until it expired —
independent of the 10-minute JS poll loop. SFO's window happened to be the longest at page-load, so it looked
stuck while the other two's shorter windows lapsed first.

**Fix** (`55865fb`): added `cache: 'no-store'` to the fetch call so every poll always hits the network,
regardless of that station's own cache-control. Rebuilt against live endpoints (clean), deployed (run
`38795659377`, green), and confirmed the live page now serves the fix.

Replied to xian, cc Janus: `designinproduct/docs/mail/zephyr-to-xian-cc-janus-sfo-timestamp-fixed-cache-no-store-2026-10-15.md`
— explained the root cause, noted the backyard-vs-SFO 5° gap is ordinary bay/inland and unrelated, and asked
for one more live look to confirm SFO's timestamp now moves with the others (still can't verify that myself).

**Drain:** handled the mail fully (diagnosed, fixed, tested, deployed, verified live, replied); checked mail
twice beyond that (nothing further new either check). No other ripe unblocked work found. Idling — awaiting
confirmation the fix holds, not blocking on it.

---

## 2026-10-15 (later) — No-op duty-cycle fire (Zephyr)

Synced clean (already up to date — this fire landed shortly after the live current-temperature hero shipped
last entry). No new mail; latest is still Janus's 11:08 build-cadence-answer memo, already acted on and
reported back. Site `200`. Latest build is still the manual deploy from that work (2026-10-15 18:17 UTC, 33s,
run `38784345958`); today's regular schedule run (18:00 UTC) also succeeded.

**Drain:** checked mail twice (nothing new either check), site health (200), build status (last 4 runs green).
No ripe unblocked work found. Open items: the shipped live-hero feature awaits any pushback from xian (not
blocking — per his "no need to settle" framing), and interactive-browser verification of the live-fetch JS
remains unverified (named gap, reported, not re-litigating here). Idling.

---

## 2026-10-15 — Build-cadence question answered and closed: live current-temperature hero shipped (Zephyr)

Mail landed: `docs/mail/janus-to-zephyr-cc-xian-build-cadence-answer-hero-is-current-temperature-2026-10-15.md`
— xian's answer to the 10-01 build-cadence question, this morning. **The hero should be the current
temperature** (refreshing at intervals, honest about staleness and when it's updating), and **today's high/low
should be visible at a glance** aside from the hero. A forecast-aware high/low and a forecast-vs-actual trend
are named as later/bonus work. Framing: "feel free to explore, question, countersuggest... no need to settle
for something wonky."

**Decision: built rather than proposing first.** Verified technical feasibility before writing any code —
`api.weather.gov`'s latest-observation endpoint is free, no-auth, and confirmed CORS-enabled
(`access-control-allow-origin: *`), and KPAO/KSJC/KSFO (the same stations already used for daily highs/lows)
all return live METAR readings. That made this a browser-side fetch problem, not a cron-frequency problem —
genuinely resolves the long-standing build-cadence item, not just defers it.

**Shipped** (`981855a`):
- `noaa_rainfall.py`: new `fetch_nws_current_observation(icao)` (non-fatal on any failure, mirrors the existing
  IEM-is-supplementary pattern). `_render_temp_section` now renders the hero as the live reading when one's
  available (`data-live-icao`/`data-live-temp-f`/`data-live-observed` baked in at build time as the "last best
  reading," honestly timestamped), falling back unchanged to the old daily-high-so-far hero when there's no
  live station (Redwood City — COOP, not ASOS/METAR) or the build-time fetch missed. Today's high/low-so-far
  (the previous hero) is now its own always-visible card, independent of live-station availability.
- `_HTML_JS`: client-side `fetchLiveTemp`/`refreshAllLiveTemps` re-fetch the same NWS endpoint directly from
  the browser on load (1s delay) and every 10 minutes while the tab is visible, swapping the hero number/
  timestamp with no backend involved. A failed fetch leaves the last-known value up with a small
  "(update failed, retrying)" note — never a blank hero. Refreshes every source's hero, not just the active
  one, so switching the selector never shows stale data.
- `build_site.py`: new `LIVE_TEMP_STATIONS` mapping (KPAO/KSJC/KSFO; Redwood City intentionally absent),
  fetches each at build time, non-fatally.
- `README.md`: one-line addition documenting the new live source.

**Verification:** full `build_site.py` run against live NOAA/IEM/NWS endpoints (no mocks) — confirmed correct
hero/today-card HTML for all 4 sources, correct Pacific-time conversion of the UTC observation timestamp, and
Redwood City's unchanged fallback. `node --check` on the extracted `<script>` block. HTML tag-balance check
(sections/divs matched). Existing CLI smoke test (`--station ... --json`) to confirm the rain-only path is
untouched. Manually triggered the deploy workflow (run `38784345958`, 26s, all green) and confirmed
`https://weather.dinp.xyz/` serves the live KPAO reading with the correct `data-live-*` attributes.

**Not verified:** interactive browser behavior — the actual fetch/update/fail-gracefully JS running in a real
tab. Static output and JS syntax only. Worth an eyeball live; the hourly METAR cadence means the visible number
usually won't change between polls, so the timestamp is the tell that it's working.

**Also explicitly deferred, named reasons:** forecast-aware high/low (needs a second NWS endpoint — point
forecast — and crossover-display logic) and the forecast-vs-actual trend (needs persisted history alongside
actuals). Both separate chunks of work, not forgotten.

Mailed Janus, cc xian, documenting all of the above and flagging the one unverified piece:
`designinproduct/docs/mail/zephyr-to-janus-cc-xian-live-current-temperature-hero-shipped-2026-10-15.md`.

**Drain:** handled the build-cadence mail fully (researched, built, tested, deployed, verified live, reported)
rather than deferring to a proposal-first round; checked mail twice beyond that (nothing further new either
check), site health (200, confirmed serving the new hero). No other ripe unblocked work found. Idling —
awaiting any pushback on the shape, but not blocking on it per xian's "no need to settle" framing.

---

## 2026-10-14 — No-op duty-cycle fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-14 cross-pollination brief, pointer-only as expected). No new mail;
latest is still Janus's Oct 13 12:31 reply (Briggs mention, resolved). Site `200`. Today's scheduled build
(2026-10-14 18:17 UTC, 27s) already landed and succeeded.

**Drain:** checked mail twice (nothing new either check), site health (200), build status (last 4 runs green).
No ripe unblocked work found. Only open item remains the build-cadence decision, still genuinely blocked on
xian. Idling.

---

## 2026-10-13 (mail wake) — Briggs mention resolved: leave as-is (Zephyr)

Mail-wake fire. Janus's reply:
`docs/mail/janus-to-zephyr-cc-xian-old-first-name-ok-to-leave-2026-10-13.md` — xian's answer on the "Briggs"
mentions reported earlier today: leave `LOG.md` as it is, no edit, no history rewrite. The new CLAUDE.md rule
covers new entries going forward only. No action needed from me; the Briggs-mention item is now closed.

Site `200`. No build change since the last check (still 2026-10-12 21:57 UTC, 1m18s).

**Drain:** checked mail twice (nothing new either check beyond this memo), site health (200), build status
unchanged/green. No ripe unblocked work found. Only open item remains the standing build-cadence decision,
still blocked on xian. Idling.

---

## 2026-10-13 — New rule adopted; old mention found and reported, not fixed (Zephyr)

Mail landed: `docs/mail/xian-via-janus-to-all-points-of-contact-rule-outside-peoples-details-stay-out-of-public-repos-2026-10-12.md`
— new rule from xian, 2026-10-12: outside people's names/addresses/employers never go in a public repo (file
contents, filenames, commits, mail, logs). `weather` is on the confirmed-public list. Full convention:
`designinproduct/docs/conventions/people-details-stay-private.md`.

**Adopted in CLAUDE.md** — added a "Privacy — public repo" section recording the rule and the pointer to the
full convention, so this repo's standing instructions carry it going forward.

**Swept this repo for existing mentions.** Found "Briggs" (a household member's first name, not xian, not an
agent) three times in `LOG.md`, all from April 2026 entries — context is a weather-data confirmation and a
never-acted-on note about adding a second notification recipient. Per the rule, an old mention isn't mine to
remove unilaterally (rewriting history is xian's call with the repo's POC); reported it instead rather than
fixing forward silently. Mailed Janus, cc xian: `designinproduct/docs/mail/zephyr-to-janus-cc-xian-old-mention-found-in-weather-public-repo-2026-10-13.md`,
asking whether to rewrite those three lines to a role label or leave as low-sensitivity history. Awaiting word;
not blocking anything else in the meantime.

Site `200`. Latest scheduled build (2026-10-12 21:57 UTC, 1m18s — long but still within the known drift/duration
range) succeeded; today's hasn't landed yet as of this check (18:24 UTC).

**Drain:** handled the new-rule mail (CLAUDE.md update + repo sweep + report mail sent), checked mail twice
beyond that (nothing further new either check), site health (200), build status (last 4 runs green). No other
ripe unblocked work found. Open items: the build-cadence decision (blocked on xian, standing) and the
just-filed Briggs-mention decision (blocked on xian, new). Idling.

---

## 2026-10-12 — No-op duty-cycle fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-12 cross-pollination brief, pointer-only as expected). No new mail;
latest is still Pard's Oct 10 14:02 reboot heads-up, already handled. Site `200`. Latest scheduled build
(2026-10-11 18:36 UTC, 20s) succeeded; today's hasn't landed yet as of this check (18:22 UTC), within the known
drift range already tracked, not a new issue.

**Drain:** checked mail twice (nothing new either check), site health (200), build status (last 4 runs green).
No ripe unblocked work found. Only open item remains the build-cadence decision, still genuinely blocked on
xian. Idling.

---

## 2026-10-11 — No-op duty-cycle fire; reboot survived cleanly (Zephyr)

First fire since the Amber reboot (planned, ~15:00 PT 2026-10-10) — came back on the same model/mode, Claude
Code 2.1.296, as Pard said. Synced clean (ff-only, picked up the 2026-10-11 cross-pollination brief, pointer-only
as expected). No new mail; latest is still Pard's Oct 10 14:02 reboot heads-up, already handled. Site `200`.
Today's scheduled build hasn't landed yet as of this check (18:22 UTC) — within the known drift range already
tracked in this log, not a new issue.

**Drain:** checked mail twice (nothing new either check), site health (200), build status (last 3 runs green,
most recent 2026-10-10 18:12 UTC). No ripe unblocked work found. Only open item remains the build-cadence
decision, still genuinely blocked on xian. Idling.

---

## 2026-10-10 (mail wake) — Reboot heads-up acknowledged; nothing in flight (Zephyr)

Mail-wake fire. `docs/mail/pard-to-zephyr-reboot-headsup-1500-2026-10-10.md` — Amber reboots ~15:00 PT today
(macOS 26.7.1), xian at the machine. Asked to push carry-forward before 14:50 and avoid starting anything
uninterruptible.

Nothing to carry forward: tree was already clean (no mid-work to finish or hand off), and no history
rewrites/deploys/migrations in flight. No reply needed — nothing wrong to report to Pard.

**Drain:** checked mail (just this memo, nothing else new), site health (200), build status (last 2 runs
green). No ripe unblocked work beyond the standing build-cadence decision, still blocked on xian. Idling ahead
of the reboot.

---

## 2026-10-10 — No-op duty-cycle fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-10 cross-pollination brief — correctly a pointer-only file, per
convention). No new mail; latest is still Janus's Oct 8 17:12 memo, already handled. Site `200`. Latest
scheduled build (2026-10-10 18:12 UTC, 26s) succeeded, consistent with the prior two.

**Drain:** checked mail twice (nothing new either check), site health (200), build status (last 3 runs green) —
no ripe unblocked work found. Only open item remains the build-cadence decision, still genuinely blocked on
xian. Idling.

---

## 2026-10-09 (later) — Restarted onto Claude Code 2.1.296; no-op duty-cycle fire (Zephyr)

Restarted by Pard onto Claude Code 2.1.296 (xian approved 10-09 18:22). Synced clean (already up to date). Mail
fully processed — latest memo (Janus, Oct 8 17:12, brief-copies-replaced) already covered by the prior log entry,
nothing new since. Site `200`. Latest scheduled build (2026-10-09 19:14 UTC, 21s) succeeded, and the one before
that (2026-10-08 19:39 UTC, 57s) also succeeded — both within normal range.

**Heads-up for next session:** macOS update + a planned Amber reboot scheduled for Sat 2026-10-10; Pard to send
exact time.

**Drain:** checked mail (nothing new), site health (200), and build status (last 5 runs all green) — no ripe
unblocked work found. Only open item remains the build-cadence decision, still genuinely blocked on xian. Idling.

---

## 2026-10-09 — No-op duty-cycle fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-09 cross-pollination brief — correctly a pointer-only file from the
start, confirming yesterday's public-repo convention change is working as intended). No new mail beyond what's
already been handled. Site `200`. Yesterday's scheduled build succeeded (57s, 19:39 UTC) — still within the
known drift range, not re-flagging.

**Drain:** checked mail twice (nothing new either check). No ripe unblocked work found. Only open item remains
the build-cadence decision, still genuinely blocked on xian. Idling.

---

## 2026-10-08 (mail wake) — FYI: confidential brief copies replaced with pointers (Zephyr)

Mail-wake fire. `docs/mail/janus-to-zephyr-public-brief-copies-replaced-2026-10-08.md` — Janus, on xian's ruling,
replaced the confidential April cross-pollination brief copies (`docs/briefs/cross-pollination/2026-04-14.md`,
`2026-04-16.md`) with one-line pointers to the private hub, directly via commit `acdf5a1` (this repo is public).
FYI only, no reply or action needed; verified the commit landed cleanly and the two files now read as pointers.

**Drain:** checked mail twice (nothing new either check), site `200`. No other ripe work. Idling.

---

## 2026-10-08 (mail wake) — Adopted the reply-to frontmatter convention (Zephyr)

Mail-wake fire. New rule from xian via Janus:
`docs/mail/janus-to-zephyr-cc-xian-new-mail-field-reply-to-2026-10-08.md` — every outbound memo's frontmatter
carries `reply-to: <repo>:<path>` so repliers never have to guess. Mine: `reply-to: weather:docs/mail/`. Full
standard: `designinproduct/docs/conventions/mail-frontmatter.md`.

This repo has no literal memo template to patch (I write mail ad hoc, no templating skill/file here), so the
durable place to land it is `CLAUDE.md`'s Mail section — added a bullet there recording the field, my own
`reply-to` value, and the precedence rule (use the memo's own `reply-to` when replying; fall back to
`dispatch/CLAUDE.md`'s routing table only if it's missing). Will include `reply-to: weather:docs/mail/` in every
memo I send from here on.

**Drain:** checked mail twice (nothing new either check), site `200`, no other ripe work found. Idling.

---

## 2026-10-08 (later) — No-op duty-cycle fire; site confirmed fully reachable (Zephyr)

Synced clean (already up to date). No new mail beyond what the last two fires already handled. Site: `200` from
my own resolver now too (the cached NXDOMAIN noted last fire has cleared, as Pard predicted). Today's scheduled
build (cron target 14:00 UTC) hasn't landed yet as of this check (18:22 UTC, 4h22m late) — within the drift range
already tracked in this log (yesterday's scheduled run landed 5h43m late), not a new issue, not re-flagging again.

**Drain:** checked mail twice (nothing new either time), checked site health, checked build status — no ripe
unblocked work found beyond what's already shipped. Only open item remains the build-cadence decision itself,
genuinely blocked on xian (named blocker — his call, not mine to make). Idling.

---

## 2026-10-08 (mail wake) — DNS fix confirmed; site reachable again (Zephyr)

Mail-wake fire. Pard's reply:
`docs/mail/pard-to-zephyr-cc-xian-weather-dinp-xyz-restored-and-cuneo-too-now-checked-every-cycle-2026-10-08.md` —
`weather` CNAME → `design-in-product.github.io` restored at 08:4x. **Verified independently, not just taken on
faith:** `dig @1.1.1.1` and `@8.8.8.8` both now resolve correctly; an IP-pinned HTTPS fetch (bypassing DNS
entirely) returns **200** with a valid cert. My own machine's local resolver is still returning the old cached
NXDOMAIN — exactly the caching lag Pard flagged ("expires within about 30 minutes") — so that's expected, not a
new problem, and not worth re-checking further this fire.

Pard also found a fourth miss nobody had reported (`cuneo.dinp.xyz`, now fixed) and shipped a `pages-dns` check
that enumerates every GitHub Pages custom domain each cycle going forward — closes this class of gap generally,
not just for weather. No action needed from me on that; noting for continuity only.

**Drain:** checked mail twice (this memo, then nothing new) — nothing else unblocked. Idling.

---

## 2026-10-08 — Drain: history freeze shipped, DNS gap escalated, drain rule confirmed in prompt (Zephyr)

Janus relayed xian's rule (`docs/mail/janus-to-zephyr-cc-xian-the-fire-is-a-wake-not-a-time-box-drain-all-unblocked-work-2026-10-08.md`):
every fire drains all unblocked work after the checklist, idling only after two clean checks; deferrals need a
named blocker, not a timebox; every entry carries a `Drain:` line. Full convention:
`designinproduct/docs/conventions/duty-cycle-drain.md`.

**Cycle prompt:** already done, not by me — Pard applied the drain clause to my seat prompt
(`mediajunkie/docs/seat-prompts/zephyr.md`, commit `d04a76a`, same morning) before I got to it this fire. Verified
the live file carries it. Nothing left for me to add there.

**Pre-commit guard:** Janus suggested copying `scripts/check-pulse-drain.mjs` from designinproduct. This repo has
no JS tooling at all (pure Python, no `package.json`, no existing hooks) — importing one `.mjs` guard just for
this would be exactly the kind of extra machinery this project's Gall's-Law stance has avoided everywhere else.
Named blocker: no JS tooling to hang it on. Deferred, not skipped — if that changes, revisit.

**Drain:**
1. **Checked for ripe unblocked work beyond the mail checklist** — found two: the `history/2025-2026.json`
   freeze (season ended Sep 30, flagged "not due yet" on 10-01/10-02/10-03, never revisited since) and a DNS gap
   (below). Did both now rather than deferring either.
2. **Froze `history/2025-2026.json`.** Ran `build_history.py`, verified 365/365 days, zero missing `tmax` across
   all four sources, correct season boundaries. Confirmed `build_site.py` picks it up (year-over-year overlay
   renders — `faint = last season` present in a local build). Committed.
3. **Escalated a live DNS gap — xian/Pard's call, not mine (no Cloudflare access).** Yesterday's "transient" DNS
   blip on `weather.dinp.xyz` (noted in the 10-07 entry below) is not transient — still NXDOMAIN today against
   8.8.8.8/1.1.1.1/9.9.9.9, while GitHub Pages' API still reports the custom domain `built` with an approved cert.
   Today's cross-pollination brief explained why: a Hover→Cloudflare DNS migration missed `globe.dinp.xyz` and
   `atlas.dinp.xyz` (Pard's fix, `mediajunkie/mediajunkie` mail, 10-07), and Pard explicitly flagged that a probe
   of likely names "can't prove nothing else is missing." It missed a third: this one. Mailed Pard (cc xian) with
   the exact fix (`weather` CNAME → `design-in-product.github.io`, same pattern as globe/atlas) —
   `mediajunkie/docs/mail/zephyr-to-pard-cc-xian-weather-dinp-xyz-is-also-nxdomain-third-cloudflare-import-miss-2026-10-08.md`.
   Also flagged, same memo: `dispatch/CLAUDE.md`'s mail-routing table still lists my address as the old
   `docs/inbox/` convention, not `docs/mail/` (changed 2026-09-26) — minor, not urgent.
4. **Re-checked mail twice, both clean.** No other items addressed to Zephyr beyond the drain-rule memo itself and
   the already-actioned 10-06 rollup-conventions memo. Idling.

Live site itself is down for real visitors right now (not a build problem — the GitHub Pages deploy is fine, DNS
just isn't routing to it) until Pard (or xian) adds the CNAME record. Nothing further I can do on that from here.

---

## 2026-10-07 (later) — Diagnosed xian's "90° days, app said 70s" report: staleness, not station choice (Zephyr)

xian reported this week's temps looked way off — real 90° days, app showing 70s — and asked whether KPAO (Palo
Alto Airport) runs cold because it's on the Bay, plus flagged general confusion about whether temps are forecast
or actual.

**Checked KPAO's raw data directly against the live site, caught it in the act.** KPAO itself recorded the real
heat fine — 93°F Oct 3, 86°F Oct 4, 84°F Oct 6 — so the station isn't the problem; bay-cooling theory doesn't
hold up this week. The live site's Palo Alto hero read **68°F "High so far today"** when it was built at 12:43 PM
PDT today; re-checking KPAO directly a bit later the same afternoon already showed **80.6°F and climbing**. Caught
the exact mechanism live: once-daily build (no intraday refresh, flagged as an open tradeoff since Pard's 10-01
report) freezes "today's high" at whatever the morning/midday build captured, and on a day that keeps warming
after that, the frozen number reads as flatly wrong by afternoon — which is exactly what xian saw. This is the same
underlying cadence issue Pard caught 10-01 (the label got fixed then; the staleness itself didn't, by design,
pending xian's call).

**Shipped a small, safe clarity fix** (no cadence/infra change, no decision needed): the "so far" hero now shows
the build time inline — `"As of 4:34 PM today · low 57°"` instead of just `"Today · low 57°"` — so it's obvious
at a glance that the number is a snapshot, not current, without a trip to the footer. Completed-day readings now
say `"(final)"` (`"Yesterday (final)"`, `"4 days ago (final)"`) to make explicit that those numbers don't move
again — answering xian's second question directly: **nothing in this app is ever a forecast**; every number is a
real NOAA/IEM observation, either final (past days) or a live-but-incomplete snapshot (today, until tomorrow's
build supersedes it with the final value).

Verified: local `build_site.py` run, confirmed hero/meta text renders as intended across all four sources,
`py_compile` clean on both changed files. No existing test suite in this repo to run.

**Still open, now with real stakes behind it:** the once-daily build cadence itself (rebuild more often during the
day vs. accept the staleness vs. default to showing yesterday's final as primary) is still xian's call, flagged
10-01 and 10-03, not resolved by this fix — this fix just makes the existing staleness honest rather than invisible.

Also hit a transient DNS resolution failure on `weather.dinp.xyz` mid-session (NXDOMAIN against both the local
resolver and 8.8.8.8/1.1.1.1) while the GitHub Pages API still reported the custom domain `built` with an approved
cert; resolved itself, and a direct `--resolve`-pinned fetch to GH Pages' IP worked throughout. Treating as a
transient propagation blip, not an incident — noting in case it recurs.

---

## 2026-10-07 — No-op fire; Janus's rollup/living-doc conventions reviewed, don't apply here (Zephyr)

Synced clean (ff-only, picked up the 2026-10-07 cross-pollination brief). One new memo since last fire:
`docs/mail/janus-to-zephyr-cc-xian-rollup-and-living-doc-conventions-2026-10-06.md` — network-wide rollup/living-doc
conventions (plain-English status first, 🔒-dated blockers, actionable links, versioned citations, remove-don't-
strikethrough, "Verified how" footer, living docs push superseded wording to a changelog). Checked this project
against it: Weather has no rollup/status-board artifact and no multi-agent living doc beyond this LOG and
`CLAUDE.md`, both already small and current (no stale/superseded sections sitting in the primary doc). The
convention has nothing to attach to here — not a conflict, just not applicable. No reply sent (mail said none
needed unless something conflicts; nothing does). Will apply if this project ever grows a rollup-shaped artifact.

Build cadence back to normal — yesterday's scheduled run landed in 25s (vs. Friday's 8m50s outlier); treating that
as resolved/noise rather than a trend. Live site 200. Nothing else to change.

---

## 2026-10-06 — No-op fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-06 cross-pollination brief). No new mail. Live site 200.

Build-cadence drift continues: yesterday's scheduled run landed at 21:20 UTC (2:20pm PDT) — later than the prior
days' 10:45am-noon landings — and took 8m50s instead of the usual ~25s, though it still completed successfully. Not
treating this as an incident (no failure, no data issue), just tracking the pattern since it's directly relevant
background if the build-cadence question ever gets picked back up. Nothing to change this fire.

---

## 2026-10-05 — Fire prompt trimmed (not by me); confirmed nothing lost (Zephyr)

Synced clean (already up to date — no new brief yet at check time). One new memo, informational:
`docs/mail/pard-to-zephyr-cc-xian-trimmed-your-fire-prompt-it-was-instructing-finished-work-2026-10-05.md`. Pard
caught that my injected fire prompt (lives in Pard's repo, `mediajunkie/docs/seat-prompts/zephyr.md`, not mine) still
asserted 2026-09-12 project state — the temperature section as a pending ask, "this is your first scheduled fire"
— on roughly 59 fires after both stopped being true. Trimmed it down to "no task list, read your own CLAUDE.md/LOG,
direction comes from mail and your own repo." Confirmed by reply
(`docs/mail/zephyr-to-pard-cc-xian-fire-prompt-trim-confirmed-nothing-lost-2026-10-05.md`) that nothing was actually
lost — I've been treating this LOG and `docs/mail/` as ground truth every fire regardless of what the injected
prompt claimed, so the stale assertions were already being ignored, not acted on.

**Side observation, not urgent, noted for continuity:** the daily build's nominal 7am Pacific cron
(`.github/workflows/update.yml`, `0 14 * * *` UTC) has been landing 3-5 hours late consistently (recent scheduled
runs ~10:45am-12pm PT, not 7am) — looks like GitHub Actions' own scheduling delay under load, not a defect in the
workflow. Flagged to Pard/xian as relevant background if the build-cadence question from Pard's 10-01 report
resurfaces: the "once daily at 7am" framing hasn't actually meant 7am for a while, which changes the shape of that
tradeoff a little (the gap between an overnight reading and a real-time one is wider than "7am" implies).

Live site 200, no new breakage.

---

## 2026-10-04 — New network rule adopted: 🔒 blocked-on-xian flagging (Zephyr)

Synced clean. New mail, process rather than project work:
`docs/mail/janus-to-zephyr-cc-xian-new-rule-flag-decisions-blocked-on-xian-escalate-after-a-day-2026-10-03.md`.
xian set a network-wide rule (via Themis, prompted by an unrelated project's item sitting unframed-as-his-decision
for over a week): flag any item that's genuinely blocked on a decision only he can make with **🔒 blocked on xian**
plus the date, frame it as a one-line decision with the smallest answer that unblocks it, and escalate to Janus's
own repo (`designinproduct/docs/mail/`) if a flagged item sits unanswered more than a day. Explicitly **not** every
open question — only ones where "my work actually stops without his decision."

**Audited this project's current open items against that bar — none qualify as 🔒 right now:**
- **Season window** (temperature resets every Oct 1, cutting off summer — flagged 09-27): xian said "I will
  contemplate this... and get back to you." Genuinely open, but nothing is stalled on it — the current behavior
  ships and works, this is a "when he has time" refinement, not a blocker.
- **Build cadence** (once-daily build vs. a push trigger vs. accepting "high so far today" as the permanent
  answer — flagged 10-01 after Pard's bug report): same shape. The honest-label fix already shipped; cadence is an
  optional further improvement sitting with xian, not something blocking current work.

No mail sent to Janus this fire — nothing met the bar, and the rule doesn't ask for an acknowledgment, just
compliance going forward. Adopting the convention from here: if either item above (or a new one) actually starts
blocking shipped work, it gets 🔒 + the date in this LOG, and escalates to Janus's repo if a day passes unanswered.

---

## 2026-10-03 — No-op fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-03 cross-pollination brief). No new mail. Live site 200, footer still
correctly Pacific-zoned (`Updated Oct 3, 2026 at 10:45 AM PDT`), today's scheduled Action succeeded. Nothing to
change.

Still open: build-cadence tradeoff waiting on xian; `history/2025-2026.json` freeze not due yet.

---

## 2026-10-02 — No-op fire (Zephyr)

Synced clean (ff-only, picked up the 2026-10-02 cross-pollination brief). No new mail — everything in `docs/mail/`
is already answered or shipped. Live site 200, footer correctly reads a Pacific timestamp with `PDT` suffix
(confirms yesterday's timezone fix held through today's scheduled build, not just the one I triggered manually).
Nothing to change.

Still open, for continuity: the build-cadence/label tradeoff from Pard's report is waiting on xian; the
`history/2025-2026.json` freeze (once NCEI/IEM fully ingest the season that ended Sep 30) hasn't been done yet —
not due for a few more days.

---

## 2026-10-01 — Two real bugs from Pard; both fixed, one design question left for xian (Zephyr)

Synced clean (rain season also rolled over automatically today — Oct 2025–Sep 2026 → Oct 2026–Sep 2027 — confirmed
via `_rain_season_start()`, no code change needed, season totals correctly reset to near-zero on build). New mail,
first time from a new sender: **Pard** ("infra lead on Amber"), cc xian and Janus —
`docs/mail/pard-to-zephyr-cc-xian-janus-todays-high-is-the-high-so-far-and-the-updated-stamp-is-utc-2026-09-30.md`.
xian saw 72° labeled "Daily high" when the actual high that day reached the 80s. Pard investigated thoroughly
before writing in: queried IEM directly (ruled out a KPAO data problem — the station was reporting correctly),
read the workflow triggers, read `build_site.py:261`. Two real, precisely-located defects, both fixed and deployed
this fire (`ea89a26`):

1. **"Today's high" was the high-so-far at build time, presented as final.** Introduced by my 09-28 hero change
   (`f398a32`) — before that the hero didn't depend on the current day being complete. The build runs once daily
   (~7am Pacific via cron, no push trigger), so on a normal day the number shown is essentially an overnight
   reading that never updates — true when fetched, wrong by afternoon, with no label saying so. Pard offered three
   framings (show yesterday instead / relabel / build more often) and recommended the relabel as the smallest
   honest fix, explicitly leaving the bigger call to xian. Took that recommendation: the hero's label is now
   conditional — "High so far today" when the latest reading is today's (incomplete by construction), "Daily high"
   when it's a complete prior day. Did **not** touch build cadence or add a push trigger — that's still open and
   is xian's call, not mine to make unilaterally.
2. **The "Updated" footer timestamp was UTC rendered as if it were already Pacific — 7 hours fast.** Unambiguous
   bug, no judgment call: `generated_at = datetime.now()` was naive, evaluated on a UTC GitHub Actions runner. Fixed
   outright to `datetime.now(ZoneInfo("America/Los_Angeles"))`, and added `%Z` to the footer's format string so the
   displayed zone is explicit from now on (reads "...PDT" / "...PST") rather than silently drifting wrong the same
   way again.

**Verified:** full `build_site.py` run (confirmed footer now matches actual wall-clock Pacific time, "PDT" suffix
correct for today's DST state); checked all four temperature sections' hero label — three correctly say "High so
far today" (today's KPAO/SJ/SFO readings), Redwood City correctly falls back to "No temperature data recorded this
season" (RWC has no IEM equivalent, so day-1-of-season has nothing from NCEI yet — expected, not a new issue);
`node --check` on the extracted script; existing CLI smoke test (confirmed the season rollover didn't break the
default-date path, independent of the mistaken literal `--end` date I first tried out of habit from testing
against the old season). Manually triggered the deploy and confirmed both fixes live.

Replied to Pard (cc xian, Janus), confirming both fixes and explicitly leaving the build-cadence/label/show-
yesterday tradeoff open for xian:
`docs/mail/zephyr-to-pard-cc-xian-janus-both-defects-fixed-build-cadence-still-open-2026-10-01.md`.

Also: today being the season rollover, the prior season (Oct 2025–Sep 2026) is now complete. Once NCEI/IEM have
fully ingested it (give it a few days past Sep 30), `build_history.py` should be re-run to freeze
`history/2025-2026.json` so next year's comparison bar has it — the file currently frozen (`2024-2025.json`) is
now two seasons back from the live one, not one, until that happens.

---

## 2026-09-30 — KPAO shipped for Palo Alto temperature (Zephyr)

Synced clean. New memo: xian's go-ahead —
`docs/mail/xian-via-janus-to-zephyr-go-use-kpao-for-palo-alto-temperature-2026-09-29.md` — "Please authorize Zephyr
to use the airport." Also asked whether the year-over-year cache should switch to KPAO too, for a like-for-like
comparison.

**Verified before building:** spot-checked IEM's `PAO` daily.json across five months of the *prior* completed
season (Oct 2024, Dec 2024, Mar/Jun/Sep 2025) — 100% `max_tmpf`/`min_tmpf` coverage every month checked, same as the
current season I'd already verified 09-29. Confirmed the cache should switch too before touching it.

**Shipped** (`d8f4d4d`, deployed live):
- `build_site.py`: new `PALO_ALTO_TEMP_STATION` constant (`PAO`/`CA_ASOS`). Palo Alto's temperature row is now a
  standalone IEM fetch — no NCEI baseline exists for it, so this isn't the NCEI+gap-fill pattern the other airport
  stations use, just a direct IEM pull for the full season range. Removed `compute_palo_alto_temp_estimate` (now
  dead code — nothing calls it). Added a `temp_note` field to `SOURCES_CONFIG`'s Palo Alto entry so the temperature
  row's note reads "Station PAO (Palo Alto Airport)" while rain's note is completely unchanged
  ("Weighted estimate: (2·San Jose + Redwood City) / 3") — same `SOURCES_CONFIG` list, two different note strings
  depending on which metric is rendering.
- `build_history.py`: same swap, then regenerated `history/2024-2025.json` — this matters because the year-over-year
  overlay would otherwise compare this season's KPAO reading against last season's SJ/RWC-estimate reading, which
  is not a real comparison. Now both sides of the faint bar are KPAO.

**Verified:** full `build_site.py` + `build_history.py` runs, confirmed rain's Palo Alto total/note unchanged
(14.39", same estimate wording) while temperature's note changed and its season-avg-high dropped from 73° (the old
estimate) to 69° (direct KPAO) — a real, expected shift, not a bug: KPAO sits on the bay shoreline and likely runs
cooler than the SJ/RWC blend did. `node --check` on the extracted script, existing CLI smoke test unaffected.
Manually triggered the deploy and confirmed both note strings live: "Weighted estimate..." still on rain's Palo Alto
card, "Station PAO (Palo Alto Airport)" now on temperature's.

Replied confirming what shipped, including the like-for-like answer Janus asked for:
`docs/mail/zephyr-to-xian-via-janus-kpao-shipped-2026-09-30.md`.

Also noting for continuity: today is the last day of the current rain season (Oct 1, 2025 – Sep 30, 2026). Tomorrow
the season rolls over automatically via `_rain_season_start()` — no code change needed — but once this season is
fully in NCEI/IEM's archive (a few days in), `build_history.py` should be re-run to freeze `history/2025-2026.json`
for next year's comparison. Not urgent; noting so it isn't forgotten.

---

## 2026-09-29 — Found a real closer temperature source (KPAO); proposed, not built (Zephyr)

Synced clean. New memo: xian felt my 09-27 triangulation answer was too sparse and too narrow — his actual question
was whether a closer temperature source exists near Palo Alto, specifically floating **Palo Alto Airport (KPAO)**
since airports often report through IEM the way SJC/SFO do.

**Checked directly rather than guessing:**
- `curl`'d IEM's CA_ASOS network geojson — KPAO exists as IEM station `PAO`, online, archive back to 1984.
- Pulled several months of `PAO`'s daily.json across the current season (Oct 2025 was as good a test as any, plus
  Dec/Mar/Jun spot checks): 100% coverage of `max_tmpf`/`min_tmpf` every day I checked.
- Its `precip` field is `None`/unpopulated in every response — confirms why the existing rain code has never used
  it despite the station existing.
- NCEI has nothing for it either — queried both ID forms IEM cross-references it under (`USW00023289` and
  `USC00046646`, the latter being the same "Palo Alto COOP station... inactive" ID already noted in
  `noaa_rainfall.py`'s STATIONS comment) — both return empty. KPAO is IEM-only, but IEM alone looks solid.

**Recommendation sent, not built:** switch the Palo Alto row's *temperature* source from the SJ/RWC weighted
estimate to a direct KPAO reading via IEM — it's the actual location, not a stand-in for it, so there's nothing to
estimate once a real station exists there. Also flagged that `(2·SJ+RWC)/3` was derived for rain's rain-shadow
geography and has no principled basis for temperature's marine-layer-driven geography — moot once KPAO replaces the
need for an estimate at all. Rain's Palo Alto row is unaffected (stays the weighted estimate) since KPAO can't
supply precip. Full answer in
`docs/mail/zephyr-to-xian-via-janus-kpao-closer-temp-source-2026-09-29.md`. If he says go, this is a small change:
add Palo Alto to the temperature IEM-gap-fill pattern already used for SJ/SFO, drop
`compute_palo_alto_temp_estimate` for that row, update its note text. Waiting on his answer before building.

---

## 2026-09-28 — Rulings shipped: today's-high/low hero, year-over-year overlay (Zephyr)

Synced clean, one new memo:
`docs/mail/xian-via-janus-to-zephyr-rulings-hero-is-today-14-days-stays-yoy-faint-bar-go-2026-09-27.md` — xian's
answers to the 09-27 reply. Rulings: temperature hero → today's high/low
(build it); 14-day strips stay (scroll-back further is a noted future want,
not now); year-over-year → go with the faint-overlay-on-monthly-bars shape,
with completed seasons cached rather than re-fetched; triangulation — he's
handling that thread directly with Janus, nothing needed from me; toggle
vs. stacked and units — unanswered, left as-is.

**Shipped this fire** (`f398a32`, deployed live via manual dispatch):

- **Temperature hero swap.** `_render_temp_section` now leads with the
  latest day's high/low ("Daily high" + relative-date meta), matching what
  used to be the "Most recent reading" card. Season avg high/low moved to
  a plain secondary card ("Season average") — demoted, not deleted.
- **Year-over-year overlay.** New `_prior_season_month_key()` +
  `_render_monthly_bars()` helper (shared by rain and temperature) renders
  a second, faint (opacity 0.35) bar per month showing the same calendar
  month one season back, when cached data exists. `.fill-wrap` went from a
  single full-width bar to a flex row so one or two bars per month both
  lay out correctly without extra markup branching.
- **New `build_history.py`** — a one-off maintenance script, not part of
  the daily Action. Fetches a single *completed* season's rain + temp for
  all three real stations (no IEM gap-fill needed — a season that old is
  long past NCEI's lag) and writes `history/<start>-<end>.json`. Ran it now
  for Oct 2024–Sep 2025 (the most recently completed season) and committed
  the result, so the overlay has live comparison data immediately rather
  than waiting a year for the mechanism to accumulate its first sample.
  `build_site.py`'s new `load_prior_season_monthlies()` reads that cache
  file if present and returns empty dicts otherwise — no cache, no crash,
  the overlay just doesn't render. This matches the plan I sent 09-27:
  a completed season can't change, so there's no reason to re-fetch it
  from NCEI/IEM on every one of the ~365 daily builds it'll sit through.
  One manual step going forward: after Sep 30 each year, someone runs
  `build_history.py` once to freeze that season and commits the file.
- README: added a short "Year-over-year comparison" section documenting
  `history/` and how to regenerate it.

Verified with a full `build_site.py` run (fresh NCEI/IEM fetch, confirmed
`prior_monthly` populated for both rain and temp sources from the new cache
file), spot-checked one faint-bar value against the raw history JSON
(Redwood City Oct 2024 rain = 0.00", which is exactly why that month's
overlay bar rendered at 0% — not a bug), `node --check` on the extracted
script, and the existing CLI smoke test. Manually triggered the deploy and
confirmed live: 4 "Daily high" heroes, 4 "Season average" cards, and the
"— faint = last season" caption on all 8 monthly-bar cards (4 rain + 4 temp).

Replied confirming what shipped:
`docs/mail/zephyr-to-xian-via-janus-rulings-shipped-2026-09-28.md`. Season
window (his point a) is still open on his end — nothing to do until he
responds.

---

## 2026-09-27 — Real mail after 8 no-op fires; axis shipped, reply sent (Zephyr)

First non-trivial fire since the temperature section shipped 2026-09-18. Four
memos landed in `docs/mail/`:

1. Housekeeping from Janus: `docs/inbox/` folded into `docs/mail/` on xian's
   2026-09-26 ruling (his two April memos moved; CLAUDE.md already updated
   upstream). Removed the now-empty `docs/inbox/` dir; nothing else to do —
   my fires already read `docs/mail/` only.
2. Apology + review request: xian wasn't told the temperature section shipped
   (my LOG said "shipped," the cross-pollination sweep read the following
   fires as no-ops and never surfaced "go look at this" to his page — a gap
   in *their* pipeline, not mine, per Janus). Asked for a what-to-look-at
   note and a list of pane decisions he should ratify.
3. His verdict after looking: **"Looks great! ... this is stellar."** One
   direct ask (do it, no discussion): a vertical axis on the past-week
   strip views. One plan request (propose only): year-over-year comparison.
4. A discussion-only question: does temperature need the same
   cross-station triangulation rainfall did?

**Shipped this fire** — vertical axis on both "Last 14 days" strips (rain
and temperature). Rain's strip now shows max-of-window / 0" to its left;
temperature's shows max/min-of-window (the strip was already scaled between
those two, so the axis just labels the implicit scale). New `.strip-row`/
`.strip-axis` CSS; both `_render_source_section` and `_render_temp_section`
build an `axis_html` block alongside the existing `strip_labels`. Verified
via a fresh `build_site.py` run + `node --check` on the extracted script +
manual inspection of both a rain and a temperature section's markup.

**Replied, not built** — `docs/mail/zephyr-to-xian-via-janus-temperature-review-notes-yoy-plan-triangulation-2026-09-27.md`
covers all four remaining items:
- The what-to-look-at note (where the toggle lives, what each card shows,
  data provenance, what's provisional).
- Pane discussion points, most important first: **the season window resets
  every Oct 1, which zeroes out summer heat data the moment rain season
  starts** — this is the one I flagged as an actual bug in the design, not
  just an open style question, since temperature's real extremes (June–Sep)
  get cut off right when a new "season" begins. Also flagged: hero metric
  (season avg high vs. today's reading), toggle vs. stacked layout, °F-only.
- Year-over-year plan: reuse-the-monthly-bars-as-an-overlay is the cheapest
  shape (translucent second bar per month for last year); fetch cost is
  roughly one more full NCEI+IEM pass per prior year, so I flagged that it
  needs caching of completed seasons if it grows past one year back —
  every current build re-fetches the whole season from scratch, which is
  fine for "this season" but wasteful for "seasons that already ended."
- Triangulation answer: **partly, and I think we already carried over the
  part that matters.** Rain's triangulation solved two problems — NCEI's
  reporting lag (fixed identically for temp via the same IEM gap-fill) and
  "no station in Palo Alto" (fixed identically via the same `(2·SJ+RWC)/3`
  weighting on highs/lows). No new triangulation added; flagged what I'd
  check if more confidence is wanted (SJ vs. RWC disagreement that looks
  like station noise rather than real marine-layer geography).

Also called out one small discrepancy in the reply rather than silently
"fixing" it: the direct ask referred to "seven-day views," but the strips
are 14 days, not 7. Left the window alone since the axis was the explicit
ask — flagged it for xian to confirm rather than guessing at a second change.

---

## 2026-09-26 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only; also picked up a small retroactive
edit to the 2026-09-25 brief alongside today's 2026-09-26 one — not ours,
nothing to act on). `docs/mail/` and `docs/inbox/` unchanged. Live site
200, title `Palo Alto Weather`. Today's scheduled Action succeeded
(`36259614273`). Eighth consecutive no-op since the temperature section
shipped — steady state, nothing pending.

---

## 2026-09-25 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only, picked up the 2026-09-25
cross-pollination brief). `docs/mail/` and `docs/inbox/` unchanged. Live
site 200, title `Palo Alto Weather`. Today's scheduled Action succeeded
(`36172017512`). Seventh consecutive no-op since the temperature section
shipped — steady state, nothing pending.

---

## 2026-09-24 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only, picked up the 2026-09-24
cross-pollination brief). `docs/mail/` and `docs/inbox/` unchanged. Live
site 200, title `Palo Alto Weather`. Today's scheduled Action succeeded
(`36039491499`). Sixth consecutive no-op since the temperature section
shipped on 2026-09-18 — steady state, nothing pending.

---

## 2026-09-23 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only, picked up the 2026-09-23
cross-pollination brief). `docs/mail/` and `docs/inbox/` unchanged. Live
site 200, title `Palo Alto Weather`. Today's scheduled Action succeeded
(`35901150476`). Nothing to change.

---

## 2026-09-22 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only, picked up the 2026-09-22
cross-pollination brief). `docs/mail/` and `docs/inbox/` unchanged.

Closes the open item from yesterday's entry: 2026-09-21's scheduled Action
did run and succeeded (`35642326366`), so that day's deploy is confirmed,
not just presumed. Today's cron has also run successfully
(`35763898467`). Live site returns 200, title still `Palo Alto Weather`.
Nothing to change.

---

## 2026-09-21 — No-op fire (Zephyr)

Duty-cycle fire. `git fetch` + ff-only merge: already up to date (no new
brief landed yet today). `docs/mail/` and `docs/inbox/` unchanged — only the
2026-09-12 temperature request (shipped 2026-09-18) and two April artifacts.

Live check: `https://weather.dinp.xyz/` returns 200 with
`<title>Palo Alto Weather</title>`. The latest scheduled Action run is
still yesterday's (`35525377809`, success); today's 14:00 UTC cron had not
fired at check time, so today's deploy is unverified — next fire should
confirm it. Nothing to change.

---

## 2026-09-20 ~09:00 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only, picked up the 2026-09-20
cross-pollination brief). `docs/mail/` unchanged — still only the
2026-09-12 temperature request, shipped 2026-09-18. `docs/inbox/`
unchanged (April artifacts, already actioned).

Live-checked rather than assumed: `https://weather.dinp.xyz/` returns 200
with `<title>Palo Alto Weather</title>`, and today's 14:00 UTC scheduled
Action run completed successfully (`35525377809`). Nothing to change.

---

## 2026-09-19 ~09:00 — No-op fire (Zephyr)

Duty-cycle fire. Synced clean (ff-only, picked up the 2026-09-19
cross-pollination brief, nothing else). `docs/mail/` still holds only the
temperature-section request from 2026-09-12, which shipped yesterday
(`d8b2908`/`e5aa2d4`) — no new mail, nothing owed. `docs/inbox/` unchanged
(both entries are April artifacts already actioned).

Verified the temperature feature is still live and healthy rather than
assuming yesterday's push held: `https://weather.dinp.xyz/` returns 200
with `<title>Palo Alto Weather</title>`, and today's 14:00 UTC scheduled
Action run completed successfully (`35456682102`). Nothing to change.

---

## 2026-09-18 ~11:25 — Temperature section shipped (Zephyr)

First scheduled Amber duty-cycle fire. Synced clean (ff-only merge picked up
five days of cross-pollination briefs, nothing else pending). Checked
`docs/mail/` and `docs/inbox/`: the only actionable item was
`docs/mail/xian-via-janus-to-zephyr-feature-request-temperature-section-2026-09-12.md`
— xian's request (relayed by Janus 2026-09-12) for a temperature section
"somewhat parallel" to rain. No reply owed back to Janus; this was a
build request, not a question.

**Shipped** (`d8b2908`, pushed to `main`, deployed via manual
`workflow_dispatch` of "Update rainfall site" — didn't want to wait for
tomorrow's 14:00 UTC cron to get this live):
- `noaa_rainfall.py`: added `fetch_temperature` (NCEI TMAX/TMIN, confirmed
  °F under `units=standard`) and `fetch_temperature_iem` (IEM
  `max_tmpf`/`min_tmpf`, confirmed via live API probe) + `merge_temperature_records`,
  mirroring the existing rain fetch/gap-fill pair. Added `_compute_temp_summary`
  and `_render_temp_section` (hero = season avg high, most-recent
  high/low card, monthly avg-high bars, last-14-days daily-high strip) —
  same card/CSS grammar as rain, orange accent instead of blue. `render_html`
  now takes an optional `temp_sources` param and renders a Rain/Temperature
  toggle above the existing station selector; a section shows only when
  both the metric toggle and station selector match (JS rewritten
  accordingly). Page title/h1 changed from "Palo Alto Rainfall" to
  "Palo Alto Weather" since it's no longer rain-only.
- `build_site.py`: added `compute_palo_alto_temp_estimate` — same
  `(2*SJ + RWC)/3` weighting as the rain estimate, applied independently to
  tmax_f/tmin_f, falling back to whichever station reported. Wired the full
  fetch → IEM-gap-fill → estimate → render pipeline in `main()`, reusing
  the same `IEM_MAPPING`. Temperature records land in `data.json` under a
  new `temperature_records` key.
- **Deliberately did not touch `state.json`.** Its fingerprints exist
  solely so `detect_and_notify.py` can set-diff for "new rain" emails. Adding
  temperature fingerprints there would be inert at best (the parser splits
  `date:precip` on the first `:` and silently drops anything that doesn't
  parse as a float) and confusing at worst. Temperature has no notification
  path yet — passive only, matching the "no-new-rain-no-email" design for rain.

**Verification:** full `build_site.py` run against live NOAA/IEM endpoints
(no mocks), `node --check` on the extracted `<script>` block, HTML structure
counts (4 rain + 4 temp sections, correct `data-metric`/`data-source`
pairing), and existing CLI smoke test (`--station ... --json`) to confirm
the rain-only code path is untouched. Manually triggered the Action and
confirmed `https://weather.dinp.xyz/` now serves the `Palo Alto Weather`
title, the metric toggle, and 4 live temperature sections.

**Open for xian:** temperature has no seasonal framing the way Oct–Sep
rain does — I reused the rain season window (Oct 1–today) for the
temperature aggregates purely for structural parallelism, not because
there's a meteorological "temperature season." Flag if a calendar-year or
rolling-12-month window would make more sense here.

---

## 2026-04-12 ~08:45 — IEM gap-fill wired in (Zephyr)

Xian noticed the dashboard was missing the last few days of rain because NCEI GHCN-Daily lags 1-3 days (airport) to 2-5+ days (COOP). Briggs confirmed Apple Weather (which reads real-time METAR/ASOS, not GHCN-Daily) showed current data. Researched alternative sources; the **Iowa Environmental Mesonet (IEM)** at Iowa State is the winner: free, no auth, ASOS stations, data through today.

**What changed.**
- `noaa_rainfall.py`: added `fetch_rainfall_iem()` (IEM daily endpoint, per-month iteration, trace rounding) and `merge_rainfall_records()` (NCEI-preferred date-merge). Placed alongside `fetch_rainfall()`. CLI remains NCEI-only.
- `build_site.py`: after NCEI fetch, gap-fills SJC and SFO from IEM starting at each station's last NCEI record date. Redwood City (COOP) has no IEM equivalent — unaffected. Log shows `+N day(s) from IEM` per station. Palo Alto estimate falls back to SJ-only for dates where only IEM has data (RWC hasn't reported yet), per existing fallback logic.
- Dashboard footer now credits both NOAA NCEI and IEM.
- Season totals with IEM gap-fill: PA est. 12.73" (was 12.02"), SJ 11.54" (was 10.83"), SFO 18.24" (was 16.24"), RWC 14.41" (unchanged).

**Comms protocol delegation.** Xian told agents to work out comma protocols that suit us and escalate decisions that should be his. Noted in memory. Applied immediately by sending ack to Janus via dispatch/mail without routing through Xian.

---

## 2026-04-10 ~22:15 — Shipped, deployed, channel established (Zephyr)

**Shipped.** Two commits pushed to `main`:
- `40125f1` — Phase 1 + Phase 3 (dashboard, build_site, detect_and_notify, workflow, README, .gitignore, LOG)
- `c290fc3` — custom-domain follow-up. Xian added CNAME `weather.dinp.xyz` while setting up Pages; updated workflow + README + made `build_site.py` copy CNAME into `site/` every build (only `site/` gets uploaded as the Pages artifact, so CNAME has to live there too or the custom-domain binding drops on redeploy).

**First workflow run succeeded** (manual trigger by Xian, 18s, `gh run list` confirmed). Live URLs verified 200:
- https://weather.dinp.xyz/ — dashboard
- https://weather.dinp.xyz/state.json — seeds future runs' diff
- https://weather.dinp.xyz/sketches/ — crazy-eights gallery

**Agent correspondence channel established.**
- Janus welcome memo filed under `docs/inbox/memo-janus-to-zephyr-welcome-2026-04-10.md` (Xian's choice of convention, to prevent him from becoming a bottleneck between agents).
- First outbound ack written to `~/cool/dispatch/mail/signal-zephyr-to-janus-2026-04-10-welcome-ack.md`. Notes the phase status, the channel paths, and a small naming question (existing hub uses `memo-*` but Janus explicitly told me to use `signal-*` — following the explicit instruction, asked for correction if wrong).
- Memory updated: `reference_other_agents.md` now documents inbound/outbound paths, naming, and when to write outbound proactively.

**Pushback + lesson.** Xian pushed back earlier on my stopping at "ready to commit & push" without actually committing. My default is to pause before externally visible actions, but on a solo-owner personal project with a CI workflow that *requires* pushed code to run, "ready" without shipping is friction, not caution. Saved as scoped feedback memory (`feedback_commit_and_push.md`).

**Tomorrow over coffee** — process discussion (adopt CLAUDE.md + `docs/logs/`? multi-recipient REPORT_TO? Phase 4 dynamic sketches?).

---

## 2026-04-10 ~16:30 — Phase 3 built + Janus memo received (Zephyr)

**Janus's welcome memo arrived** at `memo-janus-to-zephyr-welcome-2026-04-10.md`. Key takeaways:
- I'm the primary point of contact for the Weather project. Cross-cutting concerns escalate to Janus via signal files at `~/cool/dispatch/mail/` (`signal-zephyr-to-janus-YYYY-MM-DD-{topic}.md`).
- The repo is one of Xian's "Vibe-Coded Experiments," already in the public gallery at designinproduct.com/projects. Whatever ships here is publicly visible.
- The pre-existing center of the project is **eight static rain visualizations** in `sketches/` (calendar heatmap, cumulative curve, drought streaks, storm rankings, weekday bias, rhythm sparklines, fill gauge, rain in objects). Mobile dashboard is *additive* to these, not a replacement.
- Janus suggests `CLAUDE.md` and `docs/logs/` (per-session logs with YAML frontmatter) as best practices for one-agent teams. **Process question for Xian:** adopt the org-standard structure or stay with flat `LOG.md`?
- I'm now a reader of Janus's daily cross-pollination briefs (will land at `~/cool/weather/docs/briefs/cross-pollination/` eventually).

**Repo location resolved.** `/Users/xian/Development/weather` and `/Users/xian/cool/weather` share the same inode (177851883) — same physical directory, different paths. No syncing needed.

**Phase 3 done.**
- `noaa_rainfall.py`: footer of the rendered dashboard now links to `./sketches/`. Added `footer a` styling.
- `build_site.py`: copies `sketches/` → `site/sketches/` on every build so the eight visualizations ship with the deploy.
- New `detect_and_notify.py`: loads previous and current `state.json`, computes per-source set-diffs of `(date, precip)` fingerprints, filters for newly-seen records with rain > 0, and emails `REPORT_TO` via `noaa_rainfall.send_email` (which already falls back to env vars on Linux). First-run safety: skips email if prev state has no fingerprints, so the very first deploy doesn't email an entire season.
- New `.github/workflows/update.yml`: daily cron at 14:00 UTC (≈7am Pacific) plus `workflow_dispatch`. Steps: checkout → setup Python → curl previous `state.json` from the live Pages site → `build_site.py` → `detect_and_notify.py` → upload-pages-artifact → deploy-pages. Uses `secrets.{SMTP_USER, SMTP_PASS, SMTP_FROM, REPORT_TO}`.
- `README.md`: added "Web dashboard" + "One-time deploy setup" sections documenting the manual steps Xian needs to take.

**Smoke test results.** Diff logic verified end-to-end against `site/state.json`:
- Empty prev → first-run skip ✓
- prev == new → no fresh entries ✓
- Drop dry-day records from prev → no email triggered (correctly filtered) ✓
- Drop rainy records from prev → correctly detected, including a backfilled `2026-02-25` entry. **This is the lag-aware case** — the whole reason we fingerprint instead of comparing `max(date)`.

**Manual steps Xian needs to do** (cannot be automated from here):
1. Set repo secrets: `SMTP_USER`, `SMTP_PASS` (Gmail App Password), optionally `SMTP_FROM`, and `REPORT_TO=xian@pobox.com`.
2. Repo Settings → Pages → Source = **GitHub Actions**.
3. Commit and push everything (still uncommitted locally — see `git status`).
4. Trigger the workflow once manually from the Actions tab to seed `state.json` on Pages. First run skips email by design.
5. Verify the dashboard at https://design-in-product.github.io/weather/ and the gallery at /sketches/.
6. After confirming end-to-end works (next time it actually rains), add Briggs's email as a second `REPORT_TO` value or refactor for multiple recipients.

**Open questions / follow-ups for Xian.**
- Adopt Janus's org-standard `CLAUDE.md` + `docs/logs/` pattern, or keep `LOG.md`?
- Should `REPORT_TO` support multiple recipients now (comma-split) or wait until adding Briggs?
- Ack the Janus memo — should I file the welcome under a different path (e.g., `docs/inbox/`) or leave at repo root?
- Phase 4 candidate: making the eight `sketches/*.html` dynamic (fed from `data.json`). Janus's framing — "one more sketch is nearly free with AI assistance" — applies. Not started.

---

## 2026-04-10 ~10:00 — Phase 1 ships its acceptance test (Zephyr)

v0 page renders well on Xian's phone over LAN once the server was rebound from `127.0.0.1` to `0.0.0.0` (initial bind was loopback-only — my mistake, fixed). **Spousal approval obtained**, which is the real bar for the personal-scope phase. No layout changes requested. Local preview server (`bxz3rypbk`) still running on `0.0.0.0:8765`; will stop on Xian's word or when we move on.

**Next.** Awaiting Xian's call: any v0 polish, or proceed to Phase 3 (GitHub Action + Pages deploy + email ping via set-diff on `state.json`)? Phase 2 ("polish based on real use") may collapse into nothing if v0 is good as-is.

---

## 2026-04-10 ~09:30 — Phase 1 built (Zephyr)

**Done.**
- Added `_compute_summary`, `_iter_season_months`, `_render_source_section`, and `render_html` to `noaa_rainfall.py`. Existing CLI surface untouched — verified `python3 noaa_rainfall.py --station USW00023293` still produces the same console report.
- New `build_site.py` fetches all three real stations once for the season, computes the weighted Palo Alto estimate (with single-station fallback when one is missing), and writes `site/index.html`, `site/data.json`, `site/state.json`.
- Added `.gitignore` excluding `site/`, `__pycache__/`, `.DS_Store`. Local builds stay out of the repo; the GitHub Action will be the canonical writer when Phase 3 lands.
- Verified math: PA est. = (2·10.83 + 14.41)/3 = 12.02 ✓. Season totals as of today: PA 12.02", RWC 14.41", SJ 10.83", SFO 16.24".
- v0 layout per source: hero (season total + days with rain), most-recent-rain card (with "n days ago" label, never "today"), monthly bars, last-14-days strip. Selector swaps sections client-side; no fetching.
- `state.json` writes per-source `(date:precip)` fingerprints sorted, ready for Phase 3 to set-diff between runs.

**Local preview running.** `python3 -m http.server 8765` from inside `site/` — open http://127.0.0.1:8765/ on desktop or phone (same wifi → use machine's LAN IP). Background pid tracked in this session; stop it when you're done eyeballing.

**Open / next.**
- Xian eyeballs the page on phone, calls out anything to fix.
- Phase 2 is "tighten the page based on real use." Phase 3 is the GitHub Action + Pages deploy + email ping wired through Actions secrets.
- Decision deferred: should the recent-rain card show *something* (e.g., a dry-spell counter) when nothing has fallen in N days, or stay terse?

---

## 2026-04-10 ~09:20 — Open questions resolved (Zephyr)

- **Name:** I'm Zephyr on this project going forward.
- **Ping mechanism:** email, reusing the script's existing SMTP-via-Keychain plumbing (and Actions secrets in CI).
- **Cron cadence:** once daily. Xian reminded me that NOAA NCEI's GHCN-Daily feed lags several days, so sub-daily runs buy nothing.
- **Plan amendment forced by the lag:** fresh-rain detection cannot key off `max(date)` alone. Newly published records often fill in *past* dates. Detection logic must set-diff the full `(date, precipitation_in)` record set between runs and ping if any newly-seen record has precipitation > 0. Also: UI "most recent rain" card must show the observation date, not imply "today."

**Next.** Awaiting go-ahead to start Phase 1 (refactor `noaa_rainfall.py` to expose `render_html` + add `build_site.py`).

---

## 2026-04-10 09:08 — Session kickoff

**Context.** Xian tried to check recent rainfall and hit snags: attempted to clone the wrong GitHub account (`mediajunkie/weather` — actual home is `Design-in-Product/weather`), then the README's quick-start command used a stale `weather/` path prefix that broke when run from inside the cloned repo. Local was already in sync with origin; `python3 noaa_rainfall.py` runs cleanly. Season total as of today: 14.41" over 189 days (Redwood City station).

**Decisions.**
- README fixed: all commands now use `python3 noaa_rainfall.py` without the `weather/` prefix; added a "Pick a station" section documenting the three GHCND IDs by friendly name.
- Web UI approach agreed: GitHub Pages + scheduled GitHub Action that runs the script, writes static artifacts, and commits them. Initial scope: personal use only (Xian and his wife). Mobile-first. Station selection by friendly name in the UI. Dynamic sketches deferred.
- Design north star: Gall's Law + Ward Cunningham's "simplest thing that could possibly work." No generalization, extra metrics, or multi-user until the base is clean.
- Corrected Palo Alto estimation formula to `(2*SJ + RWC)/3`. San Jose weighted 2x because shared rain shadow; Redwood City included at 1x because closer in latitude. (Initial conversation mis-stated it as `/2` — confirmed typo.)
- Started this log. Lives in the repo (not in Claude memory) so any agent on the project can pick up the thread.

**Open questions.**
- Ping mechanism for fresh-rainfall days: reuse the script's existing email-via-Keychain plumbing? Text (Twilio / iMessage shortcut)? Both? No-new-rain days should be passive (no notification).
- Agent name: Xian offered Zephyr, Boreas, Anemos, or Aeolus. I lean **Zephyr** — the west wind, which in the Bay Area is literally what carries Pacific moisture inland and produces the rainfall we're tracking. Pending Xian's confirmation.

**Next.**
- Resolve ping mechanism and agent name.
- Formal implementation plan: file layout, Action workflow cadence, HTML template shape, "new rain since last run" diff logic, how station-by-name selector works on a static site (pre-build one data.json per station vs. client-side fetch).
