# Sports Betting Doyen — diagnostics (2026-12-25 02:49 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 72 → complete history 72 → valid forecast 72 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 67 → fully evaluated 67 → markets evaluated 373 → markets positive ev 32 → events positive ev 28 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (179), too few bookmakers (170), odds outside range (23)
  - primary blocker per event: prices are in line with the sharp market (58), too few bookmakers price these markets (6), value only at long odds outside the allowed range (4), no bookmaker prices yet (3), qualified (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 174 → markets positive ev 5 → events positive ev 3 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (92), too few bookmakers (80), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (14), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 70 → markets positive ev 5 → events positive ev 5 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (40), too few bookmakers (28)
  - primary blocker per event: no bookmaker prices yet (48), prices are in line with the sharp market (3), qualified (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 25, 'share_3plus_books': 0.97}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '124', 'credits_spent': 2, 'fetched': ['soccer_epl', 'soccer_spl'], 'matched': 32, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-25T02:48:01+00:00
- football-data:E0: last success 2026-12-25T02:48:02+00:00
- football-data:E1: last success 2026-12-25T02:48:03+00:00
- football-data:SP1: last success 2026-12-25T02:48:05+00:00
- football-data:D1: last success 2026-12-25T02:48:06+00:00
- football-data:I1: last success 2026-12-25T02:48:07+00:00
- football-data:F1: last success 2026-12-25T02:48:08+00:00
- football-data:N1: last success 2026-12-25T02:48:09+00:00
- football-data:P1: last success 2026-12-25T02:48:10+00:00
- football-data:B1: last success 2026-12-25T02:48:11+00:00
- football-data:SC0: last success 2026-12-25T02:48:12+00:00
- espn:international: last success 2026-12-25T02:49:28+00:00
- the-odds-api: last success 2026-12-25T02:49:44+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-25T02:49:29+00:00
- espn:nba: last success 2026-12-25T02:49:29+00:00
- espn:tennis: last success 2026-12-25T02:49:50+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-25T02:49:38+00:00
- espn:club-fixtures: last success 2026-12-25T02:48:46+00:00
