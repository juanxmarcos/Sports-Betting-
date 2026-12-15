# Sports Betting Doyen — diagnostics (2026-12-15 16:19 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 81 → complete history 81 → valid forecast 81 → fresh odds available 81 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 271 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (271)
  - primary blocker per event: too few bookmakers price these markets (81)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 228 → markets positive ev 11 → events positive ev 8 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (121), too few bookmakers (98), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (3), too few bookmakers price these markets (1), qualified (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 2 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 22 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (14), EV below threshold (8)
  - primary blocker per event: no bookmaker prices yet (52), too few bookmakers price these markets (1), prices are in line with the sharp market (1)

**TENNIS**: events discovered 19 → complete history 8 → valid forecast 19 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (19)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 99, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 0.77}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '282', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-15T16:17:08+00:00
- football-data:E0: last success 2026-12-15T16:17:09+00:00
- football-data:E1: last success 2026-12-15T16:17:10+00:00
- football-data:SP1: last success 2026-12-15T16:17:11+00:00
- football-data:D1: last success 2026-12-15T16:17:12+00:00
- football-data:I1: last success 2026-12-15T16:17:16+00:00
- football-data:F1: last success 2026-12-15T16:17:18+00:00
- football-data:N1: last success 2026-12-15T16:17:19+00:00
- football-data:P1: last success 2026-12-15T16:17:20+00:00
- football-data:B1: last success 2026-12-15T16:17:21+00:00
- football-data:SC0: last success 2026-12-15T16:17:22+00:00
- espn:international: last success 2026-12-15T16:18:43+00:00
- the-odds-api: last success 2026-12-15T16:18:57+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-15T16:18:44+00:00
- espn:nba: last success 2026-12-15T16:18:45+00:00
- espn:tennis: last success 2026-12-15T16:19:07+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-15T16:18:51+00:00
- espn:club-fixtures: last success 2026-12-15T16:17:58+00:00
