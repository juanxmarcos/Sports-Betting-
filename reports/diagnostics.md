# Sports Betting Doyen — diagnostics (2026-12-05 19:00 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 94 → complete history 89 → valid forecast 94 → fresh odds available 70 → stale odds only 2 → three plus bookmakers 30 → fully evaluated 30 → markets evaluated 254 → markets positive ev 31 → events positive ev 21 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (152), EV below threshold (80), insufficient team history (12), odds outside range (6)
  - primary blocker per event: too few bookmakers price these markets (36), prices are in line with the sharp market (25), no bookmaker prices yet (22), not enough history on one side (4), qualified (4), only stale prices available (2), value only at long odds outside the allowed range (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 44 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (44)
  - primary blocker per event: too few bookmakers price these markets (14)

**NBA**: events discovered 24 → complete history 24 → valid forecast 24 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 86 → markets positive ev 3 → events positive ev 3 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (46), too few bookmakers (36), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (15), prices are in line with the sharp market (5), too few bookmakers price these markets (2), value only at long odds outside the allowed range (2)

**TENNIS**: events discovered 2 → complete history 0 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 125, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.42}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '432', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-05T18:58:46+00:00
- football-data:E0: last success 2026-12-05T18:58:47+00:00
- football-data:E1: last success 2026-12-05T18:58:48+00:00
- football-data:SP1: last success 2026-12-05T18:58:49+00:00
- football-data:D1: last success 2026-12-05T18:58:50+00:00
- football-data:I1: last success 2026-12-05T18:58:51+00:00
- football-data:F1: last success 2026-12-05T18:58:52+00:00
- football-data:N1: last success 2026-12-05T18:58:53+00:00
- football-data:P1: last success 2026-12-05T18:58:55+00:00
- football-data:B1: last success 2026-12-05T18:58:56+00:00
- football-data:SC0: last success 2026-12-05T18:58:57+00:00
- espn:international: last success 2026-12-05T19:00:20+00:00
- the-odds-api: last success 2026-12-05T19:00:40+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-05T19:00:21+00:00
- espn:nba: last success 2026-12-05T19:00:22+00:00
- espn:tennis: last success 2026-12-05T19:00:53+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-05T19:00:34+00:00
- espn:club-fixtures: last success 2026-12-05T18:59:34+00:00
