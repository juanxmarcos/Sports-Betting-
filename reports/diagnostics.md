# Sports Betting Doyen — diagnostics (2026-12-28 14:03 UTC)

## Opportunity funnel (next 7 days)

**SOCCER**: events discovered 93 → complete history 93 → valid forecast 93 → fresh odds available 90 → stale odds only 0 → three plus bookmakers 86 → fully evaluated 86 → markets evaluated 336 → markets positive ev 57 → events positive ev 49 → events passing all rules 6 → final recommendations 1
  - market rejections: EV below threshold (215), too few bookmakers (78), odds outside range (37)
  - primary blocker per event: prices are in line with the sharp market (68), value only at long odds outside the allowed range (12), qualified (6), too few bookmakers price these markets (4), no bookmaker prices yet (3)

**NFL**: events discovered 16 → complete history 16 → valid forecast 16 → fresh odds available 16 → stale odds only 0 → three plus bookmakers 14 → fully evaluated 14 → markets evaluated 180 → markets positive ev 15 → events positive ev 8 → events passing all rules 1 → final recommendations 1
  - market rejections: EV below threshold (100), too few bookmakers (74), odds outside range (5)
  - primary blocker per event: prices are in line with the sharp market (11), too few bookmakers price these markets (3), qualified (1), value only at long odds outside the allowed range (1)

**NBA**: events discovered 52 → complete history 52 → valid forecast 52 → fresh odds available 4 → stale odds only 0 → three plus bookmakers 1 → fully evaluated 1 → markets evaluated 36 → markets positive ev 4 → events positive ev 1 → events passing all rules 1 → final recommendations 3
  - market rejections: too few bookmakers (26), EV below threshold (9)
  - primary blocker per event: no bookmaker prices yet (48), too few bookmakers price these markets (3), qualified (1)

**TENNIS**: events discovered 96 → complete history 0 → valid forecast 96 → fresh odds available 0 → stale odds only 0 → three plus bookmakers 0 → fully evaluated 0 → markets evaluated 0 → markets positive ev 0 → events positive ev 0 → events passing all rules 0 → final recommendations 0
  - primary blocker per event: no bookmaker prices yet (96)

## Odds freshness (events in next 48h)

- soccer: {'events_with_odds': 90, 'median_odds_age_h': 6.0, 'median_bookmakers': 18.0, 'share_3plus_books': 0.96}
- nfl: {'events_with_odds': 16, 'median_odds_age_h': 6.0, 'median_bookmakers': 12.0, 'share_3plus_books': 0.88}
- nba: {'events_with_odds': 4, 'median_odds_age_h': 6.0, 'median_bookmakers': 1.0, 'share_3plus_books': 0.25}
- tennis: {'events_with_odds': 0, 'median_odds_age_h': None, 'median_bookmakers': None, 'share_3plus_books': None}

## The Odds API

{'skipped': None, 'credits_remaining_after': '68', 'credits_spent': 5, 'fetched': ['soccer_portugal_primeira_liga', 'soccer_spl', 'soccer_italy_serie_a', 'soccer_spain_la_liga', 'soccer_france_ligue_one'], 'matched': 46, 'unmatched': ['soccer_portugal_primeira_liga: Casa Pia v Famalicão', 'soccer_portugal_primeira_liga: Vitória SC v Rio Ave FC', 'soccer_france_ligue_one: RC Lens v Paris Saint Germain'], 'skipped_no_matching_event': [], 'bookmakers_requested': None, 'bookmakers_ignored': None, 'cost_mismatch': None}

## Providers

- football-data:fixtures: last success 2026-12-28T08:00:50+00:00
- football-data:E0: last success 2026-12-28T08:00:50+00:00
- football-data:E1: last success 2026-12-28T08:00:50+00:00
- football-data:SP1: last success 2026-12-28T08:00:50+00:00
- football-data:D1: last success 2026-12-28T08:00:50+00:00
- football-data:I1: last success 2026-12-28T08:00:51+00:00
- football-data:F1: last success 2026-12-28T08:00:51+00:00
- football-data:N1: last success 2026-12-28T08:00:51+00:00
- football-data:P1: last success 2026-12-28T08:00:51+00:00
- football-data:B1: last success 2026-12-28T08:00:51+00:00
- football-data:SC0: last success 2026-12-28T08:00:51+00:00
- espn:international: last success 2026-12-28T08:01:49+00:00
- the-odds-api: last success 2026-12-28T08:01:59+00:00 · last error 2026-12-16T10:00:39+00:00 The Odds API quota/rate limit reached (HTTP 429)
- espn:nfl: last success 2026-12-28T08:01:50+00:00
- espn:nba: last success 2026-12-28T08:01:50+00:00
- espn:tennis: last success 2026-12-28T08:02:13+00:00
- espn:golf: last success 2026-11-12T20:55:40+00:00
- espn:context: last success 2026-12-28T08:01:55+00:00
- espn:club-fixtures: last success 2026-12-28T08:01:17+00:00
