# Sports Betting Doyen — diagnostics (2026-12-05 20:48 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 95 → complete history 90 → valid forecast 95 → fresh odds available 70 → stale odds only 2 → three plus bookmakers 39 → fully evaluated 39 → markets evaluated 250 → markets positive ev 34 → events positive ev 25 → events passing all rules 6 → final recommendations 0
  - market rejections: too few bookmakers (121), EV below threshold (101), insufficient team history (12), odds outside range (9)
  - primary blocker per event: prices are in line with the sharp market (31), too few bookmakers price these markets (27), no bookmaker prices yet (23), qualified (6), not enough history on one side (4), only stale prices available (2), value only at long odds outside the allowed range (2)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 170 → markets positive ev 4 → events positive ev 3 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (100), too few bookmakers (66), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1), qualified (1)

**NBA**: events discovered 24 → complete history 24 → valid forecast 24 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 9 → fully evaluated 9 → markets evaluated 120 → markets positive ev 4 → events positive ev 3 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (68), too few bookmakers (48), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (15), prices are in line with the sharp market (7), value only at long odds outside the allowed range (2)

**TENNIS**: events discovered 2 → complete history 2 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 125, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.4}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '424', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_netherlands_eredivisie', 'soccer_italy_serie_a'], 'matched': 40, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-05T20:47:02+00:00
- football-data:E0: last success 2026-12-05T20:47:02+00:00
- football-data:E1: last success 2026-12-05T20:47:02+00:00
- football-data:SP1: last success 2026-12-05T20:47:03+00:00
- football-data:D1: last success 2026-12-05T20:47:03+00:00
- football-data:I1: last success 2026-12-05T20:47:03+00:00
- football-data:F1: last success 2026-12-05T20:47:03+00:00
- football-data:N1: last success 2026-12-05T20:47:03+00:00
- football-data:P1: last success 2026-12-05T20:47:03+00:00
- football-data:B1: last success 2026-12-05T20:47:03+00:00
- football-data:SC0: last success 2026-12-05T20:47:03+00:00
- espn:international: last success 2026-12-05T20:48:09+00:00
- the-odds-api: last success 2026-12-05T20:48:20+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-05T20:48:09+00:00
- espn:nba: last success 2026-12-05T20:48:10+00:00
- espn:tennis: last success 2026-12-05T20:48:37+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-05T20:48:15+00:00
- espn:club-fixtures: last success 2026-12-05T20:47:32+00:00
