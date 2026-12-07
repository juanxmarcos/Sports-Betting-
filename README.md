# SB Doyen (Sports Betting Doyen)

**Live site:** https://juanxmarcos.github.io/Sports-Betting-/

A research site for **soccer, NFL, NBA and tennis**. You open it, see the day's top parlays, understand the selections and the potential payout quickly, and leave.

> Research and paper trading only. Doyen never places bets. Picks are estimates, never guarantees. Most bets lose, including good ones.

## What you see
- **Today:** a banner, a day selector (Today plus the next three days, New York time), then **parlays first and single picks below**.
  - **Estimated parlays** (the usual case): up to five a day, two or three legs each, on games that start later that New York day. Every leg must be clearly likely by the whole market (at least 60% once the sportsbooks' margin is removed), and Doyen's own model must agree where it has one. The card shows **Estimated odds**: the product of each leg's typical price, the median across sportsbooks, or one sportsbook's price where only one is stored. It is not a bet-slip quote. A day with nothing sensible shows fewer cards, or none.
  - **Verified quote parlays** (separate path, rarely used): a card built from an actual combined quote recorded from one sportsbook's bet slip (`python -m sbi parlay-quote`). It names that sportsbook and its quoted odds, and always replaces an estimate on the same games. See [docs/PARLAYS.md](docs/PARLAYS.md).
  - **Each card** shows the **Doyen Score**: a 0–10 rating that is 60% how likely the parlay is to win for its size and 40% its value at the estimated odds. The labels are 9+ Elite, 8+ Strong, 7+ Good, 5.5+ Fair and below that Risky. The card also shows every selection with its game time, a short "Why" line per leg (the market's view, Doyen's model, recent form, key injuries), the combined odds, a **$10 default stake** you can edit, and the **Potential payout**: the total return, including the stake, if every leg wins. One note below the cards says "Sportsbook odds may differ."
  - **Future days** show the same layout from the latest stored prices, with one short note that they may change before the day. A day's parlays become final on the day itself.
- **History:** every parlay and pick ever published, at its original odds, never edited. It includes:
  - the paper record by size, by Doyen Score label and by market;
  - a trust check (how often Doyen said parlays would win versus how often they did, since the current rules began on 24 Nov 2026);
  - a note on why the record and the trust check count different samples.

The homepage carries no performance panels, analytics or system status; those live in History and in the developer reports.

## How picks are made (short version)
Every selection starts from the whole market: Doyen removes the sportsbooks' margin from the stored prices to get a fair probability. Each sport has its own model (Dixon-Coles goals for soccer, points ratings for NFL and NBA, surface Elo for tennis). That model must agree with the market before a leg is used; it is a check, not a source of edge.
- **Parlays** (rules `parlay-estimated-v5`) take legs at 60%+, priced at 1.15 or longer, one per game, ranked by how likely the whole parlay is to win.
- **Single picks** (rules `singles-v3`) take up to five a day, one per game, priced at 1.60 or longer, chosen by likelihood.

The older strict "beat the sharp consensus by 3%" engine no longer publishes. Its past picks stay in History. Details: [docs/METHODOLOGY.md](docs/METHODOLOGY.md) and [docs/AUDIT.md](docs/AUDIT.md).

## Running it
```bash
pip install -r requirements.txt
```
```bash
python -m sbi daily        # ingest all sports → settle → model → EV → reassess → site
```
```bash
python -m sbi serve        # diagnostics view (docs/dev) on http://localhost:8000
python -m sbi coverage     # source coverage audit (read-only) → reports/source_coverage.md
python -m sbi league-eval  # walk-forward evidence for monitoring soccer leagues → reports/league_validation.md
python -m sbi monitor-leagues  # opt-in, local only: monitoring leagues → data/local/monitoring.sqlite (gitignored)
python -m sbi independence # bookmaker-independence audit (read-only) → reports/independence_audit.md
python -m sbi quote-sources  # quote-source audit (read-only): licensing matrix, credit use → reports/quote_sources.md
python -m sbi forecast-bench --openmodel-repo DIR --football-analytics-repo DIR
                           # third-party forecast shadow benchmark (research only) → reports/forecast_benchmark.md
python -m sbi tennis-history [--download]
                           # Sackmann tennis history from an unofficial mirror (research only) → reports/tennis_history.md
```
```bash
python -m pytest -q
```
Automation (free GitHub Actions and GitHub Pages; no paid services): `.github/workflows/daily.yml` runs twice a day (about 6 AM and 6 PM New York time: 10:47 and 22:47 UTC, i.e. 5:47 AM/PM EST or 6:47 AM/PM EDT; each with backup runs that skip when that morning's or evening's run already succeeded; issue #63) and commits the data, reports and site; GitHub Pages then serves `docs/` from `main` (the built-in "pages build and deployment"). A manual run can be started from the Actions tab (its `slot` input can count it as the evening run). A failed run opens a `data-run-failed` issue, so the owner gets an email. A Claude Code scheduled task (`automation/claude_research_routine.md`) adds evidence-graded team-news notes. Optional: the `ODDS_API_KEY` secret enables multi-bookmaker odds on The Odds API's free tier (500 credits a month, budgeted per day; soccer asks for match results only). ESPN's public scoreboards supply free single-sportsbook lines. Any spending needs the owner's explicit approval.

## Docs
[Development workflow](docs/DEVELOPMENT_WORKFLOW.md) · [Auto-merge](docs/AUTO_MERGE.md) · [Audit](docs/AUDIT.md) · [Methodology](docs/METHODOLOGY.md) · [Architecture](docs/ARCHITECTURE.md) · [Data sources](docs/DATA_SOURCES.md) · [Forecast sources](docs/FORECAST_SOURCES.md) · [Feasibility](docs/FEASIBILITY.md) · [Roadmap](docs/ROADMAP.md)
