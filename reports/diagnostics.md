# Sports Betting Doyen — diagnostics (2026-12-13 09:51 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 87 → complete history 87 → valid forecast 87 → fresh odds available 85 → stale odds only 0 → three plus bookmakers 68 → fully evaluated 68 → markets evaluated 327 → markets positive ev 59 → events positive ev 50 → events passing all rules 18 → final recommendations 2
  - market rejections: EV below threshold (161), too few bookmakers (123), odds outside range (24), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (43), qualified (18), too few bookmakers price these markets (17), value only at long odds outside the allowed range (7), no bookmaker prices yet (2)

**NFL**: events discovered 17 → complete history 17 → valid forecast 17 → fresh odds available 17 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 104 → markets positive ev 7 → events positive ev 4 → events passing all rules 0 → final recommendations 3
  - market rejections: too few bookmakers (56), EV below threshold (44), odds outside range (4)
  - primary blocker per event: too few bookmakers price these markets (10), prices are in line with the sharp market (4), value only at long odds outside the allowed range (3)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 6 → fully evaluated 6 → markets evaluated 84 → markets positive ev 4 → events positive ev 4 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (51), too few bookmakers (30), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (4), qualified (2)

**TENNIS**: events discovered 32 → complete history 10 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 85, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.99}
- nfl: {'events_with_odds': 17, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '305', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-13T09:49:46+00:00
- football-data:E0: last success 2026-12-13T09:49:48+00:00
- football-data:E1: last success 2026-12-13T09:49:50+00:00
- football-data:SP1: last success 2026-12-13T09:49:52+00:00
- football-data:D1: last success 2026-12-13T09:49:53+00:00
- football-data:I1: last success 2026-12-13T09:49:55+00:00
- football-data:F1: last success 2026-12-13T09:49:56+00:00
- football-data:N1: last success 2026-12-13T09:49:58+00:00
- football-data:P1: last success 2026-12-13T09:49:59+00:00
- football-data:B1: last success 2026-12-13T09:50:01+00:00
- football-data:SC0: last success 2026-12-13T09:50:02+00:00
- espn:international: last success 2026-12-13T09:51:02+00:00
- the-odds-api: last success 2026-12-13T09:51:12+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-13T09:51:03+00:00
- espn:nba: last success 2026-12-13T09:51:03+00:00
- espn:tennis: last success 2026-12-13T09:51:30+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-13T09:51:09+00:00
- espn:club-fixtures: last success 2026-12-13T09:50:28+00:00
