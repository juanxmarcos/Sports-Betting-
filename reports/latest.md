# Sports Betting Doyen — Daily Report, 2026-12-22

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Tue 22 Dec 21:58 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 125 |
| Events with fresh odds | 85 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 67 |
| Markets evaluated | 532 |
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
| Gil Vicente v Arouca (P1) | 1X2 D | 3.37 Pinnacle | 31.4% | +5.8% | +5.8% | ok |
| Everton v Sunderland (E0) | 1X2 D | 3.67 1xBet | 28.0% | +2.7% | +2.7% | EV below threshold |
| Man United v Nott'm Forest (E0) | 1X2 H | 2.20 1xBet | 46.5% | +2.4% | +2.4% | EV below threshold |
| Hull v Liverpool (E0) | 1X2 D | 4.72 1xBet | 21.5% | +1.5% | +1.5% | EV below threshold |
| Newcastle v Man City (E0) | 1X2 A | 1.92 1xBet | 52.7% | +1.2% | +1.2% | EV below threshold |
| Ipswich v Brentford (E0) | 1X2 A | 1.77 1xBet | 57.0% | +0.9% | +0.9% | EV below threshold |
| Tottenham v Bournemouth (E0) | 1X2 A | 3.31 GTbets | 30.5% | +0.8% | +0.8% | EV below threshold |
| Aston Villa v Leeds (E0) | 1X2 D | 3.57 1xBet | 28.2% | +0.8% | +0.8% | EV below threshold |
| Middlesbrough v Bolton (E1) | 1X2 H | 1.28 GTbets | 78.7% | +0.7% | +0.7% | odds outside range |
| Aston Villa v Leeds (E0) | 1X2 H | 2.31 1xBet | 43.5% | +0.5% | +0.5% | EV below threshold |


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

Settled 197 · W 90 / L 105 / P 2 ·
profit -22.35u · yield -11.3%
(95% CI -24.8% to +2.9%) ·
avg CLV -1.9% · max drawdown 30.43u.
*Only 197 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*