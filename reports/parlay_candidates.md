# Parlay candidates (shadow) — 2026-12-20 01:13 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 54 events |
| Usable legs | 5 | 9 (candidate legs 52, events with a leg 36) |
| Combinations checked | 26 | 17 (bounded; truncated: False) |
| Passed leg/combination screens | 4 | 13 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 10 | 10 | 10 | 4 |
| nfl | 12 | 12 | 12 | 8 |
| soccer | 31 | 31 | 31 | 24 |
| tennis | 1 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 3, "event: no fresh result-market prices": 1, "event: probability outside research band": 4, "event: too few independent bookmakers": 10, "leg: no bookmaker at or above fair value": 27}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 13 | 10 |
| 3 | 4 | 3 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-20T06:15:00+00:00, spent 7, remaining 200.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-8eade0dc9fa5` 3 legs at **1xBet**: computed product 11.0157, joint prob (if independent) 0.098, computed EV +7.6%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Vallecano v Malaga (SP1) — 1X2 H @ 1.6 (fair ex-book 0.642; model 0.63665; 2026-12-20T13:00:00+00:00)
  - Freiburg v Stuttgart (D1) — 1X2 H @ 2.08 (fair ex-book 0.482; model 0.432948; 2026-12-20T14:30:00+00:00)
  - Genoa v Udinese (I1) — 1X2 D @ 3.31 (fair ex-book 0.316; model 0.277791; 2026-12-20T17:00:00+00:00)
- `pc-be89d8a00a4a` 2 legs at **Unibet**: computed product 3.468, joint prob (if independent) 0.293, computed EV +1.5%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Cambuur v Groningen (N1) — 1X2 A @ 2.55 (fair ex-book 0.397; model 0.326326; 2026-12-20T13:30:00+00:00)
  - Las Vegas Raiders v Denver Broncos (NFL) — ML away @ 1.36 (fair ex-book 0.738; model 0.729873; 2026-12-20T21:25:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 36; won 8, lost 26, void 0, open 2; expected wins among settled (product of fair probs): 8.383
- By legs: {"2": {"won": 7, "lost": 19, "void": 0, "open": 1}, "3": {"won": 1, "lost": 3, "void": 0, "open": 1}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
