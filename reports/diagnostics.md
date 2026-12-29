# Sports Betting Doyen — diagnostics (2026-12-29 20:18 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 85 → complete history 85 → valid forecast 85 → fresh odds available 77 → stale odds only 2 → three plus bookmakers 64 → fully evaluated 64 → markets evaluated 339 → markets positive ev 47 → events positive ev 36 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (163), too few bookmakers (145), odds outside range (28)
  - primary blocker per event: prices are in line with the sharp market (47), too few bookmakers price these markets (18), value only at long odds outside the allowed range (9), no bookmaker prices yet (6), qualified (3), only stale prices available (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 206 → markets positive ev 10 → events positive ev 7 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (119), too few bookmakers (80), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (11), qualified (2), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 9 → fully evaluated 9 → markets evaluated 118 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (86), too few bookmakers (30), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (8), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 112 → complete history 0 → valid forecast 112 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (112)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 79, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.91}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '44', 'credits_spent': 6, 'fetched': ['basketball_nba', 'soccer_portugal_primeira_liga', 'soccer_epl', 'soccer_spl'], 'matched': 43, 'unmatched': ['soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-29T20:16:54+00:00
- football-data:E0: last success 2026-12-29T20:16:54+00:00
- football-data:E1: last success 2026-12-29T20:16:55+00:00
- football-data:SP1: last success 2026-12-29T20:16:55+00:00
- football-data:D1: last success 2026-12-29T20:16:55+00:00
- football-data:I1: last success 2026-12-29T20:16:55+00:00
- football-data:F1: last success 2026-12-29T20:16:55+00:00
- football-data:N1: last success 2026-12-29T20:16:55+00:00
- football-data:P1: last success 2026-12-29T20:16:55+00:00
- football-data:B1: last success 2026-12-29T20:16:56+00:00
- football-data:SC0: last success 2026-12-29T20:16:56+00:00
- espn:international: last success 2026-12-29T20:17:57+00:00
- the-odds-api: last success 2026-12-29T20:18:06+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-29T20:17:58+00:00
- espn:nba: last success 2026-12-29T20:17:58+00:00
- espn:tennis: last success 2026-12-29T20:18:20+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-29T20:18:03+00:00
- espn:club-fixtures: last success 2026-12-29T20:17:23+00:00
