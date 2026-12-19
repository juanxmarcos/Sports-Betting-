# Sports Betting Doyen — diagnostics (2026-12-19 06:10 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 78 → complete history 78 → valid forecast 78 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 73 → fully evaluated 73 → markets evaluated 480 → markets positive ev 49 → events positive ev 41 → events passing all rules 8 → final recommendations 5
  - market rejections: too few bookmakers (237), EV below threshold (209), odds outside range (25), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (55), qualified (8), too few bookmakers price these markets (8), value only at long odds outside the allowed range (7)

**NFL**: events discovered 19 → complete history 19 → valid forecast 19 → fresh odds available 19 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 172 → markets positive ev 7 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (97), too few bookmakers (70), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (15), value only at long odds outside the allowed range (3), too few bookmakers price these markets (1)

**NBA**: events discovered 47 → complete history 47 → valid forecast 47 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 30 → markets positive ev 2 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (22), EV below threshold (8)
  - primary blocker per event: no bookmaker prices yet (43), too few bookmakers price these markets (3), prices are in line with the sharp market (1)

**TENNIS**: events discovered 2 → complete history 2 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 78, 'median_odds_age_h': 0.0, 'median_bookmakers': 27.0, 'share_3plus_books': 0.97}
- nfl: {'events_with_odds': 19, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 4, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.25}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '217', 'credits_spent': 7, 'fetched': ['soccer_efl_champ', 'soccer_epl', 'soccer_spain_la_liga', 'soccer_italy_serie_a', 'soccer_germany_bundesliga', 'soccer_belgium_first_div', 'soccer_spl'], 'matched': 58, 'unmatched': ['soccer_efl_champ: Norwich City v Wolverhampton Wanderers', 'soccer_efl_champ: Wrexham AFC v Queens Park Rangers', 'soccer_germany_bundesliga: FC Schalke 04 v Borussia Monchengladbach'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-19T06:08:34+00:00
- football-data:E0: last success 2026-12-19T06:08:34+00:00
- football-data:E1: last success 2026-12-19T06:08:34+00:00
- football-data:SP1: last success 2026-12-19T06:08:34+00:00
- football-data:D1: last success 2026-12-19T06:08:35+00:00
- football-data:I1: last success 2026-12-19T06:08:35+00:00
- football-data:F1: last success 2026-12-19T06:08:35+00:00
- football-data:N1: last success 2026-12-19T06:08:35+00:00
- football-data:P1: last success 2026-12-19T06:08:35+00:00
- football-data:B1: last success 2026-12-19T06:08:35+00:00
- football-data:SC0: last success 2026-12-19T06:08:35+00:00
- espn:international: last success 2026-12-19T06:09:56+00:00
- the-odds-api: last success 2026-12-19T06:10:25+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-19T06:09:57+00:00
- espn:nba: last success 2026-12-19T06:09:59+00:00
- espn:tennis: last success 2026-12-19T06:10:35+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-19T06:10:18+00:00
- espn:club-fixtures: last success 2026-12-19T06:09:11+00:00
