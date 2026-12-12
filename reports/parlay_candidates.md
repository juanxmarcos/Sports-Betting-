# Parlay candidates (shadow) — 2026-12-12 07:00 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 0 picks | 54 events |
| Usable legs | 0 | 10 (candidate legs 46, events with a leg 31) |
| Combinations checked | 0 | 35 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 33 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 8 | 8 | 8 | 7 |
| soccer | 44 | 44 | 44 | 24 |
| tennis | 2 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 2, "event: probability outside research band": 1, "event: too few independent bookmakers": 20, "leg: no bookmaker at or above fair value": 21}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 16 | 15 |
| 3 | 13 | 12 |
| 4 | 5 | 5 |
| 5 | 1 | 1 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-12T12:01:45+00:00, spent 0, remaining 321.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-d02ff78bd084` 5 legs at **DraftKings**: computed product 32.5929, joint prob (if independent) 0.035, computed EV +13.8%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Dortmund v Augsburg (D1) — 1X2 H @ 1.625 (fair ex-book 0.627; model 0.668254; 2026-12-12T14:30:00+00:00)
  - Dundee United v St Mirren (SC0) — 1X2 H @ 1.7142857142857144 (fair ex-book 0.594; model 0.556899; 2026-12-12T15:00:00+00:00)
  - Estoril v Santa Clara (P1) — 1X2 A @ 2.7 (fair ex-book 0.390; model 0.496149; 2026-12-12T15:30:00+00:00)
  - Man City v Chelsea (E0) — 1X2 H @ 1.6666666666666665 (fair ex-book 0.601; model 0.632915; 2026-12-12T17:30:00+00:00)
  - Beveren v Cercle Brugge (B1) — 1X2 H @ 2.6 (fair ex-book 0.400; model 0.414009; 2026-12-12T19:45:00+00:00)
- `pc-93634d0ae878` 3 legs at **1xBet**: computed product 13.3006, joint prob (if independent) 0.078, computed EV +3.9%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - FC Koln v RB Leipzig (D1) — 1X2 A @ 1.95 (fair ex-book 0.520; model 0.516645; 2026-12-12T14:30:00+00:00)
  - Fulham v Brentford (E0) — 1X2 A @ 2.32 (fair ex-book 0.432; model 0.410158; 2026-12-12T15:00:00+00:00)
  - Le Havre v Le Mans (F1) — 1X2 H @ 2.94 (fair ex-book 0.347; model 0.295754; 2026-12-12T19:45:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 28; won 4, lost 19, void 0, open 5; expected wins among settled (product of fair probs): 6.232
- By legs: {"2": {"won": 3, "lost": 17, "void": 0, "open": 1}, "3": {"won": 1, "lost": 1, "void": 0, "open": 2}, "4": {"won": 0, "lost": 1, "void": 0, "open": 0}, "5": {"won": 0, "lost": 0, "void": 0, "open": 2}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
