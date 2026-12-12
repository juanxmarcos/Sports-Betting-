# Sports Betting Doyen — diagnostics (2026-12-12 06:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 90 → complete history 90 → valid forecast 90 → fresh odds available 89 → stale odds only 0 → three plus bookmakers 86 → fully evaluated 86 → markets evaluated 575 → markets positive ev 71 → events positive ev 55 → events passing all rules 9 → final recommendations 4
  - market rejections: too few bookmakers (299), EV below threshold (231), odds outside range (35), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (65), qualified (9), value only at long odds outside the allowed range (8), too few bookmakers price these markets (6), extreme disagreement (review) (1), no bookmaker prices yet (1)

**NFL**: events discovered 15 → complete history 15 → valid forecast 15 → fresh odds available 15 → stale odds only 0 → three plus bookmakers 15 → fully evaluated 15 → markets evaluated 156 → markets positive ev 8 → events positive ev 8 → events passing all rules 0 → final recommendations 0
  - market rejections: EV below threshold (84), too few bookmakers (66), odds outside range (6)
  - primary blocker per event: prices are in line with the sharp market (12), value only at long odds outside the allowed range (3)

**NBA**: events discovered 55 → complete history 55 → valid forecast 55 → fresh odds available 8 → stale odds only 0 → three plus bookmakers 8 → fully evaluated 8 → markets evaluated 140 → markets positive ev 3 → events positive ev 2 → events passing all rules 0 → final recommendations 1
  - market rejections: EV below threshold (76), too few bookmakers (64)
  - primary blocker per event: no bookmaker prices yet (47), prices are in line with the sharp market (7), too few bookmakers price these markets (1)

**TENNIS**: events discovered 30 → complete history 1 → valid forecast 30 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (30)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 89, 'median_odds_age_h': 0.0, 'median_bookmakers': 27, 'share_3plus_books': 1.0}
- nfl: {'events_with_odds': 15, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- nba: {'events_with_odds': 8, 'median_odds_age_h': 0.0, 'median_bookmakers': 21.0, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '321', 'credits_spent': 7, 'fetched': ['soccer_germany_bundesliga', 'soccer_belgium_first_div', 'soccer_epl', 'soccer_spl', 'soccer_netherlands_eredivisie', 'soccer_portugal_primeira_liga', 'soccer_france_ligue_one'], 'matched': 54, 'unmatched': ['soccer_germany_bundesliga: Borussia Monchengladbach v Eintracht Frankfurt', 'soccer_portugal_primeira_liga: Vitória SC v Alverca', 'soccer_france_ligue_one: Paris Saint Germain v Paris FC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-12T06:01:08+00:00
- football-data:E0: last success 2026-12-12T06:01:08+00:00
- football-data:E1: last success 2026-12-12T06:01:08+00:00
- football-data:SP1: last success 2026-12-12T06:01:08+00:00
- football-data:D1: last success 2026-12-12T06:01:08+00:00
- football-data:I1: last success 2026-12-12T06:01:08+00:00
- football-data:F1: last success 2026-12-12T06:01:08+00:00
- football-data:N1: last success 2026-12-12T06:01:08+00:00
- football-data:P1: last success 2026-12-12T06:01:08+00:00
- football-data:B1: last success 2026-12-12T06:01:09+00:00
- football-data:SC0: last success 2026-12-12T06:01:09+00:00
- espn:international: last success 2026-12-12T06:02:26+00:00
- the-odds-api: last success 2026-12-12T06:02:50+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-12T06:02:27+00:00
- espn:nba: last success 2026-12-12T06:02:28+00:00
- espn:tennis: last success 2026-12-12T06:03:01+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-12T06:02:44+00:00
- espn:club-fixtures: last success 2026-12-12T06:01:41+00:00
