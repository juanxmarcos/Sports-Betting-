# Sports Betting Doyen — diagnostics (2026-12-26 02:42 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 85 → complete history 85 → valid forecast 85 → fresh odds available 59 → stale odds only 10 → three plus bookmakers 46 → fully evaluated 46 → markets evaluated 197 → markets positive ev 22 → events positive ev 17 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (117), too few bookmakers (59), odds outside range (18)
  - primary blocker per event: prices are in line with the sharp market (40), no bookmaker prices yet (16), too few bookmakers price these markets (13), only stale prices available (10), qualified (3), value only at long odds outside the allowed range (3)

**NFL**: events discovered 13 → complete history 13 → valid forecast 13 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 136 → markets positive ev 7 → events positive ev 5 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (78), EV below threshold (57), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 106 → markets positive ev 2 → events positive ev 1 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (63), too few bookmakers (42)
  - primary blocker per event: no bookmaker prices yet (47), prices are in line with the sharp market (6), qualified (1), too few bookmakers price these markets (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 25, 'share_3plus_books': 1.0}
- nfl: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '107', 'credits_spent': 4, 'fetched': ['basketball_nba', 'soccer_belgium_first_div'], 'matched': 17, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-26T02:40:33+00:00
- football-data:E0: last success 2026-12-26T02:40:34+00:00
- football-data:E1: last success 2026-12-26T02:40:35+00:00
- football-data:SP1: last success 2026-12-26T02:40:36+00:00
- football-data:D1: last success 2026-12-26T02:40:37+00:00
- football-data:I1: last success 2026-12-26T02:40:38+00:00
- football-data:F1: last success 2026-12-26T02:40:39+00:00
- football-data:N1: last success 2026-12-26T02:40:40+00:00
- football-data:P1: last success 2026-12-26T02:40:41+00:00
- football-data:B1: last success 2026-12-26T02:40:42+00:00
- football-data:SC0: last success 2026-12-26T02:40:43+00:00
- espn:international: last success 2026-12-26T02:41:52+00:00
- the-odds-api: last success 2026-12-26T02:42:05+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-26T02:41:52+00:00
- espn:nba: last success 2026-12-26T02:41:53+00:00
- espn:tennis: last success 2026-12-26T02:42:17+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-26T02:42:00+00:00
- espn:club-fixtures: last success 2026-12-26T02:41:12+00:00
