# Sports Betting Doyen — diagnostics (2026-12-20 01:31 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 66 → complete history 66 → valid forecast 66 → fresh odds available 65 → stale odds only 1 → three plus bookmakers 24 → fully evaluated 24 → markets evaluated 263 → markets positive ev 13 → events positive ev 12 → events passing all rules 6 → final recommendations 0
  - market rejections: too few bookmakers (191), EV below threshold (53), odds outside range (12), extreme disagreement (review) (1)
  - primary blocker per event: too few bookmakers price these markets (41), prices are in line with the sharp market (14), qualified (6), value only at long odds outside the allowed range (3), only stale prices available (1), extreme disagreement (review) (1)

**NFL**: events discovered 19 → complete history 19 → valid forecast 19 → fresh odds available 19 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 194 → markets positive ev 5 → events positive ev 4 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (114), too few bookmakers (76), odds outside range (4)
  - primary blocker per event: prices are in line with the sharp market (15), value only at long odds outside the allowed range (3), too few bookmakers price these markets (1)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 64 → markets positive ev 4 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (40), too few bookmakers (22), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (46), prices are in line with the sharp market (4), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 1 → complete history 1 → valid forecast 1 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (1)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 66, 'median_odds_age_h': 0.0, 'median_bookmakers': 11.5, 'share_3plus_books': 0.68}
- nfl: {'events_with_odds': 19, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '207', 'credits_spent': 10, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_netherlands_eredivisie', 'soccer_italy_serie_a', 'soccer_spl', 'soccer_belgium_first_div'], 'matched': 48, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-20T01:29:21+00:00
- football-data:E0: last success 2026-12-20T01:29:22+00:00
- football-data:E1: last success 2026-12-20T01:29:24+00:00
- football-data:SP1: last success 2026-12-20T01:29:26+00:00
- football-data:D1: last success 2026-12-20T01:29:27+00:00
- football-data:I1: last success 2026-12-20T01:29:29+00:00
- football-data:F1: last success 2026-12-20T01:29:30+00:00
- football-data:N1: last success 2026-12-20T01:29:32+00:00
- football-data:P1: last success 2026-12-20T01:29:33+00:00
- football-data:B1: last success 2026-12-20T01:29:34+00:00
- football-data:SC0: last success 2026-12-20T01:29:36+00:00
- espn:international: last success 2026-12-20T01:30:40+00:00
- the-odds-api: last success 2026-12-20T01:30:51+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-20T01:30:40+00:00
- espn:nba: last success 2026-12-20T01:30:41+00:00
- espn:tennis: last success 2026-12-20T01:31:03+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-20T01:30:46+00:00
- espn:club-fixtures: last success 2026-12-20T01:30:04+00:00
