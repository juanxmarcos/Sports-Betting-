# Sports Betting Doyen — diagnostics (2026-12-13 05:37 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 87 → complete history 87 → valid forecast 87 → fresh odds available 85 → stale odds only 0 → three plus bookmakers 81 → fully evaluated 81 → markets evaluated 339 → markets positive ev 66 → events positive ev 56 → events passing all rules 19 → final recommendations 2
  - market rejections: EV below threshold (187), too few bookmakers (96), odds outside range (36), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (51), qualified (19), value only at long odds outside the allowed range (11), too few bookmakers price these markets (4), no bookmaker prices yet (2)

**NFL**: events discovered 17 → complete history 17 → valid forecast 17 → fresh odds available 17 → stale odds only 0 → three plus bookmakers 17 → fully evaluated 17 → markets evaluated 186 → markets positive ev 10 → events positive ev 7 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (105), too few bookmakers (74), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (5), too few bookmakers price these markets (1)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 6 → fully evaluated 6 → markets evaluated 84 → markets positive ev 4 → events positive ev 4 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (49), too few bookmakers (32), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (4), qualified (2)

**TENNIS**: events discovered 33 → complete history 10 → valid forecast 33 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (33)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 85, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.99}
- nfl: {'events_with_odds': 17, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '305', 'credits_spent': 7, 'fetched': ['soccer_spain_la_liga', 'soccer_efl_champ', 'soccer_epl', 'soccer_france_ligue_one', 'soccer_germany_bundesliga', 'soccer_spl', 'soccer_portugal_primeira_liga'], 'matched': 54, 'unmatched': ['soccer_efl_champ: Norwich City v Wolverhampton Wanderers', 'soccer_efl_champ: Wrexham AFC v Queens Park Rangers', 'soccer_portugal_primeira_liga: Vitória SC v Alverca'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-13T05:36:30+00:00
- football-data:E0: last success 2026-12-13T05:36:30+00:00
- football-data:E1: last success 2026-12-13T05:36:30+00:00
- football-data:SP1: last success 2026-12-13T05:36:30+00:00
- football-data:D1: last success 2026-12-13T05:36:30+00:00
- football-data:I1: last success 2026-12-13T05:36:30+00:00
- football-data:F1: last success 2026-12-13T05:36:30+00:00
- football-data:N1: last success 2026-12-13T05:36:31+00:00
- football-data:P1: last success 2026-12-13T05:36:31+00:00
- football-data:B1: last success 2026-12-13T05:36:31+00:00
- football-data:SC0: last success 2026-12-13T05:36:31+00:00
- espn:international: last success 2026-12-13T05:37:28+00:00
- the-odds-api: last success 2026-12-13T05:37:36+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-13T05:37:28+00:00
- espn:nba: last success 2026-12-13T05:37:28+00:00
- espn:tennis: last success 2026-12-13T05:37:52+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-13T05:37:33+00:00
- espn:club-fixtures: last success 2026-12-13T05:36:57+00:00
