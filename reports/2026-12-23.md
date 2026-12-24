# Sports Betting Doyen — Daily Report, 2026-12-23

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Wed 23 Dec 21:56 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 134 |
| Events with fresh odds | 93 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 82 |
| Markets evaluated | 471 |
| Events passing all rules | 3 |
| Published today | **0** |
| Highest estimated EV | — |
| Blend weight on model (1X2/OU/AH) | 0.00/0.00/0.00 |




## No qualifying opportunities today

Nothing passed the selection rules (minimum EV 3%, positive EV at
the pessimistic 10th-percentile probability, at least 3 bookmakers, odds
1.3–6.0, at least 12 matches per team, fresh odds).
No pick is better than a weak pick.


## Closest candidates (transparency)

| Match | Market | Odds | Final p | EV | Pess. EV | Status |
|---|---|---|---|---|---|---|
| Hull v Liverpool (E0) | 1X2 H | 6.50 Unibet | 16.0% | +4.1% | +4.1% | odds outside range |
| Hull v Liverpool (E0) | 1X2 D | 4.80 Unibet | 21.6% | +3.7% | +3.7% | ok |
| Coventry v Chelsea (E0) | 1X2 D | 4.70 Unibet | 22.0% | +3.4% | +3.4% | ok |
| Tottenham v Brighton (E0) | 1X2 H | 2.73 1xBet | 37.4% | +2.2% | +2.2% | EV below threshold |
| Tottenham v Bournemouth (E0) | 1X2 D | 3.75 Unibet | 27.2% | +2.1% | +2.1% | EV below threshold |
| Ipswich v Brentford (E0) | 1X2 A | 1.77 1xBet | 57.6% | +2.0% | +2.0% | EV below threshold |
| Coventry v Brentford (E0) | 1X2 H | 4.26 1xBet | 23.9% | +2.0% | +2.0% | EV below threshold |
| Man United v Sunderland (E0) | 1X2 D | 4.30 Tipico | 23.6% | +1.7% | +1.7% | EV below threshold |
| Crystal Palace v Arsenal (E0) | 1X2 A | 1.48 1xBet | 68.6% | +1.6% | +1.6% | EV below threshold |
| Middlesbrough v Bolton (E1) | 1X2 H | 1.28 GTbets | 79.1% | +1.2% | +1.2% | odds outside range |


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

Settled 201 · W 91 / L 108 / P 2 ·
profit -24.58u · yield -12.2%
(95% CI -27.0% to +2.0%) ·
avg CLV -2.0% · max drawdown 30.43u.
*Only 201 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*