# Parlay candidates (shadow) — 2026-12-19 01:08 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 49 events |
| Usable legs | 5 | 8 (candidate legs 46, events with a leg 33) |
| Combinations checked | 26 | 12 (bounded; truncated: False) |
| Passed leg/combination screens | 2 | 4 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 4 | 4 | 4 | 1 |
| nfl | 2 | 2 | 2 | 2 |
| soccer | 41 | 41 | 41 | 30 |
| tennis | 2 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 2, "event: no fresh result-market prices": 2, "event: probability outside research band": 6, "event: too few independent bookmakers": 6, "leg: no bookmaker at or above fair value": 25}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 9 | 4 |
| 3 | 3 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-19T06:10:22+00:00, spent 7, remaining 217.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-0d41e00df5c7` 2 legs at **1xBet**: computed product 2.6426, joint prob (if independent) 0.389, computed EV +2.7%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Elversberg v Hamburg (D1) — 1X2 H @ 1.81 (fair ex-book 0.562; model 0.592222; 2026-12-19T14:30:00+00:00)
  - Bournemouth v Coventry (E0) — 1X2 H @ 1.46 (fair ex-book 0.692; model 0.666693; 2026-12-19T15:00:00+00:00)
- `pc-a78d32476bf4` 2 legs at **1xBet**: computed product 2.8371, joint prob (if independent) 0.356, computed EV +1.0%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Leverkusen v Ein Frankfurt (D1) — 1X2 H @ 1.47 (fair ex-book 0.683; model 0.637509; 2026-12-19T14:30:00+00:00)
  - Leeds v Fulham (E0) — 1X2 H @ 1.93 (fair ex-book 0.521; model 0.493916; 2026-12-19T15:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 34; won 7, lost 25, void 0, open 2; expected wins among settled (product of fair probs): 7.638
- By legs: {"2": {"won": 6, "lost": 18, "void": 0, "open": 2}, "3": {"won": 1, "lost": 3, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
