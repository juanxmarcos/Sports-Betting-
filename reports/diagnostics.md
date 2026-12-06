# Sports Betting Doyen — diagnostics (2026-12-06 08:51 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 95 → complete history 90 → valid forecast 95 → fresh odds available 74 → stale odds only 1 → three plus bookmakers 24 → fully evaluated 24 → markets evaluated 322 → markets positive ev 21 → events positive ev 16 → events passing all rules 7 → final recommendations 3
  - market rejections: too few bookmakers (234), EV below threshold (61), insufficient team history (16), odds outside range (4)
  - primary blocker per event: too few bookmakers price these markets (46), no bookmaker prices yet (20), prices are in line with the sharp market (16), qualified (7), not enough history on one side (4), value only at long odds outside the allowed range (1), only stale prices available (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 170 → markets positive ev 8 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (93), too few bookmakers (74), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (13), too few bookmakers price these markets (1)

**NBA**: events discovered 34 → complete history 34 → valid forecast 34 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 9 → fully evaluated 9 → markets evaluated 116 → markets positive ev 4 → events positive ev 3 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (74), too few bookmakers (38), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (25), prices are in line with the sharp market (8), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 2 → complete history 2 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 128, 'median_odds_age_h': 0.0, 'median_bookmakers': 2.0, 'share_3plus_books': 0.39}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 0.82}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '416', 'credits_spent': 7, 'fetched': ['americanfootball_nfl', 'basketball_nba', 'soccer_netherlands_eredivisie'], 'matched': 30, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-06T08:49:56+00:00
- football-data:E0: last success 2026-12-06T08:49:56+00:00
- football-data:E1: last success 2026-12-06T08:49:56+00:00
- football-data:SP1: last success 2026-12-06T08:49:56+00:00
- football-data:D1: last success 2026-12-06T08:49:56+00:00
- football-data:I1: last success 2026-12-06T08:49:56+00:00
- football-data:F1: last success 2026-12-06T08:49:57+00:00
- football-data:N1: last success 2026-12-06T08:49:57+00:00
- football-data:P1: last success 2026-12-06T08:49:57+00:00
- football-data:B1: last success 2026-12-06T08:49:57+00:00
- football-data:SC0: last success 2026-12-06T08:49:57+00:00
- espn:international: last success 2026-12-06T08:51:19+00:00
- the-odds-api: last success 2026-12-06T08:51:39+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-06T08:51:20+00:00
- espn:nba: last success 2026-12-06T08:51:21+00:00
- espn:tennis: last success 2026-12-06T08:51:55+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-06T08:51:32+00:00
- espn:club-fixtures: last success 2026-12-06T08:50:33+00:00
