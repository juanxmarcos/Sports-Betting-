# Sports Betting Doyen — diagnostics (2026-12-31 18:16 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 81 → complete history 81 → valid forecast 81 → fresh odds available 79 → stale odds only 0 → three plus bookmakers 64 → fully evaluated 64 → markets evaluated 281 → markets positive ev 49 → events positive ev 41 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (164), too few bookmakers (89), odds outside range (26)
  - primary blocker per event: prices are in line with the sharp market (55), too few bookmakers price these markets (15), value only at long odds outside the allowed range (7), qualified (2), no bookmaker prices yet (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 174 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (93), too few bookmakers (76), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**NBA**: events discovered 52 → complete history 52 → valid forecast 52 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 108 → markets positive ev 5 → events positive ev 4 → events passing all rules 0 → final recommendations 4
  - market rejections: EV below threshold (75), too few bookmakers (30), odds outside range (3)
  - primary blocker per event: no bookmaker prices yet (44), prices are in line with the sharp market (5), value only at long odds outside the allowed range (3)

**TENNIS**: events discovered 173 → complete history 8 → valid forecast 173 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (173)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 79, 'median_odds_age_h': 0.0, 'median_bookmakers': 20, 'share_3plus_books': 0.94}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '9', 'credits_spent': 3, 'fetched': ['basketball_nba'], 'matched': 8, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-31T18:14:09+00:00
- football-data:E0: last success 2026-12-31T18:14:10+00:00
- football-data:E1: last success 2026-12-31T18:14:12+00:00
- football-data:SP1: last success 2026-12-31T18:14:13+00:00
- football-data:D1: last success 2026-12-31T18:14:14+00:00
- football-data:I1: last success 2026-12-31T18:14:15+00:00
- football-data:F1: last success 2026-12-31T18:14:16+00:00
- football-data:N1: last success 2026-12-31T18:14:17+00:00
- football-data:P1: last success 2026-12-31T18:14:18+00:00
- football-data:B1: last success 2026-12-31T18:14:19+00:00
- football-data:SC0: last success 2026-12-31T18:14:21+00:00
- espn:international: last success 2026-12-31T18:15:26+00:00
- the-odds-api: last success 2026-12-31T18:15:43+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-31T18:15:27+00:00
- espn:nba: last success 2026-12-31T18:15:27+00:00
- espn:tennis: last success 2026-12-31T18:15:57+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-31T18:15:40+00:00
- espn:club-fixtures: last success 2026-12-31T18:14:50+00:00
