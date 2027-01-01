# Sports Betting Doyen — diagnostics (2027-01-01 20:15 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 76 → complete history 76 → valid forecast 76 → fresh odds available 71 → stale odds only 0 → three plus bookmakers 68 → fully evaluated 68 → markets evaluated 437 → markets positive ev 35 → events positive ev 34 → events passing all rules 4 → final recommendations 0
  - market rejections: too few bookmakers (225), EV below threshold (181), odds outside range (27)
  - primary blocker per event: prices are in line with the sharp market (46), too few bookmakers price these markets (16), value only at long odds outside the allowed range (5), no bookmaker prices yet (5), qualified (4)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 162 → markets positive ev 6 → events positive ev 4 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (101), too few bookmakers (56), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (2)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 6 → fully evaluated 6 → markets evaluated 88 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (45), too few bookmakers (38), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (50), value only at long odds outside the allowed range (4), too few bookmakers price these markets (1), prices are in line with the sharp market (1)

**TENNIS**: events discovered 195 → complete history 42 → valid forecast 195 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (195)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 71, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '485', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a', 'soccer_epl'], 'matched': 60, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2027-01-01T20:14:01+00:00
- football-data:E0: last success 2027-01-01T20:14:01+00:00
- football-data:E1: last success 2027-01-01T20:14:01+00:00
- football-data:SP1: last success 2027-01-01T20:14:01+00:00
- football-data:D1: last success 2027-01-01T20:14:01+00:00
- football-data:I1: last success 2027-01-01T20:14:02+00:00
- football-data:F1: last success 2027-01-01T20:14:02+00:00
- football-data:N1: last success 2027-01-01T20:14:02+00:00
- football-data:P1: last success 2027-01-01T20:14:02+00:00
- football-data:B1: last success 2027-01-01T20:14:02+00:00
- football-data:SC0: last success 2027-01-01T20:14:02+00:00
- espn:international: last success 2027-01-01T20:15:14+00:00
- the-odds-api: last success 2027-01-01T20:15:28+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2027-01-01T20:15:15+00:00
- espn:nba: last success 2027-01-01T20:15:16+00:00
- espn:tennis: last success 2027-01-01T20:15:37+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2027-01-01T20:15:23+00:00
- espn:club-fixtures: last success 2027-01-01T20:14:34+00:00
