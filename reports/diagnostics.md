# Sports Betting Doyen — diagnostics (2026-12-18 01:52 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 83 → stale odds only 0 → three plus bookmakers 27 → fully evaluated 27 → markets evaluated 291 → markets positive ev 20 → events positive ev 17 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (210), EV below threshold (73), odds outside range (8)
  - primary blocker per event: too few bookmakers price these markets (56), prices are in line with the sharp market (25), value only at long odds outside the allowed range (2)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 190 → markets positive ev 14 → events positive ev 8 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (108), too few bookmakers (76), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (10), value only at long odds outside the allowed range (3), too few bookmakers price these markets (2), qualified (1)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 178 → markets positive ev 12 → events positive ev 7 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (99), too few bookmakers (74), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (42), prices are in line with the sharp market (10), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**TENNIS**: events discovered 4 → complete history 3 → valid forecast 4 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (4)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 83, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.8}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '241', 'credits_spent': 9, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a', 'soccer_netherlands_eredivisie', 'soccer_germany_bundesliga'], 'matched': 56, 'unmatched': ['soccer_germany_bundesliga: FC Schalke 04 v Borussia Monchengladbach'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-18T01:49:54+00:00
- football-data:E0: last success 2026-12-18T01:49:55+00:00
- football-data:E1: last success 2026-12-18T01:49:57+00:00
- football-data:SP1: last success 2026-12-18T01:49:59+00:00
- football-data:D1: last success 2026-12-18T01:50:00+00:00
- football-data:I1: last success 2026-12-18T01:50:01+00:00
- football-data:F1: last success 2026-12-18T01:50:03+00:00
- football-data:N1: last success 2026-12-18T01:50:05+00:00
- football-data:P1: last success 2026-12-18T01:50:07+00:00
- football-data:B1: last success 2026-12-18T01:50:08+00:00
- football-data:SC0: last success 2026-12-18T01:50:10+00:00
- espn:international: last success 2026-12-18T01:51:46+00:00
- the-odds-api: last success 2026-12-18T01:52:22+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-18T01:51:48+00:00
- espn:nba: last success 2026-12-18T01:51:50+00:00
- espn:tennis: last success 2026-12-18T01:52:35+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-18T01:52:13+00:00
- espn:club-fixtures: last success 2026-12-18T01:50:53+00:00
