# Sports Betting Doyen — diagnostics (2026-12-14 02:14 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 63 → fully evaluated 63 → markets evaluated 420 → markets positive ev 69 → events positive ev 53 → events passing all rules 21 → final recommendations 0
  - market rejections: too few bookmakers (231), EV below threshold (149), odds outside range (18), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (37), qualified (21), too few bookmakers price these markets (15), value only at long odds outside the allowed range (5), no bookmaker prices yet (5)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 15 → stale odds only 1 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 190 → markets positive ev 16 → events positive ev 8 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (113), too few bookmakers (74), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1), only stale prices available (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 2 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 22 → markets positive ev 1 → events positive ev 1 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (15), too few bookmakers (6)
  - primary blocker per event: no bookmaker prices yet (52), prices are in line with the sharp market (1), qualified (1)

**TENNIS**: events discovered 28 → complete history 9 → valid forecast 28 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (28)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 95, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 0.67}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 16.0, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '296', 'credits_spent': 9, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a', 'soccer_epl', 'soccer_spain_la_liga'], 'matched': 48, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-14T02:12:17+00:00
- football-data:E0: last success 2026-12-14T02:12:18+00:00
- football-data:E1: last success 2026-12-14T02:12:20+00:00
- football-data:SP1: last success 2026-12-14T02:12:21+00:00
- football-data:D1: last success 2026-12-14T02:12:22+00:00
- football-data:I1: last success 2026-12-14T02:12:23+00:00
- football-data:F1: last success 2026-12-14T02:12:24+00:00
- football-data:N1: last success 2026-12-14T02:12:25+00:00
- football-data:P1: last success 2026-12-14T02:12:27+00:00
- football-data:B1: last success 2026-12-14T02:12:28+00:00
- football-data:SC0: last success 2026-12-14T02:12:29+00:00
- espn:international: last success 2026-12-14T02:13:58+00:00
- the-odds-api: last success 2026-12-14T02:14:15+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-14T02:14:00+00:00
- espn:nba: last success 2026-12-14T02:14:01+00:00
- espn:tennis: last success 2026-12-14T02:14:23+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-14T02:14:06+00:00
- espn:club-fixtures: last success 2026-12-14T02:13:08+00:00
