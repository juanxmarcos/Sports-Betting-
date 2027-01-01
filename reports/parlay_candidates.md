# Parlay candidates (shadow) — 2027-01-01 03:09 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 37 events |
| Usable legs | 5 | 3 (candidate legs 18, events with a leg 15) |
| Combinations checked | 26 | 1 (bounded; truncated: False) |
| Passed leg/combination screens | 3 | 1 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 6 | 6 | 6 | 3 |
| soccer | 13 | 13 | 13 | 12 |
| tennis | 18 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 18, "event: probability outside research band": 4, "leg: no bookmaker at or above fair value": 12}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 1 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2027-01-01T08:10:48+00:00, spent 7, remaining 493.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-f7af7b505fb0` 2 legs at **1xBet**: computed product 6.023, joint prob (if independent) 0.168, computed EV +1.0%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Leeds v Everton (E0) — 1X2 H @ 1.9 (fair ex-book 0.528; model 0.535215; 2027-01-01T20:00:00+00:00)
  - Detroit Pistons v Orlando Magic (NBA) — ML away @ 3.17 (fair ex-book 0.318; model 0.361022; 2027-01-02T00:30:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 39; won 9, lost 29, void 0, open 1; expected wins among settled (product of fair probs): 9.587
- By legs: {"2": {"won": 8, "lost": 21, "void": 0, "open": 1}, "3": {"won": 1, "lost": 4, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
