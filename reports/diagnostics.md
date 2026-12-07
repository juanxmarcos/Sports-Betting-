# Sports Betting Doyen — diagnostics (2026-12-07 03:52 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 104 → complete history 101 → valid forecast 104 → fresh odds available 89 → stale odds only 1 → three plus bookmakers 28 → fully evaluated 28 → markets evaluated 393 → markets positive ev 29 → events positive ev 19 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (294), EV below threshold (64), insufficient team history (15), odds outside range (15)
  - primary blocker per event: too few bookmakers price these markets (58), prices are in line with the sharp market (19), no bookmaker prices yet (14), qualified (5), value only at long odds outside the allowed range (4), not enough history on one side (3), only stale prices available (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 14 → stale odds only 1 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 88 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (80), EV below threshold (8)
  - primary blocker per event: too few bookmakers price these markets (12), prices are in line with the sharp market (2), only stale prices available (1)

**NBA**: events discovered 33 → complete history 33 → valid forecast 33 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 58 → markets positive ev 2 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (42), EV below threshold (16)
  - primary blocker per event: no bookmaker prices yet (27), too few bookmakers price these markets (4), prices are in line with the sharp market (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 143, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.29}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.13}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.25}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '407', 'credits_spent': 1, 'fetched': ['soccer_spl'], 'matched': 5, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-07T03:50:16+00:00
- football-data:E0: last success 2026-12-07T03:50:17+00:00
- football-data:E1: last success 2026-12-07T03:50:19+00:00
- football-data:SP1: last success 2026-12-07T03:50:20+00:00
- football-data:D1: last success 2026-12-07T03:50:21+00:00
- football-data:I1: last success 2026-12-07T03:50:22+00:00
- football-data:F1: last success 2026-12-07T03:50:23+00:00
- football-data:N1: last success 2026-12-07T03:50:24+00:00
- football-data:P1: last success 2026-12-07T03:50:25+00:00
- football-data:B1: last success 2026-12-07T03:50:26+00:00
- football-data:SC0: last success 2026-12-07T03:50:27+00:00
- espn:international: last success 2026-12-07T03:51:56+00:00
- the-odds-api: last success 2026-12-07T03:52:17+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-07T03:51:58+00:00
- espn:nba: last success 2026-12-07T03:51:59+00:00
- espn:tennis: last success 2026-12-07T03:52:26+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-07T03:52:08+00:00
- espn:club-fixtures: last success 2026-12-07T03:51:05+00:00
