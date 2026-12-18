# Sports Betting Doyen — diagnostics (2026-12-18 16:32 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 84 → complete history 84 → valid forecast 84 → fresh odds available 84 → stale odds only 0 → three plus bookmakers 82 → fully evaluated 82 → markets evaluated 604 → markets positive ev 42 → events positive ev 38 → events passing all rules 5 → final recommendations 2
  - market rejections: too few bookmakers (348), EV below threshold (224), odds outside range (27)
  - primary blocker per event: prices are in line with the sharp market (54), too few bookmakers price these markets (19), value only at long odds outside the allowed range (6), qualified (5)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 164 → markets positive ev 11 → events positive ev 7 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (83), too few bookmakers (74), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (3), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 66 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 3
  - market rejections: too few bookmakers (66)
  - primary blocker per event: no bookmaker prices yet (42), too few bookmakers price these markets (12)

**TENNIS**: events discovered 2 → complete history 1 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 84, 'median_odds_age_h': 0.0, 'median_bookmakers': 27.0, 'share_3plus_books': 0.98}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 12, 'median_odds_age_h': 0.0, 'median_bookmakers': 18.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '234', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-18T16:30:38+00:00
- football-data:E0: last success 2026-12-18T16:30:39+00:00
- football-data:E1: last success 2026-12-18T16:30:41+00:00
- football-data:SP1: last success 2026-12-18T16:30:42+00:00
- football-data:D1: last success 2026-12-18T16:30:44+00:00
- football-data:I1: last success 2026-12-18T16:30:45+00:00
- football-data:F1: last success 2026-12-18T16:30:47+00:00
- football-data:N1: last success 2026-12-18T16:30:48+00:00
- football-data:P1: last success 2026-12-18T16:30:49+00:00
- football-data:B1: last success 2026-12-18T16:30:51+00:00
- football-data:SC0: last success 2026-12-18T16:30:52+00:00
- espn:international: last success 2026-12-18T16:32:05+00:00
- the-odds-api: last success 2026-12-18T16:32:25+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-18T16:32:05+00:00
- espn:nba: last success 2026-12-18T16:32:06+00:00
- espn:tennis: last success 2026-12-18T16:32:35+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-18T16:32:20+00:00
- espn:club-fixtures: last success 2026-12-18T16:31:21+00:00
