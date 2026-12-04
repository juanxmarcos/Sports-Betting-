# Parlay candidates (shadow) — 2026-12-04 06:19 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 17 events |
| Usable legs | 5 | 3 (candidate legs 8, events with a leg 5) |
| Combinations checked | 26 | 1 (bounded; truncated: False) |
| Passed leg/combination screens | 3 | 1 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 2 | 2 | 2 | 2 |
| soccer | 7 | 7 | 7 | 3 |
| tennis | 8 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 8, "event: probability outside research band": 1, "event: too few independent bookmakers": 3, "leg: no bookmaker at or above fair value": 2}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 1 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-04T11:21:24+00:00, spent 7, remaining 448.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-6b4d1f5cfadd` 2 legs at **1xBet**: computed product 4.1216, joint prob (if independent) 0.245, computed EV +1.1%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Telstar v Groningen (N1) — 1X2 A @ 2.24 (fair ex-book 0.448; model 0.374955; 2026-12-04T19:00:00+00:00)
  - Bologna v Roma (I1) — 1X2 A @ 1.84 (fair ex-book 0.548; model 0.557789; 2026-12-04T19:45:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 13; won 3, lost 9, void 0, open 1; expected wins among settled (product of fair probs): 2.861
- By legs: {"2": {"won": 2, "lost": 8, "void": 0, "open": 1}, "3": {"won": 1, "lost": 1, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
