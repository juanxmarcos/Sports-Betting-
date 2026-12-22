# Sports Betting Doyen — Daily Report, 2026-12-21

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Mon 21 Dec 22:34 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 107 |
| Events with fresh odds | 58 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 55 |
| Markets evaluated | 324 |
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
| Gent v Antwerp (B1) | 1X2 D | 4.10 Tipico | 26.0% | +6.8% | +6.8% | ok |
| Sp Lisbon v Estoril (P1) | 1X2 A | 17.50 Betfair Exchange | 6.2% | +3.9% | +3.9% | odds outside range |
| Genk v Lommel SK (B1) | 1X2 D | 5.70 Tipico | 18.2% | +3.8% | +3.8% | ok |
| Standard v St. Gilloise (B1) | 1X2 H | 6.00 Tipico | 17.1% | +2.9% | +2.9% | EV below threshold |
| Tottenham v Bournemouth (E0) | 1X2 D | 3.80 Unibet | 27.0% | +2.8% | +2.8% | EV below threshold |
| Hull v Liverpool (E0) | 1X2 A | 1.61 GTbets | 63.8% | +2.7% | +2.7% | EV below threshold |
| Aston Villa v Leeds (E0) | 1X2 D | 3.60 Unibet | 28.5% | +2.5% | +2.5% | EV below threshold |
| Cardiff v Millwall (E1) | 1X2 A | 3.30 LeoVegas | 30.9% | +2.0% | +2.0% | EV below threshold |
| Everton v Sunderland (E0) | 1X2 D | 3.67 1xBet | 27.8% | +2.0% | +2.0% | EV below threshold |
| Man United v Nott'm Forest (E0) | 1X2 H | 2.23 1xBet | 45.6% | +1.6% | +1.6% | EV below threshold |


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

Settled 193 · W 87 / L 104 / P 2 ·
profit -23.78u · yield -12.3%
(95% CI -25.5% to +1.5%) ·
avg CLV -1.8% · max drawdown 30.43u.
*Only 193 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*