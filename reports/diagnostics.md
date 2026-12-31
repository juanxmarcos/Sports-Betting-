# Sports Betting Doyen — diagnostics (2026-12-31 20:05 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 81 → stale odds only 0 → three plus bookmakers 77 → fully evaluated 77 → markets evaluated 293 → markets positive ev 65 → events positive ev 54 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (198), too few bookmakers (62), odds outside range (30)
  - primary blocker per event: prices are in line with the sharp market (66), value only at long odds outside the allowed range (8), too few bookmakers price these markets (4), qualified (3), no bookmaker prices yet (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 214 → markets positive ev 19 → events positive ev 9 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (130), too few bookmakers (78), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**NBA**: events discovered 49 → complete history 49 → valid forecast 49 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 94 → markets positive ev 5 → events positive ev 2 → events passing all rules 1 → final recommendations 3
  - market rejections: EV below threshold (67), too few bookmakers (24), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (44), prices are in line with the sharp market (3), value only at long odds outside the allowed range (1), qualified (1)

**TENNIS**: events discovered 173 → complete history 8 → valid forecast 173 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (173)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 81, 'median_odds_age_h': 0.0, 'median_bookmakers': 20, 'share_3plus_books': 0.95}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 5, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '0', 'credits_spent': 9, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_efl_champ', 'soccer_epl', 'soccer_italy_serie_a'], 'matched': 74, 'unmatched': ['soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-31T20:03:33+00:00
- football-data:E0: last success 2026-12-31T20:03:33+00:00
- football-data:E1: last success 2026-12-31T20:03:33+00:00
- football-data:SP1: last success 2026-12-31T20:03:33+00:00
- football-data:D1: last success 2026-12-31T20:03:33+00:00
- football-data:I1: last success 2026-12-31T20:03:33+00:00
- football-data:F1: last success 2026-12-31T20:03:33+00:00
- football-data:N1: last success 2026-12-31T20:03:34+00:00
- football-data:P1: last success 2026-12-31T20:03:34+00:00
- football-data:B1: last success 2026-12-31T20:03:34+00:00
- football-data:SC0: last success 2026-12-31T20:03:34+00:00
- espn:international: last success 2026-12-31T20:05:03+00:00
- the-odds-api: last success 2026-12-31T20:05:31+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-31T20:05:04+00:00
- espn:nba: last success 2026-12-31T20:05:06+00:00
- espn:tennis: last success 2026-12-31T20:05:39+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-31T20:05:24+00:00
- espn:club-fixtures: last success 2026-12-31T20:04:11+00:00
