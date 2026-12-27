# Sports Betting Doyen — diagnostics (2026-12-27 17:09 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 90 → complete history 90 → valid forecast 90 → fresh odds available 84 → stale odds only 0 → three plus bookmakers 59 → fully evaluated 59 → markets evaluated 318 → markets positive ev 36 → events positive ev 32 → events passing all rules 4 → final recommendations 0
  - market rejections: EV below threshold (151), too few bookmakers (141), odds outside range (22)
  - primary blocker per event: prices are in line with the sharp market (47), too few bookmakers price these markets (25), value only at long odds outside the allowed range (8), no bookmaker prices yet (6), qualified (4)

**NFL**: events discovered 13 → complete history 13 → valid forecast 13 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 70 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (60), EV below threshold (8), odds outside range (2)
  - primary blocker per event: too few bookmakers price these markets (11), value only at long odds outside the allowed range (1), prices are in line with the sharp market (1)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 60 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 3
  - market rejections: too few bookmakers (60)
  - primary blocker per event: no bookmaker prices yet (44), too few bookmakers price these markets (12)

**TENNIS**: events discovered 32 → complete history 0 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 84, 'median_odds_age_h': 0.0, 'median_bookmakers': 15.0, 'share_3plus_books': 0.7}
- nfl: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 0.92}
- nba: {'events_with_odds': 12, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.92}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '83', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-27T17:07:56+00:00
- football-data:E0: last success 2026-12-27T17:07:57+00:00
- football-data:E1: last success 2026-12-27T17:07:59+00:00
- football-data:SP1: last success 2026-12-27T17:08:01+00:00
- football-data:D1: last success 2026-12-27T17:08:02+00:00
- football-data:I1: last success 2026-12-27T17:08:04+00:00
- football-data:F1: last success 2026-12-27T17:08:05+00:00
- football-data:N1: last success 2026-12-27T17:08:07+00:00
- football-data:P1: last success 2026-12-27T17:08:08+00:00
- football-data:B1: last success 2026-12-27T17:08:10+00:00
- football-data:SC0: last success 2026-12-27T17:08:11+00:00
- espn:international: last success 2026-12-27T17:09:23+00:00
- the-odds-api: last success 2026-12-27T17:09:38+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-27T17:09:24+00:00
- espn:nba: last success 2026-12-27T17:09:25+00:00
- espn:tennis: last success 2026-12-27T17:09:47+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-27T17:09:32+00:00
- espn:club-fixtures: last success 2026-12-27T17:08:41+00:00
