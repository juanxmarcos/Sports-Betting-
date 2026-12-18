# Parlay candidates (shadow) — 2026-12-18 01:31 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 22 events |
| Usable legs | 5 | 3 (candidate legs 22, events with a leg 15) |
| Combinations checked | 26 | 1 (bounded; truncated: False) |
| Passed leg/combination screens | 10 | 1 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 12 | 12 | 12 | 9 |
| soccer | 6 | 6 | 6 | 6 |
| tennis | 4 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 2, "event: no fresh result-market prices": 4, "event: probability outside research band": 1, "leg: no bookmaker at or above fair value": 12}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 1 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-18T06:33:22+00:00, spent 7, remaining 234.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-2d89bb176d27` 2 legs at **1xBet**: computed product 3.1302, joint prob (if independent) 0.331, computed EV +3.7%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Frosinone v Lazio (I1) — 1X2 A @ 2.22 (fair ex-book 0.455; model 0.454625; 2026-12-18T17:30:00+00:00)
  - Bayern Munich v Werder Bremen (D1) — 1X2 H @ 1.41 (fair ex-book 0.728; model 0.830366; 2026-12-18T19:30:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 32; won 6, lost 25, void 0, open 1; expected wins among settled (product of fair probs): 7.307
- By legs: {"2": {"won": 5, "lost": 18, "void": 0, "open": 1}, "3": {"won": 1, "lost": 3, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
