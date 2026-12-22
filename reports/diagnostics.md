# Sports Betting Doyen — diagnostics (2026-12-22 19:33 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 46 → complete history 46 → valid forecast 46 → fresh odds available 44 → stale odds only 0 → three plus bookmakers 40 → fully evaluated 40 → markets evaluated 162 → markets positive ev 17 → events positive ev 14 → events passing all rules 1 → final recommendations 1
  - market rejections: EV below threshold (104), too few bookmakers (42), odds outside range (15)
  - primary blocker per event: prices are in line with the sharp market (35), too few bookmakers price these markets (4), value only at long odds outside the allowed range (4), no bookmaker prices yet (2), qualified (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 254 → markets positive ev 25 → events positive ev 10 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (196), too few bookmakers (58)
  - primary blocker per event: prices are in line with the sharp market (13), too few bookmakers price these markets (3)

**NBA**: events discovered 47 → complete history 47 → valid forecast 47 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 114 → markets positive ev 5 → events positive ev 5 → events passing all rules 2 → final recommendations 3
  - market rejections: EV below threshold (66), too few bookmakers (46)
  - primary blocker per event: no bookmaker prices yet (39), prices are in line with the sharp market (6), qualified (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 44, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.91}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 12.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '160', 'credits_spent': 8, 'fetched': ['basketball_nba', 'soccer_portugal_primeira_liga', 'americanfootball_nfl', 'soccer_belgium_first_div'], 'matched': 38, 'unmatched': ['soccer_portugal_primeira_liga: Casa Pia v Famalicão'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-22T19:31:55+00:00
- football-data:E0: last success 2026-12-22T19:31:55+00:00
- football-data:E1: last success 2026-12-22T19:31:55+00:00
- football-data:SP1: last success 2026-12-22T19:31:56+00:00
- football-data:D1: last success 2026-12-22T19:31:56+00:00
- football-data:I1: last success 2026-12-22T19:31:56+00:00
- football-data:F1: last success 2026-12-22T19:31:56+00:00
- football-data:N1: last success 2026-12-22T19:31:56+00:00
- football-data:P1: last success 2026-12-22T19:31:56+00:00
- football-data:B1: last success 2026-12-22T19:31:56+00:00
- football-data:SC0: last success 2026-12-22T19:31:56+00:00
- espn:international: last success 2026-12-22T19:33:26+00:00
- the-odds-api: last success 2026-12-22T19:33:41+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-22T19:33:27+00:00
- espn:nba: last success 2026-12-22T19:33:28+00:00
- espn:tennis: last success 2026-12-22T19:33:49+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-22T19:33:32+00:00
- espn:club-fixtures: last success 2026-12-22T19:32:35+00:00
