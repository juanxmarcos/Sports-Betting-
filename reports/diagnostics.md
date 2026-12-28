# Sports Betting Doyen — diagnostics (2026-12-28 02:28 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 93 → complete history 93 → valid forecast 93 → fresh odds available 90 → stale odds only 0 → three plus bookmakers 68 → fully evaluated 68 → markets evaluated 318 → markets positive ev 41 → events positive ev 36 → events passing all rules 6 → final recommendations 0
  - market rejections: EV below threshold (172), too few bookmakers (114), odds outside range (26)
  - primary blocker per event: prices are in line with the sharp market (53), too few bookmakers price these markets (22), value only at long odds outside the allowed range (9), qualified (6), no bookmaker prices yet (3)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 14 → stale odds only 2 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 162 → markets positive ev 11 → events positive ev 7 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (99), too few bookmakers (58), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), only stale prices available (2), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1)

**NBA**: events discovered 52 → complete history 52 → valid forecast 52 → fresh odds available 1 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 16 → markets positive ev 3 → events positive ev 1 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (9), too few bookmakers (6)
  - primary blocker per event: no bookmaker prices yet (51), qualified (1)

**TENNIS**: events discovered 32 → complete history 0 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 90, 'median_odds_age_h': 0.0, 'median_bookmakers': 17.0, 'share_3plus_books': 0.76}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 12.0, 'share_3plus_books': 0.88}
- nba: {'events_with_odds': 1, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '73', 'credits_spent': 10, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_portugal_primeira_liga', 'soccer_efl_champ', 'soccer_epl', 'soccer_spl'], 'matched': 74, 'unmatched': ['soccer_portugal_primeira_liga: Casa Pia v Famalicão', 'soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC', 'soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers', 'soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-28T02:26:21+00:00
- football-data:E0: last success 2026-12-28T02:26:23+00:00
- football-data:E1: last success 2026-12-28T02:26:24+00:00
- football-data:SP1: last success 2026-12-28T02:26:26+00:00
- football-data:D1: last success 2026-12-28T02:26:27+00:00
- football-data:I1: last success 2026-12-28T02:26:29+00:00
- football-data:F1: last success 2026-12-28T02:26:31+00:00
- football-data:N1: last success 2026-12-28T02:26:32+00:00
- football-data:P1: last success 2026-12-28T02:26:33+00:00
- football-data:B1: last success 2026-12-28T02:26:35+00:00
- football-data:SC0: last success 2026-12-28T02:26:36+00:00
- espn:international: last success 2026-12-28T02:27:47+00:00
- the-odds-api: last success 2026-12-28T02:27:59+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-28T02:27:48+00:00
- espn:nba: last success 2026-12-28T02:27:49+00:00
- espn:tennis: last success 2026-12-28T02:28:09+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-28T02:27:53+00:00
- espn:club-fixtures: last success 2026-12-28T02:27:08+00:00
