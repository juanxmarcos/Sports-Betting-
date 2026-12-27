# Parlay candidates (shadow) — 2026-12-27 02:07 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 31 events |
| Usable legs | 5 | 6 (candidate legs 34, events with a leg 22) |
| Combinations checked | 26 | 10 (bounded; truncated: False) |
| Passed leg/combination screens | 4 | 4 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 12 | 12 | 12 | 7 |
| nfl | 9 | 9 | 9 | 7 |
| soccer | 10 | 9 | 10 | 8 |

Excluded: {"event: model and market disagree strongly": 5, "event: no fresh result-market prices": 1, "event: probability outside research band": 2, "event: too few independent bookmakers": 1, "leg: no bookmaker at or above fair value": 16}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 8 | 4 |
| 3 | 2 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-27T07:08:26+00:00, spent 7, remaining 83.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-f6dff2da9f20` 2 legs at **1xBet**: computed product 4.2108, joint prob (if independent) 0.244, computed EV +2.8%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Coventry v Chelsea (E0) — 1X2 A @ 1.74 (fair ex-book 0.590; model 0.496157; 2026-12-27T14:00:00+00:00)
  - Detroit Pistons v Portland Trail Blazers (NBA) — ML away @ 2.42 (fair ex-book 0.414; model 0.37968; 2026-12-28T00:00:00+00:00)
- `pc-9f60d449015d` 2 legs at **1xBet**: computed product 1.7712, joint prob (if independent) 0.569, computed EV +0.8%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Crystal Palace v Arsenal (E0) — 1X2 A @ 1.44 (fair ex-book 0.699; model 0.679141; 2026-12-27T19:00:00+00:00)
  - New York Knicks v Brooklyn Nets (NBA) — ML home @ 1.23 (fair ex-book 0.814; model 0.76458; 2026-12-27T23:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 38; won 9, lost 27, void 0, open 2; expected wins among settled (product of fair probs): 8.773
- By legs: {"2": {"won": 8, "lost": 19, "void": 0, "open": 2}, "3": {"won": 1, "lost": 4, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
