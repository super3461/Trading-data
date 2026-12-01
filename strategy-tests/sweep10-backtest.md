# 10 AM range sweep model — backtest (run 2026-12-01)

Shaun's idea: wait for 10:00 ET, mark the range, wait for one side to be swept, then enter on a trigger (CISD, IFVG…) and trade back to the other side, ~1–3R.
Data: Dukascopy 1m CFD, NQ + ES, 2018 – Oct 2026 (~2,270 days). Code: `code/sweep10.py`. Full table: `strategy-tests/sweep10_results.csv`.

## How it was coded
- **Range:** the 9:00–10:00 ET hourly candle ("h1") or the 9:30–10:00 opening range ("or30").
- **Sweep:** after 10:00, price trades above the range high (→ look short) or below the low (→ look long). The sweep extreme keeps updating if price pushes further.
- **Triggers** (read on 1m or 5m bars): close back inside the range; CISD (close through the open of the candle run that made the sweep); IFVG (an FVG in the sweep leg gets closed through); MSS (close through the last 3-bar swing before the sweep); CISD + IFVG both.
- **Entry:** open of the next 1m bar after the trigger bar closes. **Stop:** sweep extreme ± 1 tick.
- **Targets:** other side of the range (all, or only when it's ≥1R / ≥1.5R away), or fixed 1R / 1.5R / 2R / 3R.
- Entries 10:00 → 11:00 or 12:00 ET; flat 13:25 ET (12:25 Texas). One trade a day. Costs 1 pt NQ / 0.5 pt ES. Same-bar stop + target counts as a stop.
- **Control:** the same entry traded the *other* way (with the sweep), same stop distance and R target.

## Results — 560 versions of the reversal
| | NQ | ES |
|---|---|---|
| Versions positive after costs | 6 / 280 | 6 / 280 |
| Average R per trade | −0.08 | −0.12 |
| Best t-stat | 0.66 | 1.30 |

- **No version is statistically real.** Only 4 of 560 are positive in both 2018–22 and 2023–26. The best (ES, 30-min range, 5m MSS, other-side target ≥1R) is +0.13R on 19 trades a year, t 1.3 — that's what you'd expect the best of 560 coin flips to look like.
- **It's not just costs.** Before costs the average version is still slightly negative (−0.02R). The 1m triggers make it worse: tiny stops (median ~23 pts NQ, ~5 pts ES) so costs take a big bite.
- No trigger rescues it: average R — close-back-inside −0.18, CISD −0.11, IFVG −0.07, MSS −0.08, CISD+IFVG −0.07. Targets make almost no difference (−0.09 to −0.11R).
- Spot-checked trades against raw 1m bars: range, entry, stop and exit times match.

## The control is the interesting part
- **Trading the same signals the other way (with the sweep) beats the reversal in 285 of 320 matched versions** (by ~0.06R a trade).
- A cluster of the "with the sweep" versions is positive on NQ: e.g. 30-min range, 5m MSS signal, entries to 12:00, 3R target → +0.085R, 133 trades/yr, t 2.8, positive in both halves, 9/9 green years.
- Caution: 11 of 320 control versions have t > 2, which is only a bit more than luck would give (~7). But they cluster in one place (NQ, 5m, entries to 12:00) and it agrees with what the repo already found: **NQ mornings trend past the opening range more than they reverse** — the same effect the noise-area model trades.

## Verdict
- **The 10 AM sweep-and-reverse model: dead** on NQ and ES, every trigger, every target.
- The market's lean after the 10 AM range is taken is **continuation, not reversal**. If anything here is worth a follow-up, it's a 10 AM range *breakout* model on NQ — but test it against the noise-area model first, since it's probably the same edge.
