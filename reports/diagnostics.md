# Sports Betting Doyen — diagnostics (2026-11-30 23:45 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 102 → complete history 98 → valid forecast 102 → fresh odds available 99 → stale odds only 1 → three plus bookmakers 73 → fully evaluated 69 → markets evaluated 711 → markets positive ev 101 → events positive ev 58 → events passing all rules 12 → final recommendations 0
  - market rejections: EV below threshold (334), too few bookmakers (293), insufficient team history (38), odds outside range (32), extreme disagreement (review) (2)
  - primary blocker per event: prices are in line with the sharp market (46), too few bookmakers price these markets (29), qualified (12), value only at long odds outside the allowed range (6), not enough history on one side (4), extreme disagreement (review) (2), no bookmaker prices yet (2), only stale prices available (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 148 → markets positive ev 11 → events positive ev 8 → events passing all rules 3 → final recommendations 1
  - market rejections: EV below threshold (91), too few bookmakers (52), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (7), too few bookmakers price these markets (3), qualified (3), value only at long odds outside the allowed range (1)

**NBA**: events discovered 42 → complete history 42 → valid forecast 42 → fresh odds available 11 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 74 → markets positive ev 3 → events positive ev 3 → events passing all rules 1 → final recommendations 3
  - market rejections: too few bookmakers (50), EV below threshold (23)
  - primary blocker per event: no bookmaker prices yet (31), too few bookmakers price these markets (7), prices are in line with the sharp market (3), qualified (1)

**TENNIS**: events discovered 51 → complete history 9 → valid forecast 51 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (51)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 100, 'median_odds_age_h': 0.0, 'median_bookmakers': 18.0, 'share_3plus_books': 0.82}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '0', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-30T23:42:47+00:00
- football-data:E0: last success 2026-11-30T23:42:48+00:00
- football-data:E1: last success 2026-11-30T23:42:49+00:00
- football-data:SP1: last success 2026-11-30T23:42:50+00:00
- football-data:D1: last success 2026-11-30T23:42:52+00:00
- football-data:I1: last success 2026-11-30T23:42:53+00:00
- football-data:F1: last success 2026-11-30T23:42:54+00:00
- football-data:N1: last success 2026-11-30T23:42:55+00:00
- football-data:P1: last success 2026-11-30T23:42:56+00:00
- football-data:B1: last success 2026-11-30T23:42:57+00:00
- football-data:SC0: last success 2026-11-30T23:42:59+00:00
- espn:international: last success 2026-11-30T23:44:31+00:00
- the-odds-api: last success 2026-11-30T23:44:50+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-30T23:44:32+00:00
- espn:nba: last success 2026-11-30T23:44:34+00:00
- espn:tennis: last success 2026-11-30T23:45:04+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-30T23:44:42+00:00
- espn:club-fixtures: last success 2026-11-30T23:43:39+00:00
