# Sports Betting Doyen — Daily Report, 2026-11-28

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Sat 28 Nov 13:31 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 230 |
| Events with fresh odds | 100 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 46 |
| Markets evaluated | 475 |
| Events passing all rules | 10 |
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
| Bayern Munich v Paderborn (D1) | 1X2 H | 1.15 DraftKings | 91.4% | +5.5% | +5.5% | insufficient team history |
| Como v Juventus (I1) | 1X2 D | 3.85 1xBet | 27.4% | +5.4% | +5.4% | ok |
| Udinese v Fiorentina (I1) | 1X2 D | 3.81 1xBet | 27.6% | +5.3% | +5.3% | ok |
| Crystal Palace v Hull (E0) | 1X2 D | 4.00 1xBet | 26.2% | +4.8% | +4.8% | insufficient team history |
| Newcastle v Man United (E0) | 1X2 A | 2.75 DraftKings | 38.0% | +4.5% | +4.5% | ok |
| Man City v Leeds (E0) | 1X2 A | 5.86 1xBet | 17.8% | +4.5% | +4.5% | ok |
| Fulham v Bournemouth (E0) | 1X2 D | 3.72 1xBet | 28.0% | +4.2% | +4.2% | ok |
| Alaves v Espanol (SP1) | OU under 2.5 | 1.91 William Hill | 54.2% | +3.6% | +3.6% | ok |
| Brighton v Newcastle (E0) | 1X2 D | 4.80 Unibet | 21.6% | +3.5% | +3.5% | ok |
| Barcelona v Ath Madrid (SP1) | 1X2 H | 1.47 1xBet | 70.3% | +3.4% | +3.4% | ok |


## International fixtures — model monitoring (not recommendations)

1 national-team matches analysed in the next 48h (model `dc-intl-0.1`,
trained on 50095 internationals; 0 with multi-bookmaker odds).
The model's gaps against bookmakers are **monitoring signals, not selections**: no free historical international
odds exist to validate the model against the market, so it has weight 0. Real (paper) international selections
appear in *Ranked selections* only when The Odds API supplies 3+ bookmakers and a price beats the sharp
de-vigged consensus under the standard rules.

| Kick-off | Competition | Match | Model H/D/A | Book H/D/A (no-vig) | Largest model–book gap |
|---|---|---|---|---|---|
| Sat 05 Dec 12:30 EST | International Friendly | England v Ukraine | 77/15/8 | — |  |

⚠ bias = the model is backing an underdog against a heavy bookmaker favourite (>70%). Out of sample the model
is underconfident on heavy favourites, so these gaps are most likely model error, not value.




## Track record (paper, fixed 1-unit stakes)

Settled 69 · W 26 / L 42 / P 1 ·
profit -13.10u · yield -19.0%
(95% CI -42.1% to +6.9%) ·
avg CLV -0.2% · max drawdown 15.47u.
*Only 69 settled selections. Yield CIs are wide; at typical odds, several hundred to a few thousand bets are needed before ROI distinguishes skill from luck. CLV is the faster, more reliable early indicator.*