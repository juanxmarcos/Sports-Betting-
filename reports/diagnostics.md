# Sports Betting Doyen — diagnostics (2026-12-06 20:49 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 104 → complete history 101 → valid forecast 104 → fresh odds available 68 → stale odds only 1 → three plus bookmakers 23 → fully evaluated 23 → markets evaluated 270 → markets positive ev 26 → events positive ev 18 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (193), EV below threshold (50), odds outside range (14), insufficient team history (8)
  - primary blocker per event: too few bookmakers price these markets (43), no bookmaker prices yet (35), prices are in line with the sharp market (14), qualified (5), value only at long odds outside the allowed range (4), not enough history on one side (2), only stale prices available (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 7 → stale odds only 9 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 84 → markets positive ev 7 → events positive ev 4 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (49), too few bookmakers (32), odds outside range (3)
  - primary blocker per event: only stale prices available (9), prices are in line with the sharp market (7)

**NBA**: events discovered 35 → complete history 35 → valid forecast 35 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 132 → markets positive ev 7 → events positive ev 5 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (65), too few bookmakers (64), odds outside range (3)
  - primary blocker per event: no bookmaker prices yet (27), prices are in line with the sharp market (5), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 122, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.3}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 12.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.44}
- nba: {'events_with_odds': 10, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 0.8}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '408', 'credits_spent': 8, 'fetched': ['americanfootball_nfl', 'basketball_nba', 'soccer_italy_serie_a', 'soccer_spain_la_liga'], 'matched': 34, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-06T20:47:42+00:00
- football-data:E0: last success 2026-12-06T20:47:42+00:00
- football-data:E1: last success 2026-12-06T20:47:42+00:00
- football-data:SP1: last success 2026-12-06T20:47:42+00:00
- football-data:D1: last success 2026-12-06T20:47:42+00:00
- football-data:I1: last success 2026-12-06T20:47:42+00:00
- football-data:F1: last success 2026-12-06T20:47:42+00:00
- football-data:N1: last success 2026-12-06T20:47:43+00:00
- football-data:P1: last success 2026-12-06T20:47:43+00:00
- football-data:B1: last success 2026-12-06T20:47:43+00:00
- football-data:SC0: last success 2026-12-06T20:47:43+00:00
- espn:international: last success 2026-12-06T20:48:57+00:00
- the-odds-api: last success 2026-12-06T20:49:10+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-06T20:48:58+00:00
- espn:nba: last success 2026-12-06T20:48:59+00:00
- espn:tennis: last success 2026-12-06T20:49:20+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-06T20:49:04+00:00
- espn:club-fixtures: last success 2026-12-06T20:48:16+00:00
