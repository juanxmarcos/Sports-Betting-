# Sports Betting Doyen — diagnostics (2026-12-16 10:00 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 271 → markets positive ev 21 → events positive ev 16 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (214), EV below threshold (46), odds outside range (6)
  - primary blocker per event: too few bookmakers price these markets (64), prices are in line with the sharp market (13), qualified (5), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 212 → markets positive ev 13 → events positive ev 6 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (120), too few bookmakers (84), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (10), value only at long odds outside the allowed range (4), too few bookmakers price these markets (1), qualified (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 196 → markets positive ev 5 → events positive ev 5 → events passing all rules 1 → final recommendations 5
  - market rejections: EV below threshold (130), too few bookmakers (60), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (42), prices are in line with the sharp market (11), qualified (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 15 → complete history 6 → valid forecast 15 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (15)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': None, 'credits_spent': None, 'fetched': None, 'matched': None, 'unmatched': None, 'skipped_no_matching_event': None, 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-16T09:59:17+00:00
- football-data:E0: last success 2026-12-16T09:59:17+00:00
- football-data:E1: last success 2026-12-16T09:59:17+00:00
- football-data:SP1: last success 2026-12-16T09:59:18+00:00
- football-data:D1: last success 2026-12-16T09:59:18+00:00
- football-data:I1: last success 2026-12-16T09:59:18+00:00
- football-data:F1: last success 2026-12-16T09:59:18+00:00
- football-data:N1: last success 2026-12-16T09:59:18+00:00
- football-data:P1: last success 2026-12-16T09:59:18+00:00
- football-data:B1: last success 2026-12-16T09:59:18+00:00
- football-data:SC0: last success 2026-12-16T09:59:19+00:00
- espn:international: last success 2026-12-16T10:00:25+00:00
- the-odds-api: last success 2026-12-16T06:04:36+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-16T10:00:26+00:00
- espn:nba: last success 2026-12-16T10:00:27+00:00
- espn:tennis: last success 2026-12-16T10:00:54+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-16T10:00:36+00:00
- espn:club-fixtures: last success 2026-12-16T09:59:47+00:00
