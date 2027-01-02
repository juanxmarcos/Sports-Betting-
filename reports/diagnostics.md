# Sports Betting Doyen — diagnostics (2027-01-02 02:59 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 76 → complete history 76 → valid forecast 76 → fresh odds available 71 → stale odds only 0 → three plus bookmakers 38 → fully evaluated 38 → markets evaluated 233 → markets positive ev 29 → events positive ev 28 → events passing all rules 2 → final recommendations 0
  - market rejections: too few bookmakers (119), EV below threshold (95), odds outside range (17)
  - primary blocker per event: too few bookmakers price these markets (33), prices are in line with the sharp market (32), no bookmaker prices yet (5), value only at long odds outside the allowed range (4), qualified (2)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 160 → markets positive ev 6 → events positive ev 5 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (101), too few bookmakers (54), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (13), value only at long odds outside the allowed range (2)

**NBA**: events discovered 56 → complete history 56 → valid forecast 56 → fresh odds available 7 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 42 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (42)
  - primary blocker per event: no bookmaker prices yet (49), too few bookmakers price these markets (7)

**TENNIS**: events discovered 174 → complete history 41 → valid forecast 174 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (174)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 71, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 7, 'median_odds_age_h': 0.0, 'median_bookmakers': 1, 'share_3plus_books': 0.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '484', 'credits_spent': 1, 'fetched': ['soccer_italy_serie_a'], 'matched': 20, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2027-01-02T02:57:41+00:00
- football-data:E0: last success 2027-01-02T02:57:42+00:00
- football-data:E1: last success 2027-01-02T02:57:44+00:00
- football-data:SP1: last success 2027-01-02T02:57:45+00:00
- football-data:D1: last success 2027-01-02T02:57:46+00:00
- football-data:I1: last success 2027-01-02T02:57:47+00:00
- football-data:F1: last success 2027-01-02T02:57:48+00:00
- football-data:N1: last success 2027-01-02T02:57:49+00:00
- football-data:P1: last success 2027-01-02T02:57:50+00:00
- football-data:B1: last success 2027-01-02T02:57:51+00:00
- football-data:SC0: last success 2027-01-02T02:57:52+00:00
- espn:international: last success 2027-01-02T02:58:58+00:00
- the-odds-api: last success 2027-01-02T02:59:11+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2027-01-02T02:58:59+00:00
- espn:nba: last success 2027-01-02T02:59:00+00:00
- espn:tennis: last success 2027-01-02T02:59:23+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2027-01-02T02:59:08+00:00
- espn:club-fixtures: last success 2027-01-02T02:58:22+00:00
