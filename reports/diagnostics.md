# Sports Betting Doyen — diagnostics (2026-12-15 20:19 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 82 → complete history 82 → valid forecast 82 → fresh odds available 82 → stale odds only 0 → three plus bookmakers 10 → fully evaluated 10 → markets evaluated 296 → markets positive ev 10 → events positive ev 8 → events passing all rules 2 → final recommendations 0
  - market rejections: too few bookmakers (266), EV below threshold (26), odds outside range (2)
  - primary blocker per event: too few bookmakers price these markets (72), prices are in line with the sharp market (8), qualified (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 256 → markets positive ev 16 → events positive ev 10 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (147), too few bookmakers (102), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (2), too few bookmakers price these markets (2)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 3 → stale odds only 0 → three plus bookmakers 3 → fully evaluated 3 → markets evaluated 40 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (26), too few bookmakers (12), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (51), prices are in line with the sharp market (2), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 16 → complete history 6 → valid forecast 16 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (16)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 100, 'median_odds_age_h': 0.0, 'median_bookmakers': 15.0, 'share_3plus_books': 0.76}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 3, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '274', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_uefa_europa_conference_league', 'soccer_italy_serie_a'], 'matched': 46, 'unmatched': ['soccer_uefa_europa_conference_league: Universitatea Craiova v FC Copenhagen'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-15T20:17:35+00:00
- football-data:E0: last success 2026-12-15T20:17:35+00:00
- football-data:E1: last success 2026-12-15T20:17:35+00:00
- football-data:SP1: last success 2026-12-15T20:17:35+00:00
- football-data:D1: last success 2026-12-15T20:17:35+00:00
- football-data:I1: last success 2026-12-15T20:17:35+00:00
- football-data:F1: last success 2026-12-15T20:17:35+00:00
- football-data:N1: last success 2026-12-15T20:17:35+00:00
- football-data:P1: last success 2026-12-15T20:17:35+00:00
- football-data:B1: last success 2026-12-15T20:17:35+00:00
- football-data:SC0: last success 2026-12-15T20:17:35+00:00
- espn:international: last success 2026-12-15T20:18:48+00:00
- the-odds-api: last success 2026-12-15T20:19:04+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-15T20:18:49+00:00
- espn:nba: last success 2026-12-15T20:18:51+00:00
- espn:tennis: last success 2026-12-15T20:19:14+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-15T20:18:58+00:00
- espn:club-fixtures: last success 2026-12-15T20:18:08+00:00
