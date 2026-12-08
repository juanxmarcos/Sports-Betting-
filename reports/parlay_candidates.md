# Parlay candidates (shadow) — 2026-12-08 02:55 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 19 events |
| Usable legs | 5 | 6 (candidate legs 22, events with a leg 17) |
| Combinations checked | 26 | 8 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 2 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 2 | 2 | 2 | 2 |
| soccer | 17 | 17 | 8 | 15 |

Excluded: {"event: too few independent bookmakers": 2, "leg: no bookmaker at or above fair value": 11}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 7 | 2 |
| 3 | 1 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-08T07:56:59+00:00, spent 7, remaining 384.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-75319d7d8193` 2 legs at **GTbets**: computed product 3.45, joint prob (if independent) 0.294, computed EV +1.3%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Viking FK v Feyenoord (UCL) — 1X2 H @ 2.3 (fair ex-book 0.440; model None; 2026-12-08T17:45:00+00:00)
  - Birmingham v Watford (E1) — 1X2 H @ 1.5 (fair ex-book 0.668; model 0.606017; 2026-12-08T20:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 19; won 3, lost 15, void 0, open 1; expected wins among settled (product of fair probs): 4.694
- By legs: {"2": {"won": 2, "lost": 13, "void": 0, "open": 1}, "3": {"won": 1, "lost": 1, "void": 0, "open": 0}, "4": {"won": 0, "lost": 1, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
