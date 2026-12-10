# Sports Betting Doyen — diagnostics (2026-12-10 01:09 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 90 → complete history 90 → valid forecast 90 → fresh odds available 89 → stale odds only 0 → three plus bookmakers 45 → fully evaluated 45 → markets evaluated 383 → markets positive ev 51 → events positive ev 39 → events passing all rules 12 → final recommendations 0
  - market rejections: too few bookmakers (248), EV below threshold (106), odds outside range (14), extreme disagreement (review) (2)
  - primary blocker per event: too few bookmakers price these markets (44), prices are in line with the sharp market (27), qualified (12), value only at long odds outside the allowed range (4), extreme disagreement (review) (2), no bookmaker prices yet (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 166 → markets positive ev 7 → events positive ev 6 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (102), too few bookmakers (60), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (2), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 10 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 60 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (60)
  - primary blocker per event: no bookmaker prices yet (41), too few bookmakers price these markets (10)

**TENNIS**: events discovered 32 → complete history 5 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 125, 'median_odds_age_h': 0.0, 'median_bookmakers': 17, 'share_3plus_books': 0.76}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.45}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '360', 'credits_spent': 9, 'fetched': ['americanfootball_nfl', 'soccer_uefa_europa_conference_league', 'soccer_uefa_europa_league', 'soccer_germany_bundesliga', 'soccer_belgium_first_div', 'soccer_france_ligue_one', 'soccer_italy_serie_a'], 'matched': 84, 'unmatched': ['soccer_uefa_europa_conference_league: FC Copenhagen v FC Lugano', 'soccer_uefa_europa_league: Omonoia FC v Celtic', 'soccer_germany_bundesliga: Borussia Monchengladbach v Eintracht Frankfurt', 'soccer_france_ligue_one: Paris Saint Germain v Paris FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-10T01:07:57+00:00
- football-data:E0: last success 2026-12-10T01:07:58+00:00
- football-data:E1: last success 2026-12-10T01:07:59+00:00
- football-data:SP1: last success 2026-12-10T01:08:00+00:00
- football-data:D1: last success 2026-12-10T01:08:01+00:00
- football-data:I1: last success 2026-12-10T01:08:02+00:00
- football-data:F1: last success 2026-12-10T01:08:03+00:00
- football-data:N1: last success 2026-12-10T01:08:04+00:00
- football-data:P1: last success 2026-12-10T01:08:05+00:00
- football-data:B1: last success 2026-12-10T01:08:06+00:00
- football-data:SC0: last success 2026-12-10T01:08:07+00:00
- espn:international: last success 2026-12-10T01:09:19+00:00
- the-odds-api: last success 2026-12-10T01:09:36+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-10T01:09:20+00:00
- espn:nba: last success 2026-12-10T01:09:21+00:00
- espn:tennis: last success 2026-12-10T01:09:52+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-10T01:09:32+00:00
- espn:club-fixtures: last success 2026-12-10T01:08:40+00:00
