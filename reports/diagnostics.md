# Sports Betting Doyen — diagnostics (2026-12-21 01:38 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 45 → complete history 45 → valid forecast 45 → fresh odds available 44 → stale odds only 0 → three plus bookmakers 31 → fully evaluated 31 → markets evaluated 198 → markets positive ev 21 → events positive ev 18 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (105), EV below threshold (71), odds outside range (17), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (23), too few bookmakers price these markets (13), qualified (4), value only at long odds outside the allowed range (3), extreme disagreement (review) (1), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 15 → stale odds only 1 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 172 → markets positive ev 9 → events positive ev 5 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (99), too few bookmakers (66), odds outside range (4)
  - primary blocker per event: prices are in line with the sharp market (10), value only at long odds outside the allowed range (2), qualified (2), only stale prices available (1), too few bookmakers price these markets (1)

**NBA**: events discovered 52 → complete history 52 → valid forecast 52 → fresh odds available 2 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 38 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (20), too few bookmakers (18)
  - primary blocker per event: no bookmaker prices yet (50), too few bookmakers price these markets (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 44, 'median_odds_age_h': 0.0, 'median_bookmakers': 14.0, 'share_3plus_books': 0.7}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 14.5, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '190', 'credits_spent': 10, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_portugal_primeira_liga', 'soccer_epl', 'soccer_spain_la_liga', 'soccer_belgium_first_div'], 'matched': 42, 'unmatched': ['americanfootball_nfl: Las Vegas Raiders v Tennessee Titans'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-21T01:36:33+00:00
- football-data:E0: last success 2026-12-21T01:36:34+00:00
- football-data:E1: last success 2026-12-21T01:36:35+00:00
- football-data:SP1: last success 2026-12-21T01:36:37+00:00
- football-data:D1: last success 2026-12-21T01:36:38+00:00
- football-data:I1: last success 2026-12-21T01:36:39+00:00
- football-data:F1: last success 2026-12-21T01:36:40+00:00
- football-data:N1: last success 2026-12-21T01:36:41+00:00
- football-data:P1: last success 2026-12-21T01:36:42+00:00
- football-data:B1: last success 2026-12-21T01:36:43+00:00
- football-data:SC0: last success 2026-12-21T01:36:44+00:00
- espn:international: last success 2026-12-21T01:38:06+00:00
- the-odds-api: last success 2026-12-21T01:38:23+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-21T01:38:08+00:00
- espn:nba: last success 2026-12-21T01:38:09+00:00
- espn:tennis: last success 2026-12-21T01:38:35+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-21T01:38:14+00:00
- espn:club-fixtures: last success 2026-12-21T01:37:20+00:00
