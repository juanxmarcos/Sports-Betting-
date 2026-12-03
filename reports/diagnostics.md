# Sports Betting Doyen — diagnostics (2026-12-03 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 99 → complete history 95 → valid forecast 99 → fresh odds available 85 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 311 → markets positive ev 15 → events positive ev 13 → events passing all rules 1 → final recommendations 1
  - market rejections: too few bookmakers (242), EV below threshold (48), insufficient team history (12), odds outside range (8)
  - primary blocker per event: too few bookmakers price these markets (62), prices are in line with the sharp market (16), no bookmaker prices yet (14), not enough history on one side (4), value only at long odds outside the allowed range (2), qualified (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 204 → markets positive ev 11 → events positive ev 5 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (129), too few bookmakers (70), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), qualified (2), value only at long odds outside the allowed range (1)

**NBA**: events discovered 20 → complete history 20 → valid forecast 20 → fresh odds available 7 → stale odds only 2 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 82 → markets positive ev 3 → events positive ev 2 → events passing all rules 2 → final recommendations 3
  - market rejections: EV below threshold (46), too few bookmakers (32), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (11), prices are in line with the sharp market (3), only stale prices available (2), qualified (2), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 21 → complete history 4 → valid forecast 21 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (21)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 103, 'median_odds_age_h': 1.1, 'median_bookmakers': 18, 'share_3plus_books': 0.75}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 1.1, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 13, 'median_odds_age_h': 1.1, 'median_bookmakers': 16, 'share_3plus_books': 0.54}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '463', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_epl'], 'matched': 32, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-03T12:55:08+00:00
- football-data:E0: last success 2026-12-03T12:55:09+00:00
- football-data:E1: last success 2026-12-03T12:55:10+00:00
- football-data:SP1: last success 2026-12-03T12:55:11+00:00
- football-data:D1: last success 2026-12-03T12:55:12+00:00
- football-data:I1: last success 2026-12-03T12:55:13+00:00
- football-data:F1: last success 2026-12-03T12:55:14+00:00
- football-data:N1: last success 2026-12-03T12:55:15+00:00
- football-data:P1: last success 2026-12-03T12:55:16+00:00
- football-data:B1: last success 2026-12-03T12:55:17+00:00
- football-data:SC0: last success 2026-12-03T12:55:18+00:00
- espn:international: last success 2026-12-03T12:56:21+00:00
- the-odds-api: last success 2026-12-03T12:56:40+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-03T12:56:21+00:00
- espn:nba: last success 2026-12-03T12:56:22+00:00
- espn:tennis: last success 2026-12-03T12:56:51+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-03T12:56:36+00:00
- espn:club-fixtures: last success 2026-12-03T12:55:46+00:00
