# Parlay candidates (shadow) — 2026-12-17 02:12 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 28 events |
| Usable legs | 5 | 7 (candidate legs 23, events with a leg 18) |
| Combinations checked | 26 | 8 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 4 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 3 | 3 | 3 | 2 |
| nfl | 1 | 1 | 1 | 1 |
| soccer | 18 | 18 | 0 | 15 |
| tennis | 6 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 1, "event: no fresh result-market prices": 6, "event: probability outside research band": 2, "event: too few independent bookmakers": 1, "leg: no bookmaker at or above fair value": 11}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 6 | 4 |
| 3 | 2 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-17T07:14:48+00:00, spent 7, remaining 250.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-4fbe4ebe988e` 2 legs at **Unibet**: computed product 7.965, joint prob (if independent) 0.131, computed EV +4.2%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Pafos v Hearts (UECL) — 1X2 A @ 2.95 (fair ex-book 0.353; model None; 2026-12-17T20:00:00+00:00)
  - Denver Nuggets v Atlanta Hawks (NBA) — ML away @ 2.7 (fair ex-book 0.371; model 0.45725; 2026-12-18T02:00:00+00:00)
- `pc-4969fc411835` 2 legs at **Unibet**: computed product 2.2444, joint prob (if independent) 0.450, computed EV +1.0%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Kauno Zalgiris v Freiburg (UECL) — 1X2 A @ 1.24 (fair ex-book 0.814; model None; 2026-12-17T20:00:00+00:00)
  - Indiana Pacers v Portland Trail Blazers (NBA) — ML away @ 1.81 (fair ex-book 0.553; model 0.556038; 2026-12-18T00:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 31; won 4, lost 25, void 0, open 2; expected wins among settled (product of fair probs): 6.727
- By legs: {"2": {"won": 3, "lost": 18, "void": 0, "open": 2}, "3": {"won": 1, "lost": 3, "void": 0, "open": 0}, "4": {"won": 0, "lost": 2, "void": 0, "open": 0}, "5": {"won": 0, "lost": 2, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
