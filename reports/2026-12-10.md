# Sports Betting Doyen — Daily Report, 2026-12-10

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Thu 10 Dec 22:53 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 176 |
| Events with fresh odds | 104 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 70 |
| Markets evaluated | 499 |
| Events passing all rules | 7 |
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
| Angers v Strasbourg (F1) | 1X2 D | 4.10 LeoVegas | 25.6% | +4.9% | +4.9% | ok |
| Lyon v Marseille (F1) | 1X2 A | 3.45 LeoVegas | 30.2% | +4.0% | +4.0% | ok |
| Como v Bologna (I1) | 1X2 D | 4.22 1xBet | 24.6% | +3.9% | +3.9% | ok |
| Betis v Santander (SP1) | 1X2 A | 7.40 1xBet | 14.0% | +3.8% | +3.8% | odds outside range |
| Lecce v Sassuolo (I1) | 1X2 D | 3.65 1xBet | 28.3% | +3.3% | +3.3% | ok |
| Angers v Strasbourg (F1) | 1X2 H | 4.30 LeoVegas | 24.0% | +3.3% | +3.3% | ok |
| Blackburn v Derby (E1) | 1X2 A | 3.50 LeoVegas | 29.5% | +3.3% | +3.3% | ok |
| Espanol v Celta (SP1) | 1X2 D | 3.38 1xBet | 30.4% | +2.7% | +2.7% | EV below threshold |
| Hoffenheim v Bayern Munich (D1) | 1X2 D | 4.80 Unibet | 21.4% | +2.6% | +2.6% | EV below threshold |
| Brest v Troyes (F1) | 1X2 H | 1.85 1xBet | 55.4% | +2.5% | +2.5% | EV below threshold |


## International fixtures — model monitoring (not recommendations)

1 national-team matches analysed in the next 48h (model `dc-intl-0.1`,
trained on 50096 internationals; 0 with multi-bookmaker odds).
The model's gaps against bookmakers are **monitoring signals, not selections**: no free historical international
odds exist to validate the model against the market, so it has weight 0. Real (paper) international selections
appear in *Ranked selections* only when The Odds API supplies 3+ bookmakers and a price beats the sharp
de-vigged consensus under the standard rules.

| Kick-off | Competition | Match | Model H/D/A | Book H/D/A (no-vig) | Largest model–book gap |
|---|---|---|---|---|---|
| Sun 13 Dec 15:30 EST | International Friendly | United States v Jamaica | 76/16/7 | — |  |

⚠ bias = the model is backing an underdog against a heavy bookmaker favourite (>70%). Out of sample the model
is underconfident on heavy favourites, so these gaps are most likely model error, not value.




## Track record (paper, fixed 1-unit stakes)

Settled 141 · W 55 / L 85 / P 1 ·
profit -29.65u · yield -21.0%
(95% CI -37.9% to -3.8%) ·
avg CLV -0.9% · max drawdown 30.43u.
*Only 141 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*