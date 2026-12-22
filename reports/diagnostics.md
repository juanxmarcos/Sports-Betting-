# Sports Betting Doyen — diagnostics (2026-12-22 07:31 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 44 → complete history 44 → valid forecast 44 → fresh odds available 43 → stale odds only 0 → three plus bookmakers 41 → fully evaluated 41 → markets evaluated 147 → markets positive ev 19 → events positive ev 17 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (105), too few bookmakers (24), odds outside range (16)
  - primary blocker per event: prices are in line with the sharp market (35), value only at long odds outside the allowed range (4), qualified (2), too few bookmakers price these markets (2), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 222 → markets positive ev 19 → events positive ev 9 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (164), too few bookmakers (56)
  - primary blocker per event: prices are in line with the sharp market (11), too few bookmakers price these markets (3), qualified (2)

**NBA**: events discovered 47 → complete history 47 → valid forecast 47 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 96 → markets positive ev 11 → events positive ev 7 → events passing all rules 4 → final recommendations 3
  - market rejections: too few bookmakers (48), EV below threshold (44)
  - primary blocker per event: no bookmaker prices yet (39), qualified (4), prices are in line with the sharp market (3), too few bookmakers price these markets (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 43, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.95}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 6.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '168', 'credits_spent': 7, 'fetched': ['basketball_nba', 'soccer_portugal_primeira_liga', 'americanfootball_nfl'], 'matched': 30, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-22T07:30:31+00:00
- football-data:E0: last success 2026-12-22T07:30:31+00:00
- football-data:E1: last success 2026-12-22T07:30:32+00:00
- football-data:SP1: last success 2026-12-22T07:30:32+00:00
- football-data:D1: last success 2026-12-22T07:30:32+00:00
- football-data:I1: last success 2026-12-22T07:30:32+00:00
- football-data:F1: last success 2026-12-22T07:30:32+00:00
- football-data:N1: last success 2026-12-22T07:30:32+00:00
- football-data:P1: last success 2026-12-22T07:30:33+00:00
- football-data:B1: last success 2026-12-22T07:30:33+00:00
- football-data:SC0: last success 2026-12-22T07:30:33+00:00
- espn:international: last success 2026-12-22T07:31:30+00:00
- the-odds-api: last success 2026-12-22T07:31:36+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-22T07:31:30+00:00
- espn:nba: last success 2026-12-22T07:31:31+00:00
- espn:tennis: last success 2026-12-22T07:31:48+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-22T07:31:32+00:00
- espn:club-fixtures: last success 2026-12-22T07:30:58+00:00
