# Sports Betting Doyen — diagnostics (2027-01-01 03:21 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 83 → complete history 83 → valid forecast 83 → fresh odds available 81 → stale odds only 0 → three plus bookmakers 81 → fully evaluated 81 → markets evaluated 495 → markets positive ev 67 → events positive ev 56 → events passing all rules 5 → final recommendations 0
  - market rejections: too few bookmakers (242), EV below threshold (218), odds outside range (30)
  - primary blocker per event: prices are in line with the sharp market (61), value only at long odds outside the allowed range (8), too few bookmakers price these markets (7), qualified (5), no bookmaker prices yet (2)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 164 → markets positive ev 9 → events positive ev 6 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (91), too few bookmakers (68), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (2)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 3 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 18 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (18)
  - primary blocker per event: no bookmaker prices yet (53), too few bookmakers price these markets (3)

**TENNIS**: events discovered 148 → complete history 24 → valid forecast 148 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (148)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 81, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 1.0}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 3, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '500', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2027-01-01T03:18:43+00:00
- football-data:E0: last success 2027-01-01T03:18:44+00:00
- football-data:E1: last success 2027-01-01T03:18:45+00:00
- football-data:SP1: last success 2027-01-01T03:18:46+00:00
- football-data:D1: last success 2027-01-01T03:18:47+00:00
- football-data:I1: last success 2027-01-01T03:18:49+00:00
- football-data:F1: last success 2027-01-01T03:18:50+00:00
- football-data:N1: last success 2027-01-01T03:18:51+00:00
- football-data:P1: last success 2027-01-01T03:18:52+00:00
- football-data:B1: last success 2027-01-01T03:18:53+00:00
- football-data:SC0: last success 2027-01-01T03:18:54+00:00
- espn:international: last success 2027-01-01T03:20:31+00:00
- the-odds-api: last success 2027-01-01T03:20:58+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2027-01-01T03:20:32+00:00
- espn:nba: last success 2027-01-01T03:20:34+00:00
- espn:tennis: last success 2027-01-01T03:21:11+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2027-01-01T03:20:52+00:00
- espn:club-fixtures: last success 2027-01-01T03:19:35+00:00
