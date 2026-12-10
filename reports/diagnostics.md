# Sports Betting Doyen — diagnostics (2026-12-10 10:55 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 90 → complete history 90 → valid forecast 90 → fresh odds available 89 → stale odds only 0 → three plus bookmakers 35 → fully evaluated 35 → markets evaluated 305 → markets positive ev 34 → events positive ev 23 → events passing all rules 8 → final recommendations 0
  - market rejections: too few bookmakers (200), EV below threshold (84), odds outside range (11), extreme disagreement (review) (1)
  - primary blocker per event: too few bookmakers price these markets (54), prices are in line with the sharp market (23), qualified (8), value only at long odds outside the allowed range (3), extreme disagreement (review) (1), no bookmaker prices yet (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 168 → markets positive ev 7 → events positive ev 6 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (102), too few bookmakers (62), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (2), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 184 → markets positive ev 5 → events positive ev 5 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (112), too few bookmakers (70), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (40), prices are in line with the sharp market (10), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**TENNIS**: events discovered 32 → complete history 5 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 125, 'median_odds_age_h': 0.0, 'median_bookmakers': 17, 'share_3plus_books': 0.76}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '353', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-10T10:53:06+00:00
- football-data:E0: last success 2026-12-10T10:53:08+00:00
- football-data:E1: last success 2026-12-10T10:53:09+00:00
- football-data:SP1: last success 2026-12-10T10:53:11+00:00
- football-data:D1: last success 2026-12-10T10:53:12+00:00
- football-data:I1: last success 2026-12-10T10:53:14+00:00
- football-data:F1: last success 2026-12-10T10:53:15+00:00
- football-data:N1: last success 2026-12-10T10:53:17+00:00
- football-data:P1: last success 2026-12-10T10:53:19+00:00
- football-data:B1: last success 2026-12-10T10:53:20+00:00
- football-data:SC0: last success 2026-12-10T10:53:21+00:00
- espn:international: last success 2026-12-10T10:54:25+00:00
- the-odds-api: last success 2026-12-10T10:54:46+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-10T10:54:25+00:00
- espn:nba: last success 2026-12-10T10:54:26+00:00
- espn:tennis: last success 2026-12-10T10:55:01+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-10T10:54:40+00:00
- espn:club-fixtures: last success 2026-12-10T10:53:49+00:00
