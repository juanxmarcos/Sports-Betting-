# Sports Betting Doyen — diagnostics (2027-01-01 18:35 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 74 → complete history 74 → valid forecast 74 → fresh odds available 69 → stale odds only 0 → three plus bookmakers 68 → fully evaluated 68 → markets evaluated 425 → markets positive ev 42 → events positive ev 36 → events passing all rules 8 → final recommendations 1
  - market rejections: too few bookmakers (213), EV below threshold (176), odds outside range (28)
  - primary blocker per event: prices are in line with the sharp market (43), too few bookmakers price these markets (11), qualified (8), value only at long odds outside the allowed range (7), no bookmaker prices yet (5)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 138 → markets positive ev 10 → events positive ev 7 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (80), too few bookmakers (54), odds outside range (4)
  - primary blocker per event: prices are in line with the sharp market (11), too few bookmakers price these markets (2), value only at long odds outside the allowed range (2)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 36 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (36)
  - primary blocker per event: no bookmaker prices yet (50), too few bookmakers price these markets (6)

**TENNIS**: events discovered 195 → complete history 42 → valid forecast 195 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (195)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 69, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 1.0}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '493', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2027-01-01T18:33:30+00:00
- football-data:E0: last success 2027-01-01T18:33:31+00:00
- football-data:E1: last success 2027-01-01T18:33:33+00:00
- football-data:SP1: last success 2027-01-01T18:33:35+00:00
- football-data:D1: last success 2027-01-01T18:33:36+00:00
- football-data:I1: last success 2027-01-01T18:33:38+00:00
- football-data:F1: last success 2027-01-01T18:33:39+00:00
- football-data:N1: last success 2027-01-01T18:33:41+00:00
- football-data:P1: last success 2027-01-01T18:33:42+00:00
- football-data:B1: last success 2027-01-01T18:33:44+00:00
- football-data:SC0: last success 2027-01-01T18:33:45+00:00
- espn:international: last success 2027-01-01T18:34:44+00:00
- the-odds-api: last success 2027-01-01T18:34:56+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2027-01-01T18:34:44+00:00
- espn:nba: last success 2027-01-01T18:34:45+00:00
- espn:tennis: last success 2027-01-01T18:35:08+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2027-01-01T18:34:52+00:00
- espn:club-fixtures: last success 2027-01-01T18:34:11+00:00
