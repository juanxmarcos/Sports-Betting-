# Sports Betting Doyen — Recommended Parlays of the Day (strict path gated; labelled estimates shown)

**Update, issue #47 (2026-11-17): estimated mode.** The owner approved showing up to five clearly
labelled *estimated* parlays a day alongside the strict path below, which is unchanged. See
[section 11](#11-estimated-parlays-of-the-day-issue-47). When neither a verified nor an estimated
parlay qualifies, the homepage says so in one line.

**Status: stage 1 (issue #33).** The backend can now publish a real parlay, but only when every
gate in section 7 passes for that exact combination. Today two gates are closed (no free source of
combined bookmaker prices; joint-calibration evidence too small), so the homepage still says
"No verified parlays today". Sections 1–6 are the stage-0 record (#7, #27) and still apply.

**Stage 0 record.** Since issue #27 the homepage *is* "Recommended Parlays of the Day" (single picks
moved to `#/picks`), and it says **"No verified parlays today."** Doyen publishes no parlays, because two things a trustworthy
parlay needs do not exist yet. This document records the audit behind that, the rules a parlay
would have to meet, and the plan for getting there.

## 1. Feasibility audit (2026-11-13)

| Question | Finding |
|---|---|
| Is there a bookmaker-quoted parlay price? | **No.** The Odds API (free tier), ESPN and football-data.co.uk return single-market prices per event. None returns a price for a combination, or says whether a bookmaker accepts one. |
| Can one bookmaker be shown to price every leg? | **Partly.** Each pick stores every bookmaker's quote for its market (`evidence_json.all_prices`), so a bookmaker common to all legs can be found. Only the pick's own best price has a timestamp in the export; per-bookmaker timestamps are in the `odds` table. |
| Is the leg identity reliable? | **Yes.** Each pick has a stable `rec_id` and `event_id`, teams, market, selection and line. |
| Is there a joint-probability model? | **No.** Doyen has one probability per selection. Nothing models how outcomes in different games move together. |
| Are the leg probabilities proven live? | **Not yet.** The live record has 3 published picks and 0 settled. Backtests support the price-versus-sharp-consensus method for single club-soccer bets, not for combinations. |
| Is there a multi-leg track record? | **No.** No parlay has been paper-traded, so no joint calibration can be measured. |
| How often would legs even exist? | **Rarely.** On the audit date there were 2 active picks, on different days, in the same competition, with best prices at two different bookmakers. |

One structural point matters more than the rest. A Doyen pick is a pick **at one bookmaker's
price**: the edge is that this quote is longer than the sharp, margin-free consensus. A parlay
is one bet slip at one bookmaker. The other legs would be taken at that bookmaker's price, which
is usually not the best one and usually below fair value. So a parlay built from good straight
picks is often a worse bet than the picks themselves.

## 2. The arithmetic (`sbi/parlays.py`, unit-tested)

For legs that are **independent** and priced at **one** bookmaker:

- Combined decimal odds = product of the leg odds.
- `P(all legs win)` = product of the leg probabilities.
- `EV per unit = P(all legs win) × parlay odds − 1`.

Leg EVs are never multiplied or added. Two legs at +10% and +8% give a parlay EV of +18.8%
(`1.10 × 1.08 − 1`), not 0.8% and not 18%. Two negative-EV legs always give a negative-EV parlay.

The independence assumption is the weak point. If the legs are positively related, the true
joint probability differs from the product, and the bookmaker either refuses the combination or
prices it below the product. The same goes for error: if each leg's probability is 3% too high,
a three-leg joint probability is about 9% too high.

## 3. What a published parlay would have to satisfy

1. **Legs:** 2 to 6 (issue #27; was 2 or 3). Each is already a published straight pick, status `active`, starting today
   (local calendar day), with a quote inside the freshness limit in `sbi/odds_policy.py`.
   No leg is added, and no threshold is lowered, to make a parlay possible.
2. **No known link between legs:** different games, no shared team or player, different
   competitions. Same-game parlays are excluded outright. This is a temporary safety filter.
   Passing it means "no known link", not that the legs are independent: outcomes in different
   competitions can still be related, and the screen is no evidence that they are not.
3. **One bookmaker:** the same bookmaker (not just the same owner group) quotes every leg's exact
   selection. Legs priced at different bookmakers are never combined.
4. **A real combined price:** that bookmaker's own quote for the combination. *Not available.*
5. **A supported joint probability:** calibration evidence for multiplied leg probabilities, or a
   joint model. *Not available.*
6. **Positive value at the combined price**, using 4 and 5. High combined odds alone are never a reason.
7. **Volume:** at most 1–2 per day. Zero is the normal result.

Rules 1–3 and the value check at the product of one bookmaker's leg prices are implemented as
screens. Each run counts what was checked and why it was excluded, and writes that to the
`parlays` block of `docs/data/doyen.json`:

```json
{"date": "2026-11-13", "status": "not_published", "headline": "No verified parlays today",
 "recommendations": [],
 "blockers": [{"key": "combined_quote", "text": "…"}, {"key": "joint_calibration", "text": "…"}],
 "audit": {"straight_picks_seen": 2, "usable_legs_today": 0, "combinations_checked": 0,
           "passed_leg_screens": 0, "excluded": {"leg: not scheduled today": 1}}}
```

`recommendations` is always empty in stage 0, even when a combination passes every screen. The
block carries counts only: no legs, bookmakers, odds or probabilities. The front end has no
parlay card renderer, so nothing in the data file can make a recommendation appear.

## 4. Staged plan

| Stage | What | Needs | Status |
|---|---|---|---|
| 0 | Honest empty state, audit counts, tested arithmetic and leg screens, this document | — | **Done** (issue #7) |
| 1 | **Shadow ledger.** Store every combination that passes the leg screens in an append-only table, unpublished, at the product of one bookmaker's leg prices. Settle them. Measure hit rate against the multiplied probabilities. | First, a written evaluation plan (how calibration will be estimated, the sample size needed, what result would count as support); owner approval; no added cost | Proposed, not started |
| 2 | **Combined-price source.** A zero-cost, permitted way to confirm a bookmaker's quote for the combination. | A data source. None of the current free feeds has one; scraping bet slips is not acceptable | Blocked |
| 3 | **Publication.** Cards, expanded details and immutable snapshots, only for combinations that meet every rule in §3. | Stages 1 and 2, with evidence reviewed by the owner | Not started |

Stage 2 may never be possible at zero cost. **Owner decision (PR #14 review, 2026-11-13):**
Doyen does not publish illustrative parlays as recommendations, and never presents a computed
product of leg prices as an executable bookmaker quote. A product-of-legs price may be used
only inside an unpublished shadow ledger, labelled as computed.

## 5. Snapshot design for stage 3 (not built)

Published parlays would follow the same rules as straight picks: never edited, never deleted.

- `parlays`: `parlay_id`, `published_at`, `date`, `bookmaker`, `parlay_odds`, `parlay_odds_retrieved_at`,
  `parlay_odds_source`, `joint_prob`, `joint_method`, `ev`, `method_version`, `is_paper`.
- `parlay_legs`: `parlay_id`, `rec_id`, `event_id`, `market`, `selection`, `line`, `leg_odds`,
  `leg_odds_retrieved_at`, `leg_prob`, `kickoff_utc`.
- `parlay_updates` (append-only): `parlay_id`, `checked_at`, `status` (`active`, `leg_stale`,
  `leg_withdrawn`, `withdrawn`, `settled`), `note`.

A parlay with a withdrawn or stale leg is marked, not rewritten or replaced. The same set of
legs is never published twice on one day.

## 6. Risk wording

Parlays are higher-variance and win less often than single picks. Every leg has to win, the
bookmaker's margin is paid on every leg, and a small error in each probability compounds. Any
parlay Doyen ever shows would be paper-traded research, never a guarantee and never a reason
to stake more.


## 5. Homepage card contract (issue #27)

The homepage shows at most 5 parlay cards for the current **America/New_York** day. A card is
rendered only when **all** of the following hold. The rules live in `sbi/parlays.py`
(`card_problem`, `shown_cards`) and are applied again in the browser (`parlayProblem` in
`docs/assets/doyen.js`); `tests/test_parlay_cards.py` checks that both sides agree case by case.

- The `parlays` block has `status: "published"`, `blockers: []` and today's date. In stage 0 the
  block always has blockers, so the homepage shows the one-line empty state.
- Each recommendation: `parlay_id`, `date` (today), `status: "active"`, `bookmaker`, 2–6 `legs`.
- Each leg: unique `event_id`, `title`, `selection`, sport in Soccer/NFL/NBA/Tennis,
  `status: "active"`, a timezone-aware `start_utc` on today's date that has not started yet.
- `quote`: `kind: "bookmaker_combined"` (one bookmaker's own price for the whole combination, never a
  product of best prices from different books), the same `bookmaker`, a non-empty `source`,
  `decimal_odds > 1` and a timezone-aware `quoted_at` on the same New York day, not in the future (section 7.4;
  30 minutes before #37, 150 minutes before #53).
- Anything missing, unknown, or flagged `mock`/`test` is rejected. Mock fixtures render only in tests
  that set `window.__DOYEN_ALLOW_MOCK`, and each such card is labelled "Mock data · testing only".

Each card shows the legs (game, market, selection, start time), the bookmaker, the combined odds,
a **$10 illustrative bet amount** (editable; nothing is placed or paid) and the **potential payout =
stake × combined decimal odds, including the stake**, rounded to the cent. It is not expected value
and not a probability; net profit, if ever shown, is stake × (odds − 1) and labelled separately.

The homepage loads only `docs/data/parlays.json` (about 1 KB, written by `site.build` with the
same block as `doyen.json`); other routes load the full research file on demand.


## 7. Stage 1: gates, fallback path and freshness (issue #33)

Run `python -m sbi parlay-research` for the current numbers (writes `reports/parlay_research.md`
and `data/analysis/parlay_calibration.json`; read-only, no network).

### 7.1 Combined-price sources (pages read 2026-11-16)

| Source | Combined price? | Cost / status |
|---|---|---|
| The Odds API (in use) | No. Single-market endpoints only; no parlay or bet-builder endpoint | free plan in use |
| ESPN, football-data.co.uk (in use) | No | free |
| OpticOdds Parlay API (`POST /parlay/odds`) | Yes, across sportsbooks | licence via sales; no public price or free tier found. **Not enabled** |
| OddsBlaze same-game-parlay endpoint | Yes, per sportsbook (US books) | from $299/month per a third-party review, "no free tier". **Not enabled** |
| SportsGameOdds | No (client multiplies leg odds) | n/a |
| A bookmaker's own bet slip | Yes | free, **manual owner entry only**; never scraped |

No legally usable, no-cost source qualifies. The paid options are listed for the owner's
information; enabling one needs the owner's separate approval and is not done here.

### 7.2 Gates (all must pass, per combination)

1. **Leg screens** (unchanged, section 3): 2–6 active published picks starting later today, fresh
   prices, different events, competitions and teams, one bookmaker prices every leg, positive value.
2. **Verified combined quote** (`sbi/parlay_quotes.py`): the owner records the price shown on that
   bookmaker's bet slip with
   `python -m sbi parlay-quote --bookmaker Unibet --odds 5.10 --legs <id>,<id> --source "Unibet bet slip"`
   (`--dry-run` verifies without recording; pick ids are listed in `reports/parlay_research.md`).
   It is accepted only if every leg is a current usable pick, the bookmaker quotes every leg in
   Doyen's stored prices, the combined odds are within 0.85–1.02 × the product of that bookmaker's
   leg prices (outside that band: wrong legs, a boost or correlation pricing, so it is rejected for
   review), and `quoted_at` is timezone-aware and on the same New York day (section 7.4). Records in
   `data/parlay_quotes.json` are append-only.
3. **Joint calibration** (`sbi/parlay_calibration.py`, criteria fixed in code before any result):
   at least 200 disjoint settled two-leg combinations, observed joint wins within the 95% band of the
   multiplied probabilities (|z| ≤ 1.96), legs calibrated too, and the evidence must cover each leg's
   competition and the number of legs. **Current evidence:** walk-forward test-season selections
   (`data/backtest/bets_test.csv`) give 66 combinations, 6 joint wins against 6.52 predicted
   (z = −0.22, phi = −0.04): consistent with independence, far too few, six club leagues only,
   two legs only. Live picks so far are all UEFA Nations League, which it does not cover.
4. **Positive value at the quoted price**, and the card contract (section 5 of #27).
5. **Exposure:** a straight pick appears in at most one published parlay (best value first); at most 5.

When a gate is closed, `blockers` names it and `audit.excluded` counts where each combination stopped.

### 7.3 Shadow ledger

Every combination that passes the leg screens is appended by the scheduled run to
`ledger/parlay_shadow.csv` (first sighting per day, legs and bookmaker; never edited), with the
product of that bookmaker's leg prices labelled `computed_product_not_a_quote`. It is not shown on
the site. Its settled rows are the live record that can, over time, add to the calibration evidence.

**Evaluation plan.** Shadow and backtest combinations are scored with the same test as gate 3. The
gate opens only when the pre-registered criteria pass on settled combinations that cover the leagues
and leg counts being published. Changing a criterion needs new out-of-sample evidence and owner review.

### 7.4 Freshness

- **Rule (issue #53, replaces #37's 150 minutes; two runs a day since #63):** the site is rebuilt
  **twice a day** by `daily.yml`: a morning run (`47 10 * * *` = 5:47 AM EST / 6:47 AM EDT) and an
  evening run (`47 22 * * *` = 5:47 PM EST / 6:47 PM EDT). Cron is UTC, so in daylight saving time both
  land one hour later in New York; that is accepted. Each slot has backup crons (morning `29 12 * * *`,
  `13 14 * * *`; evening `29 23 * * *`, `13 1 * * *`) that exit early, with no Odds API call and no
  commit, when **that slot** (morning = before 2 PM New York, evening = after) already succeeded that
  New York day (`data/last_daily_run.json`, `sbi/run_marker.py`). A morning success never skips an
  evening backup. A combined quote counts from `quoted_at` until the first leg starts, provided it was
  quoted on the **same New York day**. A quote from a previous New York day never counts. The browser
  applies the same rule (`PC.quoteRule` and `parlayProblem` in `docs/assets/doyen.js`);
  `tests/test_parlay_freshness.py` and `tests/test_twice_daily.py` cover the schedule, the per-slot
  backup skip logic and both limits.
- **Morning and evening runs (issue #63).** The morning run settles yesterday's games, builds and
  records today's parlays and builds the 3-day previews. The evening run settles games already
  finished today, refreshes prices, rebuilds the previews and may **add** estimated parlays, recorded
  append-only, built only from games that have not started and are not in a parlay recorded earlier
  that day. A parlay recorded in the morning is never rebuilt, changed or repriced; the evening only
  fills what is left of the day's cap of 5 cards (`MAX_CARDS`), so the daily volume does not grow.
  The free Odds API allowance is split: the morning run spends at most half of the day's allowance,
  the evening run the rest (`sbi/sources/odds_api.py: budget`).
- **Why it changed.** GitHub skipped most 2-hourly scheduled runs on 2026-11-17 (only 04:30 and 16:04 UTC
  ran), so cards built from good prices were hidden by the 150-minute limit. The owner decided one
  reliable daily refresh is enough.
- **What did not change.** Every build re-runs `quote_problem`: the legs must still be current published
  picks that have not started, and the combined odds must still sit inside 0.85–1.02 × that bookmaker's
  stored leg prices. Every card says when its price was taken ("Price as of 9:47 AM EST — check your
  book."), so a morning price is never presented as live. A quote is never re-stamped or relabelled as
  fresh.
- **Trade-off.** Prices can move between a run and the game. The card states the time, and the
  reader is told to check the book. A more frequent refresh would need the 2-hourly schedule GitHub did
  not run reliably, or a paid service; two runs a day (#63) is the compromise.
- Leg prices keep their source-specific limits in `sbi/odds_policy.py` (up to 6 hours near the start
  for The Odds API). They are used only to check the quote's consistency, never displayed as the
  combined price.

### 7.5 Scarcity (measured 2026-11-16)

All 16 published straight picks to date are UEFA Nations League, so the same-competition screen
leaves zero eligible pairs every day (the report also shows the counterfactual if that screen were
relaxed: 15 pairs on 2026-11-16). The 3–5 daily target is structurally out of reach until picks come
from several competitions on the same day. Options needing an owner decision, not enabled here:
relax the same-competition screen for international fixtures (needs its own evidence); a paid
combined-price source (7.1); recording slip prices manually each day.

## 8. Full-slate candidate engine, shadow only (issue #35, PR A)

`sbi/parlay_engine.py` (`python -m sbi parlay-candidates`, and the `parlay-candidates` job in the
daily run) widens the leg pool from published straight picks to **every scheduled, same-day
(America/New_York) event** in Soccer, NFL, NBA and Tennis. It reads only stored events, stored
predictions and fresh stored quotes. It makes no network request and spends no API credit.

**Leg screens** (research screens, not betting thresholds; no straight-pick rule changes):

| Screen | Rule |
|---|---|
| Market | Result market only: 1X2 (soccer), moneyline (NFL, NBA, tennis). Totals and handicaps are out until their calibration is measured |
| Freshness | Same source- and time-specific limits as straight picks (`odds_policy`) |
| Independent bookmakers | At least `RULES.min_bookmakers` (3) owner groups. Same-owner brands count once |
| Consensus probability | 0.30 to 0.85: no long shots and no blind heavy favourites |
| Model check | If Doyen stored a model probability in the last 36 h, it must be within 0.12 of the market consensus. Tennis stores none, so no check applies |
| Availability | No open `injury` or `lineup` research note on the event |
| Value at the slip | Each bookmaker B is valued against a leave-one-out consensus that excludes B and its owner group. A leg joins a combination at B only if B's price is at or above that fair value. Exchanges count toward consensus but are never parlay bookmakers |

**Combinations.** One selection per event (the one with the best value), at most 30 legs, then a beam
search for each bookmaker: 2 to 6 legs, top 150 per size, at most 250,000 evaluations. The stage-1
link screens apply unchanged: no same game, no shared team or player, and no two legs from one
competition. Different names are not taken as proof of independence. The shortlist holds at most 5
combinations. Each event appears in at most one, and an identical leg set is kept only at its best
bookmaker. **0 is a normal result.**

**Output, developer-only.** `reports/parlay_candidates.md` and `data/analysis/parlay_candidates.json`
show coverage by sport, combinations evaluated and kept by leg count, quota use read from the job log,
the shortlist and a plain "why not 3–5 today" list. The baseline column is the stage-1 straight-pick
view. The daily run appends the shortlist to `ledger/parlay_candidates_shadow.csv`. That file is
append-only, and it is settled read-only from final scores (a void leg makes the row void).

**Never published by this engine.** Every price is `computed_product_not_a_quote`. Each shortlisted
row lists its production blockers: no verified bookmaker combined quote, and joint calibration not
met. The homepage still comes only from `sbi.parlays.build` and its stage-1 gates (section 7).

**First real-data reading (2026-11-16).** At 14:00 UTC: 15 events today, 8 with candidate legs,
4 legs at or above fair value at some bookmaker, 1 combination evaluated, 0 kept. At 22:04 UTC:
12 events and 0 legs, because 10 events had too few fresh independent bookmakers. The Odds API quotes
from the 09:51 run were more than 6 hours old for games within 10 hours, so only one ESPN price was
left. The binding constraints are therefore (a) the timing of the multi-bookmaker refresh relative
to evening games, (b) the one-leg-per-competition screen on an NBA-heavy slate and (c) no bookmaker
offering value on two unlinked legs at once. Thresholds were not relaxed to change this.

**Still open (PR B and later):** walk-forward validation of multi-leg candidates (now section 9; log loss, Brier,
calibration, confidence intervals by sport, market, league and leg count) from permitted historical
data. A source for real single-bookmaker combined quotes (see section 7 and `reports/parlay_research.md`).
Aligning a free-quota The Odds API refresh with evening start times without exceeding the budget.

## 9. Walk-forward validation of joint probabilities, shadow only (issue #38, PR B of #35)

`sbi/parlay_walkforward.py` (`python -m sbi parlay-walkforward`; read-only on the database, no network,
no API credit) writes `reports/parlay_walkforward.md` and `data/analysis/parlay_walkforward.json`.

**Point-in-time replay.** For every recorded run of the daily job (`job_runs`, job `publish`) the database
is rebuilt in memory as it was at that moment: only events later that New York day, only `pre` quotes
retrieved by then, only predictions and research notes created by then, scores removed. The live engine
(`parlay_engine.build_pool`, `search`, `shortlist`) runs on that snapshot unchanged. Legs are then settled
from final scores; void and postponed legs are not scored.

**Samples.** Each event's first sighting as a screened leg; disjoint 2–6-leg combinations of those legs per
day that pass the live link screens; the engine's shortlisted candidates (first sighting, event-disjoint
per day); and, separately, the straight-pick backtest selections (`data/backtest/bets_test.csv`, club soccer).

**Scoring.** Log loss, Brier score (bootstrap 95% intervals), reliability by probability bucket with Wilson
intervals, and observed versus expected joint wins (z) for each leg count. Predictors: the independence
product of de-vigged market probabilities; the product of stored model probabilities where every leg has
one; for shortlisted candidates, the product of the slip bookmaker's implied probabilities. Correlation
risk: residual covariance of same-day leg pairs, split by same competition and different competition.

**Pre-registered criteria** (`CRITERIA`, fixed before the first scoring run): per leg count at least 200
disjoint settled combinations and |z| ≤ 1.96; at least 500 settled legs with |z| ≤ 1.96; at least 200
different-competition pairs whose residual-covariance interval includes 0. A leg count counts as
"calibrated" only if all of these hold. Changing them needs new out-of-sample evidence and owner review.

**First reading (replay of 34 recorded runs, 2026-11-12 to 2026-11-17 04:32 UTC).** Verdict: **not fit to
back a recommendation**. 71 settled legs (wins 45 against 42.1 expected, z +0.74); disjoint replay
combinations: 30 two-leg, 11 three-leg, 3 four-leg, none with 5 or 6 legs. Nothing contradicts the
independence product so far (2 legs: 14 joint wins against 10.6 expected, z +1.35), but every leg count is
far below 200 combinations. At the observed rate that is roughly a month of data for 2 legs, about three
months for 3 legs and close to a year for 4 legs. The backtest sample adds 66/23/5 club-soccer combinations
and does not cover NBA, NFL, tennis or international soccer.

**Correlation.** 201 same-competition and 406 different-competition same-day pairs show no detectable
dependence, but they come from 5 days and share legs. That neither justifies nor refutes the
same-competition exclusion, so it stays.

**The 0-candidate day (2026-11-16).** At 09:51 UTC, 21 of 42 events failed the bookmaker screen and none of
those 21 had 3 independent bookmakers at any age (coverage). The 3 pool legs were all NBA, so the
same-competition screen left nothing. At 21:40 UTC all 13 events failed on prices; 9 of them had 3+
bookmakers whose quotes were too old (timing). Labelled counterfactuals (never used live) give at most 1
shortlisted candidate per run that day even with all quotes treated as fresh *and* the same-competition
screen removed. Across the 5 replayed days the best single run gave 0–1 live candidates, and at most 2
with both counterfactuals. **The 3–5 daily target is not attainable on current data without lowering
thresholds**, and thresholds were not lowered.

**Ledger.** `--record` appends replayed shortlist rows to `ledger/parlay_walkforward_shadow.csv`
(append-only, `origin=walk_forward_replay`, historical decision time, `computed_product_not_a_quote`). It is
kept separate from the live `ledger/parlay_candidates_shadow.csv` so replayed rows are never mistaken for
live sightings. No homepage, pick, price or threshold changes.

## 10. Combined-quote source audit (issue #37, PR B of #27)

**Verdict: not feasible at zero cost today.** No legally usable, no-cost provider returns a
bookmaker's own combined price for a multi-leg slip on Soccer, NFL, NBA or Tennis that Doyen may
show on a public site. No adapter was built, because building one would mean inventing quotes or
relabelling products of leg prices. The owner bet-slip path (section 7.2) remains the only
compliant source of a real combined quote.

Pages were read on 2026-11-17 with an automated fetch tool, one request per page. Nothing behind
a login, paywall, 401/403/429 or anti-bot check was attempted. Quoted terms are short fragments,
not a legal review.

### 9.1 Candidates

| Source (official page) | Own combined price for 2–6 legs? | Free? | Same book / freshness / coverage | Terms for public display | Verdict |
|---|---|---|---|---|---|
| The Odds API, in use ([v4 guide](https://the-odds-api.com/liveapi/guides/v4/), [terms](https://the-odds-api.com/terms-and-conditions.html)) | **No.** The 11 documented endpoints are single-market odds, events, scores, markets and participants. The guide never mentions parlays, accumulators or bet builders. `includeLinks` returns "bookmaker links to events, markets, and betslips if available": a deep link, not a combined price | $0 Starter, 500 credits/month; key needed (already configured) | Per-book single-market prices; refreshed every 2 h within budget; all four sports | Store and display allowed; no standalone redistribution | **Not a source.** `includeLinks` could make owner entry faster (follow-up, not built) |
| ESPN scoreboard (in use) | No. Single-market DraftKings lines per game | Free, keyless | One book | Unofficial endpoint; no licence | Not a source |
| football-data.co.uk (in use) | No. Per-match 1X2/OU/AH snapshots | Free | Files, not live | Research use; no republication licence (#18, #22) | Not a source |
| Sources assessed in #15, #16, #24, #25 (Betting Data API, Polymarket, Kalshi, Betfair Exchange, Pinnacle, Smarkets, football-data.org, BALLDONTLIE, SportsDataIO, API-Football and others; see `docs/DATA_SOURCES.md`) | No. None documents a multi-leg price. Exchanges and prediction markets do not offer parlays as one priced contract | Mixed; the free ones are single-market | n/a | Several restrict automated collection (Polymarket §4.2) | Not a source |
| TheRundown ([pricing](https://therundown.io/pricing)) | Not on the pricing page for any plan, including Free | Free: BetMGM, DraftKings, FanDuel; 5-minute delay; pre-match full-game markets; 200,000 data points/month | 3 US books, US sports focus | Free is "for internal or personal use"; commercial display starts at Pro; stored data must be deleted on cancel | **Blocked:** no documented combined price, and the free tier forbids public display |
| ParlayAPI ([parlay-api.com](https://parlay-api.com/), via [sportsapis.dev review](https://sportsapis.dev/apis/parlayapi)) | **No:** "No SGP pricing or correlation data" | $0, 1,000 credits/month | Single-leg markets | Not checked (no combined price) | Not a source |
| OddsPapi ([blog post](https://oddspapi.io/blog/?p=3131)) | **No:** the client multiplies leg odds ("Combining a parlay is just multiplying the decimal odds") | Free key, limits not stated | Single-leg | Not checked | Not a source (a product of legs is not a quote) |
| SportsGameOdds ([parlay builder page](https://sportsgameodds.com/use-cases/parlay-builder-api)) | No: client-side product of leg odds (also in section 7.1) | n/a | n/a | n/a | Not a source |
| OddsBlaze BlazeBuilder ([docs](https://oddsblaze-docs.pages.dev/endpoints/same_game_parlay)) | Yes, per sportsbook, but **same-game parlays only** (Doyen excludes same-game combinations) | No free tier found; API key "Get access at oddsblaze.com"; from $299/month per a third-party review (section 7.1) | US books | Not checked | **Paid; owner approval needed; wrong product (same-game)** |
| OpticOdds Parlay API ([`POST /parlay/odds`](https://developer.opticodds.com/reference/post_parlay-odds)) | Yes, keyed by sportsbook; can also return a price "computed by applying OpticOdds correlation strengths", which would not be the book's own quote | No free tier found; licence via account manager | Many books | Licence terms not public | **Paid; owner approval needed** |
| A bookmaker's own bet slip, read by the owner | Yes | Free | Exactly one book, real time | Owner's own observation | **Only compliant zero-cost path** (section 7.2) |

### 9.2 Shortest compliant path

1. **Now, zero cost:** the owner reads a slip and runs `python -m sbi parlay-quote ...` (section 7.2).
   Since #53 a recorded quote counts for the rest of its New York day, until the first leg starts.
2. **Optional follow-up, zero cost:** request `includeLinks=true` on the existing Odds API call so
   the research report can list a deep link to each leg's market. The guide says links are returned
   "if available", and their availability and credit cost on the free plan were not measured. This
   saves the owner time; it is still not a combined quote.
3. **Owner decision, not activated:** a paid combined-price licence (OpticOdds, or OddsBlaze for
   same-game only). Either would need its terms checked for public display and Doyen's
   no-same-game rule reconsidered or kept. Nothing was signed up for, trialled or enabled.

### 9.3 How many combinations a day could yield (point-in-time replay)

The shadow engine (section 8) was replayed every 2 hours from 2026-11-12 10:30 to 2026-11-17 04:30
UTC (58 snapshots) on a scratch copy of `data/sbi.sqlite`. At each time, quotes, predictions and
research notes stored later were removed and finished events were treated as scheduled, so nothing
later leaked in. No thresholds were changed and no network request was made.

| New York day | Events today (max) | Events with a candidate leg (max) | Legs at or above fair value (max) | Combinations kept (max) |
|---|---|---|---|---|
| 2026-11-12 | 40 | 4 | 2 | 1 (2 legs) |
| 2026-11-13 | 54 | 15 | 4 | 0 |
| 2026-11-14 | 25 | 9 | 2 | 0 |
| 2026-11-15 | 37 | 27 | 4 | 0 |
| 2026-11-16 | 42 | 15 | 3 | 1 (2 legs) |

- 3 of 58 snapshots had any combination; never more than 1 per day, never more than 2 legs.
  **Against the 3–5 daily target the result is 0–1, even before the combined-quote gate.**
- Event exclusions summed over all snapshots: no fresh result-market price 671, too few
  independent bookmakers 263, probability outside the research band 61, model–market disagreement
  7, open injury/lineup note 12. Legs with no bookmaker at or above fair value: 218.
- **The scarcity is structural.** The free Odds API budget refreshes multi-book prices about once
  every few hours, so most evening games have no fresh multi-book price. The one-leg-per-competition
  screen is binding on slates dominated by one league. Few bookmakers offer value on two unrelated
  legs at the same time.
- Limits of the replay: the odds table keeps the first time each distinct price was seen, as the live
  run does. Five days in the international break are not a typical season. The replay counts shadow
  candidates only and says nothing about whether any would have won.

### 9.4 Options that need owner approval (none activated)

- A paid combined-price licence (9.2 step 3).
- A paid Odds API plan for more frequent refreshes (from $30/month, `docs/DATA_SOURCES.md`). This
  would ease the freshness exclusions but still give no combined quote.
- Relaxing the one-leg-per-competition screen. This is a research-screen change that needs its own
  evidence, and it is not a betting threshold.

## 11. Estimated parlays of the day (issue #47)

**Owner decision (2026-11-17).** Doyen is a small personal, non-commercial, paper-trading project.
The owner wants parlays on the homepage now, will not pay for data, and approved an estimated mode
alongside the strict path (sections 7–10), which keeps its gates. Code: `sbi/parlay_estimated.py`;
browser mirror: `estProblem` in `docs/assets/doyen.js`; tests: `tests/test_parlay_estimated.py`.

### 11.1 What is shown
- Up to **5** cards under "Estimated parlays of the day", earliest kickoff first. Fewer, or none, is
  normal: legs and cards are never forced. Issue #54: cards are picked **per size** (section 11.2,
  "Selection"), so a qualifying 3-leg or 4–5 leg parlay reaches the homepage even when 2-leg
  combinations score higher.
- Each card: its leg count ("Parlay N · K legs"), 2–6 legs (game, selection, start time), one
  bookmaker, **estimated combined odds**, the fixed line **"$10 bet pays $X"** (stake × estimated odds,
  $10 stake, to the cent; issue #54), an editable stake with its gross payout, an **Estimate** badge,
  and the line
  *"Estimated price: product of [bookmaker]'s single-game odds, not a bet-slip quote. Your slip may
  pay less."* It may also show "Estimated hit chance N% (model estimate, unvalidated)".
- A strict card (owner-recorded verified combined quote, section 7) is shown first with a
  **Verified bookmaker quote** badge, and no estimate reuses any of its games.
- Issue #57: **recorded cards stay all day.** Every estimate in `ledger/estimated_parlays.csv` for today's
  New York date stays on the homepage after its games start (section 11.5).
- Empty state (one line), only when nothing was recorded for today and no card qualifies now:
  *"No parlays today: no verified quotes, and no games later today meet the estimate rules."*
- The footer shows *"Estimated parlays record: W–L, paper P/L"*, linking to `#/parlays`, where the
  rules below are summarised.

### 11.2 Rules
Issue #112 (2026-11-23): new parlays are priced at the **typical odds** (median across sportsbooks) and ranked by
joint probability with a minimum combined price per size; the one-bookmaker, value and weak-leg rows below apply to
parlays recorded before that. See section 11.9.

| Rule | Implementation |
|---|---|
| Sports | Soccer, NFL, NBA, Tennis only (result market: 1X2 / moneyline; NBA and NFL also point spreads and game totals since #83, section 11.7). |
| Games | Start later today (New York date) and have not started; status `scheduled`. |
| One bookmaker | Every leg priced by that bookmaker; exchanges excluded (no accumulator slip). |
| Fresh prices | Issue #51: that bookmaker's **latest stored price retrieved on the same New York day and before the game starts** (replaces the 150-minute limit). Checked when built and again in the browser; a leg drops out as soon as its game starts. The card shows "Price as of 9:47 AM EST — check your book." (issue #53). |
| Estimated price | Product of that bookmaker's own single-leg prices. Data kind `estimated_product`; the `bookmaker_combined` kind stays reserved for real quotes. |
| Bookmakers per game | Issue #51: **1** is enough, the one pricing the parlay. |
| Leg probability | Doyen's stored model probability (Soccer, NFL, NBA). Where Doyen stores none (Tennis): the de-vigged consensus of the *other* bookmakers when it exists, otherwise (#51) the de-vigged consensus of at least **2** independent bookmakers including the pricing one. A leg with neither is skipped. Issue #106 (2026-11-23): for new parlays this raw probability is then **shrunk and capped** before value and ranking (section 11.8). |
| Parlay value | Issue #51 removed the per-leg rule (probability × price > 1 at every leg). The **whole parlay** must have positive estimated value: joint probability × estimated odds > 1. A parlay starts from a positive-value pair and no further leg may lower its value (probability × price ≥ 1), so at most one leg sits below Doyen's probability, and only if it forms a positive pair with the parlay's strongest leg. Legs are never forced. |
| Weak legs | Issue #54 makes it explicit: a leg is **weak** when it is below its own probability bar (probability × price < 1 at the pricing bookmaker). **At most one weak leg per parlay**, and the parlay as a whole must still have positive estimated value. Enforced in the search, again in the selection (`weak_legs`, `MAX_WEAK_LEGS = 1`), and in the card contract in Python and the browser ("more than one leg below its probability", with 0.0005 × price slack for the rounded stored probability). |
| Leg screens | Estimated-mode screen `parlay_estimated.screen_event` (the shadow engine's `parlay_engine.screen_event` is unchanged): market consensus probability 0.30–0.85 (one bookmaker de-vigged when it is the only one), model within 0.12 of the market (data sanity). Issue #68 (owner decision, 2026-11-18): an open injury/lineup research note is **no longer a screen** for estimated parlays, today's or previews; the leg stays eligible and its card shows a small muted line ("Injury/lineup note open: …" with the note's short text) so the owner can judge. Shown, never used to filter. The shadow engine's availability screen is unchanged. Single picks adopted the same loosened leg rules for new picks in issue #99 (METHODOLOGY.md section 17). |
| Combinations | At most one leg per game. Same-game combinations and legs sharing a team or player are out. Different games in one competition are **allowed** in this mode. |
| Ranking | Score = estimated joint probability × estimated value, where joint = product of leg probabilities (independence assumed) and value = joint × estimated odds − 1. Ties go to fewer legs. Each game appears in at most one card. |
| Selection | Issue #54: score alone almost always favours 2-leg combinations, so cards are picked per size bucket — **2**, **3** and **4–5** legs (6-leg combinations are no longer shown). Round 1 takes the best-scoring card of each size. Because a game can be in one card only, the sizes can pick games in any order: every order is tried and the one that covers the **most sizes** wins (ties: bigger sizes covered, then higher total score, then 4–5 picking first). For example, five games give a 3-leg and a 2-leg card rather than one 4-leg card. Round 2 takes a second of each size, 4–5 first. At most 2 per size (`PER_SIZE`) and 5 in total. A size with no qualifying combination is skipped, never padded. |

No single-pick threshold is read or changed. The run makes no network request and spends no API
credit: it reads prices the twice-daily `daily.yml` job already stored, and writes
`docs/data/parlays.json` (block `estimated_parlays`) and `docs/data/doyen.json`.

### 11.3 Tracking
- Every estimate shown by the scheduled run is appended to `ledger/estimated_parlays.csv` with its
  first-shown legs, **leg count (`n_legs`)**, bookmaker, prices, estimated odds, estimated hit chance
  and $10 stake. Rows are never edited or removed; if the same parlay is shown later at a different
  price, the first one counts.
- Settlement is computed read-only from final scores on every run: any lost leg loses the parlay;
  otherwise a void or postponed leg voids it (stake returned, P/L 0; bookmaker void-leg rules differ
  and are not modelled); otherwise it stays open. Paper P/L uses the $10 stake and the estimated
  price, so a real slip may have paid less.
- Issue #54: the settlement also reports `by_legs`, the same tally (won, lost, void, open, paper P/L,
  staked, expected wins) **per leg count**, read from each row's `n_legs` (or its number of legs if
  that field is empty). The `#/parlays` page shows it as a table under the record line.
- The record (with expected wins among settled rows) is the input #41's calibration work can use.

### 11.4 Previews for the next 3 days (issue #58)
- **Day switcher.** The homepage shows *Today · Tomorrow · +2 · +3*, each with its weekday and date
  (e.g. "Tomorrow · Thu, Nov 19"; New York dates). Today is the default. A *Past days: History* link
  sits under it.
- **Same rules, one exception.** Each run builds estimated parlays for each of the next 3 New York
  dates (`PREVIEW_DAYS`) with the rules of 11.2: one bookmaker, per-size selection, at most one weak
  leg, positive estimated value. Only the price rule differs: a preview leg uses that bookmaker's
  **latest stored price at the time of the run, retrieved before the game starts**; the "same New
  York day" rule is relaxed for previews only. Today's cards keep it.
- **Labelled.** Each preview card carries `preview: true` and the badge *"Preview: may change at the
  next daily update"*, next to the Estimate badge, and shows when its prices were read, with the date.
- **Not recorded.** Previews are stored under `estimated_parlays.previews` in `docs/data/parlays.json`
  and `docs/data/doyen.json` and replaced on every run; no history is kept. They are never written to
  `ledger/estimated_parlays.csv` and never count in the record. On its own day a date is rebuilt
  from that day's prices and recorded as today's parlays (11.3); a card with the same games and
  bookmaker keeps the same `parlay_id`.
- **No padding.** A day with no priced games shows *"No preview yet for this day"*. No prices are
  invented and no extra API credit is spent: previews read the prices the daily run already stored
  within the free Odds API budget (today's games first, then later days).
- **Contract.** `card_problem(..., preview=True)` in Python and `estProblem(..., true)` in the browser
  reject a preview without `preview: true`, dated for another day, with a leg on another date, a
  started leg, or a price read at or after its game's start. A preview card is never valid as
  today's card, and today's card is never valid as a preview.
- **Limit.** The odds table stores a price only when it changes, so an unchanged preview price can
  show an earlier "as of" time, sometimes from an earlier day. The card shows that time.
- **Prices for later days (issue #61).** ESPN scoreboards are read for today and the next 7 days
  (NFL, NBA, internationals), and ESPN game summaries for the 3 preview days (section "ESPN game
  context" in DATA_SOURCES.md). Each preview's `coverage.by_sport` shows, per sport, how many games
  that day have a stored price. A day stays empty when no free source lists prices yet: ESPN posts
  NBA and tennis odds only on game day, and on 2026-11-17 the Odds API NBA response (all 3 paid
  reads that day) listed only that day's games.

### 11.5 Limits
- **Not a quote.** A bookmaker may price a combination below the product of its single prices, or
  refuse it.
- **Unvalidated joint probability.** Multiplying leg probabilities assumes independence and
  calibrated legs; same-competition legs can be correlated. Nothing here has passed the
  joint-calibration criteria of section 7.
- **Cards change during the day** as prices move; a *live* card (current block) is dropped in the browser
  once any leg has started or a price is not from today (New York). Since #57 the recorded version of
  that parlay then takes its place, marked closed (section 11.5). Since #51 a price can be several hours
  old; the card shows when the prices were read.
- **Weaker evidence per leg since #51.** One bookmaker can price a leg, and a tennis leg's
  probability can come from a consensus that includes the pricing bookmaker itself, which pulls
  its estimated value towards zero. The parlay-level value check is the only value gate.
- **Per-size selection trades score for variety (#54).** On a thin day a 3- or 4-leg card can take
  games that would otherwise have made two higher-scoring 2-leg cards. The search
  keeps the best 120 combinations per size per bookmaker, so a second card of a size can be missing
  when the best combinations all share games.
- **Thin coverage.** Many games lack prices from today on the free Odds API quota, so several
  days may show few or no cards. Since #51 the ingest buys competitions with a game later
  today (New York) first, inside the per-day budget and quota safeguards (#25; since #63 the morning run spends at most half of the day's allowance and the evening run the rest); its run
  output reports `planned_today_first` and `today` (events in the responses / events priced). The
  block's `coverage` reports `events_today`, `events_with_fresh_prices` and `legs`.


### 11.5 Today's recorded parlays and the History list (issue #57)

**Owner request (2026-11-17).** A recommended parlay must not disappear from the homepage once one of
its games starts, and every recommended parlay must appear in History with its result.

- **Source.** `parlay_estimated.ledger_rows(con, day=…)` reads `ledger/estimated_parlays.csv` read-only
  and attaches per-leg and parlay results from final scores (the same rules as `settle`). `site.build`
  writes today's rows (New York date) as `estimated_parlays.ledger_today` in both `parlays.json` and
  `doyen.json`, and every row, newest first, as `parlay_history` in `doyen.json` only (the homepage
  file stays small). The ledger is never edited.
- **Homepage.** Live cards (current block, games not started) render as before. Each recorded row for
  today that is not also a live card renders as published: same legs, bookmaker and estimated odds,
  never rebuilt or repriced. The browser checks the row (`ledgerOk` in `docs/assets/doyen.js`: estimate
  kind, today's date, 2–6 legs with valid start times, odds > 1) and shows one status:
  - *"Open: first game at 7:30 PM"*: no leg has started (plus "Recorded at publication; the price shown
    is from then and may have moved" when the parlay is not in the current block, e.g. after the evening run);
  - *"Started, betting closed"*: any leg has started and the result is not final;
  - *"Won: paid $X"*, *"Lost: lost $10.00"* or *"Void: stake returned"* when final, with paper P/L.
  Each leg shows ✓ (won), ✗ (lost), "void", or "pending" once started. Recorded cards have no stake
  input and no "check your book" line; the price is labelled *"Estimated odds at publication"* and
  *"Price at publication time (published 1:10 PM EST)"*.
- **History (`#/history`).** A "Parlays" section lists every ledger row newest first: date, bookmaker,
  leg count, legs with picks and ✓/✗, estimated odds, "$10 bet pays $X", result (won/lost/void/open) and
  paper P/L, with the record line and the by-leg-count table from `settle()`.
- **Not covered.** Verified-quote (strict) parlays have no published-parlay ledger yet (none has ever
  been published), so they are not listed in History; a started verified card still leaves the homepage.
- Results on the page are as of the last data run; a game that finished after it shows "pending".


### 11.6 More bet types in parlays, step 1: soccer markets (issue #82)

**Owner request (2026-11-18).** Parlays should not only be "team to win". A soccer game can now offer
these legs besides the match result, in estimated mode only (the strict path is unchanged):

| Market | Selections | Leg text | Probability (same Dixon-Coles score matrix as 1X2) | Settlement |
|---|---|---|---|---|
| Over/Under goals | over / under, lines 1.5, 2.5, 3.5 (`OU_LINES`, half lines only) | "Over 2.5 goals" | stored model run, `P(home + away > L)` | on the line from the final score |
| Both Teams To Score | yes / no | "Both teams to score: Yes" | stored model run when a BTTS price exists, `P(home ≥ 1 and away ≥ 1)` | from both scores |
| Double Chance | 1X / X2 / 12 (`HD`, `DA`, `HA`) | "Arsenal or draw" | sum of the run's 1X2 outcomes | win if the result is covered |
| Draw No Bet | home / away | "Arsenal (draw no bet)" | `P(win) / (1 − P(draw))` from the run's 1X2 | **push on a draw** |

- **Prices: stored quotes only, never invented.** O/U is already stored (DraftKings via ESPN; Pinnacle and
  others via The Odds API `totals`). ESPN's free game summary lists Bet365 **Double Chance** in its
  `bettingOdds` block (fractional odds), so `espn_extra.summary_quotes` now stores those as market `DC`
  with the summaries it already reads (no extra request). ESPN shows no BTTS or Draw No Bet prices, and
  The Odds API's `btts` is a per-event market that costs extra credits, so it is not bought: BTTS and DNB
  legs appear only if a stored price exists. No new secrets, no extra spend.
- **Model required.** An extra-market leg needs a Doyen model probability for that market, line and
  selection (`parlay_estimated.model_probs_full`); without one there is no leg (no market-only fallback).
- **Screens unchanged.** The market reference must be inside the research band (0.30–0.85) and the model
  within 0.12 of it. Reference: de-vigged consensus of the market's own two-way prices (O/U, BTTS, DNB);
  for Double Chance the sum of the 1X2 consensus probabilities (DNB falls back to `H / (H + A)` of it).
- **One leg per game, unchanged.** Each game offers its best selection per market and line as a candidate;
  the search never puts two legs of one game in a parlay, so markets never stack within a game. All other
  rules stay: same New York day, one bookmaker prices every leg, at most one weak leg, positive parlay
  value, per-size picks. Match-result parlay ids are computed exactly as before (the line enters the id
  only for legs that have one).
- **Cards and History.** Each leg shows its market text and its own price, American and decimal (#74),
  e.g. "Over 2.5 goals" with "-120 (1.83)". Ledger legs store `market`, `selection` and, where the market
  has one, `line` (append-only; older rows are untouched).
- **Pushes.** A pushed leg (Draw No Bet on a draw) is removed at odds 1.00 and the rest of the parlay
  stands, as bookmakers settle it: settled odds = recorded odds ÷ the pushed leg's price (shown on History
  as "settled at X after a push"; the recorded price is never edited). A parlay whose legs all push is
  void. A void or postponed game still voids the whole parlay here, as before.
- **Record by market type.** `settle()` adds `by_market`, a **leg** record per market (match result,
  moneyline, O/U, BTTS, DC, DNB): legs won, lost, push, void and open. It is data only: History shows
  no by-market table (owner decision, #95).

### 11.7 Point spreads and game totals for NBA and NFL (issue #83)

**Owner request (2026-11-18).** NBA and NFL parlays may use point-spread and game-total (Over/Under points) legs
alongside moneylines. Model and backtest: METHODOLOGY.md section 16.

- **Prices.** Stored quotes only: the free ESPN scoreboard (DraftKings) and The Odds API `spreads` and `totals`,
  which the NBA/NFL request already buys (`US_MARKETS = "h2h,spreads,totals"`), so no market or credit is added.
  A spread line is stored from the home team's perspective for both selections.
- **Candidates.** Each NBA/NFL game offers up to three candidate legs: its best moneyline selection, its best
  spread selection and its best total selection (over all quoted lines), ranked by value at the pricing bookmaker
  (`candidate_legs`). Soccer and tennis still offer one result-market leg per game. **At most one leg per game** in
  a parlay (the search rejects two legs from the same game), and every rule in 11.2 still applies: same New York day,
  one bookmaker, probability band 0.30–0.85, at most one weak leg, positive parlay value, per-size picks.
- **Probability.** The backtest found no model better than the market, so spread and total legs use the de-vigged
  market consensus at that line (the other bookmakers' when it exists, otherwise at least two independent
  bookmakers including the pricing one). Each leg shows the muted line *"Probability: market consensus"*. If a
  future backtest (`python -m sbi parlay-lines-backtest`) shows a model winning with confidence, the stored model
  probability at that line is used instead (`parlay_lines.use_model`).
- **Cards and History.** Leg text names the line: *"Lakers −4.5"*, *"Celtics +4.5"*, *"Over 228.5 points"*, with the
  leg's odds (American and decimal, #74). Card legs carry `line`, `market_label` and `prob_note`; the card contract
  (`card_problem`, browser `estProblem`) rejects a spread or total leg without a numeric line.
- **Ledger.** Spread and total legs store `market`, `selection` and `line` in `ledger/estimated_parlays.csv`. The
  `parlay_id` includes the line for these legs only, so result-market ids are unchanged.
- **Settlement.** From final scores (`parlay_engine._leg_result`): a spread leg wins when margin + line > 0 for its
  side, a total leg on total − line; a push on a whole-number line is a **void leg**, which voids the parlay here
  (stake returned). A leg with no stored line stays open, never guessed.
- **Record by market type.** `settle()` adds `by_market`: legs won, lost, void and open per market type
  (`SPREAD` "Point spread" and `TOTAL` "Game total" join the 11.6 markets). It is data only: History shows no
  by-market table (owner decision, #95).
- **Limits.** The consensus probability makes a leg's value a price comparison between bookmakers, not a model
  edge. Same-game correlation is not an issue (one leg per game), but alternate lines are not stored, so a bookmaker's
  line can differ from the consensus line and then has fewer bookmakers to compare against.

### 11.8 Overconfident legs: shrunk and capped leg probabilities (issue #106)

**Owner request (2026-11-23).** After 25 settled estimated parlays the record was **3–22**, while the model
expected about **7.3** wins (`record.expected_wins_settled`). Leg record by market at the time: Moneyline 15–14,
soccer match result 5–7, **Over/Under 5–11**, **Double Chance 1–3**, Spread 2–0, Game total 0–2. The leg
probabilities, above all soccer Over/Under and Double Chance from the Dixon-Coles score matrix (#82), were too
optimistic. The owner chose to **adjust**, not pause.

**Rule (`parlay_estimated.used_prob`, `PROB_RULE = "parlay-leg-shrink-v1"`, new parlays only).** The probability a
leg uses for value, weak-leg checks, joint probability and ranking is:

1. Soccer **Over/Under, BTTS, Double Chance and Draw No Bet**: `0.25 × model + 0.75 × market`, where *market* is
   the de-vigged consensus the leg screen already computes (`SHRINK_MODEL_WEIGHT = 0.25`).
2. **Every market** (match result, moneyline, spreads, totals, tennis included): at most the market consensus
   **+ 0.05** (`MAX_OVER_MARKET`). A leg can no longer qualify on model optimism alone; for example a soccer
   Over/Under leg at 0.62 against a 0.50 market uses 0.53.

Everything else is unchanged: same-day rule, one bookmaker, probability band 0.30–0.85, model within 0.12 of the
market, at most one weak leg, positive parlay value, per-size picks, competition labels. The single picks
(`singles-v2`) keep their raw probabilities (`build_pool(adjust=False)`); the issue allowed leaving them.

**Ledger and History.** Published parlays and their stored probabilities are untouched (append-only). New ledger
legs store the probability actually used in `prob`, plus two optional fields: `raw_prob` (the raw model or
consensus probability) and `market_prob` (the de-vigged market consensus). Card legs carry the same two fields.

**Evidence (`python -m sbi parlay-calibration` → `data/backtest/parlay_calibration.json`, read-only).**

*Ledger calibration, 2026-11-23* (every settled ledger leg; push/void excluded; market probability reconstructed
from the stored odds the card saw, since older rows did not store it):

| Market | Settled legs | Mean prob used | Hit rate (95% interval) | Mean market prob |
|---|---|---|---|---|
| Match result (1X2) | 12 (5–7) | 0.565 | 0.417 (0.193–0.681) | 0.502 |
| Moneyline | 29 (15–14) | 0.636 | 0.517 (0.344–0.686) | 0.597 |
| Over/Under | 16 (5–11) | 0.608 | 0.313 (0.142–0.556) | 0.536 (11 legs) |
| Double chance | 4 (1–3) | 0.702 | 0.250 (0.046–0.699) | 0.637 |
| Point spread | 2 (2–0) | 0.529 | 1.000 (0.342–1.000) | 0.521 |
| Game total | 2 (0–2) | 0.506 | 0.000 (0.000–0.658) | 0.483 |
| **All** | 65 (28–37) | 0.613 | 0.431 (0.318–0.552) | 0.563 (60 legs) |

The legs ran about 0.18 above their hit rate; the market was closer (about 0.13 above) on a small sample.

*Shrink-weight backtest* (207 finished soccer games in the database with a model run stored before kick-off and
prices retrieved before kick-off; log loss of `w × model + (1 − w) × market`, lower is better):

| Sample | w = 0 (market) | w = 0.25 | w = 0.5 | w = 1 (model) | Best w |
|---|---|---|---|---|---|
| All OU / DC / DNB selections (n = 952) | 0.5190 | 0.5225 | 0.5278 | 0.5436 | 0.00 |
| Model above market (n = 401) | 0.5689 | 0.5713 | 0.5756 | 0.5902 | 0.00 |
| — Over/Under only (n = 56) | 0.6688 | 0.6685 | 0.6693 | 0.6741 | 0.20 |
| — Double chance only (n = 270) | 0.5559 | 0.5601 | 0.5659 | 0.5832 | 0.00 |
| — Draw no bet only (n = 75) | 0.5410 | 0.5392 | 0.5407 | 0.5530 | 0.25 |

The model alone is the worst weight everywhere. The market alone is best overall and for Double Chance; 0.20–0.25
is best for Over/Under and Draw No Bet on the "model above market" legs a value search picks. The differences
between 0 and 0.25 are small, so the owner's **0.25** is kept (one weight for all four markets, no per-market
tuning on a few hundred games). BTTS has no stored model run and is not tested. The cap applies on top.

**Limits.** 65 settled legs is a small sample and the intervals are wide. With the market weighted 75% a leg's value
comes mostly from one bookmaker pricing above the consensus, so expect fewer estimated parlays and smaller estimated
values. Re-run `python -m sbi parlay-calibration` as legs settle; the weight changes only with new evidence and
owner review.


### 11.9 Typical odds and likelihood ranking (issue #112, owner decision 2026-11-23)

> Superseded for new parlays by **11.10** (`parlay-estimated-v5`, 2026-11-26). The typical price and the consensus rules below still apply.

**Owner decision (2026-11-23):** *"We don't want to compare sportsbooks since I will not be using any of those. I use
Betano and Solcasino."* Neither sportsbook is in Doyen's free odds data (31 bookmakers stored, none of them). Before
this change every estimated parlay was priced at one bookmaker, and since #106 its value came mainly from that
bookmaker pricing above the consensus, an edge the owner cannot use. **For new parlays (`parlay-estimated-v4`)** the
rules in 11.2 change as follows; everything not listed stays as before.

| Rule | `parlay-estimated-v4` |
|---|---|
| Leg price | **Typical odds:** the median of the latest stored pre-match prices across bookmakers (exchanges and aggregate columns excluded), each retrieved on the same New York day and before the game starts (previews: latest stored before the start). `parlay_estimated.consensus_price`. Example: 1.90 / 1.95 / 2.00 / 2.30 → **1.975**. |
| Bookmakers per leg | At least **2** must price the leg (`MIN_PRICE_BOOKS`); with one, the leg is skipped ("fewer than 2 bookmakers price this leg"). |
| Combined odds | Product of the typical leg prices. Still an estimate (`estimated_product`), never a bet-slip quote. |
| Leg probability | Unchanged from #106: the shrunk and capped probability (11.8), or the de-vigged consensus where Doyen has no model. |
| Leg screens | Probability band 0.30–0.85 and model within 0.12 of the market (kept), plus **model ≥ market − 0.02** where a model exists (`MAX_MODEL_BELOW_MARKET`). |
| Value | **No value requirement.** The typical price includes the bookmakers' margin, so a leg's estimated value at that price is usually slightly negative. The single-bookmaker rule, the positive-parlay-value rule and the weak-leg rule are dropped for new parlays. |
| Ranking | **Joint probability** (product of the leg probabilities, independence assumed, unvalidated), subject to a minimum typical combined price per size so the payout stays worthwhile (`MIN_COMBINED_ODDS`): **2 legs ≥ 2.2, 3 legs ≥ 3.5, 4–5 legs ≥ 6.0**. Per-size picks, at most one leg per game, the same-day rule, competition labels and the extra markets (#82, #83) are unchanged. |
| Candidate legs | Per game and market (and soccer line), the most likely selection (it was the highest value at one bookmaker). |
| Search | Beam search over 2–5 legs at the typical price; each size keeps the most likely combinations, the most likely ones that already reach the minimum odds, and those with the highest joint × odds, so likely legs can still be extended to a worthwhile price. |
| Cards | No bookmaker is named. Combined odds show as **"Typical odds"** in American and decimal, and one short muted line per section: *"Typical odds across sportsbooks; your sportsbook's price may differ slightly."* The bet amount and payout stay. The card contract (Python `card_problem`, browser `estProblem`) requires `price_basis: "consensus"`, `price_books ≥ 2` on every leg and the size's minimum combined odds. |

**This is the owner's choice of objective:** the goal is the win–loss record at typical odds, not value hunting.
A parlay is chosen because it is likely and pays at least the minimum, never because one bookmaker is high.

**Ledger and History (append-only).** Old rows are untouched and keep their bookmaker, price and probabilities. New
rows store `bookmaker = "consensus"` (the price basis, not a sportsbook) and, on every leg, the typical price in
`price`, `price_basis: "consensus"`, `price_books` (how many bookmakers it was taken from) and
`rules_version: "parlay-estimated-v4"`, next to the probabilities stored since #106. The expected-vs-actual columns
(#107) keep using the stored probabilities. History labels typical-odds rows "Typical odds" instead of a bookmaker.

**Check on stored data (2026-11-23 20:16 UTC, read-only, copy of `data/sbi.sqlite`).** Today's build found 29 legs on
11 games and produced one card of each size (typical combined odds 2.37, 4.28 and 6.04; estimated hit chances 45%,
23% and 16%); the three preview days had 2, 2 and 1 cards. The whole build and the previews took under 0.7 s.

**Limits.** The typical price is the median of the books Doyen stores; the owner's sportsbooks may differ slightly,
and a real slip may also pay less than the product of single prices. Joint probabilities assume independent legs and
are unvalidated. With no value requirement the expected paper P/L is slightly negative by construction (the margin);
the record to watch is the win rate against the expected wins.

### 11.10 Sensible parlays, the Doyen Score and the current cards (owner decisions 2026-11-26 to 2026-12-04)

The owner asked for "good, sensible parlays, professionally studied", not the ones that pay the most. Since
2026-11-26 new parlays use `parlay-estimated-v5`; `parlay-estimated-v4` and `-v3` stay in `LEGACY_METHODS`, and
every earlier ledger row is kept as published.

| Rule | `parlay-estimated-v5` (code: `sbi/parlay_estimated.py`) |
|---|---|
| Leg filter (`sensible`) | De-vigged market consensus **≥ 60%** (`MIN_LEG_MARKET_PROB`; 65% for a few hours on 2026-11-26), typical price **≥ 1.15** (`MIN_LEG_PRICE`), and Doyen's model, where it has one, not below the market by more than `MAX_MODEL_BELOW_MARKET`. |
| One-sportsbook legs | Since 2026-12-01 a **model-backed** leg may be priced by one sportsbook (`MIN_PRICE_BOOKS_MODEL = 1`), e.g. ESPN's free DraftKings or Bet365 lines; the model must still agree with that book's de-vigged price. Since 2026-12-07 this applies to **every** leg (`MIN_PRICE_BOOKS = 1`): the owner wants good parlay recommendations, not value hunting. Games with only ESPN's free DraftKings line and no Doyen model (Champions, Europa and Conference League) can now be used. Games whose teams are not decided yet ("TBD") are skipped. Python `card_problem` and the browser apply the same rule. |
| Sizes and volume | **2 or 3 legs** (`SIZE_BUCKETS`), up to **5 parlays a day** (`MAX_CARDS`, 3 per size), one leg per game, each game in one card. A day with nothing sensible shows fewer cards or none. |
| Minimum combined odds | **2 legs ≥ 1.6, 3 legs ≥ 1.9** (`MIN_COMBINED_ODDS`), only to stop parlays that pay almost nothing. The site build publishes them as `estimated_parlays.min_combined_odds`; the browser re-checks cards against them (until 2026-12-01 it still had the v4 minimums and hid every new preview parlay). |
| Ranking | Joint probability, as in v4. |
| Why line | Each leg carries `why`: sportsbooks and market probability, Doyen's model, both teams' last five results and NBA/NFL key players out, built from stored data only (`leg_why`); a line whose data is missing is left out. |

**Doyen Score.** Every card and every ledger row (`ledger_rows`) carries `doyen_score` (0–10) and `doyen_label`:
`10 × (0.6 × likelihood + 0.4 × value)`. Likelihood is the estimated hit chance judged for the parlay's size
(`SCORE_HIT_RANGE`: 2 legs 30% → 0 and 62% → full marks; 3 legs 18% → 50%). Value is Doyen's probability ×
estimated odds − 1, from −15% (0) to +5% (full marks; `SCORE_EV_RANGE`), because the price includes the margin.
Labels: **9+ Elite, 8+ Strong, 7+ Good, 5.5+ Fair, below Risky** (`SCORE_TIERS`); the browser derives the label
from the score so older rows show the current labels. History has a win-rate table by label.

**Cards today (2026-12-04).**
- Combined prices built from the legs show as **"Estimated odds"** (`TYPICAL_ODDS_LABEL`). A verified quote card
  (sections 1–10) names its sportsbook and quoted odds.
- One note below a day's cards says "Sportsbook odds may differ." (`TYPICAL_ODDS_NOTE`).
- The fair-price line is removed. "Potential payout" is stake × odds, stake included; the default stake is $10 and
  the amount can be edited.
- Future days use the same banner and cards, with one short line saying they may change before the day.
- The trust check (settled parlays since 2026-11-24: estimated versus actual hit rate) is shown in History only.

**Odds supply.** The Odds API's free tier (500 credits a month) is asked for soccer match results only (1 credit
per league, since 2026-12-01). Over/Under goals and many other lines come free from ESPN's scoreboards and game
summaries. NBA lines usually appear about a day before tip-off, so further-out days fill in as they approach.

