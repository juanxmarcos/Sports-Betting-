# Sports Betting Doyen — diagnostics (2026-12-18 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 66 → fully evaluated 66 → markets evaluated 301 → markets positive ev 47 → events positive ev 40 → events passing all rules 5 → final recommendations 2
  - market rejections: EV below threshold (170), too few bookmakers (103), odds outside range (23)
  - primary blocker per event: prices are in line with the sharp market (55), too few bookmakers price these markets (17), value only at long odds outside the allowed range (6), qualified (5)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 190 → markets positive ev 14 → events positive ev 9 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (113), too few bookmakers (72), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (3), too few bookmakers price these markets (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 170 → markets positive ev 8 → events positive ev 6 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (87), too few bookmakers (78), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (42), prices are in line with the sharp market (7), value only at long odds outside the allowed range (3), too few bookmakers price these markets (2)

**TENNIS**: events discovered 1 → complete history 1 → valid forecast 1 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (1)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 83, 'median_odds_age_h': 7.5, 'median_bookmakers': 19, 'share_3plus_books': 0.87}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 7.5, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 12, 'median_odds_age_h': 7.5, 'median_bookmakers': 18.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '234', 'credits_spent': 7, 'fetched': ['soccer_belgium_first_div', 'soccer_efl_champ', 'americanfootball_nfl', 'soccer_epl', 'soccer_spain_la_liga'], 'matched': 55, 'unmatched': ['soccer_efl_champ: Norwich City v Wolverhampton Wanderers', 'soccer_efl_champ: Wrexham AFC v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-18T06:31:25+00:00
- football-data:E0: last success 2026-12-18T06:31:26+00:00
- football-data:E1: last success 2026-12-18T06:31:26+00:00
- football-data:SP1: last success 2026-12-18T06:31:26+00:00
- football-data:D1: last success 2026-12-18T06:31:26+00:00
- football-data:I1: last success 2026-12-18T06:31:26+00:00
- football-data:F1: last success 2026-12-18T06:31:26+00:00
- football-data:N1: last success 2026-12-18T06:31:26+00:00
- football-data:P1: last success 2026-12-18T06:31:26+00:00
- football-data:B1: last success 2026-12-18T06:31:26+00:00
- football-data:SC0: last success 2026-12-18T06:31:26+00:00
- espn:international: last success 2026-12-18T06:32:53+00:00
- the-odds-api: last success 2026-12-18T06:33:25+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-18T06:32:55+00:00
- espn:nba: last success 2026-12-18T06:32:56+00:00
- espn:tennis: last success 2026-12-18T06:33:37+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-18T06:33:18+00:00
- espn:club-fixtures: last success 2026-12-18T06:32:05+00:00
