# Sports Betting Doyen — diagnostics (2026-12-25 17:25 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 39 → fully evaluated 39 → markets evaluated 219 → markets positive ev 17 → events positive ev 15 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (104), too few bookmakers (102), odds outside range (13)
  - primary blocker per event: prices are in line with the sharp market (36), too few bookmakers price these markets (30), no bookmaker prices yet (14), value only at long odds outside the allowed range (3)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 148 → markets positive ev 4 → events positive ev 3 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (86), EV below threshold (61), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (12), too few bookmakers price these markets (4)

**NBA**: events discovered 52 → complete history 52 → valid forecast 52 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 32 → markets positive ev 2 → events positive ev 1 → events passing all rules 1 → final recommendations 2
  - market rejections: too few bookmakers (22), EV below threshold (9)
  - primary blocker per event: no bookmaker prices yet (48), too few bookmakers price these markets (3), qualified (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 25, 'share_3plus_books': 0.97}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 4, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '117', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-25T17:24:11+00:00
- football-data:E0: last success 2026-12-25T17:24:12+00:00
- football-data:E1: last success 2026-12-25T17:24:14+00:00
- football-data:SP1: last success 2026-12-25T17:24:15+00:00
- football-data:D1: last success 2026-12-25T17:24:16+00:00
- football-data:I1: last success 2026-12-25T17:24:18+00:00
- football-data:F1: last success 2026-12-25T17:24:19+00:00
- football-data:N1: last success 2026-12-25T17:24:20+00:00
- football-data:P1: last success 2026-12-25T17:24:22+00:00
- football-data:B1: last success 2026-12-25T17:24:23+00:00
- football-data:SC0: last success 2026-12-25T17:24:25+00:00
- espn:international: last success 2026-12-25T17:25:29+00:00
- the-odds-api: last success 2026-12-25T17:25:41+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-25T17:25:30+00:00
- espn:nba: last success 2026-12-25T17:25:30+00:00
- espn:tennis: last success 2026-12-25T17:25:49+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-25T17:25:36+00:00
- espn:club-fixtures: last success 2026-12-25T17:24:52+00:00
