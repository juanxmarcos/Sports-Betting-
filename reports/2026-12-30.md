# Sports Betting Doyen — Daily Report, 2026-12-30

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Wed 30 Dec 22:08 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 292 |
| Events with fresh odds | 102 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 89 |
| Markets evaluated | 608 |
| Events passing all rules | 2 |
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
| Real Madrid v Getafe (SP1) | 1X2 A | 33.00 1xBet | 3.3% | +7.3% | +7.3% | odds outside range |
| Santander v Ath Bilbao (SP1) | 1X2 A | 1.81 1xBet | 57.5% | +4.1% | +4.1% | ok |
| Fiorentina v Lazio (I1) | 1X2 A | 2.15 1xBet | 48.1% | +3.5% | +3.5% | ok |
| Sunderland v Hull (E0) | 1X2 H | 2.12 1xBet | 48.6% | +2.9% | +2.9% | EV below threshold |
| Brentford v Crystal Palace (E0) | 1X2 D | 4.37 1xBet | 23.5% | +2.8% | +2.8% | EV below threshold |
| Bristol City v West Ham (E1) | 1X2 A | 1.70 GTbets | 60.4% | +2.7% | +2.7% | EV below threshold |
| Brighton v Man United (E0) | 1X2 A | 4.78 1xBet | 21.5% | +2.5% | +2.5% | EV below threshold |
| Venezia v Roma (I1) | 1X2 A | 1.57 1xBet | 65.3% | +2.4% | +2.4% | EV below threshold |
| Nott'm Forest v Fulham (E0) | 1X2 D | 3.73 1xBet | 27.4% | +2.3% | +2.3% | EV below threshold |
| Rangers v Celtic (SC0) | 1X2 D | 4.50 Betfair Exchange | 23.7% | +2.3% | +2.3% | EV below threshold |


## International fixtures — model monitoring (not recommendations)

1 national-team matches analysed in the next 48h (model `dc-intl-0.1`,
trained on 50097 internationals; 0 with multi-bookmaker odds).
The model's gaps against bookmakers are **monitoring signals, not selections**: no free historical international
odds exist to validate the model against the market, so it has weight 0. Real (paper) international selections
appear in *Ranked selections* only when The Odds API supplies 3+ bookmakers and a price beats the sharp
de-vigged consensus under the standard rules.

| Kick-off | Competition | Match | Model H/D/A | Book H/D/A (no-vig) | Largest model–book gap |
|---|---|---|---|---|---|
| Sat 02 Jan 10:00 EST | International Friendly | Saudi Arabia v Jordan | 41/30/29 | — |  |

⚠ bias = the model is backing an underdog against a heavy bookmaker favourite (>70%). Out of sample the model
is underconfident on heavy favourites, so these gaps are most likely model error, not value.




## Track record (paper, fixed 1-unit stakes)

Settled 235 · W 108 / L 125 / P 2 ·
profit -29.04u · yield -12.4%
(95% CI -24.6% to -0.0%) ·
avg CLV -2.4% · max drawdown 30.43u.
*Only 235 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*