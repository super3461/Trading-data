# ICT Mentorship test queue — Round 1 results (run 2026-11-18; Silver Bullet added same night)

Data: Dukascopy 1m CFD (ES = USA500, NQ = USATECH), 2018 – Oct 2026, repo `super3461/trading-data`. Code: `code/ict_ends.py`, `code/ict_stats.py`.
Queue source: `strategy/ict-mentorship-test-queue.md`. ICT rules from `ict-notes/` (Ends series Parts 3–4; 2024/2026 lectures).

## 1. RTH opening-range gap → CE (midpoint) hit by 10:00 — ICT claim ~70%: FALSE
Gap = prior day 16:14 close → 9:30 open. CE = midpoint.
- **NQ: 55.4%** of days (2,194 days). **ES: 50.5%** (2,196). No year reaches 70% (NQ best 61.8% in 2021).
- The hit rate is almost entirely gap size: tiny gaps (<5% of ADR) ~96%, big gaps (>50% ADR) ~20%.
- **Control:** a level the same distance *away* from the prior close gets hit just as often (NQ 54.8% vs 55.4%; ES 47.7% vs 50.5%). So there is no pull toward the prior close — price simply wanders 30 minutes and touches nearby levels either side.
- Verdict: not an edge, and not useful as a directional bias. (Consistent with the earlier dead gap-fade test.)

## 2. Inside day → large-range next day — ICT claim (2024): NO EFFECT
Next-day range ÷ 20-day ADR:
| | NQ | ES |
|---|---|---|
| All days | 1.039 | 1.044 |
| After inside day (n≈260) | 1.060 | 1.056 |
| After range < 3-day avg | **0.984** | **0.969** |
- Inside days: +2% bigger next day, within noise, and the effect shrinks to ~0 in 2023–26. P(next day > 1.25 ADR) 25.7% vs 25.1% baseline.
- Compression (range below 3-day average) actually predicts a *smaller* next day — normal volatility clustering, the opposite of the claim.
- Verdict: dead as a day filter.

## 3. "Ends..." series ES model — DEAD in every version
Rules coded as ICT states: AM 9:30–11:30 / PM 1:30–3:30 NY; raid of prev-week, prev-day or prev-session high/low (AM session = 8:30–9:30, PM = 9:30–13:30); 5m MSS (close through the last 3-bar swing before the extreme); FVG in the displacement leg at/above equilibrium (shorts) or at/below (longs), searched 5→4→3→2→1m; limit at the near edge if ≤5 handles wide, at CE if wider; **4-pt stop, 5.25-pt target, never moved**; never chase (cancel if target trades before fill); one retry at the same level after price trades back beyond the FVG; one setup per day.
Tester choices: equilibrium = 50% of the displacement swing; displacement filter (when on) = MSS candle range ≥ 1.5× avg 5m range and body ≥ 50%; weekly bias proxy = prior week's candle direction; no news filter (no calendar data); costs 0.5 pt ES / 1.0 pt NQ per leg; touch fills (optimistic); same-bar stop+target = stop.

| Version | Trades/yr | Win % | Pts/trade | Avg R | R 2018–22 | R 2023–26 | Green yrs | t |
|---|---|---|---|---|---|---|---|---|
| ES base | 68 | 51% | −0.66 | −0.17 | −0.26 | +0.04 | 3/9 | −3.2 |
| ES base + ICT weekly mgmt (stop after 1 win / 2 losses) | 45 | 52% | −0.54 | −0.14 | −0.20 | −0.01 | 3/9 | −2.1 |
| ES + displacement filter | 30 | 52% | −0.57 | −0.14 | −0.18 | −0.02 | 3/9 | −1.8 |
| ES, stop/target scaled to ADR | 42 | 43% | −0.94 | −0.35 | −0.45 | −0.17 | 4/9 | −5.1 |
| ES, ADR-scaled + displacement | 13 | 41% | −0.99 | −0.43 | −0.48 | −0.28 | 3/9 | −3.4 |
| ES + weekly-bias proxy | 35 | 51% | −0.70 | −0.18 | −0.28 | +0.09 | 3/9 | −2.4 |
| NQ, fixed (stop/target × 4.1 NQ/ES 2022 range ratio) | 61 | 48% | −2.58 | −0.17 | −0.09 | −0.37 | 2/9 | −3.0 |
| NQ, ADR-scaled | 32 | 40% | −5.20 | −0.46 | −0.52 | −0.37 | 0/9 | −5.6 |

- **Before costs the base ES model is about breakeven (~0 pts/trade).** The 4/5.25 payoff needs ~48.6% winners after costs; it gets ~51% before management, but losses on retries and costs eat it. Nothing here has a positive edge that survives costs.
- The only positive pockets (ES 2023, 2024, 2026) are noise-level and flip negative in 2025.
- By pool: session high/low raids are 92% of trades; prev-day/prev-week raids are too rare to judge (8–17 trades each).
- ICT's own fixed 4-pt stop was sized for 2022 ES (~4,000). At 2025–26 prices (~6,000–7,500) it's a much tighter stop relative to normal movement; scaling it to volatility made results worse, not better.
- Caveats that would make it *worse* in reality: touch fills, CFD prices. Caveats that could help: a real news filter and a discretionary weekly bias, which can't be coded honestly.
- Spot-checked 3 random 2024 trades against raw 1m bars: fills, targets and exits match.

## Scoreboard update
| Idea | Status |
|---|---|
| RTH gap CE by 10:00 (70% claim) | **Dead** — ~50–55%, same as a mirror level |
| Inside day → large range day | **Dead** — no effect |
| Ends series ES model (4 / 5.25) | **Dead** — all 14 versions negative after costs |
| Silver Bullet 10–11 first FVG | **Dead** — best of 24 versions ≈ breakeven (t 0.5) |
| Still queued | high/low resistance filter; ES/NQ relative-strength leader; calendar no-trade filters (on the 10 AM model + noise area) |
| Survivors overall (unchanged) | Noise area NQ (confirmed); 10 AM body model (forward test) |

## 4. Silver Bullet (first FVG at/after 10:00 ET, 10:00–11:00) — DEAD (24 versions)
Coded: first FVG whose 3rd candle forms 10:00–11:00; trade in the FVG's direction; limit at near edge, must fill by 11:00; never chase; flat 12:00. Tested NQ and ES × 1m and 5m FVGs × stop at candle-1 extreme (c1) or at the FVG's far side (fvg) × target = nearest liquidity (9:30–10 range, 8:30–9:30 range, PDH/PDL, London; ≥1R) or fixed 2R / 3R. Costs 1 pt NQ / 0.5 pt ES.

| Best versions | Trades/yr | Win % | Avg R | 2018–22 | 2023–26 | Green yrs | t |
|---|---|---|---|---|---|---|---|
| ES 5m, c1 stop, liquidity target | 113 | 44% | +0.02 | +0.02 | +0.03 | 5/9 | +0.5 |
| NQ 5m, c1 stop, 3R | 168 | 38% | +0.01 | +0.01 | +0.01 | 5/9 | +0.3 |
| NQ 5m, c1 stop, 2R | 164 | 40% | +0.01 | 0.00 | +0.03 | 6/9 | +0.3 |

- Every 1m version is negative (−0.09 to −0.79R); every tight "FVG far side" stop is badly negative (t −3 to −14).
- The best 5m versions are exactly breakeven (t < 0.6) — no edge, just costs-neutral noise.
- Verdict: dead as a standalone model.

## 5. ICT filters on the two survivors (run 2026-11-18)
Survivors rebuilt on repo data (`code/ict_survivors.py`) to get trade lists. They reproduce the originals: 10 AM body model (all trades, NQ+ES) 78 trades/yr, **+0.21R** (rulebook v2: 82/yr, +0.20R); noise area NQ (k = 1.0, 30-min checks, flat 16:00) **+10.7 pts/day**, 145 days/yr (round 1: +9.6 / +15.1). Each filter was judged in both halves (2018–22 / 2023–26): a real filter must remove worse-than-average days in **both**.

| ICT filter | 10 AM body model | Noise area NQ | Verdict |
|---|---|---|---|
| Skip high-resistance days (most candle overlap 9:30–10:00, top third) | Removed days were worse in 18–22 (+0.11 vs +0.16R) but **best** in 23–26 (+0.42 vs +0.21R) | Removed days +9.6 vs +9.8 (18–22), **+16.7** vs +9.1 (23–26) | **Dead** — ICT's direction is wrong or random |
| Need a big opening gap (skip gap < 0.15 ADR ≈ his 45 handles) | Removed days as good or better (+0.19 vs +0.13; +0.29 vs +0.29) | Removed days **better** (+13.2 vs +8.4; +17.6 vs +9.6) | **Dead** — backwards |
| Skip Mondays | 18–22 Mondays fine (+0.21), 23–26 bad (−0.21) | Mondays weaker both halves (+7.7 vs +10.3; +2.0 vs +14.1) but still positive | Not reliable; noise-area Mondays are just weaker, not losers |
| Skip NFP week Wed (after 11:00) / Thu / Fri | Removed days **better** (+0.14 ≈ +0.15; +1.51 vs +0.17) | Removed days **better** (+12.3 vs +9.4; +25.7 vs +9.4) | **Dead** — the big-news days are where the trends are |
| Skip day after a US market holiday | 9 trades total — too few | 20 days, mixed (+56.7 / −12.6) | Too few to judge |
| ES/NQ relative-strength leader (Ep 28) | Days both fired same way (102): leader +0.37R, laggard +0.48R, rulebook "take NQ" **+0.53R** | NQ/ES divergence terciles show no pattern | **Dead** — keep the rulebook's "take NQ" |
| **Skip the day after a large-range day** (prior range > 1.5× ADR20) | Inconsistent (+0.22R removed in 18–22, −0.18R in 23–26) | Removed days **−1.0 (18–22) and −16.0 (23–26) pts/day** | **Keeper for the noise area only** |

### The one keeper: noise area, skip the day after a big-range day
- Thresholds 1.25–2.0× and ADR10 vs ADR20 (8 settings): skipped days averaged **−14 to +6 pts/day** (≈ no edge) vs +11 to +14 for kept days; kept-day t rises from 3.6 to 4.1–4.7.
- At 1.5× ADR20 (1 MNQ): **$/yr $3,102 → $3,397, max drawdown −$4,336 → −$2,360**, worst day −$682 → −$621. Skips ~24 days/yr (16%).
- Honest read: the skipped days aren't reliably *losers* (their average isn't statistically below zero); they simply have no edge, so skipping them cuts drawdown roughly in half for free. ES noise area shows the same tilt (skipped −0.4 vs kept +1.6 pts).
- Single-path drawdown number — treat as indicative. Worth adding to the noise-area rules: **"If yesterday's range was more than 1.5× the 20-day average range, don't trade the noise area today."**

## Final scoreboard (ICT mentorship queue, all 7 items done)
| Idea | Status |
|---|---|
| RTH gap CE by 10:00 (70%) | Dead |
| Inside day → large range day | Dead |
| Ends series ES model | Dead (14 versions) |
| Silver Bullet | Dead (24 versions, best ≈ breakeven) |
| High/low resistance filter | Dead (backwards in 2023–26) |
| ES/NQ relative-strength leader | Dead (rulebook "take NQ" is better) |
| Calendar no-trade rules (Monday, post-holiday, NFP week) | Dead or too few days; NFP-week days are actually the best days |
| Day after large-range day | **Keeper for noise area NQ** (drawdown ≈ halved) |

## 6. Silver Bullet in the lunch hour (run 2026-11-19) — DEAD, worse than 10–11
Same rules and 24 versions as section 4, window moved; flat 2 h after window start.
| Window | Best version | Trades/yr | Avg R | Green yrs | t | Versions positive |
|---|---|---|---|---|---|---|
| 12:00–1:00 PM NY | NQ 5m, c1 stop, 2R | 162 | +0.00 | 5/9 | +0.1 | 1 of 24 |
| 1:00–2:00 PM NY (= 12–1 Texas) | NQ 5m, c1 stop, 2R | 155 | −0.09 | 1/9 | −2.4 | 0 of 24 |
- Every ES version loses in both windows (−0.11 to −0.84R). All 1m versions and all tight "FVG far side" stops are badly negative.
- Lunch is ICT's own "don't trade" zone (noon–1:00 NY), and the data agrees: midday gaps don't follow through.
