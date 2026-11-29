# Sports Betting Doyen — diagnostics (2026-11-29 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 101 → complete history 93 → valid forecast 101 → fresh odds available 84 → stale odds only 0 → three plus bookmakers 59 → fully evaluated 54 → markets evaluated 474 → markets positive ev 65 → events positive ev 42 → events passing all rules 15 → final recommendations 9
  - market rejections: too few bookmakers (207), EV below threshold (190), insufficient team history (36), odds outside range (24), extreme disagreement (review) (2)
  - primary blocker per event: prices are in line with the sharp market (32), too few bookmakers price these markets (25), no bookmaker prices yet (17), qualified (15), not enough history on one side (6), value only at long odds outside the allowed range (4), extreme disagreement (review) (2)

**NFL**: events discovered 12 → complete history 12 → valid forecast 12 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 132 → markets positive ev 7 → events positive ev 5 → events passing all rules 1 → final recommendations 2
  - market rejections: EV below threshold (72), too few bookmakers (56), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (8), too few bookmakers price these markets (2), value only at long odds outside the allowed range (1), qualified (1)

**NBA**: events discovered 45 → complete history 45 → valid forecast 45 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 2 → fully evaluated 2 → markets evaluated 78 → markets positive ev 1 → events positive ev 1 → events passing all rules 0 → final recommendations 0
  - market rejections: too few bookmakers (70), EV below threshold (8)
  - primary blocker per event: no bookmaker prices yet (31), too few bookmakers price these markets (12), prices are in line with the sharp market (2)

**TENNIS**: events discovered 59 → complete history 10 → valid forecast 59 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (59)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 88, 'median_odds_age_h': 10.7, 'median_bookmakers': 17.0, 'share_3plus_books': 0.78}
- nfl: {'events_with_odds': 12, 'median_odds_age_h': 10.7, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 14, 'median_odds_age_h': 10.7, 'median_bookmakers': 1.0, 'share_3plus_books': 0.14}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '70', 'credits_spent': 10, 'fetched': ['soccer_netherlands_eredivisie', 'soccer_italy_serie_a', 'soccer_efl_champ', 'soccer_epl', 'soccer_belgium_first_div'], 'matched': 50, 'unmatched': ['soccer_efl_champ: Stoke City v Queens Park Rangers', 'soccer_efl_champ: Wolverhampton Wanderers v Southampton'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-29T03:20:14+00:00
- football-data:E0: last success 2026-11-29T03:20:16+00:00
- football-data:E1: last success 2026-11-29T03:20:17+00:00
- football-data:SP1: last success 2026-11-29T03:20:19+00:00
- football-data:D1: last success 2026-11-29T03:20:20+00:00
- football-data:I1: last success 2026-11-29T03:20:21+00:00
- football-data:F1: last success 2026-11-29T03:20:22+00:00
- football-data:N1: last success 2026-11-29T03:20:24+00:00
- football-data:P1: last success 2026-11-29T03:20:25+00:00
- football-data:B1: last success 2026-11-29T03:20:26+00:00
- football-data:SC0: last success 2026-11-29T03:20:27+00:00
- espn:international: last success 2026-11-29T03:21:33+00:00
- the-odds-api: last success 2026-11-29T03:21:47+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-29T03:21:33+00:00
- espn:nba: last success 2026-11-29T03:21:34+00:00
- espn:tennis: last success 2026-11-29T03:21:59+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-29T03:21:40+00:00
- espn:club-fixtures: last success 2026-11-29T03:20:56+00:00
