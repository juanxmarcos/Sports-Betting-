# Sports Betting Doyen — diagnostics (2026-12-05 03:55 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 99 → complete history 96 → valid forecast 99 → fresh odds available 94 → stale odds only 0 → three plus bookmakers 87 → fully evaluated 85 → markets evaluated 586 → markets positive ev 50 → events positive ev 39 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (302), EV below threshold (225), odds outside range (37), insufficient team history (17)
  - primary blocker per event: prices are in line with the sharp market (56), too few bookmakers price these markets (25), no bookmaker prices yet (5), qualified (5), value only at long odds outside the allowed range (5), not enough history on one side (3)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 50 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (50)
  - primary blocker per event: too few bookmakers price these markets (14)

**NBA**: events discovered 24 → complete history 24 → valid forecast 24 → fresh odds available 5 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 38 → markets positive ev 2 → events positive ev 2 → events passing all rules 1 → final recommendations 0
  - market rejections: too few bookmakers (24), EV below threshold (13)
  - primary blocker per event: no bookmaker prices yet (19), too few bookmakers price these markets (3), qualified (1), prices are in line with the sharp market (1)

**TENNIS**: events discovered 6 → complete history 4 → valid forecast 6 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (6)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 147, 'median_odds_age_h': 0.0, 'median_bookmakers': 12, 'share_3plus_books': 0.61}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 7, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.29}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '439', 'credits_spent': 1, 'fetched': ['soccer_efl_champ'], 'matched': 21, 'unmatched': ['soccer_efl_champ: Stoke City v Queens Park Rangers', 'soccer_efl_champ: Wolverhampton Wanderers v Southampton', 'soccer_efl_champ: Queens Park Rangers v Wolverhampton Wanderers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-05T03:53:08+00:00
- football-data:E0: last success 2026-12-05T03:53:09+00:00
- football-data:E1: last success 2026-12-05T03:53:11+00:00
- football-data:SP1: last success 2026-12-05T03:53:12+00:00
- football-data:D1: last success 2026-12-05T03:53:13+00:00
- football-data:I1: last success 2026-12-05T03:53:14+00:00
- football-data:F1: last success 2026-12-05T03:53:15+00:00
- football-data:N1: last success 2026-12-05T03:53:16+00:00
- football-data:P1: last success 2026-12-05T03:53:17+00:00
- football-data:B1: last success 2026-12-05T03:53:18+00:00
- football-data:SC0: last success 2026-12-05T03:53:19+00:00
- espn:international: last success 2026-12-05T03:54:42+00:00
- the-odds-api: last success 2026-12-05T03:55:13+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-05T03:54:44+00:00
- espn:nba: last success 2026-12-05T03:54:45+00:00
- espn:tennis: last success 2026-12-05T03:55:23+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-05T03:55:07+00:00
- espn:club-fixtures: last success 2026-12-05T03:53:56+00:00
