# Parlay candidates (shadow) — 2026-12-04 14:00 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 0 picks | 9 events |
| Usable legs | 0 | 4 (candidate legs 9, events with a leg 7) |
| Combinations checked | 0 | 3 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 3 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 2 | 2 | 2 | 2 |
| soccer | 6 | 6 | 6 | 5 |
| tennis | 1 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 1, "event: probability outside research band": 1, "leg: no bookmaker at or above fair value": 3}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 3 | 3 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-04T19:02:09+00:00, spent 8, remaining 440.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-d51c0e866283` 2 legs at **1xBet**: computed product 2.4477, joint prob (if independent) 0.430, computed EV +5.2%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Bayern Munich v Paderborn (D1) — 1X2 H @ 1.23 (fair ex-book 0.837; model 0.820031; 2026-12-04T19:30:00+00:00)
  - Alaves v Espanol (SP1) — 1X2 H @ 1.99 (fair ex-book 0.513; model 0.473182; 2026-12-04T20:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 14; won 3, lost 9, void 0, open 2; expected wins among settled (product of fair probs): 2.861
- By legs: {"2": {"won": 2, "lost": 8, "void": 0, "open": 2}, "3": {"won": 1, "lost": 1, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
