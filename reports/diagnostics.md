# Sports Betting Doyen — diagnostics (2026-12-25 19:47 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 84 → complete history 84 → valid forecast 84 → fresh odds available 59 → stale odds only 10 → three plus bookmakers 42 → fully evaluated 42 → markets evaluated 197 → markets positive ev 24 → events positive ev 18 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (108), too few bookmakers (71), odds outside range (15)
  - primary blocker per event: prices are in line with the sharp market (36), too few bookmakers price these markets (17), no bookmaker prices yet (15), only stale prices available (10), qualified (3), value only at long odds outside the allowed range (3)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 148 → markets positive ev 6 → events positive ev 4 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (74), EV below threshold (73), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 3 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 18 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (18)
  - primary blocker per event: no bookmaker prices yet (48), too few bookmakers price these markets (3)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 25, 'share_3plus_books': 1.0}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 3, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '111', 'credits_spent': 6, 'fetched': ['americanfootball_nfl', 'soccer_epl', 'soccer_spl', 'soccer_portugal_primeira_liga'], 'matched': 53, 'unmatched': ['soccer_portugal_primeira_liga: Casa Pia v Famalicão'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-25T19:46:28+00:00
- football-data:E0: last success 2026-12-25T19:46:28+00:00
- football-data:E1: last success 2026-12-25T19:46:28+00:00
- football-data:SP1: last success 2026-12-25T19:46:28+00:00
- football-data:D1: last success 2026-12-25T19:46:28+00:00
- football-data:I1: last success 2026-12-25T19:46:29+00:00
- football-data:F1: last success 2026-12-25T19:46:29+00:00
- football-data:N1: last success 2026-12-25T19:46:29+00:00
- football-data:P1: last success 2026-12-25T19:46:29+00:00
- football-data:B1: last success 2026-12-25T19:46:29+00:00
- football-data:SC0: last success 2026-12-25T19:46:29+00:00
- espn:international: last success 2026-12-25T19:47:29+00:00
- the-odds-api: last success 2026-12-25T19:47:39+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-25T19:47:29+00:00
- espn:nba: last success 2026-12-25T19:47:30+00:00
- espn:tennis: last success 2026-12-25T19:47:51+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-25T19:47:36+00:00
- espn:club-fixtures: last success 2026-12-25T19:46:56+00:00
