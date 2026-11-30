# Sports Betting Doyen — diagnostics (2026-11-30 15:42 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 102 → complete history 98 → valid forecast 102 → fresh odds available 100 → stale odds only 1 → three plus bookmakers 78 → fully evaluated 74 → markets evaluated 856 → markets positive ev 108 → events positive ev 62 → events passing all rules 14 → final recommendations 1
  - market rejections: too few bookmakers (411), EV below threshold (355), insufficient team history (38), odds outside range (36), extreme disagreement (review) (2)
  - primary blocker per event: prices are in line with the sharp market (50), too few bookmakers price these markets (25), qualified (14), value only at long odds outside the allowed range (5), not enough history on one side (4), extreme disagreement (review) (2), only stale prices available (1), no bookmaker prices yet (1)

**NFL**: events discovered 14 → complete history 14 → valid forecast 14 → fresh odds available 14 → stale odds only 0 → three plus bookmakers 13 → fully evaluated 13 → markets evaluated 130 → markets positive ev 7 → events positive ev 5 → events passing all rules 2 → final recommendations 1
  - market rejections: EV below threshold (96), too few bookmakers (30), odds outside range (2)
  - primary blocker per event: prices are in line with the sharp market (11), qualified (2), too few bookmakers price these markets (1)

**NBA**: events discovered 42 → complete history 42 → valid forecast 42 → fresh odds available 11 → stale odds only 0 → three plus bookmakers 11 → fully evaluated 11 → markets evaluated 128 → markets positive ev 5 → events positive ev 5 → events passing all rules 1 → final recommendations 3
  - market rejections: EV below threshold (89), too few bookmakers (36), odds outside range (2)
  - primary blocker per event: no bookmaker prices yet (31), prices are in line with the sharp market (9), value only at long odds outside the allowed range (1), qualified (1)

**TENNIS**: events discovered 59 → complete history 11 → valid forecast 59 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (59)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 101, 'median_odds_age_h': 0.0, 'median_bookmakers': 18, 'share_3plus_books': 0.86}
- nfl: {'events_with_odds': 14, 'median_odds_age_h': 0.0, 'median_bookmakers': 22.0, 'share_3plus_books': 0.93}
- nba: {'events_with_odds': 11, 'median_odds_age_h': 0.0, 'median_bookmakers': 22, 'share_3plus_books': 1.0}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '0', 'credits_spent': 10, 'fetched': ['soccer_portugal_primeira_liga', 'soccer_epl', 'soccer_spl', 'soccer_netherlands_eredivisie', 'soccer_germany_bundesliga'], 'matched': 56, 'unmatched': ['soccer_portugal_primeira_liga: Estoril v Vitória SC', 'soccer_portugal_primeira_liga: Famalicão v Académico de Viseu', 'soccer_germany_bundesliga: Bayer Leverkusen v Borussia Monchengladbach'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-11-30T15:40:40+00:00
- football-data:E0: last success 2026-11-30T15:40:40+00:00
- football-data:E1: last success 2026-11-30T15:40:40+00:00
- football-data:SP1: last success 2026-11-30T15:40:40+00:00
- football-data:D1: last success 2026-11-30T15:40:40+00:00
- football-data:I1: last success 2026-11-30T15:40:40+00:00
- football-data:F1: last success 2026-11-30T15:40:41+00:00
- football-data:N1: last success 2026-11-30T15:40:41+00:00
- football-data:P1: last success 2026-11-30T15:40:41+00:00
- football-data:B1: last success 2026-11-30T15:40:41+00:00
- football-data:SC0: last success 2026-11-30T15:40:41+00:00
- espn:international: last success 2026-11-30T15:41:58+00:00
- the-odds-api: last success 2026-11-30T15:42:15+00:00 · last error 2026-11-26T05:17:11+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-11-30T15:41:59+00:00
- espn:nba: last success 2026-11-30T15:42:00+00:00
- espn:tennis: last success 2026-11-30T15:42:32+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-11-30T15:42:06+00:00
- espn:club-fixtures: last success 2026-11-30T15:41:13+00:00
