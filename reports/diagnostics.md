# Sports Betting Doyen — diagnostics (2026-12-01 14:18 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 102 → complete history 98 → valid forecast 102 → fresh odds available 100 → stale odds only 0 → three plus bookmakers 74 → fully evaluated 70 → markets evaluated 752 → markets positive ev 87 → events positive ev 54 → events passing all rules 7 → final recommendations 1
  - market rejections: too few bookmakers (341), EV below threshold (330), insufficient team history (38), odds outside range (34), extreme disagreement (review) (2)
  - primary blocker per event: prices are in line with the sharp market (48), too few bookmakers price these markets (33), qualified (7), value only at long odds outside the allowed range (6), not enough history on one side (4), extreme disagreement (review) (2), no bookmaker prices yet (2)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 134 → markets positive ev 12 → events positive ev 8 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (87), too few bookmakers (42), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (7), qualified (3), too few bookmakers price these markets (3), value only at long odds outside the allowed range (1)

**NBA**: events discovered 39 → complete history 39 → valid forecast 39 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 164 → markets positive ev 6 → events positive ev 5 → events passing all rules 1 → final recommendations 4
  - market rejections: EV below threshold (121), too few bookmakers (42)
  - primary blocker per event: no bookmaker prices yet (27), prices are in line with the sharp market (11), qualified (1)

**TENNIS**: events discovered 47 → complete history 10 → valid forecast 47 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (47)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 100, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 0.83}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.5, 'share_3plus_books': 0.86}
- nba: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.5, 'share_3plus_books': 0.86}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '493', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-01T14:16:19+00:00
- football-data:E0: last success 2026-12-01T14:16:19+00:00
- football-data:E1: last success 2026-12-01T14:16:19+00:00
- football-data:SP1: last success 2026-12-01T14:16:19+00:00
- football-data:D1: last success 2026-12-01T14:16:19+00:00
- football-data:I1: last success 2026-12-01T14:16:20+00:00
- football-data:F1: last success 2026-12-01T14:16:20+00:00
- football-data:N1: last success 2026-12-01T14:16:20+00:00
- football-data:P1: last success 2026-12-01T14:16:20+00:00
- football-data:B1: last success 2026-12-01T14:16:20+00:00
- football-data:SC0: last success 2026-12-01T14:16:20+00:00
- espn:international: last success 2026-12-01T14:17:49+00:00
- the-odds-api: last success 2026-12-01T14:18:10+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-01T14:17:50+00:00
- espn:nba: last success 2026-12-01T14:17:51+00:00
- espn:tennis: last success 2026-12-01T14:18:18+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-01T14:18:00+00:00
- espn:club-fixtures: last success 2026-12-01T14:16:59+00:00
