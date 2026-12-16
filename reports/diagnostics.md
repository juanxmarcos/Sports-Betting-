# Sports Betting Doyen — diagnostics (2026-12-16 20:04 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 301 → markets positive ev 23 → events positive ev 17 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (244), EV below threshold (47), odds outside range (6)
  - primary blocker per event: too few bookmakers price these markets (64), prices are in line with the sharp market (14), qualified (4), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 234 → markets positive ev 24 → events positive ev 13 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (148), too few bookmakers (78), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (4), qualified (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 192 → markets positive ev 4 → events positive ev 4 → events passing all rules 0 → final recommendations 5
  - market rejections: EV below threshold (111), too few bookmakers (76), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (42), prices are in line with the sharp market (10), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 10 → complete history 5 → valid forecast 10 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (10)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '258', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_uefa_europa_conference_league', 'soccer_italy_serie_a'], 'matched': 56, 'unmatched': ['soccer_uefa_europa_conference_league: Universitatea Craiova v FC Copenhagen'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-16T20:02:41+00:00
- football-data:E0: last success 2026-12-16T20:02:42+00:00
- football-data:E1: last success 2026-12-16T20:02:43+00:00
- football-data:SP1: last success 2026-12-16T20:02:44+00:00
- football-data:D1: last success 2026-12-16T20:02:45+00:00
- football-data:I1: last success 2026-12-16T20:02:47+00:00
- football-data:F1: last success 2026-12-16T20:02:48+00:00
- football-data:N1: last success 2026-12-16T20:02:49+00:00
- football-data:P1: last success 2026-12-16T20:02:50+00:00
- football-data:B1: last success 2026-12-16T20:02:51+00:00
- football-data:SC0: last success 2026-12-16T20:02:52+00:00
- espn:international: last success 2026-12-16T20:04:09+00:00
- the-odds-api: last success 2026-12-16T20:04:33+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-16T20:04:10+00:00
- espn:nba: last success 2026-12-16T20:04:12+00:00
- espn:tennis: last success 2026-12-16T20:04:42+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-16T20:04:26+00:00
- espn:club-fixtures: last success 2026-12-16T20:03:26+00:00
