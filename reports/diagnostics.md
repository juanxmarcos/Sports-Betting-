# Sports Betting Doyen — diagnostics (2026-12-05 09:01 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 99 → complete history 96 → valid forecast 99 → fresh odds available 94 → stale odds only 0 → three plus bookmakers 73 → fully evaluated 71 → markets evaluated 518 → markets positive ev 59 → events positive ev 43 → events passing all rules 5 → final recommendations 5
  - market rejections: too few bookmakers (282), EV below threshold (189), odds outside range (24), insufficient team history (17), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (52), too few bookmakers price these markets (28), no bookmaker prices yet (5), value only at long odds outside the allowed range (5), qualified (5), not enough history on one side (3), extreme disagreement (review) (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 54 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (54)
  - primary blocker per event: too few bookmakers price these markets (14)

**NBA**: events discovered 24 → complete history 24 → valid forecast 24 → fresh odds available 9 → stale odds only 0 → three plus bookmakers 9 → fully evaluated 9 → markets evaluated 98 → markets positive ev 6 → events positive ev 4 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (62), too few bookmakers (32), odds outside range (4)
  - primary blocker per event: no bookmaker prices yet (15), prices are in line with the sharp market (7), value only at long odds outside the allowed range (2)

**TENNIS**: events discovered 6 → complete history 4 → valid forecast 6 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (6)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 147, 'median_odds_age_h': 0.0, 'median_bookmakers': 17, 'share_3plus_books': 0.62}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 9, 'median_odds_age_h': 0.0, 'median_bookmakers': 16, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '432', 'credits_spent': 7, 'fetched': ['basketball_nba', 'soccer_efl_champ', 'soccer_epl', 'soccer_spain_la_liga', 'soccer_italy_serie_a'], 'matched': 60, 'unmatched': ['soccer_efl_champ: Stoke City v Queens Park Rangers', 'soccer_efl_champ: Wolverhampton Wanderers v Southampton', 'soccer_efl_champ: Queens Park Rangers v Wolverhampton Wanderers'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-05T08:59:34+00:00
- football-data:E0: last success 2026-12-05T08:59:34+00:00
- football-data:E1: last success 2026-12-05T08:59:34+00:00
- football-data:SP1: last success 2026-12-05T08:59:35+00:00
- football-data:D1: last success 2026-12-05T08:59:35+00:00
- football-data:I1: last success 2026-12-05T08:59:35+00:00
- football-data:F1: last success 2026-12-05T08:59:35+00:00
- football-data:N1: last success 2026-12-05T08:59:35+00:00
- football-data:P1: last success 2026-12-05T08:59:35+00:00
- football-data:B1: last success 2026-12-05T08:59:35+00:00
- football-data:SC0: last success 2026-12-05T08:59:35+00:00
- espn:international: last success 2026-12-05T09:01:01+00:00
- the-odds-api: last success 2026-12-05T09:01:39+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-05T09:01:02+00:00
- espn:nba: last success 2026-12-05T09:01:03+00:00
- espn:tennis: last success 2026-12-05T09:01:56+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-05T09:01:30+00:00
- espn:club-fixtures: last success 2026-12-05T09:00:13+00:00
