# Sports Betting Doyen — diagnostics (2026-12-06 18:55 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 101 → complete history 98 → valid forecast 101 → fresh odds available 65 → stale odds only 4 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 237 → markets positive ev 8 → events positive ev 6 → events passing all rules 1 → final recommendations 1
  - market rejections: too few bookmakers (208), EV below threshold (19), insufficient team history (8), odds outside range (1)
  - primary blocker per event: too few bookmakers price these markets (56), no bookmaker prices yet (32), prices are in line with the sharp market (5), only stale prices available (4), not enough history on one side (2), value only at long odds outside the allowed range (1), qualified (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 7 → stale odds only 9 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 42 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (34), EV below threshold (8)
  - primary blocker per event: only stale prices available (9), too few bookmakers price these markets (5), prices are in line with the sharp market (2)

**NBA**: events discovered 34 → complete history 34 → valid forecast 34 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 72 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (60), EV below threshold (12)
  - primary blocker per event: no bookmaker prices yet (25), too few bookmakers price these markets (7), prices are in line with the sharp market (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 122, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.24}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 10.1, 'median_bookmakers': 1.0, 'share_3plus_books': 0.44}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 0.82}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '416', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-06T18:53:24+00:00
- football-data:E0: last success 2026-12-06T18:53:25+00:00
- football-data:E1: last success 2026-12-06T18:53:26+00:00
- football-data:SP1: last success 2026-12-06T18:53:28+00:00
- football-data:D1: last success 2026-12-06T18:53:29+00:00
- football-data:I1: last success 2026-12-06T18:53:30+00:00
- football-data:F1: last success 2026-12-06T18:53:31+00:00
- football-data:N1: last success 2026-12-06T18:53:32+00:00
- football-data:P1: last success 2026-12-06T18:53:33+00:00
- football-data:B1: last success 2026-12-06T18:53:34+00:00
- football-data:SC0: last success 2026-12-06T18:53:35+00:00
- espn:international: last success 2026-12-06T18:55:05+00:00
- the-odds-api: last success 2026-12-06T18:55:27+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-06T18:55:06+00:00
- espn:nba: last success 2026-12-06T18:55:07+00:00
- espn:tennis: last success 2026-12-06T18:55:36+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-06T18:55:17+00:00
- espn:club-fixtures: last success 2026-12-06T18:54:13+00:00
