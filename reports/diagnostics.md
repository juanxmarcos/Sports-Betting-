# Sports Betting Doyen — diagnostics (2026-11-28 18:33 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 111 → complete history 102 → valid forecast 111 → fresh odds available 81 → stale odds only 1 → three plus bookmakers 48 → fully evaluated 44 → markets evaluated 399 → markets positive ev 44 → events positive ev 29 → events passing all rules 10 → final recommendations 16
  - market rejections: too few bookmakers (213), EV below threshold (124), insufficient team history (38), odds outside range (13)
  - primary blocker per event: too few bookmakers price these markets (34), prices are in line with the sharp market (29), no bookmaker prices yet (29), qualified (10), not enough history on one side (6), value only at long odds outside the allowed range (2), only stale prices available (1)

**NFL**: events discovered 12 → complete history 12 → valid forecast 12 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 50 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 2
  - market rejections: too few bookmakers (38), EV below threshold (12)
  - primary blocker per event: too few bookmakers price these markets (10), prices are in line with the sharp market (2)

**NBA**: events discovered 48 → complete history 48 → valid forecast 48 → fresh odds available 7 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 26 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (26)
  - primary blocker per event: no bookmaker prices yet (41), too few bookmakers price these markets (7)

**TENNIS**: events discovered 59 → complete history 0 → valid forecast 59 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (59)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 82, 'median_odds_age_h': 0.0, 'median_bookmakers': 26.5, 'share_3plus_books': 0.85}
- nfl: {'events_with_odds': 12, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 7, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.71}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '96', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-28T18:31:07+00:00
- football-data:E0: last success 2026-11-28T18:31:08+00:00
- football-data:E1: last success 2026-11-28T18:31:09+00:00
- football-data:SP1: last success 2026-11-28T18:31:11+00:00
- football-data:D1: last success 2026-11-28T18:31:12+00:00
- football-data:I1: last success 2026-11-28T18:31:13+00:00
- football-data:F1: last success 2026-11-28T18:31:14+00:00
- football-data:N1: last success 2026-11-28T18:31:15+00:00
- football-data:P1: last success 2026-11-28T18:31:17+00:00
- football-data:B1: last success 2026-11-28T18:31:18+00:00
- football-data:SC0: last success 2026-11-28T18:31:19+00:00
- espn:international: last success 2026-11-28T18:32:55+00:00
- the-odds-api: last success 2026-11-28T18:33:24+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-28T18:32:57+00:00
- espn:nba: last success 2026-11-28T18:32:58+00:00
- espn:tennis: last success 2026-11-28T18:33:40+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-28T18:33:14+00:00
- espn:club-fixtures: last success 2026-11-28T18:32:01+00:00
