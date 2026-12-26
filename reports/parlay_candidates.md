# Parlay candidates (shadow) — 2026-12-26 02:13 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 39 events |
| Usable legs | 5 | 4 (candidate legs 40, events with a leg 27) |
| Combinations checked | 26 | 1 (bounded; truncated: False) |
| Passed leg/combination screens | 5 | 0 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 8 | 8 | 8 | 6 |
| nfl | 2 | 2 | 2 | 1 |
| soccer | 29 | 29 | 29 | 20 |

Excluded: {"event: model and market disagree strongly": 1, "event: probability outside research band": 3, "event: too few independent bookmakers": 8, "leg: no bookmaker at or above fair value": 23}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 1 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-26T07:14:43+00:00, spent 3, remaining 104.

## 2. Shadow shortlist (not shown on the homepage)

- none

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 36; won 9, lost 27, void 0, open 0; expected wins among settled (product of fair probs): 8.773
- By legs: {"2": {"won": 8, "lost": 19, "void": 0, "open": 0}, "3": {"won": 1, "lost": 4, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- No combination of today's legs is priced at or above leave-one-out fair value at one bookmaker after the screens; 0 candidates is the honest result.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
