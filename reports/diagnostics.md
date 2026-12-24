# Sports Betting Doyen — diagnostics (2026-12-24 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 72 → complete history 72 → valid forecast 72 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 61 → fully evaluated 61 → markets evaluated 219 → markets positive ev 33 → events positive ev 26 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (162), too few bookmakers (36), odds outside range (18)
  - primary blocker per event: prices are in line with the sharp market (54), too few bookmakers price these markets (8), value only at long odds outside the allowed range (4), qualified (3), no bookmaker prices yet (3)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 180 → markets positive ev 14 → events positive ev 7 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (125), too few bookmakers (54), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (15), too few bookmakers price these markets (1)

**NBA**: events discovered 44 → complete history 44 → valid forecast 44 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 80 → markets positive ev 6 → events positive ev 5 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (41), too few bookmakers (38)
  - primary blocker per event: no bookmaker prices yet (39), prices are in line with the sharp market (3), qualified (1), too few bookmakers price these markets (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 6.7, 'median_bookmakers': 18, 'share_3plus_books': 0.94}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 6.7, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 6.7, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '134', 'credits_spent': 7, 'fetched': ['americanfootball_nfl', 'basketball_nba', 'soccer_belgium_first_div'], 'matched': 30, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-24T07:22:16+00:00
- football-data:E0: last success 2026-12-24T07:22:16+00:00
- football-data:E1: last success 2026-12-24T07:22:17+00:00
- football-data:SP1: last success 2026-12-24T07:22:17+00:00
- football-data:D1: last success 2026-12-24T07:22:17+00:00
- football-data:I1: last success 2026-12-24T07:22:17+00:00
- football-data:F1: last success 2026-12-24T07:22:17+00:00
- football-data:N1: last success 2026-12-24T07:22:17+00:00
- football-data:P1: last success 2026-12-24T07:22:17+00:00
- football-data:B1: last success 2026-12-24T07:22:17+00:00
- football-data:SC0: last success 2026-12-24T07:22:17+00:00
- espn:international: last success 2026-12-24T07:23:34+00:00
- the-odds-api: last success 2026-12-24T07:23:53+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-24T07:23:35+00:00
- espn:nba: last success 2026-12-24T07:23:36+00:00
- espn:tennis: last success 2026-12-24T07:24:01+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-24T07:23:46+00:00
- espn:club-fixtures: last success 2026-12-24T07:22:50+00:00
