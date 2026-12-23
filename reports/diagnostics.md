# Sports Betting Doyen — diagnostics (2026-12-23 07:12 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 58 → complete history 58 → valid forecast 58 → fresh odds available 54 → stale odds only 0 → three plus bookmakers 46 → fully evaluated 46 → markets evaluated 174 → markets positive ev 21 → events positive ev 18 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (124), too few bookmakers (36), odds outside range (13)
  - primary blocker per event: prices are in line with the sharp market (42), too few bookmakers price these markets (8), no bookmaker prices yet (4), value only at long odds outside the allowed range (3), qualified (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 240 → markets positive ev 15 → events positive ev 10 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (170), too few bookmakers (70)
  - primary blocker per event: prices are in line with the sharp market (15), too few bookmakers price these markets (1)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 20 → stale odds only 0 → three plus bookmakers 20 → fully evaluated 20 → markets evaluated 290 → markets positive ev 20 → events positive ev 13 → events passing all rules 2 → final recommendations 5
  - market rejections: EV below threshold (179), too few bookmakers (106), odds outside range (3)
  - primary blocker per event: no bookmaker prices yet (33), prices are in line with the sharp market (14), qualified (2), value only at long odds outside the allowed range (2), too few bookmakers price these markets (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 54, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 20, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '151', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_belgium_first_div'], 'matched': 45, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-23T07:11:32+00:00
- football-data:E0: last success 2026-12-23T07:11:32+00:00
- football-data:E1: last success 2026-12-23T07:11:32+00:00
- football-data:SP1: last success 2026-12-23T07:11:32+00:00
- football-data:D1: last success 2026-12-23T07:11:32+00:00
- football-data:I1: last success 2026-12-23T07:11:32+00:00
- football-data:F1: last success 2026-12-23T07:11:32+00:00
- football-data:N1: last success 2026-12-23T07:11:33+00:00
- football-data:P1: last success 2026-12-23T07:11:33+00:00
- football-data:B1: last success 2026-12-23T07:11:33+00:00
- football-data:SC0: last success 2026-12-23T07:11:33+00:00
- espn:international: last success 2026-12-23T07:12:35+00:00
- the-odds-api: last success 2026-12-23T07:12:44+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-23T07:12:35+00:00
- espn:nba: last success 2026-12-23T07:12:36+00:00
- espn:tennis: last success 2026-12-23T07:12:54+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-23T07:12:40+00:00
- espn:club-fixtures: last success 2026-12-23T07:11:59+00:00
