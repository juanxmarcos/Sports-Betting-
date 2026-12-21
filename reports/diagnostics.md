# Sports Betting Doyen — diagnostics (2026-12-21 20:00 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 44 → complete history 44 → valid forecast 44 → fresh odds available 43 → stale odds only 0 → three plus bookmakers 41 → fully evaluated 41 → markets evaluated 169 → markets positive ev 19 → events positive ev 17 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (108), too few bookmakers (46), odds outside range (13)
  - primary blocker per event: prices are in line with the sharp market (36), value only at long odds outside the allowed range (3), qualified (2), too few bookmakers price these markets (2), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 244 → markets positive ev 17 → events positive ev 8 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (171), too few bookmakers (66), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (13), qualified (3)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 10 → stale odds only 0 → three plus bookmakers 10 → fully evaluated 10 → markets evaluated 136 → markets positive ev 2 → events positive ev 2 → events passing all rules 0 → final recommendations 5
  - market rejections: EV below threshold (90), too few bookmakers (42), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (43), prices are in line with the sharp market (6), value only at long odds outside the allowed range (3), too few bookmakers price these markets (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 43, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.95}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 10, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '175', 'credits_spent': 12, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_epl', 'soccer_spain_la_liga', 'soccer_portugal_primeira_liga', 'soccer_belgium_first_div', 'soccer_efl_champ', 'soccer_spl'], 'matched': 69, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Bristol City', 'soccer_efl_champ: Wolverhampton Wanderers v Swansea City'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-21T19:58:12+00:00
- football-data:E0: last success 2026-12-21T19:58:13+00:00
- football-data:E1: last success 2026-12-21T19:58:15+00:00
- football-data:SP1: last success 2026-12-21T19:58:16+00:00
- football-data:D1: last success 2026-12-21T19:58:17+00:00
- football-data:I1: last success 2026-12-21T19:58:19+00:00
- football-data:F1: last success 2026-12-21T19:58:20+00:00
- football-data:N1: last success 2026-12-21T19:58:21+00:00
- football-data:P1: last success 2026-12-21T19:58:22+00:00
- football-data:B1: last success 2026-12-21T19:58:24+00:00
- football-data:SC0: last success 2026-12-21T19:58:25+00:00
- espn:international: last success 2026-12-21T19:59:56+00:00
- the-odds-api: last success 2026-12-21T20:00:15+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-21T19:59:57+00:00
- espn:nba: last success 2026-12-21T19:59:59+00:00
- espn:tennis: last success 2026-12-21T20:00:27+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-21T20:00:06+00:00
- espn:club-fixtures: last success 2026-12-21T19:59:04+00:00
