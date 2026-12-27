# Sports Betting Doyen — diagnostics (2026-12-27 07:08 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 72 → stale odds only 0 → three plus bookmakers 65 → fully evaluated 65 → markets evaluated 304 → markets positive ev 36 → events positive ev 32 → events passing all rules 3 → final recommendations 1
  - market rejections: EV below threshold (168), too few bookmakers (109), odds outside range (24)
  - primary blocker per event: prices are in line with the sharp market (54), no bookmaker prices yet (11), value only at long odds outside the allowed range (8), too few bookmakers price these markets (7), qualified (3)

**NFL**: events discovered 13 → complete history 13 → valid forecast 13 → fresh odds available 13 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 130 → markets positive ev 9 → events positive ev 5 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (66), too few bookmakers (62), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (9), too few bookmakers price these markets (3), value only at long odds outside the allowed range (1)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 11 → fully evaluated 11 → markets evaluated 158 → markets positive ev 4 → events positive ev 4 → events passing all rules 1 → final recommendations 3
  - market rejections: EV below threshold (79), too few bookmakers (72), odds outside range (6)
  - primary blocker per event: no bookmaker prices yet (44), prices are in line with the sharp market (5), value only at long odds outside the allowed range (3), too few bookmakers price these markets (3), qualified (1)

**TENNIS**: events discovered 32 → complete history 0 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 72, 'median_odds_age_h': 0.0, 'median_bookmakers': 20.0, 'share_3plus_books': 0.9}
- nfl: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 0.92}
- nba: {'events_with_odds': 12, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.92}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '83', 'credits_spent': 7, 'fetched': ['soccer_spl', 'soccer_belgium_first_div', 'soccer_epl', 'soccer_portugal_primeira_liga', 'soccer_efl_champ', 'soccer_italy_serie_a', 'soccer_spain_la_liga'], 'matched': 65, 'unmatched': ['soccer_portugal_primeira_liga: Casa Pia v Famalicão', 'soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers', 'soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-27T07:07:12+00:00
- football-data:E0: last success 2026-12-27T07:07:12+00:00
- football-data:E1: last success 2026-12-27T07:07:12+00:00
- football-data:SP1: last success 2026-12-27T07:07:13+00:00
- football-data:D1: last success 2026-12-27T07:07:13+00:00
- football-data:I1: last success 2026-12-27T07:07:13+00:00
- football-data:F1: last success 2026-12-27T07:07:13+00:00
- football-data:N1: last success 2026-12-27T07:07:13+00:00
- football-data:P1: last success 2026-12-27T07:07:13+00:00
- football-data:B1: last success 2026-12-27T07:07:13+00:00
- football-data:SC0: last success 2026-12-27T07:07:13+00:00
- espn:international: last success 2026-12-27T07:08:18+00:00
- the-odds-api: last success 2026-12-27T07:08:29+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-27T07:08:18+00:00
- espn:nba: last success 2026-12-27T07:08:19+00:00
- espn:tennis: last success 2026-12-27T07:08:41+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-27T07:08:24+00:00
- espn:club-fixtures: last success 2026-12-27T07:07:42+00:00
