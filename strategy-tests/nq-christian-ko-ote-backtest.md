# NQ.Christian "KO + OTE" model — backtest (run 2026-11-24)

Ruleset: `NQ.Christian_KO___OTE_ruleset.md` (one 1:46 TikTok + nq1.net). Data: Dukascopy NQ 1m CFD, 2018 – Oct 2026, 2,125 days. Code: `code/ko_ote.py` (repo `super3461/trading-data`). Costs 1 pt per trade (≈ $2 per MNQ). Money figures are per 1 MNQ ($2/pt).

## How the gaps were filled (all tested as separate variants)
- **KO line:** prior NY session's 10:00 open. On 1m data the 10:00 candle open, the 10 AM hourly open and the "10 AM session open" are the same price, so there is one definition.
- **Model A (limit at the line):** side = the side price comes from (touches from above → long, from below → short). Line validity: first tap only, or re-arm once after a stop (max 2 tries, stop after a win).
- **Model B (confirmation):** the same tap, but only when the KO line sits at the 0.88–1.0 retracement (0.95 OTE ± band) of a leg since 9:30 that broke a previous high (longs) / low (shorts). Trigger: touch (limit), or a 1m close back through the line within 5 bars. The "rejection order block CE" has no objective definition, so it is replaced by the OTE + KO confluence itself.
- **Stops:** 15 / 20 / 25 pts. **Targets:** nearest opposing liquidity (today's session high/low before entry or prior-day high/low, ≥1R away), 2R, 3R, 10R (his "10.62 RR" example).
- **Entry windows:** 9:30–11:00, 9:30–4:00, 10:00–12:00. Flat 3:55 PM. Conservative fills: same-bar stop counts; target not counted on the fill bar.

## Results — 144 variants
| | Model A (72 variants) | Model B (72 variants) |
|---|---|---|
| Variants positive overall | 36 / 72 (coin flip) | 37 / 72 |
| Positive in both 2018–22 and 2023–26 | 11 | 7 |
| Best t-stat | +1.11 (not significant) | +0.87 |
| Trades per year | 70–170 | **2–3** (setup almost never forms) |

**Best Model A versions (ranked by t):**
| Window / validity / stop / target | Trades/yr | Win % | Avg win | Avg loss | PF | Avg R | 2018–22 / 2023–26 | $/yr | Max DD | Green yrs |
|---|---|---|---|---|---|---|---|---|---|---|
| 9:30–4:00, first tap, 15, 10R | 103 | 16% | +93 | −16 | 1.13 | +0.11 | +0.06 / +0.19 | +$350 | −$1,996 | 5/9 |
| 9:30–4:00, re-arm, 20, liquidity | 160 | 30% | +52 | −20 | 1.09 | +0.06 | −0.04 / +0.18 | +$411 | −$1,833 | 5/9 |
| 9:30–11:00, re-arm, 15, 10R | 111 | 15% | +105 | −16 | 1.12 | +0.11 | +0.12 / +0.10 | +$372 | −$1,937 | 6/9 |
| 9:30–11:00, first tap, 15, 10R | 73 | 14% | +105 | −16 | 1.10 | +0.10 | +0.18 / −0.00 | +$208 | −$2,061 | 6/9 |

- Averages over all variants: 10R targets +0.04R, liquidity 0.00R, 2R −0.03R, 3R −0.01R. Stops and windows make no consistent difference.
- **Model B:** the 0.95 OTE + KO confluence happens only 2–3 times a year. Some versions show high average R, but on ~20 trades in 9 years with signs flipping between halves (e.g. −0.24R then +1.20R) — that's noise, not evidence.

## Control: is the 10 AM line special?
The same top-4 Model A rules, with the line moved to other prior-day opens:
| Line | Avg R of the 4 configs |
|---|---|
| **Prior-day 10:00 open (KO)** | **+0.11, +0.11, +0.06, −0.03** |
| 9:45 | −0.17, −0.17, −0.06, −0.22 |
| 11:00 | −0.04, −0.01, −0.04, −0.08 |
| 1:00 PM | −0.13, −0.11, −0.10, −0.04 |
| 2:00 PM | 0.00, 0.00, −0.03, −0.07 |
- The 10 AM line does come out ~0.1–0.2R better than the other lines. That's a small hint that it's a slightly "stickier" level, but the 4 configs were the best of 72 on the 10 AM line, so some of that gap is selection, and none of it is statistically significant (t ≈ 1.1).

## Verdict: no edge that survives costs
- Neither model has a statistically real edge. Model A is a coin flip across variants; the best versions make ~$200–$480 a year per MNQ against ~$2,000 drawdowns.
- The 10R-target versions win only 14–16% of trades — expect losing streaks of 15–25 in a row. That alone would fail most prop evals.
- His 10.62 RR trade is the kind of outlier that shows up ~1 in 7 trades in the 10R versions; it says nothing about the 6 losers around it.
- Model B as described can't be traded systematically — it barely ever happens.
- Only thing worth noting: prior-day 10:00 open slightly beats other prior-day levels. Not enough to trade; could be a minor confluence for the 10 AM body model at most, and would need its own test.
