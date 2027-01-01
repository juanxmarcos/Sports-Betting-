# Sports Betting Doyen — Daily Report, 2026-12-31

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Thu 31 Dec 22:18 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 302 |
| Events with fresh odds | 99 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 96 |
| Markets evaluated | 677 |
| Events passing all rules | 5 |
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
| Monza v Milan (I1) | 1X2 H | 5.10 Unibet | 20.9% | +6.5% | +6.5% | ok |
| Genoa v Monza (I1) | 1X2 A | 3.40 Unibet | 30.9% | +5.0% | +5.0% | ok |
| Real Madrid v Getafe (SP1) | 1X2 A | 33.00 1xBet | 3.2% | +4.7% | +4.7% | odds outside range |
| St Mirren v Aberdeen (SC0) | 1X2 A | 3.03 Pinnacle | 34.4% | +4.1% | +4.1% | ok |
| Roma v Frosinone (I1) | 1X2 A | 6.50 Unibet | 16.0% | +3.8% | +3.8% | odds outside range |
| Santander v Ath Bilbao (SP1) | 1X2 A | 1.81 1xBet | 57.3% | +3.7% | +3.7% | ok |
| Inter v Sassuolo (I1) | 1X2 A | 13.00 Paddy Power | 8.0% | +3.4% | +3.4% | odds outside range |
| Bologna v Juventus (I1) | 1X2 A | 2.09 1xBet | 49.3% | +3.1% | +3.1% | ok |
| Leeds v Everton (E0) | 1X2 D | 3.78 1xBet | 27.2% | +2.8% | +2.8% | EV below threshold |
| Atalanta v Como (I1) | 1X2 H | 3.29 1xBet | 31.2% | +2.6% | +2.6% | EV below threshold |


## International fixtures — model monitoring (not recommendations)

2 national-team matches analysed in the next 48h (model `dc-intl-0.1`,
trained on 50097 internationals; 0 with multi-bookmaker odds).
The model's gaps against bookmakers are **monitoring signals, not selections**: no free historical international
odds exist to validate the model against the market, so it has weight 0. Real (paper) international selections
appear in *Ranked selections* only when The Odds API supplies 3+ bookmakers and a price beats the sharp
de-vigged consensus under the standard rules.

| Kick-off | Competition | Match | Model H/D/A | Book H/D/A (no-vig) | Largest model–book gap |
|---|---|---|---|---|---|
| Sat 02 Jan 10:00 EST | International Friendly | Saudi Arabia v Jordan | 41/30/29 | — |  |
| Thu 07 Jan 12:00 EST | AFC Asian Cup | Saudi Arabia v Palestine | 50/29/20 | — |  |

⚠ bias = the model is backing an underdog against a heavy bookmaker favourite (>70%). Out of sample the model
is underconfident on heavy favourites, so these gaps are most likely model error, not value.




## Track record (paper, fixed 1-unit stakes)

Settled 239 · W 110 / L 127 / P 2 ·
profit -29.33u · yield -12.3%
(95% CI -25.1% to +0.6%) ·
avg CLV -2.5% · max drawdown 30.43u.
*Only 239 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*