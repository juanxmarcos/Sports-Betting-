# Sports Betting Doyen — diagnostics (2026-12-31 07:57 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 79 → complete history 79 → valid forecast 79 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 74 → fully evaluated 74 → markets evaluated 324 → markets positive ev 52 → events positive ev 45 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (191), too few bookmakers (102), odds outside range (29)
  - primary blocker per event: prices are in line with the sharp market (65), value only at long odds outside the allowed range (7), too few bookmakers price these markets (4), qualified (2), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 182 → markets positive ev 2 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (99), too few bookmakers (76), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (3)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 124 → markets positive ev 6 → events positive ev 3 → events passing all rules 0 → final recommendations 5
  - market rejections: EV below threshold (74), too few bookmakers (46), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (44), prices are in line with the sharp market (5), value only at long odds outside the allowed range (2), too few bookmakers price these markets (2)

**TENNIS**: events discovered 173 → complete history 8 → valid forecast 173 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (173)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 78, 'median_odds_age_h': 0.0, 'median_bookmakers': 20.0, 'share_3plus_books': 0.95}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 0.0, 'median_bookmakers': 21, 'share_3plus_books': 0.89}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '12', 'credits_spent': 6, 'fetched': ['soccer_epl', 'soccer_italy_serie_a', 'soccer_spl', 'soccer_spain_la_liga', 'soccer_france_ligue_one', 'soccer_portugal_primeira_liga'], 'matched': 64, 'unmatched': ['soccer_france_ligue_one: RC Lens v Paris Saint Germain', 'soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-31T07:55:15+00:00
- football-data:E0: last success 2026-12-31T07:55:15+00:00
- football-data:E1: last success 2026-12-31T07:55:15+00:00
- football-data:SP1: last success 2026-12-31T07:55:16+00:00
- football-data:D1: last success 2026-12-31T07:55:16+00:00
- football-data:I1: last success 2026-12-31T07:55:16+00:00
- football-data:F1: last success 2026-12-31T07:55:16+00:00
- football-data:N1: last success 2026-12-31T07:55:16+00:00
- football-data:P1: last success 2026-12-31T07:55:16+00:00
- football-data:B1: last success 2026-12-31T07:55:16+00:00
- football-data:SC0: last success 2026-12-31T07:55:16+00:00
- espn:international: last success 2026-12-31T07:56:43+00:00
- the-odds-api: last success 2026-12-31T07:57:09+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-31T07:56:44+00:00
- espn:nba: last success 2026-12-31T07:56:45+00:00
- espn:tennis: last success 2026-12-31T07:57:17+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-31T07:57:03+00:00
- espn:club-fixtures: last success 2026-12-31T07:55:52+00:00
