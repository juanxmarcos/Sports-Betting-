# Sports Betting Doyen — diagnostics (2026-12-02 08:18 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 109 → complete history 105 → valid forecast 109 → fresh odds available 100 → stale odds only 0 → three plus bookmakers 78 → fully evaluated 75 → markets evaluated 472 → markets positive ev 74 → events positive ev 57 → events passing all rules 7 → final recommendations 4
  - market rejections: EV below threshold (217), too few bookmakers (197), odds outside range (33), insufficient team history (18)
  - primary blocker per event: prices are in line with the sharp market (60), too few bookmakers price these markets (21), no bookmaker prices yet (9), value only at long odds outside the allowed range (8), qualified (7), not enough history on one side (4)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 180 → markets positive ev 12 → events positive ev 8 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (113), too few bookmakers (64), odds outside range (1)
  - primary blocker per event: prices are in line with the sharp market (12), qualified (1), too few bookmakers price these markets (1)

**NBA**: events discovered 31 → complete history 31 → valid forecast 31 → fresh odds available 17 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 222 → markets positive ev 9 → events positive ev 6 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (136), too few bookmakers (78), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (14), prices are in line with the sharp market (12), qualified (2), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 32 → complete history 11 → valid forecast 32 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (32)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 109, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.85}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 21, 'median_odds_age_h': 0.0, 'median_bookmakers': 21, 'share_3plus_books': 0.71}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '478', 'credits_spent': 7, 'fetched': ['basketball_nba', 'soccer_spain_la_liga', 'soccer_epl', 'soccer_spl', 'soccer_netherlands_eredivisie'], 'matched': 67, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-02T08:16:45+00:00
- football-data:E0: last success 2026-12-02T08:16:46+00:00
- football-data:E1: last success 2026-12-02T08:16:47+00:00
- football-data:SP1: last success 2026-12-02T08:16:48+00:00
- football-data:D1: last success 2026-12-02T08:16:49+00:00
- football-data:I1: last success 2026-12-02T08:16:50+00:00
- football-data:F1: last success 2026-12-02T08:16:51+00:00
- football-data:N1: last success 2026-12-02T08:16:52+00:00
- football-data:P1: last success 2026-12-02T08:16:53+00:00
- football-data:B1: last success 2026-12-02T08:16:54+00:00
- football-data:SC0: last success 2026-12-02T08:16:55+00:00
- espn:international: last success 2026-12-02T08:17:55+00:00
- the-odds-api: last success 2026-12-02T08:18:06+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-02T08:17:55+00:00
- espn:nba: last success 2026-12-02T08:17:56+00:00
- espn:tennis: last success 2026-12-02T08:18:22+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-02T08:18:02+00:00
- espn:club-fixtures: last success 2026-12-02T08:17:22+00:00
