# Sports Betting Doyen — diagnostics (2026-12-15 14:07 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 81 → complete history 81 → valid forecast 81 → fresh odds available 81 → stale odds only 0 → three plus bookmakers 10 → fully evaluated 10 → markets evaluated 369 → markets positive ev 12 → events positive ev 9 → events passing all rules 1 → final recommendations 0
  - market rejections: too few bookmakers (339), EV below threshold (27), odds outside range (2)
  - primary blocker per event: too few bookmakers price these markets (71), prices are in line with the sharp market (9), qualified (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 276 → markets positive ev 26 → events positive ev 10 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (166), too few bookmakers (98), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (10), qualified (3), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 2 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 30 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (16), too few bookmakers (14)
  - primary blocker per event: no bookmaker prices yet (52), prices are in line with the sharp market (2)

**TENNIS**: events discovered 19 → complete history 7 → valid forecast 19 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (19)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 99, 'median_odds_age_h': 6.1, 'median_bookmakers': 15, 'share_3plus_books': 0.77}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 6.1, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 6.1, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '282', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_uefa_europa_conference_league'], 'matched': 35, 'unmatched': ['soccer_uefa_europa_conference_league: Universitatea Craiova v FC Copenhagen'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-15T07:58:50+00:00
- football-data:E0: last success 2026-12-15T07:58:52+00:00
- football-data:E1: last success 2026-12-15T07:58:54+00:00
- football-data:SP1: last success 2026-12-15T07:58:55+00:00
- football-data:D1: last success 2026-12-15T07:58:56+00:00
- football-data:I1: last success 2026-12-15T07:58:58+00:00
- football-data:F1: last success 2026-12-15T07:58:59+00:00
- football-data:N1: last success 2026-12-15T07:59:01+00:00
- football-data:P1: last success 2026-12-15T07:59:02+00:00
- football-data:B1: last success 2026-12-15T07:59:04+00:00
- football-data:SC0: last success 2026-12-15T07:59:05+00:00
- espn:international: last success 2026-12-15T08:00:23+00:00
- the-odds-api: last success 2026-12-15T08:00:38+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-15T08:00:24+00:00
- espn:nba: last success 2026-12-15T08:00:25+00:00
- espn:tennis: last success 2026-12-15T08:00:53+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-15T08:00:32+00:00
- espn:club-fixtures: last success 2026-12-15T07:59:40+00:00
