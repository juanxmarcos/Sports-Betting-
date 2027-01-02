# Sports Betting Doyen — diagnostics (2027-01-02 07:43 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 76 → complete history 76 → valid forecast 76 → fresh odds available 71 → stale odds only 0 → three plus bookmakers 32 → fully evaluated 32 → markets evaluated 269 → markets positive ev 27 → events positive ev 25 → events passing all rules 3 → final recommendations 3
  - market rejections: too few bookmakers (173), EV below threshold (82), odds outside range (11)
  - primary blocker per event: too few bookmakers price these markets (39), prices are in line with the sharp market (26), no bookmaker prices yet (5), qualified (3), value only at long odds outside the allowed range (3)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 182 → markets positive ev 4 → events positive ev 3 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (123), too few bookmakers (54), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (3)

**NBA**: events discovered 58 → complete history 58 → valid forecast 58 → fresh odds available 10 → stale odds only 0 → three plus bookmakers 10 → fully evaluated 10 → markets evaluated 138 → markets positive ev 5 → events positive ev 4 → events passing all rules 1 → final recommendations 2
  - market rejections: EV below threshold (94), too few bookmakers (40), odds outside range (3)
  - primary blocker per event: no bookmaker prices yet (48), prices are in line with the sharp market (8), value only at long odds outside the allowed range (1), qualified (1)

**TENNIS**: events discovered 171 → complete history 39 → valid forecast 171 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (171)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 71, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 10, 'median_odds_age_h': 0.0, 'median_bookmakers': 23.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '477', 'credits_spent': 7, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_italy_serie_a'], 'matched': 45, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2027-01-02T07:41:53+00:00
- football-data:E0: last success 2027-01-02T07:41:54+00:00
- football-data:E1: last success 2027-01-02T07:41:54+00:00
- football-data:SP1: last success 2027-01-02T07:41:54+00:00
- football-data:D1: last success 2027-01-02T07:41:54+00:00
- football-data:I1: last success 2027-01-02T07:41:54+00:00
- football-data:F1: last success 2027-01-02T07:41:54+00:00
- football-data:N1: last success 2027-01-02T07:41:54+00:00
- football-data:P1: last success 2027-01-02T07:41:55+00:00
- football-data:B1: last success 2027-01-02T07:41:55+00:00
- football-data:SC0: last success 2027-01-02T07:41:55+00:00
- espn:international: last success 2027-01-02T07:42:58+00:00
- the-odds-api: last success 2027-01-02T07:43:10+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2027-01-02T07:42:58+00:00
- espn:nba: last success 2027-01-02T07:42:59+00:00
- espn:tennis: last success 2027-01-02T07:43:22+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2027-01-02T07:43:07+00:00
- espn:club-fixtures: last success 2027-01-02T07:42:22+00:00
