# NQ 10 AM breakout & breakout-pullback — backtest (run 2026-12-01)

Follow-up to `sweep10-backtest.md`, where trading *with* the 10 AM range sweep beat fading it.
Data: Dukascopy 1m CFD, 2018 – Oct 2026. Costs 1 pt NQ / 0.5 pt ES. Code: `code/brk10.py`, `code/bp10.py`, `code/bp10_vs_noise.py`.
Tables: `brk10_results.csv`, `bp10_results.csv`, `bp10_vs_noise.csv`, `bp10_noise_filter.csv`; trades: `bp10_candidate_trades.csv`.

## 1. Plain breakout — no edge
First 5m or 15m close beyond the 9:30–10:00 (or 9:00–10:00) range after 10:00, enter next bar; 4 stops × 4 targets × windows × skip-big-day filter = 256 versions per market.
- **NQ:** 157 / 256 positive but averaging **~0.00R**; best t 1.34. **ES:** 14 / 256 positive.
- Buying the break itself doesn't pay — the edge in sweep10's control came from *where* it entered: after a pullback.

## 2. Breakout-pullback — a real-looking pocket on NQ
Rules: after 10:00 the range is taken; wait for a pullback trigger *against* the break (MSS / IFVG / CISD, 1m or 5m); then enter **with** the break at the next 1m open.
384 versions per market (range × timeframe × trigger × window × 4 stops × 4 targets).
- **NQ:** 26 versions with t > 2, 110 positive in both 2018–22 and 2023–26. **ES: nothing** (0 with t > 2).
- What works: a **volatility stop (0.15 × ADR10)** and **holding to 13:25 ET** with no target. All 24 "ADR stop + hold" versions are positive (+0.02 to +0.11R). Stopping at the pullback extreme fails (stops too tight); fixed 2R/3R targets are weaker.

**Candidate (most consistent version):** 9:30–10:00 range · range taken after 10:00 · 1m MSS against the break (pullback) · enter with the break, entries 10:00–11:00 ET · stop 0.15 × ADR10 (~39 NQ pts median) · no target · flat 13:25 ET (12:25 Texas).
| Trades/yr | Win % | Avg R | t | 2018–22 | 2023–26 | Green yrs | $/yr at $150 risk | Max DD |
|---|---|---|---|---|---|---|---|---|
| 194 | 38% | +0.125 | 3.0 | +0.09 | +0.17 | 9/9 | +$3,600 | −$3,640 |
- Weakest years 2019, 2020, 2022 (~+0.01–0.04R); best 2024 (+0.31R).
- It was picked from ~640 versions, so expect live results below this. The reason to trust the pocket at all is that the whole "ADR stop + hold" family is positive, both halves, and it agrees with the noise-area result.
- 38% win rate on a hold-to-time exit → expect losing streaks of 8–10.

## 3. Vs the noise-area model — mostly the same edge
- On days both trade (~93/yr), they go the **same direction 85%** of the time; daily P&L correlation 0.41.
- So this is largely the noise area's edge (NQ mornings trend) expressed differently — **but it exits at 12:25 Texas time**, while the noise area holds to 3:00 PM Texas, past when Shaun is free.
- Filtering to entries where price is already beyond the noise band at entry (known live): +0.22R per trade but only ~51 trades/yr. Entries *not* beyond the band still make +0.09R, so the breakout isn't only the noise signal.

## Prop eval sim (EOD trailing DD, rolling starts, same method as `survivors-combo-prop-eval.md`)
| Setup | $/yr | 25K pass / fail | 50K pass / fail | 50K median days | 50K pass, starts 2023+ |
|---|---|---|---|---|---|
| Breakout-pullback alone, $150 risk | +$3,345 | 41% / 59% | 50% / 44% | 112 | 80% |
| Noise area filtered, 1 MNQ | +$3,399 | 71% / 21% | 62% / 12% | 163 | 69% |
| Both, breakout $150 | +$6,744 | 44% / 56% | 59% / 41% | 66 | 74% |
| **Both, breakout $100** | +$5,629 | 52% / 48% | **82% / 4%** | 113 | **93%** |
- Alone it fails too many evals (low win rate, long streaks). Paired with the noise area at **$100 risk** on a **50K**, the sim passes 82% and fails 4%. Treat that with care: the two models are correlated, these are EOD-only numbers (intraday drawdown not modeled), and the breakout was chosen from many versions.
- 25K is bad for every version — the $1K drawdown is too tight.

## Verdict
- Plain 10 AM breakout: **dead.** 10 AM sweep-and-reverse: **dead** (see `sweep10-backtest.md`).
- **NQ 10 AM breakout-pullback: candidate**, worth forward testing. It's mostly the noise-area edge, but in a form that's done by 12:25 Texas time.
- Before trading it: forward test on paper, size at $100 risk on a 50K, and expect the backtest's +0.125R to shrink.
