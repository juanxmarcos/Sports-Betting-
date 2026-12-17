# Sports Betting Doyen — diagnostics (2026-12-17 16:59 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 287 → markets positive ev 19 → events positive ev 14 → events passing all rules 3 → final recommendations 0
  - market rejections: too few bookmakers (239), EV below threshold (41), odds outside range (4)
  - primary blocker per event: too few bookmakers price these markets (67), prices are in line with the sharp market (12), qualified (3), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 184 → markets positive ev 10 → events positive ev 6 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (110), too few bookmakers (68), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (3), too few bookmakers price these markets (2)

**NBA**: events discovered 57 → complete history 57 → valid forecast 57 → fresh odds available 3 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 16 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (16)
  - primary blocker per event: no bookmaker prices yet (54), too few bookmakers price these markets (3)

**TENNIS**: events discovered 4 → complete history 2 → valid forecast 4 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (4)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 3, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '250', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-17T16:57:38+00:00
- football-data:E0: last success 2026-12-17T16:57:40+00:00
- football-data:E1: last success 2026-12-17T16:57:42+00:00
- football-data:SP1: last success 2026-12-17T16:57:43+00:00
- football-data:D1: last success 2026-12-17T16:57:44+00:00
- football-data:I1: last success 2026-12-17T16:57:46+00:00
- football-data:F1: last success 2026-12-17T16:57:47+00:00
- football-data:N1: last success 2026-12-17T16:57:49+00:00
- football-data:P1: last success 2026-12-17T16:57:50+00:00
- football-data:B1: last success 2026-12-17T16:57:51+00:00
- football-data:SC0: last success 2026-12-17T16:57:53+00:00
- espn:international: last success 2026-12-17T16:59:08+00:00
- the-odds-api: last success 2026-12-17T16:59:33+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-17T16:59:09+00:00
- espn:nba: last success 2026-12-17T16:59:10+00:00
- espn:tennis: last success 2026-12-17T16:59:44+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-17T16:59:28+00:00
- espn:club-fixtures: last success 2026-12-17T16:58:25+00:00
