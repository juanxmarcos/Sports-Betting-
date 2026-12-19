# Sports Betting Doyen — diagnostics (2026-12-19 15:39 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 73 → complete history 73 → valid forecast 73 → fresh odds available 54 → stale odds only 1 → three plus bookmakers 24 → fully evaluated 24 → markets evaluated 204 → markets positive ev 22 → events positive ev 18 → events passing all rules 4 → final recommendations 2
  - market rejections: too few bookmakers (132), EV below threshold (61), odds outside range (7)
  - primary blocker per event: too few bookmakers price these markets (30), prices are in line with the sharp market (18), no bookmaker prices yet (18), qualified (4), value only at long odds outside the allowed range (2), only stale prices available (1)

**NFL**: events discovered 19 → complete history 19 → valid forecast 19 → fresh odds available 19 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 74 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (46), EV below threshold (27), odds outside range (1)
  - primary blocker per event: too few bookmakers price these markets (14), prices are in line with the sharp market (4), value only at long odds outside the allowed range (1)

**NBA**: events discovered 47 → complete history 47 → valid forecast 47 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 24 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (24)
  - primary blocker per event: no bookmaker prices yet (43), too few bookmakers price these markets (4)

**TENNIS**: events discovered 1 → complete history 1 → valid forecast 1 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (1)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 55, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 0.87}
- nfl: {'events_with_odds': 19, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 4, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.25}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '217', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-19T15:37:25+00:00
- football-data:E0: last success 2026-12-19T15:37:27+00:00
- football-data:E1: last success 2026-12-19T15:37:29+00:00
- football-data:SP1: last success 2026-12-19T15:37:30+00:00
- football-data:D1: last success 2026-12-19T15:37:32+00:00
- football-data:I1: last success 2026-12-19T15:37:33+00:00
- football-data:F1: last success 2026-12-19T15:37:35+00:00
- football-data:N1: last success 2026-12-19T15:37:36+00:00
- football-data:P1: last success 2026-12-19T15:37:38+00:00
- football-data:B1: last success 2026-12-19T15:37:39+00:00
- football-data:SC0: last success 2026-12-19T15:37:41+00:00
- espn:international: last success 2026-12-19T15:38:53+00:00
- the-odds-api: last success 2026-12-19T15:39:11+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-19T15:38:54+00:00
- espn:nba: last success 2026-12-19T15:38:55+00:00
- espn:tennis: last success 2026-12-19T15:39:21+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-19T15:39:06+00:00
- espn:club-fixtures: last success 2026-12-19T15:38:11+00:00
