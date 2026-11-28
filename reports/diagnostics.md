# Sports Betting Doyen — diagnostics (2026-11-28 20:28 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 111 → complete history 103 → valid forecast 111 → fresh odds available 95 → stale odds only 0 → three plus bookmakers 75 → fully evaluated 70 → markets evaluated 555 → markets positive ev 73 → events positive ev 49 → events passing all rules 15 → final recommendations 14
  - market rejections: EV below threshold (242), too few bookmakers (228), insufficient team history (40), odds outside range (28), extreme disagreement (review) (2)
  - primary blocker per event: prices are in line with the sharp market (45), too few bookmakers price these markets (21), no bookmaker prices yet (16), qualified (15), not enough history on one side (6), value only at long odds outside the allowed range (6), extreme disagreement (review) (2)

**NFL**: events discovered 12 → complete history 12 → valid forecast 12 → fresh odds available 12 → stale odds only 0 → three plus bookmakers 12 → fully evaluated 12 → markets evaluated 126 → markets positive ev 5 → events positive ev 4 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (73), too few bookmakers (50), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (8), too few bookmakers price these markets (3), value only at long odds outside the allowed range (1)

**NBA**: events discovered 48 → complete history 48 → valid forecast 48 → fresh odds available 7 → stale odds only 0 → three plus bookmakers 7 → fully evaluated 7 → markets evaluated 92 → markets positive ev 5 → events positive ev 3 → events passing all rules 1 → final recommendations 0
  - market rejections: EV below threshold (52), too few bookmakers (36), odds outside range (3)
  - primary blocker per event: no bookmaker prices yet (41), prices are in line with the sharp market (4), qualified (1), too few bookmakers price these markets (1), value only at long odds outside the allowed range (1)

**TENNIS**: events discovered 59 → complete history 10 → valid forecast 59 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (59)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 95, 'median_odds_age_h': 0.0, 'median_bookmakers': 19, 'share_3plus_books': 0.84}
- nfl: {'events_with_odds': 12, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 7, 'median_odds_age_h': 0.0, 'median_bookmakers': 23, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '80', 'credits_spent': 16, 'fetched': ['basketball_nba', 'americanfootball_nfl', 'soccer_portugal_primeira_liga', 'soccer_netherlands_eredivisie', 'soccer_italy_serie_a', 'soccer_efl_champ', 'soccer_epl'], 'matched': 72, 'unmatched': ['soccer_portugal_primeira_liga: Vitória SC v CF Estrela', 'soccer_efl_champ: Stoke City v Queens Park Rangers', 'soccer_efl_champ: Wolverhampton Wanderers v Southampton'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-28T20:26:19+00:00
- football-data:E0: last success 2026-11-28T20:26:19+00:00
- football-data:E1: last success 2026-11-28T20:26:20+00:00
- football-data:SP1: last success 2026-11-28T20:26:20+00:00
- football-data:D1: last success 2026-11-28T20:26:20+00:00
- football-data:I1: last success 2026-11-28T20:26:20+00:00
- football-data:F1: last success 2026-11-28T20:26:20+00:00
- football-data:N1: last success 2026-11-28T20:26:20+00:00
- football-data:P1: last success 2026-11-28T20:26:20+00:00
- football-data:B1: last success 2026-11-28T20:26:20+00:00
- football-data:SC0: last success 2026-11-28T20:26:20+00:00
- espn:international: last success 2026-11-28T20:27:43+00:00
- the-odds-api: last success 2026-11-28T20:28:03+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-28T20:27:44+00:00
- espn:nba: last success 2026-11-28T20:27:45+00:00
- espn:tennis: last success 2026-11-28T20:28:14+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-28T20:27:55+00:00
- espn:club-fixtures: last success 2026-11-28T20:26:57+00:00
