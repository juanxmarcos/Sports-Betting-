# Sports Betting Doyen — Daily Report, 2026-12-24

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Thu 24 Dec 09:03 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 132 |
| Events with fresh odds | 90 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 82 |
| Markets evaluated | 479 |
| Events passing all rules | 4 |
| Published today | **1** |
| Highest estimated EV | -4.2% |
| Blend weight on model (1X2/OU/AH) | 0.00/0.00/0.00 |




## Ranked selections

Ranking: by **pessimistic EV** (EV computed with the 10th-percentile model probability from
parameter uncertainty), so that thinly estimated edges rank below robust ones.


### 1. Philadelphia Eagles +7.5 — Philadelphia Eagles v Houston Texans

| Field | Value |
|---|---|
| Sport / competition | NFL — NFL |
| Kick-off | Thu 24 Dec 20:15 EST |
| Market / selection | SPREAD — **Philadelphia Eagles +7.5** |
| Best price | **1.81** @ consensus |
| Model probability (raw) | 52.9% |
| Market no-vig probability | 52.9% (bookmakers' consensus (margin removed)) |
| Final probability (blend) | 52.9% |
| Fair odds | 1.89 |
| Expected value | **-4.2%** (pessimistic -4.2%) |
| Stake (paper) | 1.0 unit |
| Bookmakers quoting | 1 |
| Odds snapshot | Thu 24 Dec 02:23 EST |

**Statistical evidence.** No further model detail is stored for this pick.

**Why it may be value.** The best available price (1.81) exceeds the estimated fair
price (1.89). The
model rates this outcome 0.0 pp above the de-vigged consensus.

**Context / research flags.** 
- [verified_fact · lineup · against] Per the Eagles' official Dec. 23, 2026 injury report, QB Joe Milton (ankle) is out and Tanner McKee was announced as the Eagles' starting QB for the Dec. 24 game vs Houston (Cole Payton is the backup). ([source](https://www.philadelphiaeagles.com/news/texans-vs-eagles-injury-report-2026-week-16-christmas-eve), 2026-12-24T14:03:42+00:00)
- [verified_fact · injury · against] Per the Eagles' official Dec. 23, 2026 injury report, RB Saquon Barkley (neck), CB Riq Woolen (quad) and DT Byron Young (pectoral) are out for the Dec. 24 game vs Houston, and DT Jalen Carter (neck, did not practice) is questionable. ([source](https://www.philadelphiaeagles.com/news/texans-vs-eagles-injury-report-2026-week-16-christmas-eve), 2026-12-24T14:03:43+00:00)
- [verified_fact · injury · supports] Houston's practice reports through Tue. Dec. 22, 2026 show LB Henry To'oTo'o, G Ed Ingram and DT Tommy Togiai did not practice ahead of the Dec. 24 game at Philadelphia; QB C.J. Stroud and most key defenders (Anderson, Hunter, Stingley) practiced fully Tuesday. ([source](https://www.philadelphiaeagles.com/news/texans-vs-eagles-injury-report-2026-week-16-christmas-eve), 2026-12-24T14:03:43+00:00)


**Reasons this could be wrong.**
- Typical odds (issue #112): the price is the median across sportsbooks and includes their margin, so the estimated value is usually slightly negative; picks are chosen by likelihood, and your sportsbook's price may differ slightly.

Sources: 




## Closest candidates (transparency)

| Match | Market | Odds | Final p | EV | Pess. EV | Status |
|---|---|---|---|---|---|---|


## International fixtures — model monitoring (not recommendations)

1 national-team matches analysed in the next 48h (model `dc-intl-0.1`,
trained on 50097 internationals; 0 with multi-bookmaker odds).
The model's gaps against bookmakers are **monitoring signals, not selections**: no free historical international
odds exist to validate the model against the market, so it has weight 0. Real (paper) international selections
appear in *Ranked selections* only when The Odds API supplies 3+ bookmakers and a price beats the sharp
de-vigged consensus under the standard rules.

| Kick-off | Competition | Match | Model H/D/A | Book H/D/A (no-vig) | Largest model–book gap |
|---|---|---|---|---|---|
| Sun 27 Dec 10:00 EST | International Friendly | Saudi Arabia v Qatar | 56/27/17 | — |  |

⚠ bias = the model is backing an underdog against a heavy bookmaker favourite (>70%). Out of sample the model
is underconfident on heavy favourites, so these gaps are most likely model error, not value.




## Track record (paper, fixed 1-unit stakes)

Settled 204 · W 92 / L 110 / P 2 ·
profit -25.79u · yield -12.6%
(95% CI -26.0% to +1.0%) ·
avg CLV -2.0% · max drawdown 30.43u.
*Only 204 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*