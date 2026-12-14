# Sports Betting Doyen — diagnostics (2026-12-14 14:08 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 79 → stale odds only 2 → three plus bookmakers 30 → fully evaluated 30 → markets evaluated 297 → markets positive ev 35 → events positive ev 27 → events passing all rules 7 → final recommendations 2
  - market rejections: too few bookmakers (207), EV below threshold (68), odds outside range (14), extreme disagreement (review) (1)
  - primary blocker per event: too few bookmakers price these markets (49), prices are in line with the sharp market (19), qualified (7), value only at long odds outside the allowed range (4), only stale prices available (2), no bookmaker prices yet (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 234 → markets positive ev 30 → events positive ev 13 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (143), too few bookmakers (82), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (11), too few bookmakers price these markets (2), qualified (2), value only at long odds outside the allowed range (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 11 → stale odds only 0 → three plus bookmakers 11 → fully evaluated 11 → markets evaluated 154 → markets positive ev 6 → events positive ev 4 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (105), too few bookmakers (48), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (44), prices are in line with the sharp market (11)

**TENNIS**: events discovered 25 → complete history 9 → valid forecast 25 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (25)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 98, 'median_odds_age_h': 3.8, 'median_bookmakers': 14.5, 'share_3plus_books': 0.65}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 3.8, 'median_bookmakers': 19.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 3.8, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '289', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a'], 'matched': 39, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-14T10:17:03+00:00
- football-data:E0: last success 2026-12-14T10:17:04+00:00
- football-data:E1: last success 2026-12-14T10:17:05+00:00
- football-data:SP1: last success 2026-12-14T10:17:21+00:00
- football-data:D1: last success 2026-12-14T10:17:22+00:00
- football-data:I1: last success 2026-12-14T10:17:23+00:00
- football-data:F1: last success 2026-12-14T10:17:24+00:00
- football-data:N1: last success 2026-12-14T10:17:25+00:00
- football-data:P1: last success 2026-12-14T10:17:26+00:00
- football-data:B1: last success 2026-12-14T10:17:27+00:00
- football-data:SC0: last success 2026-12-14T10:17:28+00:00
- espn:international: last success 2026-12-14T10:18:32+00:00
- the-odds-api: last success 2026-12-14T10:18:38+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-14T10:18:32+00:00
- espn:nba: last success 2026-12-14T10:18:33+00:00
- espn:tennis: last success 2026-12-14T10:18:54+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-14T10:18:36+00:00
- espn:club-fixtures: last success 2026-12-14T10:17:57+00:00
