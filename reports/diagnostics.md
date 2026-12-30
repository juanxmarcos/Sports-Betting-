# Sports Betting Doyen — diagnostics (2026-12-30 07:54 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 84 → complete history 84 → valid forecast 84 → fresh odds available 78 → stale odds only 0 → three plus bookmakers 53 → fully evaluated 53 → markets evaluated 364 → markets positive ev 36 → events positive ev 27 → events passing all rules 5 → final recommendations 5
  - market rejections: too few bookmakers (197), EV below threshold (141), odds outside range (21)
  - primary blocker per event: prices are in line with the sharp market (38), too few bookmakers price these markets (28), value only at long odds outside the allowed range (7), no bookmaker prices yet (6), qualified (5)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 188 → markets positive ev 9 → events positive ev 7 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (114), too few bookmakers (68), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (13), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 68 → markets positive ev 4 → events positive ev 3 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (42), EV below threshold (24), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (48), value only at long odds outside the allowed range (2), prices are in line with the sharp market (2), too few bookmakers price these markets (2)

**TENNIS**: events discovered 144 → complete history 0 → valid forecast 144 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (144)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 78, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 0.91}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 13.5, 'share_3plus_books': 0.67}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '34', 'credits_spent': 4, 'fetched': ['soccer_epl', 'soccer_spl', 'soccer_portugal_primeira_liga', 'soccer_efl_champ'], 'matched': 43, 'unmatched': ['soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC', 'soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-30T07:52:19+00:00
- football-data:E0: last success 2026-12-30T07:52:19+00:00
- football-data:E1: last success 2026-12-30T07:52:19+00:00
- football-data:SP1: last success 2026-12-30T07:52:19+00:00
- football-data:D1: last success 2026-12-30T07:52:19+00:00
- football-data:I1: last success 2026-12-30T07:52:19+00:00
- football-data:F1: last success 2026-12-30T07:52:20+00:00
- football-data:N1: last success 2026-12-30T07:52:20+00:00
- football-data:P1: last success 2026-12-30T07:52:20+00:00
- football-data:B1: last success 2026-12-30T07:52:20+00:00
- football-data:SC0: last success 2026-12-30T07:52:20+00:00
- espn:international: last success 2026-12-30T07:53:48+00:00
- the-odds-api: last success 2026-12-30T07:54:12+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-30T07:53:50+00:00
- espn:nba: last success 2026-12-30T07:53:51+00:00
- espn:tennis: last success 2026-12-30T07:54:25+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-30T07:54:05+00:00
- espn:club-fixtures: last success 2026-12-30T07:52:58+00:00
