# Sports Betting Doyen — diagnostics (2026-12-09 07:16 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 96 → complete history 96 → valid forecast 96 → fresh odds available 92 → stale odds only 2 → three plus bookmakers 22 → fully evaluated 22 → markets evaluated 310 → markets positive ev 24 → events positive ev 21 → events passing all rules 8 → final recommendations 3
  - market rejections: too few bookmakers (240), EV below threshold (57), odds outside range (4), extreme disagreement (review) (1)
  - primary blocker per event: too few bookmakers price these markets (70), prices are in line with the sharp market (11), qualified (8), value only at long odds outside the allowed range (2), only stale prices available (2), no bookmaker prices yet (2), extreme disagreement (review) (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 196 → markets positive ev 14 → events positive ev 9 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (124), too few bookmakers (68), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (12), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1), qualified (1)

**NBA**: events discovered 40 → complete history 40 → valid forecast 40 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 44 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (27), too few bookmakers (16), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (35), prices are in line with the sharp market (3), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 36 → complete history 7 → valid forecast 36 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (36)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 139, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 0.64}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 10, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '369', 'credits_spent': 7, 'fetched': ['soccer_uefa_champs_league', 'soccer_efl_champ', 'basketball_nba', 'soccer_uefa_europa_conference_league', 'soccer_uefa_europa_league'], 'matched': 62, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Watford', 'soccer_efl_champ: Wolverhampton Wanderers v Millwall', 'basketball_nba: Boston Celtics v San Antonio Spurs', 'soccer_uefa_europa_conference_league: FC Copenhagen v FC Lugano', 'soccer_uefa_europa_league: Omonoia FC v Celtic'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-09T07:14:25+00:00
- football-data:E0: last success 2026-12-09T07:14:26+00:00
- football-data:E1: last success 2026-12-09T07:14:28+00:00
- football-data:SP1: last success 2026-12-09T07:14:29+00:00
- football-data:D1: last success 2026-12-09T07:14:30+00:00
- football-data:I1: last success 2026-12-09T07:14:31+00:00
- football-data:F1: last success 2026-12-09T07:14:32+00:00
- football-data:N1: last success 2026-12-09T07:14:33+00:00
- football-data:P1: last success 2026-12-09T07:14:34+00:00
- football-data:B1: last success 2026-12-09T07:14:35+00:00
- football-data:SC0: last success 2026-12-09T07:14:36+00:00
- espn:international: last success 2026-12-09T07:15:42+00:00
- the-odds-api: last success 2026-12-09T07:15:55+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-09T07:15:43+00:00
- espn:nba: last success 2026-12-09T07:15:43+00:00
- espn:tennis: last success 2026-12-09T07:16:11+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-09T07:15:51+00:00
- espn:club-fixtures: last success 2026-12-09T07:15:06+00:00
