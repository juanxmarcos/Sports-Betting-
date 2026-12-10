# Parlay candidates (shadow) — 2026-12-10 00:00 New York

Developer-only. **Nothing here is published.** Prices are computed products of single-market quotes (`computed_product_not_a_quote`), not bookmaker combined quotes. Method `parlay-fullslate-shadow-v1`; no network request, no API credit.

## 1. Coverage: before (straight picks only) and after (full slate)

| Measure | Stage-1 (published picks) | Full-slate engine |
|---|---|---|
| Legs considered today | 5 picks | 54 events |
| Usable legs | 5 | 12 (candidate legs 59, events with a leg 44) |
| Combinations checked | 26 | 64 (bounded; truncated: False) |
| Passed leg/combination screens | 0 | 16 |

| Sport | Events today | Fresh prices | Stored model prob | Events with candidate legs |
|---|---|---|---|---|
| nba | 13 | 13 | 13 | 12 |
| nfl | 1 | 1 | 1 | 0 |
| soccer | 36 | 36 | 0 | 32 |
| tennis | 4 | 0 | 0 | 0 |

Excluded: {"event: model and market disagree strongly": 2, "event: no fresh result-market prices": 4, "event: probability outside research band": 2, "event: too few independent bookmakers": 2, "leg: no bookmaker at or above fair value": 32}

| Legs | Combinations evaluated | Kept (positive computed EV, beam-capped) |
|---|---|---|
| 2 | 40 | 16 |
| 3 | 24 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

The Odds API (read from job log, not called here): last run 2026-12-10T05:02:12+00:00, spent 7, remaining 353.

## 2. Shadow shortlist (not shown on the homepage)

- `pc-7386542d08be` 2 legs at **Coolbet**: computed product 4.712, joint prob (if independent) 0.223, computed EV +5.2%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Iberia 1999 v Red Star Belgrade (UECL) — 1X2 A @ 1.52 (fair ex-book 0.667; model None; 2026-12-10T17:45:00+00:00)
  - Lyon v St. Gilloise (UEL) — 1X2 A @ 3.1 (fair ex-book 0.335; model None; 2026-12-10T20:00:00+00:00)
- `pc-1e6fc1be94af` 2 legs at **1xBet**: computed product 2.431, joint prob (if independent) 0.420, computed EV +2.0%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - SK Brann v Sp Braga (UECL) — 1X2 A @ 1.87 (fair ex-book 0.542; model None; 2026-12-10T17:45:00+00:00)
  - Hapoel Be'er v Juventus (UEL) — 1X2 A @ 1.3 (fair ex-book 0.774; model None; 2026-12-10T17:45:00+00:00)
- `pc-20978464d41d` 2 legs at **Coolbet**: computed product 2.7664, joint prob (if independent) 0.368, computed EV +1.8%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Freiburg v Panathinaikos (UECL) — 1X2 H @ 1.82 (fair ex-book 0.550; model None; 2026-12-10T17:45:00+00:00)
  - Leverkusen v Besiktas (UEL) — 1X2 H @ 1.52 (fair ex-book 0.670; model None; 2026-12-10T20:00:00+00:00)
- `pc-f4a6b72cbcaf` 2 legs at **Coolbet**: computed product 4.35, joint prob (if independent) 0.233, computed EV +1.3%. Blocked: no verified bookmaker combined quote (price shown is a computed product); joint calibration criteria not met
  - Brighton v Monaco (UECL) — 1X2 H @ 1.5 (fair ex-book 0.667; model None; 2026-12-10T20:00:00+00:00)
  - Lech Poznan v Ferencvaros (UEL) — 1X2 H @ 2.9 (fair ex-book 0.349; model None; 2026-12-10T20:00:00+00:00)

## 3. Shadow settlement (`ledger/parlay_candidates_shadow.csv`, read-only from final scores)

- Rows: 23; won 3, lost 16, void 0, open 4; expected wins among settled (product of fair probs): 4.988
- By legs: {"2": {"won": 2, "lost": 14, "void": 0, "open": 4}, "3": {"won": 1, "lost": 1, "void": 0, "open": 0}, "4": {"won": 0, "lost": 1, "void": 0, "open": 0}}
- Far too small for any conclusion; walk-forward multi-leg validation is follow-up work (issue #35, PR B).

## 4. Why not 3–5 recommended parlays today

- Legs cluster in few competitions, and two legs from one competition are never combined.
- Every candidate is shadow: no free source returns a bookmaker's own combined price, so the shown price is a computed product of single-market prices, not a quote.
- Joint calibration not passed (66 disjoint settled pairs of 200 required; 2-leg, six club leagues only).
