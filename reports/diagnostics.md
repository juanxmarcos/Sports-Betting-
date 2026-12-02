# Sports Betting Doyen — diagnostics (2026-12-02 22:43 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 98 → complete history 94 → valid forecast 98 → fresh odds available 85 → stale odds only 0 → three plus bookmakers 36 → fully evaluated 36 → markets evaluated 319 → markets positive ev 34 → events positive ev 26 → events passing all rules 6 → final recommendations 0
  - market rejections: too few bookmakers (193), EV below threshold (87), insufficient team history (18), odds outside range (15)
  - primary blocker per event: too few bookmakers price these markets (45), prices are in line with the sharp market (25), no bookmaker prices yet (13), qualified (6), value only at long odds outside the allowed range (5), not enough history on one side (4)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 180 → markets positive ev 7 → events positive ev 4 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (116), too few bookmakers (60), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (11), value only at long odds outside the allowed range (1), too few bookmakers price these markets (1), qualified (1)

**NBA**: events discovered 31 → complete history 31 → valid forecast 31 → fresh odds available 17 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 214 → markets positive ev 14 → events positive ev 10 → events passing all rules 1 → final recommendations 1
  - market rejections: EV below threshold (116), too few bookmakers (92), odds outside range (5)
  - primary blocker per event: no bookmaker prices yet (14), prices are in line with the sharp market (11), too few bookmakers price these markets (3), value only at long odds outside the allowed range (2), qualified (1)

**TENNIS**: events discovered 23 → complete history 6 → valid forecast 23 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (23)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 103, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.75}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 21, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 0.71}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '470', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_epl', 'soccer_netherlands_eredivisie'], 'matched': 49, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-02T22:41:38+00:00
- football-data:E0: last success 2026-12-02T22:41:39+00:00
- football-data:E1: last success 2026-12-02T22:41:39+00:00
- football-data:SP1: last success 2026-12-02T22:41:39+00:00
- football-data:D1: last success 2026-12-02T22:41:39+00:00
- football-data:I1: last success 2026-12-02T22:41:39+00:00
- football-data:F1: last success 2026-12-02T22:41:39+00:00
- football-data:N1: last success 2026-12-02T22:41:39+00:00
- football-data:P1: last success 2026-12-02T22:41:39+00:00
- football-data:B1: last success 2026-12-02T22:41:40+00:00
- football-data:SC0: last success 2026-12-02T22:41:40+00:00
- espn:international: last success 2026-12-02T22:42:39+00:00
- the-odds-api: last success 2026-12-02T22:42:57+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-02T22:42:40+00:00
- espn:nba: last success 2026-12-02T22:42:40+00:00
- espn:tennis: last success 2026-12-02T22:43:13+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-02T22:42:52+00:00
- espn:club-fixtures: last success 2026-12-02T22:42:06+00:00
