# Sports Betting Doyen — diagnostics (2026-12-19 01:47 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 78 → complete history 78 → valid forecast 78 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 76 → fully evaluated 76 → markets evaluated 556 → markets positive ev 46 → events positive ev 40 → events passing all rules 6 → final recommendations 0
  - market rejections: too few bookmakers (318), EV below threshold (211), odds outside range (20), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (51), too few bookmakers price these markets (15), qualified (6), value only at long odds outside the allowed range (6)

**NFL**: events discovered 19 → complete history 19 → valid forecast 19 → fresh odds available 19 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 216 → markets positive ev 12 → events positive ev 9 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (134), too few bookmakers (76), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (3), too few bookmakers price these markets (2), qualified (1)

**NBA**: events discovered 46 → complete history 46 → valid forecast 46 → fresh odds available 1 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 12 → markets positive ev 2 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (8), too few bookmakers (4)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (1)

**TENNIS**: events discovered 2 → complete history 2 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 78, 'median_odds_age_h': 0.0, 'median_bookmakers': 27.0, 'share_3plus_books': 0.97}
- nfl: {'events_with_odds': 19, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 1, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '224', 'credits_spent': 10, 'fetched': ['americanfootball_nfl', 'basketball_nba', 'soccer_efl_champ', 'soccer_epl', 'soccer_spain_la_liga', 'soccer_italy_serie_a'], 'matched': 57, 'unmatched': ['soccer_efl_champ: Norwich City v Wolverhampton Wanderers', 'soccer_efl_champ: Wrexham AFC v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-19T01:44:10+00:00
- football-data:E0: last success 2026-12-19T01:44:12+00:00
- football-data:E1: last success 2026-12-19T01:44:13+00:00
- football-data:SP1: last success 2026-12-19T01:44:15+00:00
- football-data:D1: last success 2026-12-19T01:44:16+00:00
- football-data:I1: last success 2026-12-19T01:44:18+00:00
- football-data:F1: last success 2026-12-19T01:44:19+00:00
- football-data:N1: last success 2026-12-19T01:44:21+00:00
- football-data:P1: last success 2026-12-19T01:44:22+00:00
- football-data:B1: last success 2026-12-19T01:44:24+00:00
- football-data:SC0: last success 2026-12-19T01:44:25+00:00
- espn:international: last success 2026-12-19T01:45:56+00:00
- the-odds-api: last success 2026-12-19T01:46:28+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-19T01:45:58+00:00
- espn:nba: last success 2026-12-19T01:46:00+00:00
- espn:tennis: last success 2026-12-19T01:47:15+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-19T01:46:19+00:00
- espn:club-fixtures: last success 2026-12-19T01:45:05+00:00
