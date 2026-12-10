# Parlay candidates (shadow) — 2026-12-10 05:53 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 0 picks | 54 events |
| Usable legs | 0 | 0 (candidate legs 20, events with a leg 12) |
| Combinations checked | 0 | 0 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 0 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 13 | 13 | 13 | 12 |
| nfl | 1 | 1 | 1 | 0 |
| soccer | 36 | 35 | 0 | 0 |
| tennis | 4 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 2, "event: no fresh result-market prices": 5, "event: too few independent bookmakers": 35, "leg: no bookmaker at or above fair value": 12}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-10T10:54:43+00:00, spent 0, remaining 353.

## 2. Shadow shortlist (not shown on the homepage)

- none

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 23; won 3, lost 16, void 0, open 4; expected wins among settled (product of fair probs): 4.988
- By legs: {"2": {"won": 2, "lost": 14, "void": 0, "open": 4}, "3": {"won": 1, "lost": 1, "void": 0, "open": 0}, "4": {"won": 0, "lost": 1, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- No combination of today's legs is priced at or above leave-one-out fair value at one bookmaker after the screens; 0 candidates is the honest result.
- Only 0 leg(s) are at or above fair value at any bookmaker.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
