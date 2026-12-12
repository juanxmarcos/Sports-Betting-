# Parlay candidates (shadow) — 2026-12-12 01:01 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 54 events |
| Usable legs | 5 | 15 (candidate legs 69, events with a leg 47) |
| Combinations checked | 26 | 89 (bounded; truncated: False) |
| Passed leg/combination screens | 26 | 71 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 8 | 8 | 8 | 8 |
| soccer | 44 | 44 | 44 | 39 |
| tennis | 2 | 0 | 0 | 0 |

Excluded: {"event: no fresh result-market prices": 2, "event: probability outside research band": 3, "event: too few independent bookmakers": 2, "leg: no bookmaker at or above fair value": 32}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 28 | 25 |
| 3 | 33 | 26 |
| 4 | 22 | 16 |
| 5 | 6 | 4 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-12T06:02:47+00:00, spent 7, remaining 321.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-d9632b32acf9` 5 legs at **1xBet**: computed product 74.8276, joint prob (if independent) 0.014, computed EV +6.7%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Cagliari v Venezia (I1) — 1X2 D @ 3.29 (fair ex-book 0.306; model 0.287343; 2026-12-12T14:00:00+00:00)
  - FC Koln v RB Leipzig (D1) — 1X2 A @ 1.95 (fair ex-book 0.520; model 0.516654; 2026-12-12T14:30:00+00:00)
  - Fulham v Brentford (E0) — 1X2 A @ 2.32 (fair ex-book 0.432; model 0.410163; 2026-12-12T15:00:00+00:00)
  - Villarreal v Vallecano (SP1) — 1X2 H @ 1.71 (fair ex-book 0.597; model 0.627296; 2026-12-12T15:15:00+00:00)
  - Le Havre v Le Mans (F1) — 1X2 H @ 2.94 (fair ex-book 0.347; model 0.295748; 2026-12-12T19:45:00+00:00)
- `pc-212b4e360657` 2 legs at **LeoVegas**: computed product 6.188, joint prob (if independent) 0.169, computed EV +4.5%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Stoke v West Brom (E1) — 1X2 D @ 3.4 (fair ex-book 0.305; model 0.296783; 2026-12-12T12:30:00+00:00)
  - Brest v Troyes (F1) — 1X2 H @ 1.82 (fair ex-book 0.554; model 0.582908; 2026-12-12T19:45:00+00:00)
- `pc-1f2213b3682c` 3 legs at **Bwin**: computed product 5.6558, joint prob (if independent) 0.181, computed EV +2.2%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Paris SG v Paris FC (F1) — 1X2 H @ 1.47 (fair ex-book 0.683; model 0.670819; 2026-12-12T16:15:00+00:00)
  - M'gladbach v Ein Frankfurt (D1) — 1X2 A @ 2.25 (fair ex-book 0.446; model 0.414792; 2026-12-12T17:30:00+00:00)
  - Heerenveen v Go Ahead Eagles (N1) — 1X2 H @ 1.71 (fair ex-book 0.593; model 0.558393; 2026-12-12T17:45:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 26; won 4, lost 19, void 0, open 3; expected wins among settled (product of fair probs): 6.232
- By legs: {"2": {"won": 3, "lost": 17, "void": 0, "open": 1}, "3": {"won": 1, "lost": 1, "void": 0, "open": 1}, "4": {"won": 0, "lost": 1, "void": 0, "open": 0}, "5": {"won": 0, "lost": 0, "void": 0, "open": 1}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
