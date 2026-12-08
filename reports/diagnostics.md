# Sports Betting Doyen — diagnostics (2026-12-08 22:08 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 96 → complete history 96 → valid forecast 96 → fresh odds available 92 → stale odds only 0 → three plus bookmakers 22 → fully evaluated 22 → markets evaluated 350 → markets positive ev 24 → events positive ev 21 → events passing all rules 9 → final recommendations 0
  - market rejections: too few bookmakers (284), EV below threshold (53), odds outside range (4)
  - primary blocker per event: too few bookmakers price these markets (70), prices are in line with the sharp market (10), qualified (9), no bookmaker prices yet (4), value only at long odds outside the allowed range (3)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 214 → markets positive ev 20 → events positive ev 12 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (151), too few bookmakers (58), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), too few bookmakers price these markets (2), qualified (2)

**NBA**: events discovered 40 → complete history 40 → valid forecast 40 → fresh odds available 2 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 24 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (17), too few bookmakers (6), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (38), prices are in line with the sharp market (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 28 → complete history 7 → valid forecast 28 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (28)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 137, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 0.65}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '376', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_uefa_champs_league', 'soccer_efl_champ'], 'matched': 40, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Watford', 'soccer_efl_champ: Wolverhampton Wanderers v Millwall'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-08T22:05:54+00:00
- football-data:E0: last success 2026-12-08T22:05:56+00:00
- football-data:E1: last success 2026-12-08T22:05:57+00:00
- football-data:SP1: last success 2026-12-08T22:05:58+00:00
- football-data:D1: last success 2026-12-08T22:05:59+00:00
- football-data:I1: last success 2026-12-08T22:06:00+00:00
- football-data:F1: last success 2026-12-08T22:06:02+00:00
- football-data:N1: last success 2026-12-08T22:06:03+00:00
- football-data:P1: last success 2026-12-08T22:06:04+00:00
- football-data:B1: last success 2026-12-08T22:06:05+00:00
- football-data:SC0: last success 2026-12-08T22:06:06+00:00
- espn:international: last success 2026-12-08T22:07:39+00:00
- the-odds-api: last success 2026-12-08T22:08:07+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-08T22:07:41+00:00
- espn:nba: last success 2026-12-08T22:07:43+00:00
- espn:tennis: last success 2026-12-08T22:08:19+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-08T22:07:58+00:00
- espn:club-fixtures: last success 2026-12-08T22:06:47+00:00
