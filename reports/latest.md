# Sports Betting Doyen — Daily Report, 2027-01-01

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Fri 01 Jan 21:57 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 321 |
| Events with fresh odds | 93 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 53 |
| Markets evaluated | 435 |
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
| Crystal Palace v Chelsea (E0) | 1X2 A | 1.89 GTbets | 54.9% | +3.7% | +3.7% | ok |
| Atalanta v Como (I1) | 1X2 H | 3.29 1xBet | 31.3% | +3.1% | +3.1% | ok |
| Nott'm Forest v Fulham (E0) | 1X2 D | 3.73 1xBet | 27.6% | +2.9% | +2.9% | EV below threshold |
| Frosinone v Bologna (I1) | 1X2 H | 2.50 1xBet | 41.1% | +2.8% | +2.8% | EV below threshold |
| Venezia v Roma (I1) | 1X2 A | 1.57 1xBet | 65.4% | +2.7% | +2.7% | EV below threshold |
| Man United v Newcastle (E0) | 1X2 H | 2.12 1xBet | 48.3% | +2.5% | +2.5% | EV below threshold |
| Udinese v Atalanta (I1) | 1X2 A | 2.16 1xBet | 47.4% | +2.4% | +2.4% | EV below threshold |
| Arsenal v Ipswich (E0) | 1X2 D | 9.80 1xBet | 10.4% | +2.2% | +2.2% | odds outside range |
| Bologna v Juventus (I1) | 1X2 A | 2.09 1xBet | 48.9% | +2.1% | +2.1% | EV below threshold |
| Nott'm Forest v Hull (E0) | 1X2 H | 1.65 GTbets | 61.9% | +2.1% | +2.1% | EV below threshold |


## International fixtures — model monitoring (not recommendations)

5 national-team matches analysed in the next 48h (model `dc-intl-0.1`,
trained on 50097 internationals; 0 with multi-bookmaker odds).
The model's gaps against bookmakers are **monitoring signals, not selections**: no free historical international
odds exist to validate the model against the market, so it has weight 0. Real (paper) international selections
appear in *Ranked selections* only when The Odds API supplies 3+ bookmakers and a price beats the sharp
de-vigged consensus under the standard rules.

| Kick-off | Competition | Match | Model H/D/A | Book H/D/A (no-vig) | Largest model–book gap |
|---|---|---|---|---|---|
| Sat 02 Jan 10:00 EST | International Friendly | Saudi Arabia v Jordan | 41/30/29 | — |  |
| Thu 07 Jan 12:00 EST | AFC Asian Cup | Saudi Arabia v Palestine | 50/29/20 | — |  |
| Fri 08 Jan 05:30 EST | AFC Asian Cup | Bahrain v North Korea (N) | 32/30/38 | — |  |
| Fri 08 Jan 08:30 EST | AFC Asian Cup | Kuwait v Oman (N) | 24/30/46 | — |  |
| Fri 08 Jan 11:30 EST | AFC Asian Cup | Uzbekistan v Jordan (N) | 40/29/32 | — |  |

⚠ bias = the model is backing an underdog against a heavy bookmaker favourite (>70%). Out of sample the model
is underconfident on heavy favourites, so these gaps are most likely model error, not value.




## Track record (paper, fixed 1-unit stakes)

Settled 244 · W 113 / L 129 / P 2 ·
profit -29.03u · yield -11.9%
(95% CI -25.1% to +0.7%) ·
avg CLV -2.5% · max drawdown 30.43u.
*Only 244 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*