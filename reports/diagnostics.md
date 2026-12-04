# Sports Betting Doyen — diagnostics (2026-12-04 11:21 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 98 → complete history 94 → valid forecast 98 → fresh odds available 95 → stale odds only 0 → three plus bookmakers 51 → fully evaluated 48 → markets evaluated 313 → markets positive ev 44 → events positive ev 34 → events passing all rules 8 → final recommendations 3
  - market rejections: too few bookmakers (153), EV below threshold (121), insufficient team history (16), odds outside range (15)
  - primary blocker per event: too few bookmakers price these markets (43), prices are in line with the sharp market (36), qualified (8), not enough history on one side (4), value only at long odds outside the allowed range (4), no bookmaker prices yet (3)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 190 → markets positive ev 9 → events positive ev 7 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (110), too few bookmakers (76), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (1), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 26 → complete history 26 → valid forecast 26 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 44 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (32), too few bookmakers (12)
  - primary blocker per event: no bookmaker prices yet (22), prices are in line with the sharp market (4)

**TENNIS**: events discovered 14 → complete history 7 → valid forecast 14 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (14)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 148, 'median_odds_age_h': 0.0, 'median_bookmakers': 15.0, 'share_3plus_books': 0.59}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.67}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '448', 'credits_spent': 7, 'fetched': ['basketball_nba', 'soccer_netherlands_eredivisie', 'soccer_germany_bundesliga', 'soccer_italy_serie_a', 'soccer_efl_champ'], 'matched': 52, 'unmatched': ['soccer_germany_bundesliga: Bayer Leverkusen v Borussia Monchengladbach', 'soccer_efl_champ: Stoke City v Queens Park Rangers', 'soccer_efl_champ: Wolverhampton Wanderers v Southampton', 'soccer_efl_champ: Queens Park Rangers v Wolverhampton Wanderers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-04T11:19:51+00:00
- football-data:E0: last success 2026-12-04T11:19:52+00:00
- football-data:E1: last success 2026-12-04T11:19:53+00:00
- football-data:SP1: last success 2026-12-04T11:19:55+00:00
- football-data:D1: last success 2026-12-04T11:19:56+00:00
- football-data:I1: last success 2026-12-04T11:19:57+00:00
- football-data:F1: last success 2026-12-04T11:19:58+00:00
- football-data:N1: last success 2026-12-04T11:19:59+00:00
- football-data:P1: last success 2026-12-04T11:20:00+00:00
- football-data:B1: last success 2026-12-04T11:20:01+00:00
- football-data:SC0: last success 2026-12-04T11:20:02+00:00
- espn:international: last success 2026-12-04T11:21:05+00:00
- the-odds-api: last success 2026-12-04T11:21:26+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-04T11:21:06+00:00
- espn:nba: last success 2026-12-04T11:21:06+00:00
- espn:tennis: last success 2026-12-04T11:21:43+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-04T11:21:21+00:00
- espn:club-fixtures: last success 2026-12-04T11:20:32+00:00
