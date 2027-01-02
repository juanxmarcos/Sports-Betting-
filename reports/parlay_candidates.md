# Parlay candidates (shadow) — 2027-01-02 02:41 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 47 events |
| Usable legs | 5 | 5 (candidate legs 21, events with a leg 14) |
| Combinations checked | 26 | 4 (bounded; truncated: False) |
| Passed leg/combination screens | 8 | 2 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 10 | 10 | 10 | 9 |
| nfl | 2 | 2 | 2 | 2 |
| soccer | 27 | 26 | 27 | 3 |
| tennis | 8 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 9, "event: probability outside research band": 3, "event: too few independent bookmakers": 21, "leg: no bookmaker at or above fair value": 9}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 4 | 2 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2027-01-02T07:43:08+00:00, spent 7, remaining 477.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-b68c4f4371b4` 2 legs at **1xBet**: computed product 5.6966, joint prob (if independent) 0.180, computed EV +2.5%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Cagliari v Genoa (I1) — 1X2 D @ 3.13 (fair ex-book 0.327; model 0.302606; 2027-01-02T11:30:00+00:00)
  - Portland Trail Blazers v Boston Celtics (NBA) — ML away @ 1.82 (fair ex-book 0.550; model 0.65839; 2027-01-03T03:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 40; won 9, lost 30, void 0, open 1; expected wins among settled (product of fair probs): 9.754
- By legs: {"2": {"won": 8, "lost": 22, "void": 0, "open": 1}, "3": {"won": 1, "lost": 4, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
