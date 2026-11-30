# Sports Betting Doyen — diagnostics (2026-11-30 15:25 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 102 → complete history 98 → valid forecast 102 → fresh odds available 91 → stale odds only 3 → three plus bookmakers 22 → fully evaluated 22 → markets evaluated 621 → markets positive ev 35 → events positive ev 20 → events passing all rules 6 → final recommendations 1
  - market rejections: too few bookmakers (460), EV below threshold (121), insufficient team history (22), odds outside range (11), extreme disagreement (review) (1)
  - primary blocker per event: too few bookmakers price these markets (65), prices are in line with the sharp market (14), no bookmaker prices yet (8), qualified (6), not enough history on one side (4), only stale prices available (3), value only at long odds outside the allowed range (1), extreme disagreement (review) (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 130 → markets positive ev 7 → events positive ev 5 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (96), too few bookmakers (30), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (11), qualified (2), too few bookmakers price these markets (1)

**NBA**: events discovered 42 → complete history 42 → valid forecast 42 → fresh odds available 11 → stale odds only 0 → three plus bookmakers 11 → fully evaluated 11 → markets evaluated 128 → markets positive ev 6 → events positive ev 6 → events passing all rules 1 → final recommendations 3
  - market rejections: EV below threshold (87), too few bookmakers (38), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (31), prices are in line with the sharp market (9), value only at long odds outside the allowed range (1), qualified (1)

**TENNIS**: events discovered 58 → complete history 11 → valid forecast 58 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (58)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 94, 'median_odds_age_h': 0.0, 'median_bookmakers': 15.0, 'share_3plus_books': 0.62}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '10', 'credits_spent': 10, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a', 'soccer_spain_la_liga'], 'matched': 46, 'unmatched': ['americanfootball_nfl: Denver Broncos v Miami Dolphins'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-30T15:24:04+00:00
- football-data:E0: last success 2026-11-30T15:24:05+00:00
- football-data:E1: last success 2026-11-30T15:24:05+00:00
- football-data:SP1: last success 2026-11-30T15:24:05+00:00
- football-data:D1: last success 2026-11-30T15:24:05+00:00
- football-data:I1: last success 2026-11-30T15:24:05+00:00
- football-data:F1: last success 2026-11-30T15:24:05+00:00
- football-data:N1: last success 2026-11-30T15:24:05+00:00
- football-data:P1: last success 2026-11-30T15:24:05+00:00
- football-data:B1: last success 2026-11-30T15:24:06+00:00
- football-data:SC0: last success 2026-11-30T15:24:06+00:00
- espn:international: last success 2026-11-30T15:24:50+00:00
- the-odds-api: last success 2026-11-30T15:24:52+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-30T15:24:50+00:00
- espn:nba: last success 2026-11-30T15:24:50+00:00
- espn:tennis: last success 2026-11-30T15:25:07+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-30T15:24:50+00:00
- espn:club-fixtures: last success 2026-11-30T15:24:25+00:00
