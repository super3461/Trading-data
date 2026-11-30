# Survivors combined — prop eval simulation (run 2026-11-30)

Models (rebuilt on repo data, `code/ict_survivors.py`, combo sim `code/combo_eval.py`):
- **10 AM body model, TIGHT** (stop < 0.127 × ADR10), NQ + ES, take NQ when both fire, **$150 risk** per trade, flat 13:25.
- **Noise area NQ**, k = 1.0, 30-min checks, flat 16:00, **skip the day after a big-range day** (prior RTH range > 1.5× 20-day avg), 1 or 2 MNQ ($2/pt each).
Costs included (1 pt NQ / 0.5 pt ES per trade). 2018 – Oct 2026.

Eval sim: start an eval on **every trading day** in the history, walk forward on the real day sequence, EOD trailing drawdown from the high-water mark. 25K = $1,500 target / $1,000 DD; 50K = $3,000 target / $2,000 DD. "Open" = neither passed nor failed within 250 trading days.

## Do they lose on the same days?
- They overlap only ~15 days a year, and their P&L on those days barely moves together (correlation 0.12).
- On days the 10 AM model lost, the noise area won 52 times and also lost 50 times — basically independent. That's why combining helps.

## Results
| Setup | $/yr | Trade days/yr | Max DD | Worst day | Green yrs | 25K pass / fail | 50K pass / fail | 50K median days to pass | 50K pass, starts 2023+ |
|---|---|---|---|---|---|---|---|---|---|
| 10 AM tight only | +$1,994 | 33 | −$2,300 | −$166 | 8/9 | 42% / 38% | 36% / 9% | 127 | 39% |
| Noise filtered, 1 MNQ | +$3,397 | 122 | −$2,360 | −$621 | 8/9 | 71% / 21% | 62% / 12% | 163 | 69% |
| Noise filtered, 2 MNQ | +$6,794 | 122 | −$4,719 | −$1,241 | 8/9 | 58% / 42% | 71% / 21% | 82 | 67% |
| Noise unfiltered, 1 MNQ | +$3,102 | 145 | −$4,336 | −$682 | 8/9 | 66% / 25% | 46% / 14% | 151 | 50% |
| **COMBO: 10 AM tight + noise filtered 1 MNQ** | **+$5,392** | **139** | **−$2,976** | **−$621** | **8/9** | 59% / 35% | **69% / 7%** | **94** | **83%** |
| COMBO with noise 2 MNQ | +$8,789 | 139 | −$5,270 | −$1,241 | 8/9 | 54% / 46% | 66% / 26% | 55 | 59% |
| COMBO with 10 AM all trades | +$5,407 | 157 | −$3,644 | −$621 | 8/9 | 60% / 39% | 67% / 20% | 81 | 67% |
| COMBO with 10 AM at $250 risk | +$6,721 | 139 | −$3,533 | −$621 | 8/9 | 47% / 49% | 60% / 20% | 63 | 66% |

## Best setup: 50K, 10 AM tight ($150) + noise area filtered (1 MNQ)
- **69% pass, only 7% fail** on all start dates (the other 24% are still running after a year — slow, not blown). **83% pass** for evals started 2023 or later.
- Median ~94 trading days (~4–5 months) to pass. ~$5.4K/yr at this size, max DD −$3.0K across 9 years.
- Bigger size passes faster but fails a lot more (2 MNQ noise: fail 7% → 26%). The 50K's $2K trailing DD is what decides it — stay small.
- 25K is worse for every combo: the $1K drawdown is too tight for the noise area's normal swings.

## Caveats
- End-of-day P&L only. Intraday trailing drawdown, daily loss limits and consistency rules aren't modeled; the noise area's intraday swings are bigger than its closing P&L, so real pass rates will be somewhat lower. Check the firm's rules: an **EOD** trailing drawdown fits this best.
- Rolling starts overlap, so the pass rates aren't independent samples — treat ±10% as the error bar.
- The noise area holds to 4:00 PM ET (3:00 PM Texas), past the 12:30 Texas time Shaun is free; it needs alerts/automation or the earlier flat (13:25 ET), which earns less (see `noise-band-backtest.md`).
- CFD data, not CME futures.
