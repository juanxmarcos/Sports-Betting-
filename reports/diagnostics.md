# Sports Betting Doyen — diagnostics (2026-12-30 19:49 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 81 → complete history 81 → valid forecast 81 → fresh odds available 72 → stale odds only 0 → three plus bookmakers 32 → fully evaluated 32 → markets evaluated 272 → markets positive ev 15 → events positive ev 12 → events passing all rules 2 → final recommendations 1
  - market rejections: too few bookmakers (176), EV below threshold (85), odds outside range (9)
  - primary blocker per event: too few bookmakers price these markets (40), prices are in line with the sharp market (29), no bookmaker prices yet (9), qualified (2), value only at long odds outside the allowed range (1)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 172 → markets positive ev 14 → events positive ev 8 → events passing all rules 3 → final recommendations 0
  - market rejections: EV below threshold (109), too few bookmakers (54), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (11), qualified (3), too few bookmakers price these markets (2)

**NBA**: events discovered 54 → complete history 54 → valid forecast 54 → fresh odds available 6 → stale odds only 0 → three plus bookmakers 6 → fully evaluated 6 → markets evaluated 92 → markets positive ev 4 → events positive ev 2 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (56), too few bookmakers (34), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (48), prices are in line with the sharp market (4), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1)

**TENNIS**: events discovered 144 → complete history 0 → valid forecast 144 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (144)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 72, 'median_odds_age_h': 0.0, 'median_bookmakers': 20.0, 'share_3plus_books': 0.83}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '29', 'credits_spent': 5, 'fetched': ['basketball_nba', 'soccer_epl', 'soccer_portugal_primeira_liga'], 'matched': 22, 'unmatched': ['soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-30T19:48:25+00:00
- football-data:E0: last success 2026-12-30T19:48:25+00:00
- football-data:E1: last success 2026-12-30T19:48:25+00:00
- football-data:SP1: last success 2026-12-30T19:48:25+00:00
- football-data:D1: last success 2026-12-30T19:48:26+00:00
- football-data:I1: last success 2026-12-30T19:48:26+00:00
- football-data:F1: last success 2026-12-30T19:48:26+00:00
- football-data:N1: last success 2026-12-30T19:48:26+00:00
- football-data:P1: last success 2026-12-30T19:48:26+00:00
- football-data:B1: last success 2026-12-30T19:48:26+00:00
- football-data:SC0: last success 2026-12-30T19:48:26+00:00
- espn:international: last success 2026-12-30T19:49:31+00:00
- the-odds-api: last success 2026-12-30T19:49:43+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-30T19:49:31+00:00
- espn:nba: last success 2026-12-30T19:49:32+00:00
- espn:tennis: last success 2026-12-30T19:49:56+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-30T19:49:38+00:00
- espn:club-fixtures: last success 2026-12-30T19:48:54+00:00
