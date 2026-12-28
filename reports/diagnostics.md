# Sports Betting Doyen — diagnostics (2026-12-28 21:13 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 92 → complete history 92 → valid forecast 92 → fresh odds available 89 → stale odds only 0 → three plus bookmakers 81 → fully evaluated 81 → markets evaluated 307 → markets positive ev 51 → events positive ev 44 → events passing all rules 7 → final recommendations 0
  - market rejections: EV below threshold (202), too few bookmakers (64), odds outside range (34)
  - primary blocker per event: prices are in line with the sharp market (64), value only at long odds outside the allowed range (10), too few bookmakers price these markets (8), qualified (7), no bookmaker prices yet (3)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 16 → fully evaluated 16 → markets evaluated 256 → markets positive ev 12 → events positive ev 8 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (167), too few bookmakers (80), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), qualified (2), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1)

**NBA**: events discovered 52 → complete history 52 → valid forecast 52 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 56 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (35), too few bookmakers (20), odds outside range (1)
  - primary blocker per event: no bookmaker prices yet (48), prices are in line with the sharp market (3), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 96 → complete history 0 → valid forecast 96 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (96)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 89, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.94}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 4, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '60', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_efl_champ', 'soccer_portugal_primeira_liga'], 'matched': 45, 'unmatched': ['soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers', 'soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers', 'soccer_portugal_primeira_liga: Casa Pia v Famalicão', 'soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-28T21:10:58+00:00
- football-data:E0: last success 2026-12-28T21:10:59+00:00
- football-data:E1: last success 2026-12-28T21:11:01+00:00
- football-data:SP1: last success 2026-12-28T21:11:02+00:00
- football-data:D1: last success 2026-12-28T21:11:04+00:00
- football-data:I1: last success 2026-12-28T21:11:05+00:00
- football-data:F1: last success 2026-12-28T21:11:06+00:00
- football-data:N1: last success 2026-12-28T21:11:08+00:00
- football-data:P1: last success 2026-12-28T21:11:09+00:00
- football-data:B1: last success 2026-12-28T21:11:11+00:00
- football-data:SC0: last success 2026-12-28T21:11:12+00:00
- espn:international: last success 2026-12-28T21:12:33+00:00
- the-odds-api: last success 2026-12-28T21:12:49+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-28T21:12:34+00:00
- espn:nba: last success 2026-12-28T21:12:35+00:00
- espn:tennis: last success 2026-12-28T21:12:59+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-28T21:12:42+00:00
- espn:club-fixtures: last success 2026-12-28T21:11:46+00:00
