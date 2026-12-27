# Sports Betting Doyen — diagnostics (2026-12-27 02:00 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 72 → stale odds only 0 → three plus bookmakers 56 → fully evaluated 56 → markets evaluated 300 → markets positive ev 22 → events positive ev 20 → events passing all rules 4 → final recommendations 0
  - market rejections: EV below threshold (143), too few bookmakers (132), odds outside range (20), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (47), too few bookmakers price these markets (16), no bookmaker prices yet (11), qualified (4), value only at long odds outside the allowed range (4), extreme disagreement (review) (1)

**NFL**: events discovered 13 → complete history 13 → valid forecast 13 → fresh odds available 12 → stale odds only 1 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 126 → markets positive ev 6 → events positive ev 5 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (64), too few bookmakers (60), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (9), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1), only stale prices available (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 150 → markets positive ev 5 → events positive ev 4 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (82), too few bookmakers (60), odds outside range (7)
  - primary blocker per event: no bookmaker prices yet (43), prices are in line with the sharp market (8), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1), qualified (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 72, 'median_odds_age_h': 0.0, 'median_bookmakers': 10.0, 'share_3plus_books': 0.78}
- nfl: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 0.92}
- nba: {'events_with_odds': 12, 'median_odds_age_h': 0.0, 'median_bookmakers': 18.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '90', 'credits_spent': 10, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_spl', 'soccer_belgium_first_div', 'soccer_epl', 'soccer_portugal_primeira_liga'], 'matched': 60, 'unmatched': ['soccer_portugal_primeira_liga: Casa Pia v Famalicão'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-27T01:58:17+00:00
- football-data:E0: last success 2026-12-27T01:58:18+00:00
- football-data:E1: last success 2026-12-27T01:58:20+00:00
- football-data:SP1: last success 2026-12-27T01:58:21+00:00
- football-data:D1: last success 2026-12-27T01:58:22+00:00
- football-data:I1: last success 2026-12-27T01:58:24+00:00
- football-data:F1: last success 2026-12-27T01:58:25+00:00
- football-data:N1: last success 2026-12-27T01:58:26+00:00
- football-data:P1: last success 2026-12-27T01:58:27+00:00
- football-data:B1: last success 2026-12-27T01:58:29+00:00
- football-data:SC0: last success 2026-12-27T01:58:30+00:00
- espn:international: last success 2026-12-27T01:59:55+00:00
- the-odds-api: last success 2026-12-27T02:00:13+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-27T01:59:56+00:00
- espn:nba: last success 2026-12-27T01:59:57+00:00
- espn:tennis: last success 2026-12-27T02:00:29+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-27T02:00:06+00:00
- espn:club-fixtures: last success 2026-12-27T01:59:06+00:00
