# Sports Betting Doyen — diagnostics (2026-12-17 07:15 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 265 → markets positive ev 22 → events positive ev 17 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (208), EV below threshold (47), odds outside range (6)
  - primary blocker per event: too few bookmakers price these markets (64), prices are in line with the sharp market (14), qualified (4), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 196 → markets positive ev 11 → events positive ev 7 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (112), too few bookmakers (76), odds outside range (8)
  - primary blocker per event: prices are in line with the sharp market (10), value only at long odds outside the allowed range (4), too few bookmakers price these markets (2)

**NBA**: events discovered 57 → complete history 57 → valid forecast 57 → fresh odds available 3 → stale odds only 0 → three plus bookmakers 3 → fully evaluated 3 → markets evaluated 46 → markets positive ev 6 → events positive ev 3 → events passing all rules 1 → final recommendations 2
  - market rejections: EV below threshold (37), too few bookmakers (8)
  - primary blocker per event: no bookmaker prices yet (54), prices are in line with the sharp market (2), qualified (1)

**TENNIS**: events discovered 10 → complete history 6 → valid forecast 10 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (10)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 3, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '250', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_uefa_europa_conference_league'], 'matched': 36, 'unmatched': ['soccer_uefa_europa_conference_league: Universitatea Craiova v FC Copenhagen'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-17T07:12:52+00:00
- football-data:E0: last success 2026-12-17T07:12:53+00:00
- football-data:E1: last success 2026-12-17T07:12:53+00:00
- football-data:SP1: last success 2026-12-17T07:12:53+00:00
- football-data:D1: last success 2026-12-17T07:12:53+00:00
- football-data:I1: last success 2026-12-17T07:12:53+00:00
- football-data:F1: last success 2026-12-17T07:12:53+00:00
- football-data:N1: last success 2026-12-17T07:12:53+00:00
- football-data:P1: last success 2026-12-17T07:12:53+00:00
- football-data:B1: last success 2026-12-17T07:12:53+00:00
- football-data:SC0: last success 2026-12-17T07:12:54+00:00
- espn:international: last success 2026-12-17T07:14:19+00:00
- the-odds-api: last success 2026-12-17T07:14:52+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-17T07:14:20+00:00
- espn:nba: last success 2026-12-17T07:14:21+00:00
- espn:tennis: last success 2026-12-17T07:15:03+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-17T07:14:45+00:00
- espn:club-fixtures: last success 2026-12-17T07:13:26+00:00
