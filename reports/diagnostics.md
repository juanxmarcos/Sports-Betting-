# Sports Betting Doyen — diagnostics (2027-01-01 14:04 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 82 → complete history 82 → valid forecast 82 → fresh odds available 80 → stale odds only 0 → three plus bookmakers 80 → fully evaluated 80 → markets evaluated 506 → markets positive ev 46 → events positive ev 39 → events passing all rules 8 → final recommendations 4
  - market rejections: too few bookmakers (242), EV below threshold (226), odds outside range (30)
  - primary blocker per event: prices are in line with the sharp market (51), too few bookmakers price these markets (14), qualified (8), value only at long odds outside the allowed range (7), no bookmaker prices yet (2)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 164 → markets positive ev 9 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (91), too few bookmakers (68), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (2), too few bookmakers price these markets (1)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 6 → fully evaluated 6 → markets evaluated 88 → markets positive ev 3 → events positive ev 3 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (47), too few bookmakers (36), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (50), value only at long odds outside the allowed range (3), prices are in line with the sharp market (3)

**TENNIS**: events discovered 177 → complete history 34 → valid forecast 177 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (177)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 80, 'median_odds_age_h': 5.9, 'median_bookmakers': 27.0, 'share_3plus_books': 1.0}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 5.9, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 5.9, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '493', 'credits_spent': 7, 'fetched': ['basketball_nba', 'soccer_efl_champ', 'soccer_epl', 'soccer_italy_serie_a', 'soccer_spl'], 'matched': 62, 'unmatched': ['soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2027-01-01T08:09:31+00:00
- football-data:E0: last success 2027-01-01T08:09:31+00:00
- football-data:E1: last success 2027-01-01T08:09:32+00:00
- football-data:SP1: last success 2027-01-01T08:09:32+00:00
- football-data:D1: last success 2027-01-01T08:09:32+00:00
- football-data:I1: last success 2027-01-01T08:09:32+00:00
- football-data:F1: last success 2027-01-01T08:09:32+00:00
- football-data:N1: last success 2027-01-01T08:09:32+00:00
- football-data:P1: last success 2027-01-01T08:09:32+00:00
- football-data:B1: last success 2027-01-01T08:09:32+00:00
- football-data:SC0: last success 2027-01-01T08:09:33+00:00
- espn:international: last success 2027-01-01T08:10:37+00:00
- the-odds-api: last success 2027-01-01T08:10:50+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2027-01-01T08:10:37+00:00
- espn:nba: last success 2027-01-01T08:10:38+00:00
- espn:tennis: last success 2027-01-01T08:11:00+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2027-01-01T08:10:46+00:00
- espn:club-fixtures: last success 2027-01-01T08:10:01+00:00
