# Sports Betting Doyen — diagnostics (2026-12-08 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 104 → complete history 104 → valid forecast 104 → fresh odds available 100 → stale odds only 0 → three plus bookmakers 37 → fully evaluated 37 → markets evaluated 312 → markets positive ev 33 → events positive ev 29 → events passing all rules 7 → final recommendations 3
  - market rejections: too few bookmakers (201), EV below threshold (95), odds outside range (9)
  - primary blocker per event: too few bookmakers price these markets (63), prices are in line with the sharp market (26), qualified (7), value only at long odds outside the allowed range (4), no bookmaker prices yet (4)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 228 → markets positive ev 24 → events positive ev 10 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (174), too few bookmakers (50), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (14), qualified (1)

**NBA**: events discovered 40 → complete history 40 → valid forecast 40 → fresh odds available 2 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 26 → markets positive ev 2 → events positive ev 1 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (16), too few bookmakers (10)
  - primary blocker per event: no bookmaker prices yet (38), prices are in line with the sharp market (2)

**TENNIS**: events discovered 28 → complete history 7 → valid forecast 28 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (28)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 154, 'median_odds_age_h': 6.1, 'median_bookmakers': 15.0, 'share_3plus_books': 0.68}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 6.1, 'median_bookmakers': 21, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 2, 'median_odds_age_h': 6.1, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '384', 'credits_spent': 7, 'fetched': ['soccer_uefa_champs_league', 'americanfootball_nfl', 'soccer_uefa_europa_conference_league', 'soccer_uefa_europa_league', 'soccer_germany_bundesliga'], 'matched': 74, 'unmatched': ['soccer_uefa_champs_league: Aston Villa v Paris Saint Germain', 'soccer_uefa_europa_conference_league: FC Copenhagen v FC Lugano', 'soccer_uefa_europa_league: Omonoia FC v Celtic', 'soccer_germany_bundesliga: Borussia Monchengladbach v Eintracht Frankfurt'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-08T07:55:15+00:00
- football-data:E0: last success 2026-12-08T07:55:16+00:00
- football-data:E1: last success 2026-12-08T07:55:18+00:00
- football-data:SP1: last success 2026-12-08T07:55:19+00:00
- football-data:D1: last success 2026-12-08T07:55:20+00:00
- football-data:I1: last success 2026-12-08T07:55:21+00:00
- football-data:F1: last success 2026-12-08T07:55:22+00:00
- football-data:N1: last success 2026-12-08T07:55:23+00:00
- football-data:P1: last success 2026-12-08T07:55:24+00:00
- football-data:B1: last success 2026-12-08T07:55:25+00:00
- football-data:SC0: last success 2026-12-08T07:55:26+00:00
- espn:international: last success 2026-12-08T07:56:43+00:00
- the-odds-api: last success 2026-12-08T07:57:01+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-08T07:56:44+00:00
- espn:nba: last success 2026-12-08T07:56:45+00:00
- espn:tennis: last success 2026-12-08T07:57:17+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-08T07:56:56+00:00
- espn:club-fixtures: last success 2026-12-08T07:56:02+00:00
