# Parlay candidates (shadow) — 2026-12-14 05:17 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 23 events |
| Usable legs | 5 | 1 (candidate legs 20, events with a leg 14) |
| Combinations checked | 26 | 0 (bounded; truncated: False) |
| Passed leg/combination screens | 5 | 0 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 11 | 11 | 11 | 11 |
| nfl | 1 | 1 | 1 | 1 |
| soccer | 5 | 5 | 5 | 2 |
| tennis | 6 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 6, "event: too few independent bookmakers": 3, "leg: no bookmaker at or above fair value": 13}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-14T10:18:37+00:00, spent 7, remaining 289.

## 2. Shadow shortlist (not shown on the homepage)

- none

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 29; won 4, lost 25, void 0, open 0; expected wins among settled (product of fair probs): 6.727
- By legs: {"2": {"won": 3, "lost": 18, "void": 0, "open": 0}, "3": {"won": 1, "lost": 3, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- No combination of today's legs is priced at or above leave-one-out fair value at one bookmaker after the screens; 0 candidates is the honest result.
- Only 1 leg(s) are at or above fair value at any bookmaker.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
