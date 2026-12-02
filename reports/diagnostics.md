# Sports Betting Doyen — diagnostics (2026-12-02 17:55 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 109 → complete history 105 → valid forecast 109 → fresh odds available 100 → stale odds only 0 → three plus bookmakers 36 → fully evaluated 36 → markets evaluated 368 → markets positive ev 33 → events positive ev 27 → events passing all rules 3 → final recommendations 4
  - market rejections: too few bookmakers (244), EV below threshold (90), insufficient team history (16), odds outside range (15)
  - primary blocker per event: too few bookmakers price these markets (60), prices are in line with the sharp market (28), no bookmaker prices yet (9), value only at long odds outside the allowed range (5), not enough history on one side (4), qualified (3)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 34 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (34)
  - primary blocker per event: too few bookmakers price these markets (14)

**NBA**: events discovered 31 → complete history 31 → valid forecast 31 → fresh odds available 17 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 118 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 1
  - market rejections: too few bookmakers (98), EV below threshold (20)
  - primary blocker per event: no bookmaker prices yet (14), too few bookmakers price these markets (13), prices are in line with the sharp market (4)

**TENNIS**: events discovered 25 → complete history 6 → valid forecast 25 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (25)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 111, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.84}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 21, 'median_odds_age_h': 0.0, 'median_bookmakers': 21, 'share_3plus_books': 0.71}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '478', 'credits_spent': 0, 'fetched': [], 'matched': 0, 'unmatched': [], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-02T17:53:16+00:00
- football-data:E0: last success 2026-12-02T17:53:18+00:00
- football-data:E1: last success 2026-12-02T17:53:20+00:00
- football-data:SP1: last success 2026-12-02T17:53:21+00:00
- football-data:D1: last success 2026-12-02T17:53:23+00:00
- football-data:I1: last success 2026-12-02T17:53:24+00:00
- football-data:F1: last success 2026-12-02T17:53:25+00:00
- football-data:N1: last success 2026-12-02T17:53:27+00:00
- football-data:P1: last success 2026-12-02T17:53:28+00:00
- football-data:B1: last success 2026-12-02T17:53:30+00:00
- football-data:SC0: last success 2026-12-02T17:53:31+00:00
- espn:international: last success 2026-12-02T17:54:38+00:00
- the-odds-api: last success 2026-12-02T17:54:54+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-02T17:54:39+00:00
- espn:nba: last success 2026-12-02T17:54:39+00:00
- espn:tennis: last success 2026-12-02T17:55:09+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-02T17:54:48+00:00
- espn:club-fixtures: last success 2026-12-02T17:53:59+00:00
