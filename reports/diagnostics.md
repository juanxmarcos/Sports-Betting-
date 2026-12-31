# Sports Betting Doyen — diagnostics (2026-12-31 03:10 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 79 → complete history 79 → valid forecast 79 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 65 → fully evaluated 65 → markets evaluated 314 → markets positive ev 50 → events positive ev 40 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (165), too few bookmakers (119), odds outside range (28)
  - primary blocker per event: prices are in line with the sharp market (57), too few bookmakers price these markets (13), value only at long odds outside the allowed range (6), qualified (2), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 182 → markets positive ev 2 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (99), too few bookmakers (76), odds outside range (7)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (3)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 112 → markets positive ev 6 → events positive ev 3 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (72), too few bookmakers (36), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (5), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**TENNIS**: events discovered 144 → complete history 0 → valid forecast 144 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (144)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 78, 'median_odds_age_h': 0.0, 'median_bookmakers': 20.0, 'share_3plus_books': 0.83}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '18', 'credits_spent': 11, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_efl_champ', 'soccer_italy_serie_a', 'soccer_spl', 'soccer_spain_la_liga', 'soccer_france_ligue_one'], 'matched': 77, 'unmatched': ['soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers', 'soccer_france_ligue_one: RC Lens v Paris Saint Germain'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-31T03:08:39+00:00
- football-data:E0: last success 2026-12-31T03:08:40+00:00
- football-data:E1: last success 2026-12-31T03:08:42+00:00
- football-data:SP1: last success 2026-12-31T03:08:44+00:00
- football-data:D1: last success 2026-12-31T03:08:46+00:00
- football-data:I1: last success 2026-12-31T03:08:47+00:00
- football-data:F1: last success 2026-12-31T03:08:49+00:00
- football-data:N1: last success 2026-12-31T03:08:50+00:00
- football-data:P1: last success 2026-12-31T03:08:52+00:00
- football-data:B1: last success 2026-12-31T03:08:54+00:00
- football-data:SC0: last success 2026-12-31T03:08:55+00:00
- espn:international: last success 2026-12-31T03:10:07+00:00
- the-odds-api: last success 2026-12-31T03:10:25+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-31T03:10:07+00:00
- espn:nba: last success 2026-12-31T03:10:08+00:00
- espn:tennis: last success 2026-12-31T03:10:34+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-31T03:10:18+00:00
- espn:club-fixtures: last success 2026-12-31T03:09:25+00:00
