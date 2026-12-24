# Sports Betting Doyen — Daily Report, 2026-12-24

*Research and paper-trading only. Not financial advice. No bets are placed automatically.
All times America/New_York. Generated Thu 24 Dec 14:03 EST. Model `dc-0.1`.*

## Daily overview

| Item | Value |
|---|---|
| Period | next 7 days (rolling 168h, same as the website "This Week") |
| Events discovered | 133 |
| Events with fresh odds | 90 |
| Events fully evaluated (3+ independent bookmakers, complete history) | 88 |
| Markets evaluated | 669 |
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

**Context / research flags.** No contextual research recorded yet (team news is not modelled — check before acting).

**Reasons this could be wrong.**
- Typical odds (issue #112): the price is the median across sportsbooks and includes their margin, so the estimated value is usually slightly negative; picks are chosen by likelihood, and your sportsbook's price may differ slightly.

Sources: 




## Closest candidates (transparency)

| Match | Market | Odds | Final p | EV | Pess. EV | Status |
|---|---|---|---|---|---|---|
| Coventry v Chelsea (E0) | 1X2 D | 4.70 Unibet | 22.0% | +3.4% | +3.4% | ok |
| Hull v Liverpool (E0) | 1X2 H | 6.50 Unibet | 15.9% | +3.3% | +3.3% | odds outside range |
| Hull v Liverpool (E0) | 1X2 D | 4.80 Unibet | 21.5% | +3.0% | +3.0% | ok |
| Tottenham v Bournemouth (E0) | 1X2 D | 3.75 Unibet | 27.3% | +2.2% | +2.2% | EV below threshold |
| Tottenham v Brighton (E0) | 1X2 H | 2.73 1xBet | 37.4% | +2.2% | +2.2% | EV below threshold |
| Ipswich v Brentford (E0) | 1X2 A | 1.77 1xBet | 57.6% | +2.0% | +2.0% | EV below threshold |
| Coventry v Brentford (E0) | 1X2 H | 4.26 1xBet | 23.9% | +2.0% | +2.0% | EV below threshold |
| Charlton v Southampton (E1) | 1X2 H | 4.10 LeoVegas | 24.9% | +2.0% | +2.0% | EV below threshold |
| Aston Villa v Leeds (E0) | 1X2 H | 2.31 1xBet | 44.1% | +1.8% | +1.8% | EV below threshold |
| Man United v Sunderland (E0) | 1X2 D | 4.30 Tipico | 23.6% | +1.7% | +1.7% | EV below threshold |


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