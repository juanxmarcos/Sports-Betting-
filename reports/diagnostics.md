# Sports Betting Doyen — diagnostics (2026-12-26 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 81 → complete history 81 → valid forecast 81 → fresh odds available 75 → stale odds only 0 → three plus bookmakers 69 → fully evaluated 69 → markets evaluated 261 → markets positive ev 22 → events positive ev 18 → events passing all rules 1 → final recommendations 4
  - market rejections: EV below threshold (182), too few bookmakers (54), odds outside range (23), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (63), too few bookmakers price these markets (6), no bookmaker prices yet (6), value only at long odds outside the allowed range (4), qualified (1), extreme disagreement (review) (1)

**NFL**: events discovered 13 → complete history 13 → valid forecast 13 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 128 → markets positive ev 8 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (82), EV below threshold (45), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (10), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 102 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (58), too few bookmakers (44)
  - primary blocker per event: no bookmaker prices yet (46), prices are in line with the sharp market (6), too few bookmakers price these markets (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 79, 'median_odds_age_h': 6.8, 'median_bookmakers': 19, 'share_3plus_books': 0.95}
- nfl: {'events_with_odds': 13, 'median_odds_age_h': 6.8, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 6.8, 'median_bookmakers': 21.0, 'share_3plus_books': 0.88}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '104', 'credits_spent': 3, 'fetched': ['soccer_efl_champ', 'soccer_spl', 'soccer_portugal_primeira_liga'], 'matched': 48, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Bristol City', 'soccer_efl_champ: Wolverhampton Wanderers v Swansea City', 'soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers', 'soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers', 'soccer_portugal_primeira_liga: Casa Pia v Famalicão'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-26T07:13:40+00:00
- football-data:E0: last success 2026-12-26T07:13:40+00:00
- football-data:E1: last success 2026-12-26T07:13:40+00:00
- football-data:SP1: last success 2026-12-26T07:13:40+00:00
- football-data:D1: last success 2026-12-26T07:13:40+00:00
- football-data:I1: last success 2026-12-26T07:13:40+00:00
- football-data:F1: last success 2026-12-26T07:13:41+00:00
- football-data:N1: last success 2026-12-26T07:13:41+00:00
- football-data:P1: last success 2026-12-26T07:13:41+00:00
- football-data:B1: last success 2026-12-26T07:13:41+00:00
- football-data:SC0: last success 2026-12-26T07:13:41+00:00
- espn:international: last success 2026-12-26T07:14:36+00:00
- the-odds-api: last success 2026-12-26T07:14:44+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-26T07:14:36+00:00
- espn:nba: last success 2026-12-26T07:14:37+00:00
- espn:tennis: last success 2026-12-26T07:14:52+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-26T07:14:42+00:00
- espn:club-fixtures: last success 2026-12-26T07:14:05+00:00
