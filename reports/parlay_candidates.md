# Parlay candidates (shadow) — 2026-12-13 04:49 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 0 picks | 58 events |
| Usable legs | 0 | 7 (candidate legs 35, events with a leg 24) |
| Combinations checked | 0 | 27 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 19 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 6 | 6 | 6 | 4 |
| nfl | 13 | 13 | 13 | 3 |
| soccer | 35 | 35 | 35 | 17 |
| tennis | 4 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 3, "event: no fresh result-market prices": 4, "event: probability outside research band": 3, "event: too few independent bookmakers": 24, "leg: no bookmaker at or above fair value": 17}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 11 | 10 |
| 3 | 10 | 7 |
| 4 | 5 | 2 |
| 5 | 1 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-13T09:51:10+00:00, spent 0, remaining 305.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-ccba6e60a699` 4 legs at **1xBet**: computed product 60.4785, joint prob (if independent) 0.018, computed EV +7.6%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Sunderland v Nott'm Forest (E0) — 1X2 D @ 3.31 (fair ex-book 0.305; model 0.312461; 2026-12-13T14:00:00+00:00)
  - Lorient v Lille (F1) — 1X2 D @ 3.27 (fair ex-book 0.311; model 0.286773; 2026-12-13T14:00:00+00:00)
  - La Coruna v Ath Bilbao (SP1) — 1X2 A @ 2.29 (fair ex-book 0.448; model 0.360031; 2026-12-13T15:15:00+00:00)
  - Sacramento Kings v New Orleans Pelicans (NBA) — ML home @ 2.44 (fair ex-book 0.418; model 0.439039; 2026-12-14T02:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 29; won 4, lost 24, void 0, open 1; expected wins among settled (product of fair probs): 6.709
- By legs: {"2": {"won": 3, "lost": 18, "void": 0, "open": 0}, "3": {"won": 1, "lost": 3, "void": 0, "open": 0}, "4": {"won": 0, "lost": 1, "void": 0, "open": 1}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
