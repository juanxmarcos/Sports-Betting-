# Sports Betting Doyen — diagnostics (2026-12-29 04:28 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 92 → complete history 92 → valid forecast 92 → fresh odds available 89 → stale odds only 0 → three plus bookmakers 85 → fully evaluated 85 → markets evaluated 279 → markets positive ev 52 → events positive ev 44 → events passing all rules 4 → final recommendations 0
  - market rejections: EV below threshold (218), odds outside range (33), too few bookmakers (24)
  - primary blocker per event: prices are in line with the sharp market (71), value only at long odds outside the allowed range (10), qualified (4), too few bookmakers price these markets (4), no bookmaker prices yet (3)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 202 → markets positive ev 8 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (121), too few bookmakers (76), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), too few bookmakers price these markets (3), value only at long odds outside the allowed range (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 52 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (52)
  - primary blocker per event: no bookmaker prices yet (45), too few bookmakers price these markets (9)

**TENNIS**: events discovered 96 → complete history 0 → valid forecast 96 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (96)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 89, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '56', 'credits_spent': 4, 'fetched': ['soccer_epl', 'soccer_spl', 'soccer_italy_serie_a', 'soccer_spain_la_liga'], 'matched': 52, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-29T04:26:50+00:00
- football-data:E0: last success 2026-12-29T04:26:51+00:00
- football-data:E1: last success 2026-12-29T04:26:52+00:00
- football-data:SP1: last success 2026-12-29T04:26:53+00:00
- football-data:D1: last success 2026-12-29T04:26:54+00:00
- football-data:I1: last success 2026-12-29T04:26:55+00:00
- football-data:F1: last success 2026-12-29T04:26:56+00:00
- football-data:N1: last success 2026-12-29T04:26:58+00:00
- football-data:P1: last success 2026-12-29T04:26:59+00:00
- football-data:B1: last success 2026-12-29T04:27:00+00:00
- football-data:SC0: last success 2026-12-29T04:27:01+00:00
- espn:international: last success 2026-12-29T04:28:09+00:00
- the-odds-api: last success 2026-12-29T04:28:19+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-29T04:28:09+00:00
- espn:nba: last success 2026-12-29T04:28:10+00:00
- espn:tennis: last success 2026-12-29T04:28:28+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-29T04:28:15+00:00
- espn:club-fixtures: last success 2026-12-29T04:27:32+00:00
