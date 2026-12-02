# Parlay candidates (shadow) — 2026-12-02 03:16 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 37 events |
| Usable legs | 5 | 6 (candidate legs 31, events with a leg 25) |
| Combinations checked | 26 | 7 (bounded; truncated: False) |
| Passed leg/combination screens | 2 | 5 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 11 | 11 | 11 | 10 |
| soccer | 16 | 16 | 16 | 15 |
| tennis | 10 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 1, "event: no fresh result-market prices": 10, "event: probability outside research band": 1, "leg: no bookmaker at or above fair value": 19}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 6 | 4 |
| 3 | 1 | 1 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-02T08:18:04+00:00, spent 7, remaining 478.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-56f64cb5208f` 3 legs at **1xBet**: computed product 6.0362, joint prob (if independent) 0.174, computed EV +5.2%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Sociedad v Real Madrid (SP1) — 1X2 A @ 1.45 (fair ex-book 0.702; model 0.631769; 2026-12-02T18:00:00+00:00)
  - Liverpool v Sunderland (E0) — 1X2 H @ 1.33 (fair ex-book 0.756; model 0.652222; 2026-12-02T19:30:00+00:00)
  - Atlanta Hawks v Indiana Pacers (NBA) — ML away @ 3.13 (fair ex-book 0.328; model 0.269934; 2026-12-03T01:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 12; won 2, lost 9, void 0, open 1; expected wins among settled (product of fair probs): 2.686
- By legs: {"2": {"won": 2, "lost": 8, "void": 0, "open": 0}, "3": {"won": 0, "lost": 1, "void": 0, "open": 1}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
