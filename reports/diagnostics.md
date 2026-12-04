# Sports Betting Doyen — diagnostics (2026-12-04 19:02 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 98 → complete history 94 → valid forecast 98 → fresh odds available 95 → stale odds only 0 → three plus bookmakers 94 → fully evaluated 90 → markets evaluated 647 → markets positive ev 69 → events positive ev 52 → events passing all rules 11 → final recommendations 2
  - market rejections: too few bookmakers (329), EV below threshold (240), odds outside range (37), insufficient team history (28), extreme disagreement (review) (1)
  - primary blocker per event: prices are in line with the sharp market (54), too few bookmakers price these markets (20), qualified (11), value only at long odds outside the allowed range (5), not enough history on one side (4), no bookmaker prices yet (3), extreme disagreement (review) (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 158 → markets positive ev 6 → events positive ev 5 → events passing all rules 2 → final recommendations 0
  - market rejections: EV below threshold (81), too few bookmakers (72), odds outside range (3)
  - primary blocker per event: prices are in line with the sharp market (10), qualified (2), too few bookmakers price these markets (2)

**NBA**: events discovered 26 → complete history 26 → valid forecast 26 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 4 → fully evaluated 4 → markets evaluated 46 → markets positive ev 2 → events positive ev 1 → events passing all rules 0 → final recommendations 2
  - market rejections: EV below threshold (30), too few bookmakers (16)
  - primary blocker per event: no bookmaker prices yet (22), prices are in line with the sharp market (3), too few bookmakers price these markets (1)

**TENNIS**: events discovered 7 → complete history 4 → valid forecast 7 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (7)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 148, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.64}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 6, 'median_odds_age_h': 0.0, 'median_bookmakers': 19.0, 'share_3plus_books': 0.67}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '440', 'credits_spent': 8, 'fetched': ['basketball_nba', 'soccer_germany_bundesliga', 'soccer_italy_serie_a', 'soccer_efl_champ', 'soccer_spain_la_liga', 'soccer_portugal_primeira_liga'], 'matched': 61, 'unmatched': ['soccer_germany_bundesliga: Bayer Leverkusen v Borussia Monchengladbach', 'soccer_efl_champ: Stoke City v Queens Park Rangers', 'soccer_efl_champ: Wolverhampton Wanderers v Southampton', 'soccer_efl_champ: Queens Park Rangers v Wolverhampton Wanderers', 'soccer_portugal_primeira_liga: Estoril v Vitória SC'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-04T19:00:23+00:00
- football-data:E0: last success 2026-12-04T19:00:25+00:00
- football-data:E1: last success 2026-12-04T19:00:27+00:00
- football-data:SP1: last success 2026-12-04T19:00:28+00:00
- football-data:D1: last success 2026-12-04T19:00:30+00:00
- football-data:I1: last success 2026-12-04T19:00:31+00:00
- football-data:F1: last success 2026-12-04T19:00:33+00:00
- football-data:N1: last success 2026-12-04T19:00:34+00:00
- football-data:P1: last success 2026-12-04T19:00:36+00:00
- football-data:B1: last success 2026-12-04T19:00:37+00:00
- football-data:SC0: last success 2026-12-04T19:00:39+00:00
- espn:international: last success 2026-12-04T19:01:47+00:00
- the-odds-api: last success 2026-12-04T19:02:12+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-04T19:01:48+00:00
- espn:nba: last success 2026-12-04T19:01:49+00:00
- espn:tennis: last success 2026-12-04T19:02:22+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-04T19:02:06+00:00
- espn:club-fixtures: last success 2026-12-04T19:01:09+00:00
