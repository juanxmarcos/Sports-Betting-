# Sports Betting Doyen — diagnostics (2026-12-11 03:55 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 90 → complete history 90 → valid forecast 90 → fresh odds available 89 → stale odds only 0 → three plus bookmakers 55 → fully evaluated 55 → markets evaluated 329 → markets positive ev 47 → events positive ev 36 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (164), EV below threshold (136), odds outside range (21), extreme disagreement (review) (2)
  - primary blocker per event: prices are in line with the sharp market (40), too few bookmakers price these markets (34), value only at long odds outside the allowed range (8), qualified (5), extreme disagreement (review) (2), no bookmaker prices yet (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 170 → markets positive ev 8 → events positive ev 6 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (86), too few bookmakers (76), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (11), qualified (2), value only at long odds outside the allowed range (2)

**NBA**: events discovered 43 → complete history 43 → valid forecast 43 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (43)

**TENNIS**: events discovered 28 → complete history 3 → valid forecast 28 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (28)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 89, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.7}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 1, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '344', 'credits_spent': 9, 'fetched': ['americanfootball_nfl', 'soccer_germany_bundesliga', 'soccer_belgium_first_div', 'soccer_france_ligue_one', 'soccer_italy_serie_a', 'soccer_efl_champ', 'soccer_spain_la_liga'], 'matched': 70, 'unmatched': ['soccer_germany_bundesliga: Borussia Monchengladbach v Eintracht Frankfurt', 'soccer_france_ligue_one: Paris Saint Germain v Paris FC', 'soccer_efl_champ: Queens Park Rangers v Watford', 'soccer_efl_champ: Wolverhampton Wanderers v Millwall'], 'skipped_no_matching_event': ['basketball_nba'], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-11T03:53:23+00:00
- football-data:E0: last success 2026-12-11T03:53:24+00:00
- football-data:E1: last success 2026-12-11T03:53:26+00:00
- football-data:SP1: last success 2026-12-11T03:53:28+00:00
- football-data:D1: last success 2026-12-11T03:53:30+00:00
- football-data:I1: last success 2026-12-11T03:53:31+00:00
- football-data:F1: last success 2026-12-11T03:53:32+00:00
- football-data:N1: last success 2026-12-11T03:53:34+00:00
- football-data:P1: last success 2026-12-11T03:53:35+00:00
- football-data:B1: last success 2026-12-11T03:53:36+00:00
- football-data:SC0: last success 2026-12-11T03:53:38+00:00
- espn:international: last success 2026-12-11T03:55:05+00:00
- the-odds-api: last success 2026-12-11T03:55:36+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-11T03:55:06+00:00
- espn:nba: last success 2026-12-11T03:55:08+00:00
- espn:tennis: last success 2026-12-11T03:55:51+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-11T03:55:28+00:00
- espn:club-fixtures: last success 2026-12-11T03:54:15+00:00
