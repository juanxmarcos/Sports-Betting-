# Sports Betting Doyen — diagnostics (2026-12-13 02:23 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 87 → complete history 87 → valid forecast 87 → fresh odds available 69 → stale odds only 1 → three plus bookmakers 32 → fully evaluated 32 → markets evaluated 269 → markets positive ev 24 → events positive ev 20 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (173), EV below threshold (74), odds outside range (18)
  - primary blocker per event: too few bookmakers price these markets (37), prices are in line with the sharp market (23), no bookmaker prices yet (17), value only at long odds outside the allowed range (5), qualified (4), only stale prices available (1)

**NFL**: events discovered 17 → complete history 17 → valid forecast 17 → fresh odds available 17 → stale odds only 0 → three plus bookmakers 17 → fully evaluated 17 → markets evaluated 192 → markets positive ev 10 → events positive ev 7 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (109), too few bookmakers (76), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (5), too few bookmakers price these markets (1)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 114 → markets positive ev 7 → events positive ev 7 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (69), too few bookmakers (42), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (5), qualified (2), too few bookmakers price these markets (1)

**TENNIS**: events discovered 33 → complete history 10 → valid forecast 33 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (33)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 70, 'median_odds_age_h': 0.0, 'median_bookmakers': 25.5, 'share_3plus_books': 0.79}
- nfl: {'events_with_odds': 17, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '312', 'credits_spent': 9, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_netherlands_eredivisie', 'soccer_italy_serie_a', 'soccer_belgium_first_div'], 'matched': 54, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-13T02:21:06+00:00
- football-data:E0: last success 2026-12-13T02:21:07+00:00
- football-data:E1: last success 2026-12-13T02:21:09+00:00
- football-data:SP1: last success 2026-12-13T02:21:10+00:00
- football-data:D1: last success 2026-12-13T02:21:12+00:00
- football-data:I1: last success 2026-12-13T02:21:13+00:00
- football-data:F1: last success 2026-12-13T02:21:14+00:00
- football-data:N1: last success 2026-12-13T02:21:16+00:00
- football-data:P1: last success 2026-12-13T02:21:17+00:00
- football-data:B1: last success 2026-12-13T02:21:18+00:00
- football-data:SC0: last success 2026-12-13T02:21:20+00:00
- espn:international: last success 2026-12-13T02:22:38+00:00
- the-odds-api: last success 2026-12-13T02:23:02+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-13T02:22:39+00:00
- espn:nba: last success 2026-12-13T02:22:41+00:00
- espn:tennis: last success 2026-12-13T02:23:13+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-13T02:22:52+00:00
- espn:club-fixtures: last success 2026-12-13T02:21:52+00:00
