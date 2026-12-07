# Sports Betting Doyen — diagnostics (2026-12-07 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 104 → complete history 101 → valid forecast 104 → fresh odds available 89 → stale odds only 1 → three plus bookmakers 24 → fully evaluated 24 → markets evaluated 423 → markets positive ev 25 → events positive ev 18 → events passing all rules 3 → final recommendations 1
  - market rejections: too few bookmakers (336), EV below threshold (55), insufficient team history (15), odds outside range (14)
  - primary blocker per event: too few bookmakers price these markets (62), prices are in line with the sharp market (17), no bookmaker prices yet (14), value only at long odds outside the allowed range (4), not enough history on one side (3), qualified (3), only stale prices available (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 174 → markets positive ev 8 → events positive ev 7 → events passing all rules 1 → final recommendations 1
  - market rejections: EV below threshold (118), too few bookmakers (52), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (12), qualified (1), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1)

**NBA**: events discovered 33 → complete history 33 → valid forecast 33 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 6 → fully evaluated 6 → markets evaluated 92 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (54), too few bookmakers (38)
  - primary blocker per event: no bookmaker prices yet (27), prices are in line with the sharp market (6)

**TENNIS**: events discovered 16 → complete history 0 → valid forecast 16 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (16)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 143, 'median_odds_age_h': 4.3, 'median_bookmakers': 2, 'share_3plus_books': 0.29}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 4.3, 'median_bookmakers': 18, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 4.3, 'median_bookmakers': 21.0, 'share_3plus_books': 0.75}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '400', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a'], 'matched': 31, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-07T09:45:57+00:00
- football-data:E0: last success 2026-12-07T09:45:57+00:00
- football-data:E1: last success 2026-12-07T09:45:57+00:00
- football-data:SP1: last success 2026-12-07T09:45:57+00:00
- football-data:D1: last success 2026-12-07T09:45:57+00:00
- football-data:I1: last success 2026-12-07T09:45:58+00:00
- football-data:F1: last success 2026-12-07T09:45:58+00:00
- football-data:N1: last success 2026-12-07T09:45:58+00:00
- football-data:P1: last success 2026-12-07T09:45:58+00:00
- football-data:B1: last success 2026-12-07T09:45:58+00:00
- football-data:SC0: last success 2026-12-07T09:45:58+00:00
- espn:international: last success 2026-12-07T09:46:58+00:00
- the-odds-api: last success 2026-12-07T09:47:09+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-07T09:46:58+00:00
- espn:nba: last success 2026-12-07T09:46:59+00:00
- espn:tennis: last success 2026-12-07T09:47:25+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-07T09:47:05+00:00
- espn:club-fixtures: last success 2026-12-07T09:46:25+00:00
