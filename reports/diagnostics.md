# Sports Betting Doyen — diagnostics (2026-12-06 03:35 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 95 → complete history 90 → valid forecast 95 → fresh odds available 74 → stale odds only 1 → three plus bookmakers 30 → fully evaluated 30 → markets evaluated 282 → markets positive ev 30 → events positive ev 22 → events passing all rules 6 → final recommendations 0
  - market rejections: too few bookmakers (180), EV below threshold (74), insufficient team history (12), odds outside range (9)
  - primary blocker per event: too few bookmakers price these markets (40), prices are in line with the sharp market (21), no bookmaker prices yet (20), qualified (6), not enough history on one side (4), value only at long odds outside the allowed range (3), only stale prices available (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 172 → markets positive ev 5 → events positive ev 4 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (108), too few bookmakers (60), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (1), qualified (1)

**NBA**: events discovered 31 → complete history 31 → valid forecast 31 → fresh odds available 7 → stale odds only 0 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 86 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (44), too few bookmakers (38), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (24), prices are in line with the sharp market (5), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 2 → complete history 2 → valid forecast 2 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (2)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 128, 'median_odds_age_h': 0.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.39}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 7, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '423', 'credits_spent': 1, 'fetched': ['soccer_netherlands_eredivisie'], 'matched': 7, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-06T03:32:55+00:00
- football-data:E0: last success 2026-12-06T03:32:56+00:00
- football-data:E1: last success 2026-12-06T03:32:58+00:00
- football-data:SP1: last success 2026-12-06T03:32:59+00:00
- football-data:D1: last success 2026-12-06T03:33:00+00:00
- football-data:I1: last success 2026-12-06T03:33:02+00:00
- football-data:F1: last success 2026-12-06T03:33:03+00:00
- football-data:N1: last success 2026-12-06T03:33:04+00:00
- football-data:P1: last success 2026-12-06T03:33:05+00:00
- football-data:B1: last success 2026-12-06T03:33:06+00:00
- football-data:SC0: last success 2026-12-06T03:33:08+00:00
- espn:international: last success 2026-12-06T03:34:50+00:00
- the-odds-api: last success 2026-12-06T03:35:17+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-06T03:34:51+00:00
- espn:nba: last success 2026-12-06T03:34:53+00:00
- espn:tennis: last success 2026-12-06T03:35:33+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-06T03:35:08+00:00
- espn:club-fixtures: last success 2026-12-06T03:33:54+00:00
