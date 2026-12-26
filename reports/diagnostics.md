# Sports Betting Doyen — diagnostics (2026-12-26 16:42 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 79 → complete history 79 → valid forecast 79 → fresh odds available 62 → stale odds only 0 → three plus bookmakers 50 → fully evaluated 50 → markets evaluated 212 → markets positive ev 13 → events positive ev 11 → events passing all rules 1 → final recommendations 1
  - market rejections: EV below threshold (132), too few bookmakers (62), odds outside range (16), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (45), no bookmaker prices yet (17), too few bookmakers price these markets (12), value only at long odds outside the allowed range (3), qualified (1), extreme disagreement (review) (1)

**NFL**: events discovered 13 → complete history 13 → valid forecast 13 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 48 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (44), EV below threshold (4)
  - primary blocker per event: too few bookmakers price these markets (11), prices are in line with the sharp market (2)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 110 → markets positive ev 2 → events positive ev 2 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (76), too few bookmakers (34)
  - primary blocker per event: no bookmaker prices yet (46), prices are in line with the sharp market (8)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 62, 'median_odds_age_h': 0.0, 'median_bookmakers': 13.0, 'share_3plus_books': 0.9}
- nfl: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '100', 'credits_spent': 4, 'fetched': ['basketball_nba', 'soccer_belgium_first_div'], 'matched': 15, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-26T16:40:31+00:00
- football-data:E0: last success 2026-12-26T16:40:32+00:00
- football-data:E1: last success 2026-12-26T16:40:33+00:00
- football-data:SP1: last success 2026-12-26T16:40:34+00:00
- football-data:D1: last success 2026-12-26T16:40:35+00:00
- football-data:I1: last success 2026-12-26T16:40:36+00:00
- football-data:F1: last success 2026-12-26T16:40:37+00:00
- football-data:N1: last success 2026-12-26T16:40:38+00:00
- football-data:P1: last success 2026-12-26T16:40:39+00:00
- football-data:B1: last success 2026-12-26T16:40:40+00:00
- football-data:SC0: last success 2026-12-26T16:40:41+00:00
- espn:international: last success 2026-12-26T16:41:40+00:00
- the-odds-api: last success 2026-12-26T16:41:49+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-26T16:41:40+00:00
- espn:nba: last success 2026-12-26T16:41:41+00:00
- espn:tennis: last success 2026-12-26T16:42:06+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-26T16:41:46+00:00
- espn:club-fixtures: last success 2026-12-26T16:41:07+00:00
