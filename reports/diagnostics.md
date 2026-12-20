# Sports Betting Doyen — diagnostics (2026-12-20 06:15 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 66 → complete history 66 → valid forecast 66 → fresh odds available 65 → stale odds only 1 → three plus bookmakers 42 → fully evaluated 42 → markets evaluated 281 → markets positive ev 35 → events positive ev 31 → events passing all rules 6 → final recommendations 1
  - market rejections: too few bookmakers (155), EV below threshold (102), odds outside range (17), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (30), too few bookmakers price these markets (23), qualified (6), value only at long odds outside the allowed range (5), only stale prices available (1), extreme disagreement (review) (1)

**NFL**: events discovered 19 → complete history 19 → valid forecast 19 → fresh odds available 19 → stale odds only 0 → three plus bookmakers 17 → fully evaluated 17 → markets evaluated 190 → markets positive ev 6 → events positive ev 5 → events passing all rules 0 → final recommendations 3
  - market rejections: too few bookmakers (96), EV below threshold (90), odds outside range (4)
  - primary blocker per event: prices are in line with the sharp market (13), too few bookmakers price these markets (4), value only at long odds outside the allowed range (2)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 10 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 90 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (56), EV below threshold (32), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (41), too few bookmakers price these markets (6), prices are in line with the sharp market (3), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 1 → complete history 1 → valid forecast 1 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (1)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 66, 'median_odds_age_h': 0.0, 'median_bookmakers': 20.0, 'share_3plus_books': 0.79}
- nfl: {'events_with_odds': 19, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 10, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.4}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '200', 'credits_spent': 7, 'fetched': ['soccer_netherlands_eredivisie', 'soccer_italy_serie_a', 'soccer_spl', 'soccer_belgium_first_div', 'soccer_spain_la_liga', 'soccer_epl', 'soccer_germany_bundesliga'], 'matched': 46, 'unmatched': ['soccer_germany_bundesliga: FC Schalke 04 v Borussia Monchengladbach'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-20T06:13:24+00:00
- football-data:E0: last success 2026-12-20T06:13:24+00:00
- football-data:E1: last success 2026-12-20T06:13:24+00:00
- football-data:SP1: last success 2026-12-20T06:13:24+00:00
- football-data:D1: last success 2026-12-20T06:13:24+00:00
- football-data:I1: last success 2026-12-20T06:13:24+00:00
- football-data:F1: last success 2026-12-20T06:13:24+00:00
- football-data:N1: last success 2026-12-20T06:13:24+00:00
- football-data:P1: last success 2026-12-20T06:13:24+00:00
- football-data:B1: last success 2026-12-20T06:13:25+00:00
- football-data:SC0: last success 2026-12-20T06:13:25+00:00
- espn:international: last success 2026-12-20T06:14:45+00:00
- the-odds-api: last success 2026-12-20T06:15:05+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-20T06:14:46+00:00
- espn:nba: last success 2026-12-20T06:14:46+00:00
- espn:tennis: last success 2026-12-20T06:15:13+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-20T06:14:57+00:00
- espn:club-fixtures: last success 2026-12-20T06:14:02+00:00
