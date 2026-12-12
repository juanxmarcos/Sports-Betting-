# Sports Betting Doyen — diagnostics (2026-12-12 03:47 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 90 → complete history 90 → valid forecast 90 → fresh odds available 87 → stale odds only 0 → three plus bookmakers 85 → fully evaluated 85 → markets evaluated 627 → markets positive ev 62 → events positive ev 43 → events passing all rules 9 → final recommendations 0
  - market rejections: too few bookmakers (344), EV below threshold (237), odds outside range (34), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (55), too few bookmakers price these markets (13), value only at long odds outside the allowed range (9), qualified (9), no bookmaker prices yet (3), extreme disagreement (review) (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 208 → markets positive ev 12 → events positive ev 8 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (126), too few bookmakers (76), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (2)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 128 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (76), too few bookmakers (52)
  - primary blocker per event: no bookmaker prices yet (47), prices are in line with the sharp market (7), too few bookmakers price these markets (1)

**TENNIS**: events discovered 30 → complete history 1 → valid forecast 30 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (30)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 87, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 0.99}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '328', 'credits_spent': 9, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_efl_champ', 'soccer_spain_la_liga', 'soccer_italy_serie_a'], 'matched': 53, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Watford', 'soccer_efl_champ: Wolverhampton Wanderers v Millwall'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-12T03:45:43+00:00
- football-data:E0: last success 2026-12-12T03:45:45+00:00
- football-data:E1: last success 2026-12-12T03:45:47+00:00
- football-data:SP1: last success 2026-12-12T03:45:48+00:00
- football-data:D1: last success 2026-12-12T03:45:50+00:00
- football-data:I1: last success 2026-12-12T03:45:51+00:00
- football-data:F1: last success 2026-12-12T03:45:53+00:00
- football-data:N1: last success 2026-12-12T03:45:54+00:00
- football-data:P1: last success 2026-12-12T03:45:55+00:00
- football-data:B1: last success 2026-12-12T03:45:57+00:00
- football-data:SC0: last success 2026-12-12T03:45:58+00:00
- espn:international: last success 2026-12-12T03:47:02+00:00
- the-odds-api: last success 2026-12-12T03:47:20+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-12T03:47:03+00:00
- espn:nba: last success 2026-12-12T03:47:04+00:00
- espn:tennis: last success 2026-12-12T03:47:38+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-12T03:47:14+00:00
- espn:club-fixtures: last success 2026-12-12T03:46:25+00:00
