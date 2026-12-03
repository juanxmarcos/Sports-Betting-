# Sports Betting Doyen — diagnostics (2026-12-03 21:55 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 98 → complete history 94 → valid forecast 98 → fresh odds available 84 → stale odds only 0 → three plus bookmakers 27 → fully evaluated 24 → markets evaluated 310 → markets positive ev 22 → events positive ev 19 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (218), EV below threshold (64), insufficient team history (20), odds outside range (8)
  - primary blocker per event: too few bookmakers price these markets (56), prices are in line with the sharp market (23), no bookmaker prices yet (14), not enough history on one side (4), value only at long odds outside the allowed range (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 234 → markets positive ev 16 → events positive ev 9 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (157), too few bookmakers (72), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (12), qualified (2)

**NBA**: events discovered 20 → complete history 20 → valid forecast 20 → fresh odds available 7 → stale odds only 2 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 84 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 3
  - market rejections: EV below threshold (58), too few bookmakers (24), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (11), prices are in line with the sharp market (7), only stale prices available (2)

**TENNIS**: events discovered 14 → complete history 5 → valid forecast 14 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (14)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 137, 'median_odds_age_h': 0.0, 'median_bookmakers': 15, 'share_3plus_books': 0.55}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 13, 'median_odds_age_h': 0.0, 'median_bookmakers': 17, 'share_3plus_books': 0.54}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '455', 'credits_spent': 8, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_netherlands_eredivisie', 'soccer_germany_bundesliga'], 'matched': 38, 'unmatched': ['soccer_germany_bundesliga: Bayer Leverkusen v Borussia Monchengladbach'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-03T21:52:59+00:00
- football-data:E0: last success 2026-12-03T21:53:01+00:00
- football-data:E1: last success 2026-12-03T21:53:03+00:00
- football-data:SP1: last success 2026-12-03T21:53:04+00:00
- football-data:D1: last success 2026-12-03T21:53:06+00:00
- football-data:I1: last success 2026-12-03T21:53:07+00:00
- football-data:F1: last success 2026-12-03T21:53:09+00:00
- football-data:N1: last success 2026-12-03T21:53:10+00:00
- football-data:P1: last success 2026-12-03T21:53:11+00:00
- football-data:B1: last success 2026-12-03T21:53:13+00:00
- football-data:SC0: last success 2026-12-03T21:53:14+00:00
- espn:international: last success 2026-12-03T21:54:45+00:00
- the-odds-api: last success 2026-12-03T21:55:21+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-03T21:54:45+00:00
- espn:nba: last success 2026-12-03T21:54:46+00:00
- espn:tennis: last success 2026-12-03T21:55:30+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-03T21:55:13+00:00
- espn:club-fixtures: last success 2026-12-03T21:53:53+00:00
