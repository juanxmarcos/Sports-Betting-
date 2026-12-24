# Sports Betting Doyen — diagnostics (2026-12-24 02:58 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 72 → complete history 72 → valid forecast 72 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 61 → fully evaluated 61 → markets evaluated 215 → markets positive ev 32 → events positive ev 25 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (163), too few bookmakers (32), odds outside range (18)
  - primary blocker per event: prices are in line with the sharp market (56), too few bookmakers price these markets (8), value only at long odds outside the allowed range (3), no bookmaker prices yet (3), qualified (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 190 → markets positive ev 9 → events positive ev 5 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (117), too few bookmakers (72)
  - primary blocker per event: prices are in line with the sharp market (12), too few bookmakers price these markets (3), qualified (1)

**NBA**: events discovered 46 → complete history 46 → valid forecast 46 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 66 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (40), EV below threshold (26)
  - primary blocker per event: no bookmaker prices yet (38), too few bookmakers price these markets (4), prices are in line with the sharp market (4)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.94}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 13.5, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '141', 'credits_spent': 2, 'fetched': ['soccer_epl', 'soccer_spl'], 'matched': 32, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-24T02:57:00+00:00
- football-data:E0: last success 2026-12-24T02:57:02+00:00
- football-data:E1: last success 2026-12-24T02:57:04+00:00
- football-data:SP1: last success 2026-12-24T02:57:06+00:00
- football-data:D1: last success 2026-12-24T02:57:07+00:00
- football-data:I1: last success 2026-12-24T02:57:09+00:00
- football-data:F1: last success 2026-12-24T02:57:10+00:00
- football-data:N1: last success 2026-12-24T02:57:12+00:00
- football-data:P1: last success 2026-12-24T02:57:13+00:00
- football-data:B1: last success 2026-12-24T02:57:15+00:00
- football-data:SC0: last success 2026-12-24T02:57:16+00:00
- espn:international: last success 2026-12-24T02:58:28+00:00
- the-odds-api: last success 2026-12-24T02:58:41+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-24T02:58:29+00:00
- espn:nba: last success 2026-12-24T02:58:29+00:00
- espn:tennis: last success 2026-12-24T02:58:49+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-24T02:58:35+00:00
- espn:club-fixtures: last success 2026-12-24T02:57:47+00:00
