# Parlay candidates (shadow) — 2026-12-05 03:59 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 54 events |
| Usable legs | 5 | 13 (candidate legs 30, events with a leg 26) |
| Combinations checked | 26 | 50 (bounded; truncated: False) |
| Passed leg/combination screens | 11 | 35 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 2 | 2 | 2 | 1 |
| soccer | 48 | 47 | 48 | 25 |
| tennis | 4 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 2, "event: no fresh result-market prices": 5, "event: probability outside research band": 3, "event: too few independent bookmakers": 18, "leg: no bookmaker at or above fair value": 13}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 24 | 18 |
| 3 | 19 | 13 |
| 4 | 7 | 4 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-05T09:01:35+00:00, spent 7, remaining 432.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-6418183eaca6` 4 legs at **1xBet**: computed product 4.0325, joint prob (if independent) 0.257, computed EV +3.8%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Leeds v Ipswich (E0) — 1X2 H @ 1.48 (fair ex-book 0.682; model 0.677791; 2026-12-05T15:00:00+00:00)
  - Napoli v Lecce (I1) — 1X2 H @ 1.39 (fair ex-book 0.728; model 0.71225; 2026-12-05T19:45:00+00:00)
  - Barcelona v Celta (SP1) — 1X2 H @ 1.21 (fair ex-book 0.839; model 0.841341; 2026-12-05T20:00:00+00:00)
  - Portland Trail Blazers v Memphis Grizzlies (NBA) — ML home @ 1.62 (fair ex-book 0.618; model 0.63245; 2026-12-06T03:00:00+00:00)
- `pc-28ae376e72d2` 2 legs at **Unibet**: computed product 5.712, joint prob (if independent) 0.178, computed EV +1.7%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Bolton v Blackburn (E1) — 1X2 H @ 2.38 (fair ex-book 0.425; model 0.406138; 2026-12-05T12:30:00+00:00)
  - Nott'm Forest v Brighton (E0) — 1X2 A @ 2.4 (fair ex-book 0.419; model 0.404445; 2026-12-05T17:30:00+00:00)
- `pc-9caac498515c` 2 legs at **GTbets**: computed product 2.812, joint prob (if independent) 0.360, computed EV +1.1%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Norwich v Wrexham (E1) — 1X2 H @ 1.85 (fair ex-book 0.543; model 0.482412; 2026-12-05T15:00:00+00:00)
  - Frosinone v Inter (I1) — 1X2 A @ 1.52 (fair ex-book 0.662; model 0.666979; 2026-12-05T17:00:00+00:00)
- `pc-3163e71fab9e` 2 legs at **1xBet**: computed product 2.7714, joint prob (if independent) 0.364, computed EV +0.8%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Monza v Como (I1) — 1X2 A @ 1.49 (fair ex-book 0.673; model 0.735558; 2026-12-05T14:00:00+00:00)
  - Vallecano v Levante (SP1) — 1X2 H @ 1.86 (fair ex-book 0.540; model 0.500329; 2026-12-05T15:15:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 18; won 3, lost 11, void 0, open 4; expected wins among settled (product of fair probs): 3.536
- By legs: {"2": {"won": 2, "lost": 10, "void": 0, "open": 3}, "3": {"won": 1, "lost": 1, "void": 0, "open": 0}, "4": {"won": 0, "lost": 0, "void": 0, "open": 1}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
