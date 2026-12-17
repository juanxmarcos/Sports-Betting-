# Sports Betting Doyen — diagnostics (2026-12-17 02:56 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 19 → fully evaluated 19 → markets evaluated 259 → markets positive ev 22 → events positive ev 17 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (202), EV below threshold (47), odds outside range (6)
  - primary blocker per event: too few bookmakers price these markets (64), prices are in line with the sharp market (14), qualified (4), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 198 → markets positive ev 17 → events positive ev 11 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (123), too few bookmakers (68), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (4)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 1 → stale odds only 1 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 6 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (6)
  - primary blocker per event: no bookmaker prices yet (52), only stale prices available (1), too few bookmakers price these markets (1)

**TENNIS**: events discovered 10 → complete history 6 → valid forecast 10 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (10)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '257', 'credits_spent': 1, 'fetched': ['soccer_netherlands_eredivisie'], 'matched': 9, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-17T02:53:30+00:00
- football-data:E0: last success 2026-12-17T02:53:32+00:00
- football-data:E1: last success 2026-12-17T02:53:33+00:00
- football-data:SP1: last success 2026-12-17T02:53:35+00:00
- football-data:D1: last success 2026-12-17T02:53:36+00:00
- football-data:I1: last success 2026-12-17T02:53:38+00:00
- football-data:F1: last success 2026-12-17T02:53:39+00:00
- football-data:N1: last success 2026-12-17T02:53:41+00:00
- football-data:P1: last success 2026-12-17T02:53:42+00:00
- football-data:B1: last success 2026-12-17T02:53:43+00:00
- football-data:SC0: last success 2026-12-17T02:53:45+00:00
- espn:international: last success 2026-12-17T02:55:28+00:00
- the-odds-api: last success 2026-12-17T02:56:04+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-17T02:55:30+00:00
- espn:nba: last success 2026-12-17T02:55:33+00:00
- espn:tennis: last success 2026-12-17T02:56:13+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-17T02:55:54+00:00
- espn:club-fixtures: last success 2026-12-17T02:54:29+00:00
