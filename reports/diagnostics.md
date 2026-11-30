# Sports Betting Doyen — diagnostics (2026-11-30 14:38 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 102 → complete history 98 → valid forecast 102 → fresh odds available 91 → stale odds only 3 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 521 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (499), insufficient team history (22)
  - primary blocker per event: too few bookmakers price these markets (87), no bookmaker prices yet (8), not enough history on one side (4), only stale prices available (3)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 80 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (80)
  - primary blocker per event: too few bookmakers price these markets (14)

**NBA**: events discovered 42 → complete history 42 → valid forecast 42 → fresh odds available 11 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 60 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (60)
  - primary blocker per event: no bookmaker prices yet (31), too few bookmakers price these markets (11)

**TENNIS**: events discovered 62 → complete history 11 → valid forecast 62 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (62)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 94, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.49}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.14}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.18}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '20', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-30T14:36:10+00:00
- football-data:E0: last success 2026-11-30T14:36:11+00:00
- football-data:E1: last success 2026-11-30T14:36:13+00:00
- football-data:SP1: last success 2026-11-30T14:36:14+00:00
- football-data:D1: last success 2026-11-30T14:36:15+00:00
- football-data:I1: last success 2026-11-30T14:36:16+00:00
- football-data:F1: last success 2026-11-30T14:36:17+00:00
- football-data:N1: last success 2026-11-30T14:36:18+00:00
- football-data:P1: last success 2026-11-30T14:36:19+00:00
- football-data:B1: last success 2026-11-30T14:36:20+00:00
- football-data:SC0: last success 2026-11-30T14:36:22+00:00
- espn:international: last success 2026-11-30T14:37:42+00:00
- the-odds-api: last success 2026-11-30T14:37:59+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-30T14:37:43+00:00
- espn:nba: last success 2026-11-30T14:37:44+00:00
- espn:tennis: last success 2026-11-30T14:38:10+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-30T14:37:52+00:00
- espn:club-fixtures: last success 2026-11-30T14:36:57+00:00
