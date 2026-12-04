# Sports Betting Doyen — diagnostics (2026-12-04 14:38 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 98 → complete history 94 → valid forecast 98 → fresh odds available 95 → stale odds only 0 → three plus bookmakers 48 → fully evaluated 45 → markets evaluated 331 → markets positive ev 41 → events positive ev 32 → events passing all rules 8 → final recommendations 3
  - market rejections: too few bookmakers (176), EV below threshold (112), insufficient team history (20), odds outside range (15)
  - primary blocker per event: too few bookmakers price these markets (46), prices are in line with the sharp market (33), qualified (8), not enough history on one side (4), value only at long odds outside the allowed range (4), no bookmaker prices yet (3)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 148 → markets positive ev 3 → events positive ev 3 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (82), too few bookmakers (62), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (1), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 26 → complete history 26 → valid forecast 26 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 40 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (22), too few bookmakers (18)
  - primary blocker per event: no bookmaker prices yet (22), prices are in line with the sharp market (4)

**TENNIS**: events discovered 13 → complete history 6 → valid forecast 13 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (13)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 148, 'median_odds_age_h': 0.0, 'median_bookmakers': 15.0, 'share_3plus_books': 0.59}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.67}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '448', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-04T14:35:51+00:00
- football-data:E0: last success 2026-12-04T14:35:51+00:00
- football-data:E1: last success 2026-12-04T14:35:51+00:00
- football-data:SP1: last success 2026-12-04T14:35:51+00:00
- football-data:D1: last success 2026-12-04T14:35:51+00:00
- football-data:I1: last success 2026-12-04T14:35:51+00:00
- football-data:F1: last success 2026-12-04T14:35:51+00:00
- football-data:N1: last success 2026-12-04T14:35:51+00:00
- football-data:P1: last success 2026-12-04T14:35:51+00:00
- football-data:B1: last success 2026-12-04T14:35:51+00:00
- football-data:SC0: last success 2026-12-04T14:35:51+00:00
- espn:international: last success 2026-12-04T14:37:16+00:00
- the-odds-api: last success 2026-12-04T14:37:50+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-04T14:37:18+00:00
- espn:nba: last success 2026-12-04T14:37:18+00:00
- espn:tennis: last success 2026-12-04T14:37:59+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-04T14:37:42+00:00
- espn:club-fixtures: last success 2026-12-04T14:36:27+00:00
