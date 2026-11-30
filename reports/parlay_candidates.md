# Parlay candidates (shadow) — 2026-11-30 10:40 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 0 picks | 21 events |
| Usable legs | 0 | 3 (candidate legs 19, events with a leg 12) |
| Combinations checked | 0 | 1 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 1 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 7 | 7 | 7 | 6 |
| nfl | 1 | 1 | 1 | 1 |
| soccer | 5 | 5 | 5 | 5 |
| tennis | 8 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 8, "event: probability outside research band": 1, "leg: no bookmaker at or above fair value": 9}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 1 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-11-30T15:42:10+00:00, spent 10, remaining 0.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-081e80372b0e` 2 legs at **Marathon Bet**: computed product 10.7584, joint prob (if independent) 0.096, computed EV +3.6%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Espanol v Getafe (SP1) — 1X2 D @ 3.28 (fair ex-book 0.310; model 0.311073; 2026-11-30T20:00:00+00:00)
  - Houston Rockets v Los Angeles Lakers (NBA) — ML away @ 3.28 (fair ex-book 0.310; model 0.364377; 2026-12-01T00:30:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 11; won 2, lost 8, void 0, open 1; expected wins among settled (product of fair probs): 2.59
- By legs: {"2": {"won": 2, "lost": 7, "void": 0, "open": 1}, "3": {"won": 0, "lost": 1, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
