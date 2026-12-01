# POC tap in balance vs imbalance — automated count (run 2026-12-01)

Plan: Shaun's `POC_Tap_Balance_Test.md` (rule: fade POC taps in balance, don't fade in imbalance). Instead of 20 hand-counted taps, every tap 2018 – Oct 2026 on NQ and ES (~1,000 per market). Code: `code/poc_tap_test.py`.

## How it was counted (all decided before the tap)
- **POC:** the prior RTH day's (9:30–4:00) time-based POC = the price NQ/ES spent the most 1-minute bars at. The data has no volume, so this is the Market Profile (TPO) POC, not the volume POC; they usually sit close together. **Value area** = 70% of the time around the POC.
- **Balance vs imbalance**, two definitions:
  - *Open:* today's 9:30 open inside yesterday's value area = balance; outside = imbalance.
  - *Prior day:* yesterday closed inside its own value area with a normal-or-smaller range = balance.
- **Tap:** the first RTH touch of the POC, coming from one side.
- **Bounce vs slice:** after the tap, which comes first — price moves 0.15 × ADR back the way it came (bounce) or 0.15 × ADR through the POC (slice). Also checked at 0.10 and 0.25 × ADR.
- **Control:** the same test on a random price inside yesterday's range. That shows what "any level" does.
- **Gamma could not be tested** — no historical gamma data. That part stays a manual check.

## Results (0.15 × ADR, "open" definition)
| | Balance taps: bounce | Imbalance taps: slice | Random level, balance: bounce |
|---|---|---|---|
| **ES** (≈990 taps) | **56.4%** (±4.9%) | **53.9%** | 49.4% |
| NQ (≈1,000 taps) | 48.5% | 50.7% | 45.8% |
- ES holds in both halves: balance bounce 56.1% (2018–22) / 56.8% (2023–26); imbalance bounce 48.6% / 42.8%.
- ES at 0.25 × ADR: balance bounce 56.1%, imbalance slice 55.9%, random level 50.3%. At 0.10 × ADR it fades to 51.7% / 52.3%.
- "Prior day" balance definition is weaker on both (ES 52.1% bounce).
- **NQ: nothing.** Balance and imbalance taps behave the same and barely differ from a random level.

## Verdict
- **On ES the read holds up**: about 56% bounce in balance and 54–56% slice in imbalance, vs ~50% for a random level, steady in both periods. That's a real-looking but small tilt (≈2 standard errors; 4 versions were tried, so some of it may be luck).
- **On NQ it doesn't** — the market Shaun trades most.
- 56% on a 1:1 fade (stop = target = 0.25 × ADR, ~15–20 ES pts) works out to roughly +0.1R per trade after costs, ~45 trades a year. Not a strategy yet — a candidate.

## Next step
Turn the ES version into a real trade test: fade the first prior-day POC tap on balance-open days (stop/target in ADR units, flat by 12:30 Texas), and on imbalance-open days test the opposite — trade the slice. Keep the hand count going live with the gamma column, since the gamma part can only be checked by hand.
