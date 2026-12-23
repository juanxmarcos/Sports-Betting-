# Sports Betting Doyen — diagnostics (2026-12-23 03:00 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 58 → complete history 58 → valid forecast 58 → fresh odds available 54 → stale odds only 0 → three plus bookmakers 46 → fully evaluated 46 → markets evaluated 170 → markets positive ev 21 → events positive ev 18 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (124), too few bookmakers (32), odds outside range (13)
  - primary blocker per event: prices are in line with the sharp market (43), too few bookmakers price these markets (8), no bookmaker prices yet (4), value only at long odds outside the allowed range (2), qualified (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 230 → markets positive ev 16 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (156), too few bookmakers (74)
  - primary blocker per event: prices are in line with the sharp market (15), too few bookmakers price these markets (1)

**NBA**: events discovered 51 → complete history 51 → valid forecast 51 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 5 → fully evaluated 5 → markets evaluated 132 → markets positive ev 4 → events positive ev 4 → events passing all rules 2 → final recommendations 1
  - market rejections: too few bookmakers (94), EV below threshold (36)
  - primary blocker per event: no bookmaker prices yet (36), too few bookmakers price these markets (10), prices are in line with the sharp market (3), qualified (2)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 54, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.4}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '158', 'credits_spent': 2, 'fetched': ['soccer_efl_champ', 'soccer_epl'], 'matched': 33, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Bristol City', 'soccer_efl_champ: Wolverhampton Wanderers v Swansea City', 'soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-23T02:58:39+00:00
- football-data:E0: last success 2026-12-23T02:58:41+00:00
- football-data:E1: last success 2026-12-23T02:58:43+00:00
- football-data:SP1: last success 2026-12-23T02:58:44+00:00
- football-data:D1: last success 2026-12-23T02:58:46+00:00
- football-data:I1: last success 2026-12-23T02:58:47+00:00
- football-data:F1: last success 2026-12-23T02:58:48+00:00
- football-data:N1: last success 2026-12-23T02:58:50+00:00
- football-data:P1: last success 2026-12-23T02:58:52+00:00
- football-data:B1: last success 2026-12-23T02:58:53+00:00
- football-data:SC0: last success 2026-12-23T02:58:54+00:00
- espn:international: last success 2026-12-23T03:00:12+00:00
- the-odds-api: last success 2026-12-23T03:00:28+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-23T03:00:14+00:00
- espn:nba: last success 2026-12-23T03:00:15+00:00
- espn:tennis: last success 2026-12-23T03:00:38+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-23T03:00:19+00:00
- espn:club-fixtures: last success 2026-12-23T02:59:24+00:00
