# Sports Betting Doyen — diagnostics (2026-12-30 18:06 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 88 → complete history 88 → valid forecast 88 → fresh odds available 82 → stale odds only 0 → three plus bookmakers 29 → fully evaluated 29 → markets evaluated 314 → markets positive ev 15 → events positive ev 14 → events passing all rules 5 → final recommendations 5
  - market rejections: too few bookmakers (227), EV below threshold (73), odds outside range (9)
  - primary blocker per event: too few bookmakers price these markets (53), prices are in line with the sharp market (22), no bookmaker prices yet (6), qualified (5), value only at long odds outside the allowed range (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 172 → markets positive ev 14 → events positive ev 7 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (111), too few bookmakers (54), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (13), too few bookmakers price these markets (2), qualified (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 36 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (36)
  - primary blocker per event: no bookmaker prices yet (48), too few bookmakers price these markets (6)

**TENNIS**: events discovered 144 → complete history 0 → valid forecast 144 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (144)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 82, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 0.87}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 13.5, 'share_3plus_books': 0.67}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '34', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-30T18:04:08+00:00
- football-data:E0: last success 2026-12-30T18:04:10+00:00
- football-data:E1: last success 2026-12-30T18:04:11+00:00
- football-data:SP1: last success 2026-12-30T18:04:13+00:00
- football-data:D1: last success 2026-12-30T18:04:14+00:00
- football-data:I1: last success 2026-12-30T18:04:16+00:00
- football-data:F1: last success 2026-12-30T18:04:17+00:00
- football-data:N1: last success 2026-12-30T18:04:19+00:00
- football-data:P1: last success 2026-12-30T18:04:20+00:00
- football-data:B1: last success 2026-12-30T18:04:21+00:00
- football-data:SC0: last success 2026-12-30T18:04:23+00:00
- espn:international: last success 2026-12-30T18:05:35+00:00
- the-odds-api: last success 2026-12-30T18:05:50+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-30T18:05:35+00:00
- espn:nba: last success 2026-12-30T18:05:36+00:00
- espn:tennis: last success 2026-12-30T18:06:01+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-30T18:05:46+00:00
- espn:club-fixtures: last success 2026-12-30T18:04:53+00:00
