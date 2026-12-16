# Sports Betting Doyen — diagnostics (2026-12-16 04:54 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 255 → markets positive ev 21 → events positive ev 16 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (198), EV below threshold (46), odds outside range (6)
  - primary blocker per event: too few bookmakers price these markets (64), prices are in line with the sharp market (13), qualified (5), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 262 → markets positive ev 18 → events positive ev 11 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (146), too few bookmakers (108), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (2), too few bookmakers price these markets (2), qualified (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 11 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 72 → markets positive ev 2 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (66), EV below threshold (4), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (44), too few bookmakers price these markets (10), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 16 → complete history 7 → valid forecast 16 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (16)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.09}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '273', 'credits_spent': 1, 'fetched': ['soccer_netherlands_eredivisie'], 'matched': 9, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-16T04:53:04+00:00
- football-data:E0: last success 2026-12-16T04:53:05+00:00
- football-data:E1: last success 2026-12-16T04:53:06+00:00
- football-data:SP1: last success 2026-12-16T04:53:07+00:00
- football-data:D1: last success 2026-12-16T04:53:08+00:00
- football-data:I1: last success 2026-12-16T04:53:09+00:00
- football-data:F1: last success 2026-12-16T04:53:10+00:00
- football-data:N1: last success 2026-12-16T04:53:11+00:00
- football-data:P1: last success 2026-12-16T04:53:12+00:00
- football-data:B1: last success 2026-12-16T04:53:13+00:00
- football-data:SC0: last success 2026-12-16T04:53:14+00:00
- espn:international: last success 2026-12-16T04:54:20+00:00
- the-odds-api: last success 2026-12-16T04:54:29+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-16T04:54:21+00:00
- espn:nba: last success 2026-12-16T04:54:22+00:00
- espn:tennis: last success 2026-12-16T04:54:44+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-16T04:54:25+00:00
- espn:club-fixtures: last success 2026-12-16T04:53:43+00:00
