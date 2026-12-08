# Sports Betting Doyen — diagnostics (2026-12-08 00:06 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 104 → complete history 104 → valid forecast 104 → fresh odds available 100 → stale odds only 0 → three plus bookmakers 33 → fully evaluated 33 → markets evaluated 340 → markets positive ev 27 → events positive ev 23 → events passing all rules 6 → final recommendations 0
  - market rejections: too few bookmakers (241), EV below threshold (86), odds outside range (7)
  - primary blocker per event: too few bookmakers price these markets (67), prices are in line with the sharp market (25), qualified (6), no bookmaker prices yet (4), value only at long odds outside the allowed range (2)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 218 → markets positive ev 22 → events positive ev 11 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (175), too few bookmakers (40), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (15)

**NBA**: events discovered 35 → complete history 35 → valid forecast 35 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 70 → markets positive ev 4 → events positive ev 2 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (42), too few bookmakers (28)
  - primary blocker per event: no bookmaker prices yet (30), prices are in line with the sharp market (5)

**TENNIS**: events discovered 28 → complete history 7 → valid forecast 28 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (28)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 154, 'median_odds_age_h': 0.0, 'median_bookmakers': 11.0, 'share_3plus_books': 0.51}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 21, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 7, 'median_odds_age_h': 0.0, 'median_bookmakers': 21, 'share_3plus_books': 0.71}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '391', 'credits_spent': 9, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_uefa_champs_league', 'soccer_efl_champ', 'soccer_uefa_europa_conference_league'], 'matched': 76, 'unmatched': ['soccer_uefa_champs_league: Aston Villa v Paris Saint Germain', 'soccer_efl_champ: Queens Park Rangers v Wolverhampton Wanderers', 'soccer_efl_champ: Queens Park Rangers v Watford', 'soccer_efl_champ: Wolverhampton Wanderers v Millwall', 'soccer_uefa_europa_conference_league: FC Copenhagen v FC Lugano'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-08T00:04:10+00:00
- football-data:E0: last success 2026-12-08T00:04:11+00:00
- football-data:E1: last success 2026-12-08T00:04:12+00:00
- football-data:SP1: last success 2026-12-08T00:04:13+00:00
- football-data:D1: last success 2026-12-08T00:04:14+00:00
- football-data:I1: last success 2026-12-08T00:04:15+00:00
- football-data:F1: last success 2026-12-08T00:04:16+00:00
- football-data:N1: last success 2026-12-08T00:04:17+00:00
- football-data:P1: last success 2026-12-08T00:04:18+00:00
- football-data:B1: last success 2026-12-08T00:04:19+00:00
- football-data:SC0: last success 2026-12-08T00:04:20+00:00
- espn:international: last success 2026-12-08T00:05:33+00:00
- the-odds-api: last success 2026-12-08T00:05:47+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-08T00:05:34+00:00
- espn:nba: last success 2026-12-08T00:05:35+00:00
- espn:tennis: last success 2026-12-08T00:05:59+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-08T00:05:42+00:00
- espn:club-fixtures: last success 2026-12-08T00:04:54+00:00
