# Sports Betting Doyen — diagnostics (2026-12-25 07:40 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 72 → complete history 72 → valid forecast 72 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 67 → fully evaluated 67 → markets evaluated 373 → markets positive ev 28 → events positive ev 24 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (178), too few bookmakers (170), odds outside range (23)
  - primary blocker per event: prices are in line with the sharp market (50), too few bookmakers price these markets (12), value only at long odds outside the allowed range (5), no bookmaker prices yet (3), qualified (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 172 → markets positive ev 5 → events positive ev 5 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (94), EV below threshold (77), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (16)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 68 → markets positive ev 2 → events positive ev 1 → events passing all rules 1 → final recommendations 3
  - market rejections: EV below threshold (43), too few bookmakers (24)
  - primary blocker per event: no bookmaker prices yet (48), prices are in line with the sharp market (4), qualified (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 25, 'share_3plus_books': 0.97}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '117', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_belgium_first_div'], 'matched': 30, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-25T07:38:45+00:00
- football-data:E0: last success 2026-12-25T07:38:45+00:00
- football-data:E1: last success 2026-12-25T07:38:45+00:00
- football-data:SP1: last success 2026-12-25T07:38:45+00:00
- football-data:D1: last success 2026-12-25T07:38:46+00:00
- football-data:I1: last success 2026-12-25T07:38:46+00:00
- football-data:F1: last success 2026-12-25T07:38:46+00:00
- football-data:N1: last success 2026-12-25T07:38:46+00:00
- football-data:P1: last success 2026-12-25T07:38:46+00:00
- football-data:B1: last success 2026-12-25T07:38:46+00:00
- football-data:SC0: last success 2026-12-25T07:38:46+00:00
- espn:international: last success 2026-12-25T07:39:52+00:00
- the-odds-api: last success 2026-12-25T07:40:02+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-25T07:39:53+00:00
- espn:nba: last success 2026-12-25T07:39:53+00:00
- espn:tennis: last success 2026-12-25T07:40:14+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-25T07:39:58+00:00
- espn:club-fixtures: last success 2026-12-25T07:39:17+00:00
