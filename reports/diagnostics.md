# Sports Betting Doyen — diagnostics (2026-12-30 03:05 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 84 → complete history 84 → valid forecast 84 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 63 → fully evaluated 63 → markets evaluated 348 → markets positive ev 51 → events positive ev 40 → events passing all rules 8 → final recommendations 0
  - market rejections: too few bookmakers (159), EV below threshold (153), odds outside range (27), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (41), too few bookmakers price these markets (20), value only at long odds outside the allowed range (8), qualified (8), no bookmaker prices yet (6), extreme disagreement (review) (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 188 → markets positive ev 9 → events positive ev 7 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (114), too few bookmakers (68), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (13), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 68 → markets positive ev 4 → events positive ev 4 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (34), EV below threshold (32), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (50), prices are in line with the sharp market (3), value only at long odds outside the allowed range (2)

**TENNIS**: events discovered 112 → complete history 0 → valid forecast 112 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (112)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 78, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 0.91}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '38', 'credits_spent': 6, 'fetched': ['basketball_nba', 'americanfootball_nfl'], 'matched': 23, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-30T03:03:47+00:00
- football-data:E0: last success 2026-12-30T03:03:48+00:00
- football-data:E1: last success 2026-12-30T03:03:49+00:00
- football-data:SP1: last success 2026-12-30T03:03:50+00:00
- football-data:D1: last success 2026-12-30T03:03:51+00:00
- football-data:I1: last success 2026-12-30T03:03:52+00:00
- football-data:F1: last success 2026-12-30T03:03:53+00:00
- football-data:N1: last success 2026-12-30T03:03:54+00:00
- football-data:P1: last success 2026-12-30T03:03:55+00:00
- football-data:B1: last success 2026-12-30T03:03:56+00:00
- football-data:SC0: last success 2026-12-30T03:03:57+00:00
- espn:international: last success 2026-12-30T03:05:10+00:00
- the-odds-api: last success 2026-12-30T03:05:19+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-30T03:05:10+00:00
- espn:nba: last success 2026-12-30T03:05:11+00:00
- espn:tennis: last success 2026-12-30T03:05:30+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-30T03:05:16+00:00
- espn:club-fixtures: last success 2026-12-30T03:04:27+00:00
