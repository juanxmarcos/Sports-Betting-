# Sports Betting Doyen — diagnostics (2026-12-21 07:14 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 45 → complete history 45 → valid forecast 45 → fresh odds available 44 → stale odds only 0 → three plus bookmakers 42 → fully evaluated 42 → markets evaluated 198 → markets positive ev 22 → events positive ev 19 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (106), too few bookmakers (72), odds outside range (16), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (34), value only at long odds outside the allowed range (4), qualified (3), too few bookmakers price these markets (2), extreme disagreement (review) (1), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 186 → markets positive ev 13 → events positive ev 9 → events passing all rules 4 → final recommendations 0
  - market rejections: EV below threshold (100), too few bookmakers (78), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (8), qualified (4), value only at long odds outside the allowed range (2), too few bookmakers price these markets (2)

**NBA**: events discovered 53 → complete history 53 → valid forecast 53 → fresh odds available 10 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 78 → markets positive ev 3 → events positive ev 1 → events passing all rules 1 → final recommendations 5
  - market rejections: too few bookmakers (68), EV below threshold (9)
  - primary blocker per event: no bookmaker prices yet (43), too few bookmakers price these markets (9), qualified (1)

**TENNIS**: 

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 44, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 0.95}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 14.5, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 10, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.1}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '187', 'credits_spent': 3, 'fetched': ['soccer_belgium_first_div', 'soccer_efl_champ', 'soccer_spl'], 'matched': 25, 'unmatched': ['soccer_efl_champ: Queens Park Rangers v Bristol City', 'soccer_efl_champ: Wolverhampton Wanderers v Swansea City'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-21T07:13:05+00:00
- football-data:E0: last success 2026-12-21T07:13:05+00:00
- football-data:E1: last success 2026-12-21T07:13:05+00:00
- football-data:SP1: last success 2026-12-21T07:13:05+00:00
- football-data:D1: last success 2026-12-21T07:13:05+00:00
- football-data:I1: last success 2026-12-21T07:13:05+00:00
- football-data:F1: last success 2026-12-21T07:13:05+00:00
- football-data:N1: last success 2026-12-21T07:13:05+00:00
- football-data:P1: last success 2026-12-21T07:13:06+00:00
- football-data:B1: last success 2026-12-21T07:13:06+00:00
- football-data:SC0: last success 2026-12-21T07:13:06+00:00
- espn:international: last success 2026-12-21T07:14:28+00:00
- the-odds-api: last success 2026-12-21T07:14:41+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-21T07:14:29+00:00
- espn:nba: last success 2026-12-21T07:14:30+00:00
- espn:tennis: last success 2026-12-21T07:14:52+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-21T07:14:35+00:00
- espn:club-fixtures: last success 2026-12-21T07:13:40+00:00
