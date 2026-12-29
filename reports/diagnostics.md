# Sports Betting Doyen — diagnostics (2026-12-29 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 92 → complete history 92 → valid forecast 92 → fresh odds available 89 → stale odds only 2 → three plus bookmakers 77 → fully evaluated 77 → markets evaluated 311 → markets positive ev 47 → events positive ev 38 → events passing all rules 5 → final recommendations 3
  - market rejections: EV below threshold (196), too few bookmakers (80), odds outside range (30)
  - primary blocker per event: prices are in line with the sharp market (62), too few bookmakers price these markets (12), value only at long odds outside the allowed range (10), qualified (5), only stale prices available (2), no bookmaker prices yet (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 206 → markets positive ev 9 → events positive ev 7 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (120), too few bookmakers (80), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1), qualified (1)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 9 → fully evaluated 9 → markets evaluated 126 → markets positive ev 5 → events positive ev 4 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (62), too few bookmakers (62), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (45), prices are in line with the sharp market (7), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 112 → complete history 0 → valid forecast 112 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (112)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 91, 'median_odds_age_h': 5.8, 'median_bookmakers': 19, 'share_3plus_books': 0.93}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 5.8, 'median_bookmakers': 22.0, 'share_3plus_books': 0.94}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 5.8, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '50', 'credits_spent': 6, 'fetched': ['basketball_nba', 'soccer_efl_champ', 'soccer_portugal_primeira_liga', 'soccer_italy_serie_a'], 'matched': 44, 'unmatched': ['soccer_efl_champ: Swansea City v Queens Park Rangers', 'soccer_efl_champ: Watford v Wolverhampton Wanderers', 'soccer_efl_champ: Millwall v Wolverhampton Wanderers', 'soccer_efl_champ: Watford v Queens Park Rangers', 'soccer_portugal_primeira_liga: Casa Pia v Famalicão', 'soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-29T08:16:16+00:00
- football-data:E0: last success 2026-12-29T08:16:17+00:00
- football-data:E1: last success 2026-12-29T08:16:17+00:00
- football-data:SP1: last success 2026-12-29T08:16:17+00:00
- football-data:D1: last success 2026-12-29T08:16:17+00:00
- football-data:I1: last success 2026-12-29T08:16:17+00:00
- football-data:F1: last success 2026-12-29T08:16:17+00:00
- football-data:N1: last success 2026-12-29T08:16:18+00:00
- football-data:P1: last success 2026-12-29T08:16:18+00:00
- football-data:B1: last success 2026-12-29T08:16:18+00:00
- football-data:SC0: last success 2026-12-29T08:16:18+00:00
- espn:international: last success 2026-12-29T08:17:20+00:00
- the-odds-api: last success 2026-12-29T08:17:29+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-29T08:17:20+00:00
- espn:nba: last success 2026-12-29T08:17:21+00:00
- espn:tennis: last success 2026-12-29T08:17:43+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-29T08:17:26+00:00
- espn:club-fixtures: last success 2026-12-29T08:16:46+00:00
