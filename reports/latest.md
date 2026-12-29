# Sports Betting Doyen — Daily Report, 2026-12-28

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Mon 28 Dec 23:26 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 258 |
| Events with fresh odds | 114 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 100 |
| Markets evaluated | 533 |
| Events passing all rules | 4 |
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
| Moreirense v Academico Viseu (P1) | 1X2 D | 3.29 Pinnacle | 31.9% | +5.0% | +5.0% | ok |
| Le Mans v Lyon (F1) | 1X2 H | 4.42 1xBet | 23.6% | +4.2% | +4.2% | ok |
| Real Madrid v Getafe (SP1) | 1X2 A | 28.00 1xBet | 3.7% | +3.8% | +3.8% | odds outside range |
| Bournemouth v Aston Villa (E0) | 1X2 A | 3.17 1xBet | 32.6% | +3.5% | +3.5% | ok |
| Leeds v Everton (E0) | 1X2 D | 3.74 1xBet | 27.7% | +3.5% | +3.5% | ok |
| Brest v Marseille (F1) | 1X2 H | 2.83 1xBet | 36.4% | +2.9% | +2.9% | EV below threshold |
| Espanol v Barcelona (SP1) | 1X2 A | 1.24 1xBet | 83.0% | +2.9% | +2.9% | odds outside range |
| Coventry v Brentford (E0) | 1X2 A | 1.85 1xBet | 55.6% | +2.8% | +2.8% | EV below threshold |
| Fiorentina v Lazio (I1) | 1X2 A | 2.15 1xBet | 47.7% | +2.6% | +2.6% | EV below threshold |
| Derby v Blackburn (E1) | 1X2 H | 2.28 Unibet | 44.9% | +2.4% | +2.4% | EV below threshold |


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

Settled 223 · W 104 / L 117 / P 2 ·
profit -24.17u · yield -10.8%
(95% CI -23.8% to +2.2%) ·
avg CLV -2.2% · max drawdown 30.43u.
*Only 223 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*