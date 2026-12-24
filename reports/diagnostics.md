# Sports Betting Doyen — diagnostics (2026-12-24 19:05 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 72 → complete history 72 → valid forecast 72 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 67 → fully evaluated 67 → markets evaluated 379 → markets positive ev 38 → events positive ev 31 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (187), too few bookmakers (168), odds outside range (22)
  - primary blocker per event: prices are in line with the sharp market (57), too few bookmakers price these markets (6), value only at long odds outside the allowed range (4), no bookmaker prices yet (3), qualified (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 200 → markets positive ev 10 → events positive ev 5 → events passing all rules 1 → final recommendations 1
  - market rejections: EV below threshold (138), too few bookmakers (60), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (15), qualified (1)

**NBA**: events discovered 45 → complete history 45 → valid forecast 45 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 90 → markets positive ev 6 → events positive ev 4 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (55), too few bookmakers (34)
  - primary blocker per event: no bookmaker prices yet (40), prices are in line with the sharp market (4), qualified (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 25, 'share_3plus_books': 0.97}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '126', 'credits_spent': 8, 'fetched': ['americanfootball_nfl', 'basketball_nba', 'soccer_belgium_first_div', 'soccer_efl_champ'], 'matched': 50, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Bristol City', 'soccer_efl_champ: Wolverhampton Wanderers v Swansea City', 'soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-24T19:03:47+00:00
- football-data:E0: last success 2026-12-24T19:03:47+00:00
- football-data:E1: last success 2026-12-24T19:03:47+00:00
- football-data:SP1: last success 2026-12-24T19:03:47+00:00
- football-data:D1: last success 2026-12-24T19:03:48+00:00
- football-data:I1: last success 2026-12-24T19:03:48+00:00
- football-data:F1: last success 2026-12-24T19:03:48+00:00
- football-data:N1: last success 2026-12-24T19:03:48+00:00
- football-data:P1: last success 2026-12-24T19:03:48+00:00
- football-data:B1: last success 2026-12-24T19:03:48+00:00
- football-data:SC0: last success 2026-12-24T19:03:48+00:00
- espn:international: last success 2026-12-24T19:04:50+00:00
- the-odds-api: last success 2026-12-24T19:05:01+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-24T19:04:50+00:00
- espn:nba: last success 2026-12-24T19:04:51+00:00
- espn:tennis: last success 2026-12-24T19:05:11+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-24T19:04:57+00:00
- espn:club-fixtures: last success 2026-12-24T19:04:15+00:00
