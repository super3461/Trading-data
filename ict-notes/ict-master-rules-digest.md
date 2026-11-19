# ICT Mentorship — Rules & Gaps Digest (condensed from the master notes)

Source: Shaun's full "ICT Mentorship Study Notes" master file (4 MB, ~566 videos / ~437 hours: 2022, 2023, 2024 mentorships, 2025 Lecture Series, 2026 SMC Lecture, Market Maker Primer, "Ends..." series, 2016–17 Core Content). Imported Nov. 18, 2026.

What this file is: only the parts a ruleset/backtest needs — every series synthesis, cross-episode pattern section, wrap-up, "stated rules vs gaps" block and gaps list, kept word-for-word. Per-episode walk-throughs (chart examples, narrative) were dropped because the full file is too big for the project (4 MB vs ~0.6 MB free). Shaun keeps the full master file; ask him to re-attach it when a specific episode's chart detail is needed.
Companion docs: `video-notes/ict-mentorship/ict-2022-eps-1-15.md` (full detail, 2022 Eps 1–15) and `ict-2022-ep-28.md`. Test queue built from this: `strategy/ict-mentorship-test-queue.md`.

All performance figures quoted are ICT's own claims, unverified. "UNCLEAR" marks garbled transcript passages — do not resolve by guessing.




## 2022 ICT Mentorship


### Episode 5 — Episode 5, "Intraday Order Flow & Understanding The Daily Range" (46:03, Feb 1, 2022)

Futures mechanics: ES/NQ/YM contracts Mar/Jun/Sep/Dec, codes H/M/U/Z, expire the 3rd Friday, roll ~1 week before, trade the front month / largest open interest; check the CME site; TradingView free, set to New York time. Daily range layout: vertical lines at 8:30am, noon, 1pm NY. Morning 8:30am–noon (preferably in before 11am); noon–1pm NO TRADE (lunch); afternoon from 1pm, especially the 1:30pm macro; close acceleration 3:50–4pm (market-on-close orders). 15-min is the "bellwether" timeframe for key highs/lows, imbalances and OBs. Swing high = a candle with a lower high on its left AND right; swing low = a candle with a higher low on its left AND right; the close is irrelevant to the swing definition. Liquidity sits above/below those swings; the swings before 8:30am are the most significant/obvious. Transpose 15-min levels down to 5-min, then 3/2/1-min for entry. Three Drives pattern: 3 progressively higher swing highs pressing into an old high (or lower lows), each run collecting liquidity — from Larry Connors / Linda Raschke, "Street Smarts". Displacement — KEY CONCEPT: an obvious, energetic move, no doubt; after an old high is taken, look for displacement down below a swing low, then an FVG, then short on the retrace into the FVG. A weak/lethargic move is NOT displacement. If there is no stop hunt, the alternative is a sudden displacement + FVG alone. Afternoon: same logic from 1:30pm — first swing high/low after 1:30, wait for a stop hunt (swing low violated), then displacement up = a Buy Program (algorithms spooling, continuously offering higher prices) — buy the sell stops below the low, expect the high above to be taken out; or displacement up + FVG retrace = buy. Only those two patterns; no breakers/OBs needed in this stripped model. Daily bias: is the daily candle expanding higher or lower? If bullish, look for afternoon continuation in the same direction as the morning. Measured move: the afternoon can duplicate the morning move (e.g. 200 pts morning + 200 afternoon = 400-pt range) or consolidate then trend. Afternoon close: MOC orders 3:50–4pm accelerate the direction. Live NQ example, Feb 1: 1:30pm swing low, relative equal lows, FVG left behind, displacement down then rally, buy stops above relative equal highs; demo account shown for teaching, also traded live that day. Futures are cleaner / more predictable than FX in his view, except around news/volatility — then stand aside; it may take a day/week to smooth out. Homework: go back through charts and describe each day — morning trend bullish/bearish/consolidation, and what the afternoon did (reverse / continue / measured move). Do not micro-scalp a handful of ticks with many contracts; risking a lot for a little move = no understanding of the daily range.
Connection to Shaun: this is the daily-range / session-timing backbone of Shaun's macros — 8:30 open, lunch dead zone, 1:30pm afternoon macro — and Displacement is now a named, testable filter (energetic vs lethargic).

### Cross-episode patterns (Episodes 16–27)

1. **One model, repeated everywhere.** Every episode uses the same skeleton: daily bias → liquidity pool as the draw → Judas swing / manipulation around an opening price → displacement → MSS → FVG entry (top-down 5→1-min) → target the nearest liquidity pool. FX (Eps 17, 18), DXY (Eps 19–21), ES (Eps 16, 19, 21–22, 25–26) and NQ (Eps 22–24, 27) are all traded with it. ICT's claim is that the model is universal across markets; the differences are only session times and which opening price governs.
2. **The opening-price system hardens into a rule set.** Midnight NY opening (London framing) vs 8:30am NY opening (NY session framing). Bearish: want price above the opening first. Bullish: want price below it first. If price is below BOTH and you are bullish, that is deep discount; if the midnight opening is below where price trades at 8:30, use the 8:30 opening. In FX, use the lower of the two when bearish. When price cannot rally above EITHER opening (Ep 21), the market is extremely heavy/light and the textbook entry will not come.
3. **Two FVGs stacked = enter the lower, stop above the upper.** Stated in Eps 16, 18, 21 and 22, with live examples. This is one of the most repeatable, ruleset-ready rules in the slice.
4. **Order block, corrected and re-corrected.** Eps 18 and 22 hammer the same point: an order block is a SERIES of same-direction candles PLUS an imbalance — not the last candle before the move, not supply/demand. Entry is at the lowest (bearish) / highest (bullish) candle of the series, and the higher-timeframe parent FVG can cut the series short (the last candle may never be traded to).
5. **OTE 62–79% and the premium-only rule.** Eps 19, 22 and 25 give the entry zone (62–79% retracement, bodies) and the hardline filter (short only at/above the 50% equilibrium of the displacement leg). Together they turn "buy discount / sell premium" into measurable levels.
6. **SMT graduates from hint to named concept.** Ep 7 only hinted at ES/NQ divergence; Ep 22 names SMT, defines it (correlated markets diverging at a high/low), shows how to plot it (overlay, compare high-to-high), and uses it as confirmation of distribution. It is still a confirming input, not a standalone trigger — no threshold or failure rule is given.
7. **Sweep vs run, and the false breakout.** Ep 20 (EURUSD above the prior week's high = false breakout because DXY hit its level) and Ep 23 (sweep = shallow poke + reverse; run = through + continue) give Shaun vocabulary to distinguish a liquidity grab that reverses from one that continues. Ep 24 adds the discipline: a run without displacement is not a setup at all.
8. **Counter-trend is the same model, not a new one.** Eps 26 and 27 both trade against the daily bias using identical pieces — the difference is the CONDITION: the opposing liquidity must already have been taken, with a lack of follow-through (Ep 26), or a week-long move into Friday squaring (Ep 27). No stop or sizing rule is given for counter-trend trades in either episode — a gap for any future ruleset.
9. **Multiple setups per session, but a cap and a unique model.** Ep 16 caps it at 2 morning + 2 afternoon trades; Eps 16, 22 and 23 all stress that different traders will take different setups from the same move and that is correct — find the ONE setup that repeats for you ("your unique model") rather than trading every FVG.
10. **Risk and discipline rules that repeat.** 1% max risk, preferably 0.5% or 0.25% while learning (Ep 20); one contract / lowest realistic leverage in demo, goal to double the account (Ep 19); no new entries in lunch, no overnight/weekend holds, typical hold 90 min–2 h (Eps 16, 21); pull unfilled limit orders by 11:30am (Ep 18); don't trade on a phone for entries (Eps 18, 27); if the chart is sloppy/consolidated, trade nothing (Ep 19); if the setup never forms, that is the model working, not failing (Ep 24).
11. **Pyramiding template.** Biggest position first, then smaller adds at logical levels (order block, FVG), bulk off at the first liquidity pool, runner for the best case; stop to breakeven once funded (Eps 16, 22, 26). Never add increasing size.
12. **The self-talk / backtesting method is taught as a skill in itself.** Eps 16, 19 and 27 all teach annotating hindsight charts in positive language as if the move was foreseen, to build "pseudo-experience". ICT is explicit that this is self-deception with a purpose (his framing). Whether Shaun adopts it is his call — but the annotation habit itself (levels, times, what formed, what did not) is what makes a future ruleset possible, and it is assigned as homework in some form in nearly every episode.
13. **Claims to treat as HIS claims, not verified results.** Live account "over $51,000" (Ep 16); +51% in 2 weeks was Ep 7, not this slice; $100,000 paper account to $354,000 in ~a week (Ep 27); "over $5,000 hypothetical" in the Ep 26 tape-reading example; ~$12,000 "could have" been made on Apr 27 (Ep 21); DXY 99.92 call landing (Eps 19–20) — the call and the outcome are both on the record in the transcripts, but the precision ("within 2–3 pips, sometimes right on the low") relies on methods he explicitly withholds. None of these are verified results and none should be used as return expectations for Shaun.
14. **Gaps left open for a future ruleset.** No fixed stop-loss distance (only "above the FVG candle / above the swing high / above the upper FVG"); no position-sizing formula beyond fixed-percentage risk and micro-vs-mini guidance; no SMT threshold/failure rule; no counter-trend entry condition beyond narrative judgement ("lack of follow-through", "Friday squaring"); no rule for which of several stacked targets (order-block low vs body vs mean threshold vs high; swing-projection SD levels) to pick when they disagree — ICT says pick the easiest / nearest, but that is judgement, not a formula; the "fine-tune the low of the day" methods are explicitly withheld (Ep 20); full order-block theory is withheld for his books (Ep 19).

### Emerging model (synthesis of Episodes 1–15 only — NOT ICT's finished model; later episodes may change it)

1. Ask Daily Bias first: will the daily range expand higher or lower than the open? What is the draw on liquidity (old high/low, or an FVG to rebalance)?
2. Wait for the liquidity run (stop hunt) in the opposite direction, ideally at a Killzone / macro time (8:30–11am NY morning; 1:30pm afternoon; Forex London 2–5am, NY 7–10am).
3. Require Displacement — an energetic move — then a Market Structure Shift.
4. Find the FVG between the displacement high/low (top-down 5→1-min, stop at the first one; if none, no trade).
5. Enter on the retrace into the FVG (limit), stop beyond the FVG/displacement candle (Ep 6: above candle 1's high while learning; Ep 13: below the OB candle's low for longs).
6. Trade in premium for shorts / discount for longs (50% equilibrium); target the closest objective — internal FVG / old low-high first, external liquidity second.
7. Take a partial, do not trail the stop aggressively, only roll it after a significant intermediate low/high is taken out.
8. Do not trade lunch (noon–1pm NY); do not chase an overnight run — skip the morning and wait for 1pm; after a big win, do not rush back in.
9. Journal every setup with: time MSS→FVG retrace, time entry→target, heat/drawdown, entry candle high/low as alternative fill.
10. Risk: his figures are his own (max ~4.5%, comfortable ~3–3.5%, beginners 0.25–1%); micros for learning; $10,000 minimum for an NQ mini in his view; demo for at least 6 consistent months before live, in his framework. These are ICT's stated numbers, not recommendations — flag them as such when building a ruleset.

Concepts NOT yet taught in Episodes 1–15 (do not build rules for them yet): SMT is only hinted at via ES/NQ/Dow divergence in Ep 7 (not named as a formal concept); the Breaker is mentioned once in Ep 10 (taught in his free lessons, not developed here); OTE levels are referenced but not taught in detail; COT is explicitly excluded; "tape reading" is in the title of Ep 26, not yet covered. UPDATE after Episodes 16–27: SMT is now formally named and demonstrated (Ep 22, NQ higher high vs ES lower high ~2:30am Apr 29, 2022); OTE 62–79% is now taught in detail (Eps 19, 22, 25, body-to-body, wick extremes only on FOMC); tape reading is covered (Eps 26–27); the premium-only hardline rule (short only at/above the 50% equilibrium of the displacement leg) is now stated (Ep 25); the Breaker is still only mentioned, not taught; COT remains explicitly excluded. UPDATE after Episodes 29–41: the Breaker is now formally defined (Eps 37, 39); Power of 3 is named and defined (Ep 37); SMT is formally defined with a TradingView compare-chart how-to (Eps 29, 35, 38); risk management is now taught in full (Ep 41: 1% rule, sizing formula, halving risk after losses, systematic stop movement — 25% trim at 50%-to-target, breakeven at 75%); Caleb's simplified 5-point model (Ep 39) is the most ruleset-ready version in the series; daily-bias rules are now stated (Ep 40: weekly expansion + economic calendar, trade only the sweet spots). The 2022 Mentorship is now complete — all 41 episodes covered (Ep 28 watched Nov. 18, 2026; silent video, notes from on-screen visuals only).

### Cross-episode patterns (Episodes 29–41)

1. **The day always starts with a liquidity target, stated before the open.** Every episode: ICT names the pool (a relative-equal high/low, an old low, a round number like 4,000/3,805, previous day's high/low) on Twitter before 9:30, then watches price go there — or fail to. The target is the bias; the FVG/MSS is only the entry.
2. **SMT is the confirmation tool, used in 6 of 13 episodes (29, 34, 35, 38, 40, and by reference in 39).** Always the same read: correlated markets disagree at a low/high → the one that refuses to go lower is under accumulation. How-to (Ep 35/38): TradingView Compare, plot on LOW when comparing lows. Never an indicator.
3. **Lunch is a decision point, not a dead zone.** Two opposite patterns, both taught: (a) consolidation into lunch → sweep the lunch lows/highs after lunch, then continue (Ep 30, Ep 32's 3–4pm variant); (b) retracement into lunch → fast market, works through lunch, buy the discount FVG during lunch (Ep 38). Which one applies depends on whether price consolidated or retraced into noon.
4. **3–4pm is the second engine.** Ep 32 (consolidation day → run one side → back to mid-range), Ep 39 (market-on-close macro most days), Ep 41 (PM session 1:30–4pm). The close is where the daily range gets completed.
5. **"No setup" is a result, not a failure.** Repeated in Eps 29, 30, 32, 38, 41: price sells off with no FVG/MSS = no trade; bias objective fails = no loss, just no trade; wrong on the level but right on the middle of the move = still profitable. Discipline is framed as the edge.
6. **FVG is the entry level; support/resistance is explicitly rejected.** Eps 33, 38, 39 hammer this: old lows don't act as resistance — the FVG at the break does. If there's no FVG, there's no level. And FVGs don't need to fully fill (Ep 38 vs Chris Lori).
7. **Time gates everything.** 8:30 (news), 9:30 (equities open), 10–11am (London close profit-taking), noon–1pm (NY lunch), 1:30pm (PM session), 3–4pm (close). Ep 39 makes it doctrine: time first, price second; a level without its time is useless.
8. **Partials + stop management, not home runs.** Every trade shown takes partials at logical levels (old highs/lows, FVGs, mid-range) and moves the stop systematically (Ep 41's 25%-at-50% / breakeven-at-75% rule). "You don't need the absolute highest high and lowest low."
9. **NFP/FOMC weeks have their own rules.** Done by Wednesday (Eps 36, 37); don't trade NFP Friday — study it; FOMC weeks are choppy/range-bound (Ep 34); Powell speaking = quiet day before, volatile at 2pm (Ep 29).
10. **The teaching arc moves from pattern → narrative → money.** Eps 29–37 are mostly live trade reviews demonstrating the Ep 1–15 model plus SMT/breaker/Power of 3. Ep 38 teaches bias-changing and narrative. Ep 39 teaches the simplified Caleb model (the most ruleset-ready material). Ep 40 teaches daily bias + calendar. Ep 41 teaches risk/stop management and closes the model.

### 2022 Mentorship as a whole — synthesis

> **Coordinator note (Nov. 18, 2026):** helper H8 wrote this synthesis from Episodes 1–15 (secondhand summary) and 29–41 (studied first-hand); Episodes 16–27 were covered separately by helper H7 and are compiled into the master notes above — read the whole 2022 section, not this synthesis alone, for the complete picture of all 41 episodes.

> **Scope label:** this synthesis is built from (a) the Episodes 29–41 transcripts studied first-hand here, and (b) the Episodes 1–15 summary supplied as secondhand context by the parent agent. Episodes 16–28 were NOT studied by this session — anything about them is unknown here, not a finding. Do not treat this synthesis as a complete account of all 41 episodes.

**The complete model as it stands after Ep 41:**

1. **Weekly/daily bias (Ep 40 + Ep 1–15 context).** Weekly chart: which way is the range likely to expand — toward an old high/low or an imbalance? Daily bias (Ep 1–15): will the daily range expand above or below the open? Only expect a bias on days where a high/medium-impact news event lines up with the weekly direction (Ep 40). No bias expected on other days — permission not to trade.
2. **Liquidity target / DOL.** Name the pool before the open: relative equal highs/lows, old daily/weekly lows/highs, previous day's high/low, round numbers, unfilled gaps, daily FVGs. Price is drawn to the nearest pool.
3. **Power of 3 (Ep 37/38/39).** Each day (and each session) runs accumulation → manipulation (Judas swing / stop-run) → distribution (the real move). Bullish day: open at NY midnight → drop to the low of the day → rally. Bearish day: open → rally to premium → drop. London often makes the daily low (~70% claim, Ep 40, unverified).
4. **SMT confirmation (Eps 29/35/38/40).** ES vs NQ (or correlated forex pairs): disagreement at a low/high = accumulation/distribution. Compare chart plotted on lows (bullish) — highs implied for bearish, not explicitly taught.
5. **Entry — the model (Ep 1–15 context + Eps 29–41 refinements).** Liquidity run → displacement (must leave an FVG; the FVG must sit above 50% of the displacement leg for a short, below 50% for a long — Ep 29) → MSS (intraday) → retrace into the FVG → enter (ideal, close-proximity, OTE 62–79% — Ep 41 uses 62–70% in its example, unresolved) → stop below/above the swing low/high or the FVG extreme. Entry variants (Ep 38): OTE, turtle soup, FVG-below-50%, buy-stop above the swing high. A swing-high/low (3 bars) after the FVG can be the trigger (Ep 31). No displacement = no trade even with an FVG (Ep 41). No FVG between displacement high/low = no trade (Ep 1–15).
6. **Order blocks & breakers.** Order block = a series of same-direction candles, entry at its opening; sensitive areas are its low, open, and 50% mean threshold (Ep 35). Breaker = a failed swing (low–high–low / high–low–high); the middle extreme extended in time becomes the level (Ep 37/39).
7. **Premium/discount & targets.** 50% equilibrium splits the dealing range; trade from discount to premium (longs) or premium to discount (shorts). Measure the fib on the impulsive leg IN the direction you trade (Ep 34). Targets: nearest liquidity pool, previous day high/low, mid-range on chop days (Ep 32), unfilled gaps, daily FVG. Take partials at each logical level.
8. **Time rules.** 8:30 news, 9:30 open, 10–11am London close (~80% off in forex), noon–1pm NY lunch (sweep or fast-market retracement), 1:30–4pm PM session, 3–4pm close macro. No lunch trading (Ep 1–15) refined by Eps 30/38. NFP weeks: done by Wednesday NY session; never trade NFP Friday (study it). Skip the morning after an overnight run, wait for 1pm (Ep 1–15).
9. **Caleb's simplified model (Ep 39) — the most ruleset-ready version.** 8:30 or 9:30 (or 1:30pm) only; bias + liquidity target; Judas to premium; FVG short/long after displacement; 5-point target on ES; one live trade per day; demo the rest. Gaps for a ruleset: stop placement, FVG selection rule, displacement definition, sizing beyond the 1-contract example.
10. **Risk & trade management (Ep 41).** 1% risk/trade; size = (equity × 1%) ÷ stop distance ÷ $/point (micro contracts if a mini doesn't fit); halve risk after each loss until 50% of the loss is recovered (floor 0.25%); stop trims 25% at 50%-to-target, breakeven at 75%-to-target; always a hard stop; partials at static 15–20 points when risking 3–4.5%. Commissions excluded from his math — a ruleset must add them.
11. **Journaling (Ep 37 + Ep 1–15 context).** Annotate charts after the fact, log time-to-retrace / time-to-target / heat, phrase observations as if you saw them beforehand, positive factual self-talk only, review weekly and monthly. Backtest by collecting examples from old data (Eps 33/39/40).

**Honest gaps across the whole series (what a ruleset still needs):**
- No exact displacement definition (how many points/how fast/which timeframe confirms it).
- No universal stop rule (below swing low? below FVG? below the breaker? — varies by episode).
- OTE range inconsistent: 62–79% (Ep 38) vs 62–70% (Ep 41).
- No rule for which FVG to use when several exist (first? deepest? highest timeframe?).
- No rule for when to use 1% vs 2% vs 3–4.5% risk.
- SMT: no threshold for how much divergence counts; bearish comparison (highs) implied, not taught.
- "Close proximity" entries have no distance limit.
- Breaker selection: which swing's middle extreme counts when several exist?
- All performance figures (son Caleb's account growth $2,810 → $18,300+, ~400% in ~4 weeks; ICT's own $5M MT4 run; 1%/day "easy" for seasoned traders; London low 70%) are **ICT's claims, unverified** — record them as claims, never as results.
- ICT states all shown trades are paper/demo ("demo baller") and not trade advice; viewers are told not to trade live while learning.

**What Episodes 29–41 add that Episodes 1–15 did not have:** SMT formally defined + how-to; breaker formally defined; Power of 3 named; mean threshold; Sunday gap as a weekly level; lunch sweep vs lunch retracement (fast market); 3–4pm close model; mid-range target on chop days; outside-day read; bias-changing/narrative; Caleb's 5-point model; daily-bias calendar rules; London-close 10–11am rule; risk halving after losses; systematic stop-movement rule; the fib-leg measurement correction; FVG-doesn't-need-to-fill; "no displacement = no trade."


## 2023 ICT Mentorship


### Cross-episode patterns (for later ruleset work — all from the transcripts above)

1. **Daily volume imbalance is the recurring HTF draw.** Ep 01 (ES 4H imbalance), Ep 02 (daily imbalance above, ~3920), Ep 03 (NQ daily wicks-only imbalance, 11075.50), Ep 05 (ES Dec 15 close → Dec 16 open imbalance). It is always rooted to specific candle opens/closes and must be on the chart at all times, visible on all timeframes.
2. **BISI/SIBI terminology is now fixed.** Ep 03 gives the formal definitions; Ep 01 and Ep 05 use the terms. A BISI is a buy-side imbalance (up candle FVG); a SIBI is a sell-side imbalance (down candle FVG). Neither is a liquidity void — a real liquidity void is an actual gap with no trading.
3. **Consequent encroachment (50% of a FVG) and mean threshold (50% of an order block)** are the two "halfway" reference points, introduced in Ep 02 and used in every episode after.
4. **Breakaway gap vs measuring gap** (Ep 03): a gap that stays open vs a gap in the middle of a move used to project the target. Which one a gap is can only be judged in real time by whether price trades back into it — no advance rule is given.
5. **NFP week / FOMC = do not trade** (Ep 03, Ep 05). Trade Mon–Wed only in NFP weeks; demo NFP if you want to study it.
6. **Midnight NY open** (Ep 05) is the daily opening price the algorithm uses — a new filter not mentioned in Ep 01–03.
7. **Relative equal highs/lows = liquidity pools** in every episode (3864, 11048, 3876.25, 3814.50, 3822.50). "Smooth edges like to be made jagged" (Ep 05).
8. **Trade management is consistent:** pyramid into FVG dips, move stop to breakeven after liquidity is run, peel partials one at a time at each liquidity level ("running down equity"), never widen a stop, be done by 3pm if the target is hit.
9. **Deliberately withheld:** full order block theory ("it's not the last down-closed candle... I purposely left things out") and rejection-block construction are not defined in this slice; both are flagged as book/advanced material.
10. **SMT appears in two forms:** intermarket relative strength (NQ vs ES, Ep 03) and same-instrument divergence (ES vs MES, Ep 05).

**For:** Shaun Mansion (discretionary ES/NQ futures day trader)
**Source:** Full video transcripts only — no titles, descriptions, or other YouTubers' summaries used.
**Status:** Study material. Shaun has NOT decided whether this becomes a backtest ruleset, so notes are structured for ruleset-building later: per-episode concepts, stated rules, chart examples, honest gaps.

### Cross-episode patterns (Episodes 7–12)

**1. Levels first, entries second — every episode, same workflow.**
Each review starts from the daily/weekly chart (old closes, wick midpoints, old highs/lows, 3-day high/low matrix), publishes 2–4 specific prices, and only then drops to the 1-min chart for entries. The entries are always the same small set: FVG dip, order-block touch, IOFED one-tick touch, breaker retest. Nothing in these six episodes adds a new entry pattern beyond the "unicorn" (FVG inside a breaker after a liquidity sweep — Ep 7).

**2. The 50% line is the whole game, but there are now two of them.**
CE (50% of a FVG or a wick/gap) and mean threshold (50% of an order block) are used constantly — as targets (3959.75, 3982.50, 4043.25), as stop lines (Ep 9), as invalidation lines (3977.75, 3961.75), and as "failure to get there = trade the other way" signals. Ep 12 finally names the distinction explicitly (gap theory vs order-block theory) but defers the full teaching.

**3. The session map is getting fuller.**
Midnight open → London open killzone (2–5am) → 8:30 open → 9:30 open → 9:50–10:10 macro → 10am–noon opposite-end-of-range window → London close (~noon) → 1:30pm open → 3–4pm last-hour macro → 4:15 close. Episodes 7–12 add the 9:50–10:10 macro, the 10am–noon window, and the 1:30pm open to the map from Eps 1–6.

**4. "Neutral" and "gun to my head" are process, not waffle.**
Ep 10 makes it explicit: when there's no setup, the correct position is to wait (neutral = waiting for more information, usually the 9:30 open) — but a forced lean is still given. Ep 12 repeats the posture ("I might be wrong and I'm completely comfortable being wrong"). For Shaun's journaling, this is a usable rule: *no clear setup = no trade, and say so in the journal rather than forcing one.*

**5. Turtle soup / Judas swing is the preferred fade, in both directions.**
Ep 7 (sell model), Ep 10 (wanted turtle soup above Tuesday's high, didn't get it, so no big short), Ep 11 (buy model), Ep 12 (sold the Judas swing high on ES 1-min; faded the NQ three-drive). The shape is always the same: sweep the obvious pool → fail → displace the other way. The discipline note from Ep 10 is the important one: if the sweep doesn't print, don't take the trade.

**6. MSS refined twice.**
Ep 10: only the *right* swing low counts (the one that made the new high). Ep 12: a shift never requires a *close* through the level — a wick through is enough. Together these are the two most ruleset-ready refinements in this slice.

**7. Partials and exits are about liquidity, not perfection.**
Ep 9: take the bulk off at the pre-published objective (4030). Ep 10: take partials 0.5–1 point *above* the exact FVG low because the exact low is only touched for a second. Ep 7: ICT's own stop got tagged before the target — he reports it rather than hiding it. The through-line: exits are placed where orders can actually fill.

**8. What ICT will not teach (still gaps after 12 episodes).**
- Full order-block theory (reserved for his book).
- Rejection-block construction (named, levelled at 4038.75, never defined).
- The "Enigma" algorithm itself (explicitly never to be taught).
- The complete CE-vs-mean-threshold distinction and the premium-becomes-discount inversion (both deferred to later in 2023).
- A mechanical rule for which candle is *the* order block/breaker when several overlap (shown by example only).
- Any rule for which equal highs/lows count as a liquidity pool ("my eye jumps right to them").

**9. Recurring claims to keep labelled as claims.**
- "To the tick" precision on multiple levels (4030.75, 3961.75, 3943.75, Jan 10 high = Jan 18 low).
- Student "Paladin" withdrawing $250k+ through prop firms (Ep 7).
- His own +$10,400 single trade at 1.2–1.3% risk (Ep 9).
- HFT firms using IOFED because he taught it (Ep 10).
- Forex brokers "cannibalising" tight stops, making futures the only precise market (Eps 7, 9, 10).
- The algorithm being "controlled/manipulated" rather than driven by buying/selling pressure (Ep 10). This is ICT's framing; the observable content (levels, timing, patterns) stands on its own in the notes above.

**10. Homework tally for this slice.**
- Ep 7: none. Ep 8: Fib 1.5 projection exercise on EUR/USD (low→high, check 1.5 vs the 10am–noon closing price). Ep 9: none. Ep 10: none formal (study tweets + backtest the levels). Ep 11: none formal (re-watch, annotate levels). Ep 12: find two five-handle runs before noon on the 1-min (one worked example given: FVG candle → 3982 buy-side).

---

*End of notes — Episodes 7–12. Next slice: Episodes 13+ (for later). Episode 4 (2023) is now covered — browser watch Nov. 18, 2026 (see its section above).*

## Slice summary — what's new in Eps 13–24 (for the coordinator)

**New named concepts:** Intermediate-term / short-term / long-term lows (ITL/STL/LTL); Fib standard-deviation projections for the high of the day; the PM session reversal model + the 2:00 macro; inversion FVG; PD array matrix with a 20-day lookback; institutional order flow entry drill (IOFED) defined as a swing low inside a BISI after MSS after a liquidity hunt; propulsion block; volume imbalance vs liquidity void (sharpened); balanced price range (defined: both sides delivered + midpoint + leaves the range); "soft bias"; "priming"; "maximum carnage" (event-day thinking exercise); low-resistance vs high-resistance liquidity runs; the lunch macro 10:50–11:10am; Seek and Destroy (market profile); close-proximity entries (no breaker retest needed); mitigation-block re-entry; the 10-handle-potential filter for 5-handle trades; "cut bait" 2–3 minute time filter; FOMC two-stage rule (2:00 fake / 2:30 real, tradeable after ~2:45).

**Most ruleset-ready material:** Ep 22's FVG-picking procedure (buy-side taken → displacement → MSS → above-equilibrium FVGs only → prefer volume imbalance + bearish OB confluence → stop above the OB's mean threshold, e.g. 4132.00 for a 2-handle stop) and its premium/discount pyramid cutoff (stop adding once price crosses the discount midpoint of the displacement leg); Ep 15's PM reversal model (objective hit → CE rejection → swing-low break → short the return to the FVG, stop above the FVG high, target lunch-hour lows); Ep 24's binary entry choice (CE for highest probability vs IOFED low/one-tick-below for the easiest fill) plus the 10-handle-potential filter.

**Honest gaps carried forward:** Rejection-block construction still not defined; which earlier breaker counts as "the original" is judgement; the three 3–4pm macros are promised but not taught; the Fib standard-deviation settings are shown, not stated; Ep 23 (tape reading, Feb 7) is now covered by a browser watch Nov. 18, 2026 — it is a livestream setup/test, not a structured lesson; the "pink box / not a bearish breaker" explanation from the FOMC episode is deferred by ICT himself ("I'll teach you"); no position sizing is stated for most examples beyond the 6-4-2-1 / 6-3-1 pyramid shapes and the "2% is too high for someone new" comment.

---

## Cross-episode summary (Eps 25–30)

**New concepts introduced in this slice (not in 2022 or 2023 Eps 1–12):**
1. **NWOG as a magnet and weekly fair value** — Friday close vs Sunday open, three levels (top/midpoint/CE/bottom), extended all week; repeated returns to it = consolidation, trade nimble. Daily 5pm→6pm gap works the same way over 12–16 hours. New-day (9:30) opening gap is the same idea intraday.
2. **Liquidity void, corrected** — only NWOG and new-day opening gaps are true voids (no trading inside). A FVG/SIBI is NOT a void; trading did happen there, one-sidedly. ICT corrects his own earlier loose use of the term (Ep 28).
3. **Wick levels** — CE (midpoint) of a wick; the quarter-of-the-wick level (25%); short stubby wicks (low probed to CE but not through) vs long wicks (failure to reach CE = very bearish). The 25% level is found by Fib on close→high, then Fib on that 50%→close.
4. **Balanced price range** — a price range traded in both directions (paint roller / lawn mower, "no Mohawks"); its midpoint is the mean threshold; price may retrace to halfway, rarely all the way back. An FVG is the opposite: a pocket never traded, which price seeks to fill.
5. **Low- vs high-resistance liquidity runs** — the central trade-selection filter of this slice. Low resistance: fast, clean, straight to target, instant feedback. High resistance: choppy, slow, grinding, wearing. Only trade low resistance; pre-CPI / pre-NFP / Fed-speaker days are high resistance by nature.
6. **Propulsion block** (Ep 27) — the last up/down-close candle before displacement; retracement must not pass its midpoint if the move is genuine.
7. **IOFED** (Ep 29) — Institutional Order Flow Entry Drill: a partial retracement into a FVG (not reaching CE) that leaves the gap open; a bullish/bearish signature, not a full fill.
8. **Breakaway gap** (Ep 29) — a FVG left open after displacement; price has no interest in repricing it yet.
9. **Standard deviation targeting** (Eps 26, 29, 30) — Fib from swing low to swing high (wicks allowed for measurement) projecting -0.5 / -1 / -2 / -3 SD; explicitly replaces classical Fib ratios for ICT.
10. **FVG gradient / quarters** (Ep 30) — split a FVG into low / 25% / CE / 75% / high; bullish = hold in the upper quarter; entries at the high, the midpoint between high and CE, and the CE; stop below the FVG low.
11. **Last-hour macro 3:15–3:45** (Eps 27, 30) — run on the highs/lows; fund stops sit several handles beyond old highs (up to ~10); a run that happens early (before the last 10 minutes) behaves differently from one on time; worked example Feb 13: MSS by 1 tick → order block → volume imbalance → SD target 4150.00, hit 4150.25.
12. **Opening range defined** (Ep 30) — 9:30–10:00 (~30 min); judge willingness to reprice to the previous session close; gap down + no return = extremely bearish.
13. **Previous session close as a level** (Ep 30) — toggle to regular trading hours, mark it bold, toggle back to electronic hours.
14. **Four weeks of NWOGs on the chart** (Ep 30) — the "x-ray view"; ICT claims a whole model could be built from this alone.
15. **Turtle soup named in passing** (Ep 30) — DXY piercing its Feb 9 low then rejecting; no definition given here (already covered in Eps 1–12).
16. **SMT across instruments** (Ep 30) — EUR/GBP, DXY/EUR, YM/NQ live divergences; always short-term, needs confirmation.

**Rules that harden into backtestable form (candidate ruleset material):**
- MSS = 1-tick pierce of a swing high/low (no close required). Repeated in Eps 26, 29, 30.
- Trade only low-resistance runs; 1-min chart: movement expected within 10 minutes of entry.
- Don't add to a position once price crosses equilibrium of the dealing range into discount (short) / premium (long).
- Pyramiding: largest size first, then half, then smaller — never inverted pyramid.
- Don't trail stops up (no threshold given yet — promised later in the year).
- Propulsion-block midpoint rule; order-block mean-threshold rip-through test; FVG upper-quarter hold test.
- CPI / NFP / FOMC days: no trading before the release; day-before expectations low, risk paired back.
- Close the session when the morning objective is hit; don't force afternoon trades (FOMO discipline).
- Preserve capital first; kill a trade when it shows you something you don't want to see rather than waiting for the stop.

**Honest gaps / unresolved items for a future ruleset:**
- No complete entry/stop/target triple is given for any setup in this slice — ICT is tape reading, not trading, in Eps 26–30. Entries are described as hypotheticals ("you would have…").
- IOFED, the FVG gradient entries, and standard-deviation targets all lack a fixed selection rule (which swing to anchor, which SD level is the target, which of the three FVG entries to take).
- The "three PD arrays" comment (Ep 27) is garbled and undeveloped — do not use as a rule.
- The 10:50–11:10 macro's full teaching (when it forms, when to ignore it) is promised but not delivered in this slice.
- The OTE 62–79% vs 62–70% inconsistency from 2022 is not addressed here.
- Ep 27 (8,037 words, ~112 wpm) and Ep 30 (14,746 words, ~133 wpm) run below the ~160 wpm expected density — long silent live-watching stretches; some chart action has no spoken content.

---

## Cross-episode notes (37–42)

- **NWOG is the thread of the slice.** Eps 37–38 use NWOGs live on screen before defining them; Ep 39 defines them in full (Friday 4:59pm close → Sunday 6:00pm open, CE = midpoint, keep 4–5 on the chart); Eps 40–41 use the NWOG as the trade target. The homework (build the second Monday-9:30 NWOG template) is the only written chart homework in the slice.
- **Mitigation block gets its first on-camera definition in Ep 41** — "the up close candle all through the consolidation" for a long — but it is a one-line definition, not a complete rule. It was only *named* in 2023 Ep 12 before this.
- **The breaker is defined twice, consistently.** Ep 37 (2023) introduced the "unicorn" (FVG inside a breaker); Ep 42 defines the bearish breaker precisely as high → low → higher high taking buy-side, with the breaker range made of the down-close candles between the two highs, and adds the allowance rule: a FVG inside a breaker can trade up to the breaker high plus one tick.
- **"How far" questions get answered with gaps.** Ep 38 answers "how far below old lows can it go?" with three tools: NWOG, new day opening gap, opening range gap. Ep 42 answers the mirror question on the long side with the ORG example (yesterday's close → today's 9:30 open). The dedicated new-day-opening-gap and opening-range-gap videos are promised but not in this slice.
- **The no-trade calendar hardens into a protocol.** Fed testimony days (Eps 37–38): do not trade at all. NFP Thursday + Friday (Ep 38): do not trade live funds; finish by Wednesday 11am. Day before FOMC (Ep 42): slow session, lower expectations, be nimble. NFP Thursday specifically (Ep 41): "give and take," precision "not as pristine."
- **Risk sizing across the slice is consistent but has two different contexts — do not mix them.** ICT's own rule (2022 Ep 41) is 1% risk. The 15-contract maximum is a *funded-challenge rule* for the $150,000 option (Eps 40–41), and the 5-for-5, one-contract drill (Ep 42) is a *training* specification. None of the three is a substitute for the others.
- **Analyst / trader / gambler (Ep 38)** is the only new psychology framework in the slice, and it ties the rest together: the analyst sets rules like the NFP protocol, the trader executes drills like the 5-for-5, and the gambler is the part that chases, copies, and trades Fed/NFP days.
- **Claims to treat as ICT's claims, not verified results:** the algorithm delivers price to NWOGs/CE "to the tick"; DXY's delivery to its volume imbalance "has nothing to do with retail"; his students' payouts and broker statements (interviews announced in Ep 38, not shown here); "I have blown accounts" on NFP weeks (his own admission, recorded as stated).
- **Mentorship end date restated (Ep 38):** "The second Friday of November, we're done, ICT's done mentoring." Relevant for pacing the study — the 2023 mentorship is a bounded series.

---

## Cross-episode summary (for the coordinator / ruleset builder)

**New concepts introduced or defined in this slice:**
- **Silver Bullet (Eps 44, 47, 48 — the headline item):** 10:00–11:00am NY window; displacement creates a FVG; entry on the return into that FVG; target the nearest untapped liquidity pool; minimum expectation five handles; forms every trading day; do not chase the daily range with it. Macros inside the window: 9:50–10:10 and 10:50–11:10. An afternoon version is promised, not taught here.
- **Lunch macro (Ep 46):** 11:50–12:10 — a price run begins in that window and runs to liquidity.
- **PM session structure (Ep 47):** starts 1:30pm; 2:00–4:00 sweet spot (usually continuation of the morning direction); market-on-close macro 3:15–3:45.
- **New day opening gap (Ep 45):** 5:00pm close → 6:00pm reopen; behaves like a NWOG/ORG; its CE is a level.
- **Initial FVG (Ep 48):** the FVG formed in the first 30 minutes (9:30–10:00), and the Monday 2:50pm FVG extended through the week, as standing reference points.
- **Symmetrical market / sick sister (Ep 48):** all three averages + DXY + FX in agreement = symmetrical; the lagging index is the sick sister and catches up in sympathy.
- **Dealing range (Ep 48):** swing high down to the bullish breaker; sideways inside it is time distortion; breakout above the highs = shift in market structure.
- **Volume imbalance as most flexible PD array (Ep 46):** can be revisited multiple times; done only when a candle body closes across it.
- **Turtle soup vs swept low (Ep 46):** a low already swept gives way immediately on the next test; it does not turtle-soup twice.
- **NWOG holiday rule (Ep 46):** don't use a NWOG distorted by a holiday-shortened Friday; use the closest NWOG in the last 60 days, or none at all.

**Management rules stated across the slice (ruleset-ready, all ICT's words):**
- Stop only ever reduces in risk; never widen a stop — collapse the trade instead (Ep 44).
- Abort a trade the moment it is no longer viable; never feel bad about it; a smaller loss beats a full stop-out (Ep 45).
- Partials pay 100% of the time (Eps 44, 45, 46).
- Three PD arrays (FVG + volume imbalance + order-block mean threshold) must support an open trade; a closing body below the mean threshold means take something off, even while still in profit (Ep 45).
- Don't pyramid past equilibrium / in premium (Ep 45).
- High probability = you cannot frame the other side of the trade; if you can argue both sides, it's 50/50 — don't push the button (Ep 46).
- Bread and butter: five handles and done, stop trading (Eps 44, 46).
- Cut bait: AM session blown → done; back at 1:45pm; nothing by 2:30pm → done for the day, not even the last hour (Ep 44).
- Seek and Destroy days are predictable — don't risk a lot or don't trade at all; paper-trade / tape-read only (Ep 44).
- Thursday NY session generally creates the opposite end of the range (Ep 44).
- IFVG entry: trade above it, close, start a new candle, then trade down into it (Ep 48).
- Paper/demo benchmark: do it consistently ~70% of the time before considering funded/live; scale leverage slowly and controlled (Ep 48).
- CPI (and by extension big 8:30 news): give your opinion, don't trade it — "it can rip your face off" (Ep 47).
- NY midnight opening price: best shorts above it, best longs below it (Ep 43).
- Backtesting = annotation + forward walk-through on your own chart, top-down (Ep 43).

**Gaps / unresolved (carried forward):**
- No stop-loss distance, sizing, or exact entry price is stated for the Silver Bullet in any episode — only window, displacement + FVG, liquidity target, five-handle minimum. A ruleset will need tester-chosen stops/sizing.
- The afternoon Silver Bullet session and "immediate rebalance" are promised, not taught.
- OTE 62–79% vs 62–70% inconsistency from earlier episodes remains unresolved; OTE is mentioned only in passing here.
- SMT is used constantly (ES/NQ/Dow/DXY/cable) but no formal SMT rule is restated in this slice.
- ICT's "algorithm / market maker controls price" framing is asserted throughout and presented as the reason for the precision; no mechanism is given.
- Auto-caption garbles flagged in-episode: Ep 44 "4170.75" (likely 4070.75); Ep 47 the 4180-area wick CE decimals; Ep 48 "4180" in the Silver Bullet displacement passage (levels in context are 4133–4140).

**Episodes NOT studied:** none in this slice — all six studied from full auto-generated transcripts. No video lacked captions.

---

## Cross-episode summary — key new concepts in Eps 49–60

1. **ICT Silver Bullet (Eps 54, 57, 58, 59, 60 — the core of this slice).** A time-based model: three 60-minute windows daily, New York local time — 3:00–4:00 AM (London open), 10:00–11:00 AM (AM session), 2:00–3:00 PM (PM session). Entry = an FVG traded into inside the window (the FVG may form before the window; the ENTRY must be inside it). Framework minimum: 10 handles for index futures / 15 pips Forex — the potential range of the whole move, not entry-to-exit. Book 5 handles / 10 pips. Target = the next draw on liquidity (previous day/week high-low, London high/low, NWOG, inefficiency, 2022 model). The trade is often held past the window. One market is enough — one setup forms every day. **Biggest gap: no stop-loss rule is ever stated for the Silver Bullet in any episode in this slice.**
2. **Evolving Silver Bullet (Eps 57, 58).** If the first FVG never gets traded into, move the setup to the next FVG that forms (inside the window). Better to miss the move than chase it. Cancel if price runs too far past the FVG (Ep 57: below 4203 = cancel).
3. **NWOG (Eps 49, 50, 51, 53).** Friday close vs Sunday 6 PM open. Magnet for weeks/months; still valid after being filled; look back 60 days, at least 5 on the chart; converging NWOGs = consolidation; sharp move away from the current NWOG = trending. Midpoint rule: reaching halfway between two NWOGs likely leads through the next one.
4. **NDOG (Ep 52).** 5 PM close vs 6 PM reopen. Forms Mon–Thu. Only valid inside its own week. Needs a meaningful separation (preferably more than 1 handle; ignore 1–2 ticks). Confluence only, never standalone.
5. **Sick Sister (Eps 49, 53, 56).** Correlated-market divergence with a regime-dependent use: in consolidation, trade the laggard after it drops into a deep discount (below equilibrium, OTE 62–79%, order block + FVG), expecting it to catch up and take the highs/lows the others took. In a trending market, the same divergence means the laggard resumes higher. Distinct from SMT (the divergence itself).
6. **Immediate rebalance (Eps 59, 60).** Market opens and trades straight to a previous high/low with no FVG left behind — no room for a deferred inefficiency. One of the strongest delivery signatures. Only useful if you already know the draw/bias.
7. **Opening range gap (Eps 55, 56, 58, 60).** Previous RTH close to 9:30 AM open (toggle ETH→RTH on TradingView). Gap higher + bullish = trade down to reprice it, then go higher; can project multiples/standard deviations above it once fully repriced. Expires after 3 days. Overlapping gaps from consecutive days both matter.
8. **Volume imbalance (Ep 50).** Micro-FVG: the separation between one candle's body close and the next candle's open (no wick). Price reprices through it.
9. **Balanced price range (Eps 55, 56, 58, 60).** An FVG becomes a BPR only after price trades through it BOTH ways and leaves the range. How to tell a FVG will NOT fully fill: lower-timeframe layering — multiple back-and-forth passes inside the FVG on a lower timeframe mean it is already balanced; price will stop at consequent encroachment or lower.
10. **IOFED (Ep 56).** Institutional Order Flow Entry Drill — a partial entry into a FVG that does not completely fill. No depth quantified.
11. **FVG gradient levels (Ep 55).** Fib on any FVG/gap: 25% / 50% (consequent encroachment) / 75%. Not quarters theory, not supply and demand.
12. **Consequent encroachment vs mean threshold (Ep 60, explicit).** CE = midpoint (50%) of an inefficiency/gap. Mean threshold = midpoint of an order block.
13. **Mitigation block (Ep 60).** A down-close candle between a high and a lower high — the inverse of a breaker; price trades up into it, then drives lower.
14. **Rejection block (Eps 59, 60).** Lowest close among down-close candles (a short target / partial level) — and also used for the highest up-close candle price rejects from. Term is context-dependent; ICT never reconciles the two uses.
15. **Real liquidity void (Ep 60).** A separation between candles with zero trades printed — a true hole, distinct from an ordinary FVG. Price must come back and rebalance it. A breakaway gap should NOT completely close.
16. **Midnight NY opening price (Ep 60).** Power of 3 entries: best longs below it if bullish; best shorts at/above it if bearish.
17. **Time macros (Eps 50, 56, 59, 60).** NY lunch 12:00–1:00 PM = stop hunt / reversal window; market-on-close 3:15–3:45 PM = final run for untapped liquidity (after 3:45 PM, only a 5–10 handle sputter). NFP week: new traders should not trade Thu/Fri.
18. **Seasonality (Ep 50).** Sell in May into early June; long in the fall into year-end / first week of February. A roadmap, not a guarantee.
19. **Journaling/backtesting method (Eps 55, 56, 60).** Annotate old charts in detail (PowerPoint-style, timeframe by timeframe), mark where orders would realistically fill (not highs/lows) and the heat taken, use arrows at turning points, positive self-talk only, one market only, review on weekends. "You are writing the most important useful trading manual that you'll ever read."
20. **Execution habits shown (Eps 50, 57, 59, 60).** Pyramid build 6 + 3 + 1 = 10 contracts; partial above old highs / cover below old lows; re-enter after a stop-out if the criteria still exist; use the delivery contract (ESM23), not the continuous contract; sub-1-minute charts (15-sec, 10-sec) via the intraday matrix for entries invisible on the 1-minute chart.

## Gaps that block a backtest ruleset (honest list)

- **No Silver Bullet stop-loss rule in any episode in this slice.** Stops are mentioned ("stopped out in profit", "stop at 4208.25", "stop probably below this swing low") but no general rule is ever stated. A tester must choose one and label it as a tester choice.
- **No FVG-selection rule** when several FVGs exist inside a Silver Bullet window.
- **No draw-on-liquidity priority rule** when several draws exist (previous day high vs NWOG vs inefficiency).
- **No tolerance band for the immediate rebalance** (how close to the previous high/low counts as "right to it").
- **No quantified IOFED depth** (how partial is a partial entry).
- **No count rule for lower-timeframe "layering"** that marks a FVG as balanced.
- **No formula for the standard-deviation projection** of the opening range gap (Ep 55: "two standard deviations"; Ep 56: "-1.1 standard deviations" at 4214.75 — method not given, held for the book).
- **OTE range** remains 62–79% (Ep 53) vs the 62–70% variant from the 2022 mentorship — still unresolved; Ep 53 uses 62% and 79% as the two levels.
- **Rejection block** has two inconsistent uses (Eps 59–60).
- **The 3:00–4:00 PM window** is mentioned in Ep 60 in a garbled passage — unclear whether it is a fourth Silver Bullet window or the MOC macro. Ep 54's three windows (3–4 AM, 10–11 AM, 2–3 PM) remain the stated model.
- **Performance claims are ICT's own and unverified**: +$19,937.50 in a day on a $150k demo (Ep 50); "one setup forms every single day"; "6% a month doubles your account"; seasonal tendencies repeating since 2016. His son Cameron failed Topstep seven times (stated by ICT). All forecasts (DXY 104.50, EURUSD 1.07, ES buyside 4244, ES 4214.75 exit) are his calls, not verified outcomes beyond what he shows in the follow-up videos.

---

## Cross-episode notes (Eps 61–64)

**Recurring rules worth carrying into a ruleset:**
- Bodies tell the story, wicks do the damage (all four episodes).
- Smooth/clean levels get made jagged — never trust a clean relative-equal high/low as resistance/support (Eps 61, 62, 63, 64).
- Never trade ahead of CPI/FOMC/NFP; trade after the impact (Ep 64). NFP hour is off-limits for learners (Ep 61).
- No setup formed = no trade = no loss; an unfulfilled opinion is not a failed trade (Ep 63).
- Partials at every short-term high run while heading to an objective; −0.5 SD is always a partial (Eps 63, 64).
- The gap hierarchy: common (reclaimable) → breakaway (portion stays open, needs HTF context + MSS) → measuring (projectable via −1 SD, must agree with liquidity below) (Ep 62; previewed Ep 61).
- Inversion FVG confirmation: body close at the FVG high or at CE = the gap below stays open (Ep 61).
- Order-block qualification is tightening across these episodes: series of same-direction candles (2022) → anchor by wick length (Ep 61) → change in state of delivery, larger body, lowest close, must have an FVG (Ep 64).
- Grading a price swing (25/50/75) and the implied dealing range let you anticipate where setups will form before the candles print (Ep 61).
- HRLR vs LRLR filter: only trade low-resistance runs to the objective (Ep 62).
- Inter-market chain: bonds leave a range → dollar moves → FX and equities trend; NQ leads ES to the upside (Eps 61, 64).
- Day trade (daily range, wide unmoved stop below the open/CE) vs session trade (in/out within a session, stop moved up to protect session profits) (Ep 64).
- Lunch-hour macro 12:00–1:30pm NY runs morning winners' stops (Ep 64) — testable, unverified here.

**Gaps and inconsistencies flagged (do not paper over):**
- Ep 62 admits the gap hierarchy is incomplete — more gap types exist that he has not taught yet, "not even to charter members."
- The measuring-gap / swing-projection target needs two agreeing conditions (projection + old liquidity below); no rule is given for which to trust when they disagree.
- The first-liquidity-run rule (Ep 64) is a tendency, not a tested edge.
- ICT's claims about his students' funded payouts, his own fills, and "to the tick" levels are his claims throughout — none verified from the transcripts.
- The "algorithm / HFT model" mechanism is repeatedly invoked and explicitly withheld ("not permitted to teach") — several rules rest on it without a mechanism.
- Stop-loss rules are missing for: the inversion-FVG entry (Ep 61), the measuring-gap projection trade (Ep 62), the EUR/USD London trade he would have taken (Ep 63), and the post-CPI order-block entry (Ep 64).

---

## Cross-episode patterns (Eps 68–78)

- **The A-to-B breaker leg + standard deviations (Eps 70, 74, 75, 76)** is the biggest new framework in this slice: measure the breaker leg, project SDs for targets (-1 SD = measured move; -2 SD framed TGIF; -6.5 SD hit the June 16 high). Applied live twice (ES 4496.50, NQ 16,028.75). **Gap: the Fib/SD construction is never specified on screen — a backtest cannot reproduce it without tester-chosen settings.**
- **The Reaper (Ep 76)** is the single most ruleset-ready new PD array: FVG in discount of a bullish breaker's impulsive leg (premium for bearish), price trades through it, CE is the level. **Gap: the confirming "signature" candle is not defined as a rule.**
- **Macros named in this slice:** 9:50–10:10, 10:50–11:10, 11:50–12:10, 2:50–3:10 — plus Silver Bullet windows 10–11am and 2–3pm, PM session 2–4pm (3–4pm window from Eps 1–12). Macro = timing only, never direction; no movement at a macro → close charts.
- **TGIF (Eps 70, 74, 75):** Friday retracement to 20–30% of the weekly range, only after the weekly range/liquidity has been fulfilled.
- **Propulsion block (Eps 73, 75, 76):** order block digging into an earlier order block; invalidation = closing price below its mean threshold (50%).
- **Mitigation block (Ep 75):** opposite of a breaker; use as a target, not an entry; breakers are stronger; "breakers are mitigation by default" (Ep 78).
- **Immediate rebalance (Eps 72, 75, 77, 78):** displacement with NO FVG left — next candle rebalances to the displaced candle's low immediately; "very, very powerful" / "one of the strongest algorithmic signatures."
- **Gap anatomy (Eps 68, 69, 72, 74, 77):** ORG defined (Friday 4:14pm close vs Monday 9:30am open; 5-day expiry; ORG lower = discount, higher = premium); every gap has three sensitive points (low / CE / high) plus 25/50/75 quadrants; real liquidity void = no trading at all (different from SIBI/BISI); volume imbalance = no candle BODY between two candles on that timeframe.
- **Change in state of delivery (Eps 75, 78):** the order-block validation rule for both sides — a candle crossing the opening price of the last down-close candle (bullish) or last up-close candle (bearish) before MSS.
- **SMT constrained (Ep 70):** qualifier/confirmation only — never a timing or selection tool.
- **Breakers on news days (Ep 73):** NFP/CPI/FOMC — treat high–low–higher-high as a balanced price range, not a breaker.
- **NFP profile (Eps 73, 78):** first run after 8:30am news is usually the false run; both sides get taken before the real move.
- **Journaling (Ep 78):** the method — daily top-down annotation, one market, positive language, record as if you saw it coming, rule of three PD arrays, review weekly/monthly.
- **ICT's order-flow position (Ep 75):** DOM/footprint/level 2 are spoofable history, not institutional order flow; price-action PD arrays are his order flow. Directly relevant to Shaun's order-flow study thread.
- **Recurring levels/claims in this slice (his claims, unverified):** ES 4493.75 (June 16 high), 4496.50 (-1 SD), 4480.75 (-2 SD), 4484.50 (breaker MT); NQ 15,693 (mitigation block, approximate), 15,698.50 (TGIF 20%), 15,856.25 (-2 SD), 16,028.75 (Reaper target), 15,781 (Reaper entry); ES 4388.00 (June 23 close), 4370 (ORG target), 4381.50 (daily FVG); DXY 103.42 (wick CE); ES 4400 (closing-basis line), ~4300 (SIBI); $26,240 NQ day (Ep 71), ~$14k+ Reaper trade (Ep 76), $16k combined ES+NQ (Ep 69).

---

## Cross-episode patterns in this slice (for the ruleset builder)

1. **August discipline is the dominant theme of Eps 79–87.** ICT repeats in nearly every episode: August is choppy, thin, manipulative; do not chase funded challenges or big leverage; use the month for study, journaling, and prep for September–November. Ep 90 extends the same logic to post-holiday mornings.
2. **TGIF is formalised across Eps 84, 85, 89.** Bearish week → Friday retraces 20–30% of the weekly range upward (Ep 84); bullish week → Friday retraces 20–30% downward (Ep 89). Ep 89 gives the cleanest worked example: TGIF level 15,455 called, low 15,454 delivered, +$15,400 live. Ep 85 uses TGIF as the long objective for the Aug 18 reversal. The 20–30% band is the rule; the exact endpoint within the band is discretionary.
3. **Offside detection (Ep 85) is the most ruleset-ready new item in the slice.** Bearish = down-close candles must be smashed through with no respect. Respect of a down-close candle's opening price (price touching it and reclaiming above its consequent encroachment and the BISI) = offside → close the trade yourself (do not wait for the stop) and consider reversing. The mirror logic for longs is implied, not stated.
4. **Stop-loss placement rules, stated twice (Eps 85, 89).** Never trail a stop into an FVG immediately after an MSS (Ep 85 — demonstrated by deliberately doing it and getting stopped out in profit). Correct placement: below the consequent encroachment of the wick / below the low of the inversion FVG, allowing one tick of "coloring outside the lines" (Ep 85); or just above the longest wick, above the wick's midpoint / consequent encroachment (Ep 89 short). No universal stop rule covering all setups is given.
5. **Relative-strength selection between ES and NQ flips by day.** Ep 79: short the weaker (NQ leading down). Ep 85: long the stronger (ES failed to make a lower low). Ep 86: short the higher-premium one (NQ reached the high end of its daily SIBI; ES only its midpoint). Ep 90: NQ is the upside leader, ES the laggard. The selection inputs are consistent (who reached higher into the daily inefficiency, whose bodies respect it, who made the lower low) but the choice depends on direction and day — no single "always trade X" rule.
6. **Breakaway vs measuring gap (Eps 84, 90).** A gap that stays open — price never returns to touch it or the higher-timeframe level behind it — is a breakaway gap; the measuring-gap read projects the range (half the move). Full rules deferred to ICT's book in both episodes.
7. **"Bodies tell the narrative; wicks do the damage"** is repeated in Eps 79, 81, 82, 84, 85, 86, 87, 90 — the single most repeated principle in the slice. Wicks poking outside a level (mohawk / coloring outside the lines) never invalidate it; only candle-body closes through a level change the read.
8. **Mean threshold vs consequent encroachment clarified (Ep 86).** Candle-range midpoint (high to low) = mean threshold; wick or gap midpoint = consequent encroachment. Earlier episodes use them loosely; Ep 86 is the explicit distinction.
9. **SMT has two uses in the slice.** (a) Directional confirmation with a bias: NQ failing to make ES's higher high (Eps 79, 81, 89) supports a short. (b) No-trade filter without a bias: ES/NQ disagreeing intraday = cracked correlation = sit out (Ep 90). Do not conflate the two.
10. **Unresolved items carried forward.** OTE 62–79% vs 62–70% inconsistency (from 2022) is not addressed in this slice. The breakaway/measuring-gap rules, the IOFED selection rules, and the "tradable high of the week" identification for TGIF are all deferred to ICT's book or left as discretion. Ep 83 (silent executions) and Ep 88 (interactive study prompt) have no captions and were not studied; Ep 85 and Ep 89 cover their substance second-hand.

---

## Cross-episode threads (for later ruleset work)

- **Ma Deuce Model (Ep 91)** is the most ruleset-ready new model in this slice: inversion FVG + 8:30 news + partials at CE and lower 25% + best case BISI low. Missing: stop rule, FVG-selection rule, sizing.
- **Silver Bullet, complete windows (Ep 92):** London 3–4am, AM 10–11am, PM 2–3pm, PM 3–4pm NY. Entry mechanic on the 30-second chart (bump the inversion FVG low inside the 5-min breaker). Management: add only in premium (above equilibrium), 2-minute time stop, inefficiencies must stay open (upper half for shorts).
- **Balanced price range (Ep 92):** a FVG with a single opposite-direction candle beside it is stronger — a ranking tool for FVG entries, and the only place ICT ties FVG quality to size (15–20 vs ≤10 contracts, his sizing).
- **Standard deviation projections (Ep 92):** -1 / -1.5 / -2 / -2.5 / -3 off a range, used where they converge with a PD array or liquidity pool. Anchor rule (which range) is example-only.
- **Immediate rebalance (Ep 92):** next candle (or the one after) trades back into the prior impulsive candle — strongest acceleration signal; if it does not run by the second candle, expect consolidation/reversal.
- **NDOG + Opening Range Gap (Ep 92):** NDOG = 5pm close to 6pm reopen; Opening Range Gap = Friday 4:15pm close to Monday 9:30am open (a true liquidity void). Levels: high / upper 25% / 50% / lower 25% / low. Opening range gaps useful ~60 days; keep last ~5 weeks on a template.
- **Three Drives (Ep 93):** three pushes above buy-side, then MSS — new pattern; entry at breaker + inversion FVG; no stop/target stated.
- **Stop-as-reversal (Ep 94):** only when "absolutely offside." FOMC 2pm rule: light size, no max leverage, expect asymmetry until Thu/Fri.
- **High-probability test (Ep 95):** if you can argue both sides, skip the trade. Weekly-first bias. FVGs need not be fresh. 1–2 markets max. Singles, then stop; day trading ≠ everyday trading.
- **Breaker entries with stop below mean threshold + pyramid on touches + partials at structure highs (Ep 96):** concrete stop placement for breaker trades; mohawk tolerance of one tick.
- **Unresolved from earlier episodes, still unresolved:** OTE 62–79% vs 62–70% inconsistency; no stop rule for Caleb's model; order-block full theory still withheld for ICT's book (he repeats in Ep 92 that the book will not come until a verified 1M-subscriber plaque).
- **ICT leaving Twitter Nov 11, 2023** is repeated across Eps 92, 93, 95 — his real-time level calls move off Twitter after that date; the 25,000-likes ask in Ep 93 is for short pre-market videos on YouTube after Feb 2024.
- **Claims to keep flagged, not treated as fact:** "to the tick" precision on called levels (levels are recorded as stated); "100% strike rate" on sentiment reads; DXY to 115–122; trading halted within 24 months; "biggest wealth transfer in history"; his son's results; student millionaires; the $5,000,000 bounty; market "rigged/controlled" framing.

---

## 2023 series wrap-up

This slice (Eps 98–105) is the end of the 2023 mentorship: Ep 104 is the last teaching lecture (Market Maker Models), Ep 105 is a live NFP execution, and the series closes with ICT saying no further formal instructional lectures will follow on the channel (market reviews/live streams could continue to Nov 10). The episodes are mostly market-review commentary restating one standing bias (dollar bullish, EUR/GBP/gold/ES/NQ bearish into Oct/Nov 2023, quarterly shift down), so the durable teaching is concentrated in a handful of concepts. The 3–5 most important models/concepts the whole 2023 series teaches, as they stand after this final slice:

1. **The Market Maker Model (Ep 104, previewed Ep 103).** Original consolidation → buy-side delivery (run above relative equal highs into a higher-timeframe FVG) → smart money reversal (mohawk, bodies inside the FVG) → sell-side delivery below the original consolidation → first-stage distribution (breaker, low-risk short at the FVG's CE) → second-stage redistribution (bearish order block at mean threshold — the fastest, lowest-resistance move, the "unicorn") → target sell-side liquidity below the original consolidation. Reverse for buys. This is the capstone: it organises FVGs, order blocks, breakers, MSS, displacement and DOL into one sequence, and ICT says 99% of his trades use it as the framework. It is also the least backtest-ready model in the series (see gaps below).

2. **The Inversion FVG (Eps 101–102, applied in 103–105).** When a FVG fails (price trades through it instead of respecting it), it becomes an inversion FVG and is traded the opposite way on the retest — and *how far* it retraces depends on how much of it was already delivered before it failed (partly delivered → retest stops at the low/just below CE; never touched → retest may go to the top, mohawk allowed). The same inversion logic applies to every PD array (breaker, mitigation block, order block). This turns a losing trade into the next setup, and it is the most precise, ruleset-ready teaching in the 2023 series.

3. **Imbalance anatomy and the three-PD-array rule (Eps 98, 101, 105).** Every FVG has five levels (high, low, CE/midpoint, upper quadrant, lower quadrant — quadrants only if the range is big enough); wicks/tails are treated as gaps with their own CE; volume imbalances must be included inside the FVG. Stops and bias invalidations sit behind *three* PD arrays: if three PD arrays that should have held are traded through, the idea is dead and you get out. This is the closest the series comes to a formal invalidation rule.

4. **The calendar/time protocols (Eps 99–101, 103).** NFP week: trade Mon–Tue–Wed up to 11:00am NY, then stop (new traders); NFP and FOMC themselves are "not for professionals." Two high-impact drivers in one session = two-stage delivery and seek-and-destroy chop — do not trade ahead of the second driver. Silver Bullet windows (10–11am, 2–3pm, 3–4pm NY; 3–4am London; 7–8:30am NY). Inside week/bar = compression, expect a large-range expansion candle within 1–2 candles (magnitude only). Weekend sentiment routine (headlines + streamer chats, fade dogma) and no weekend positions (gap risk). These are the most directly testable rules in the series.

5. **Trade management as a system (Eps 98–100, 102, 105).** Preserve capital first: halve or close a trade the moment it becomes uncertain; mental capital is harder to replace than account capital. Take partials on high-resistance runs, no partials on low-resistance runs; leave one contract as a runner with the stop moved to profit; fund the trade early so it cannot become a losing day; stretch targets gradually (10 → 15 → 20 handles); only ~3 best trades a week from 4H/hourly into a weekly/daily objective; "you're never right, you're either profitable or unprofitable"; gambler's numbness — if you are pushing the button just to push it, get out and take the rest of the week off.

**Biggest gaps a backtest ruleset would still need filled:**

1. **Risk % is contradicted three ways and never reconciled.** 2022 Ep 41: 1% risk, halve after each loss. Ep 98 (this slice): "never more than one percent." Ep 102: 5% maximum near higher-timeframe levels, 1.5% away from them, each pyramid entry 5% (up to ~20% at risk). No reconciliation is given anywhere in the series. A ruleset must pick one and label it a tester choice.
2. **The Market Maker Model cannot be coded as stated.** The original consolidation has no objective definition (ICT calls it a "knack" — levels that repeat); two traders can frame it differently and both be "correct." There is no stop rule for the smart-money-reversal or second-stage entries, no invalidation rule for the model, no rule for how far above relative equal highs price may run, and no rule for choosing the first-stage vs second-stage entry. A tester would have to invent all of these.
3. **"Unicorn" is defined two different ways.** Ep 101: a SIBI + breaker setup on ES 60-min ("this setup alone is a model in and of itself"). Ep 104: second-stage redistribution in a market maker sell model ("the fastest elevator ride"). Both cannot be the definition. A ruleset must pick one and note the conflict.
4. **OTE range is still unresolved.** 62–79% (2022 Ep 38) vs 62–70% (2022 Ep 41) — never addressed again in Eps 98–105.
5. **No exit system.** ICT says outright his exits are his weakness and he has no uniform exit method; he hopes a student will invent one. Every model in the series therefore has entries and targets but no exit rule beyond "take partials" and "leave a runner" — a backtest must supply its own exit logic.
6. **SMT vs sick sister has no measurement rule.** The distinction is taught by example (DXY vs EUR in Ep 103; ES vs NQ in Ep 99) but there is no rule for timeframe, magnitude, or how long the divergence must persist before it counts.
7. **The inversion-FVG retracement rule is eyeballed.** "How much of the FVG was already delivered" is judged visually; there is no percentage threshold (e.g. "if price traded into the upper 25%"), and no rule for how many retests an inversion FVG survives.
8. **Several core claims are untestable as stated.** The "Enigma" algorithm is never taught; "manual intervention" and "central banks originate price" are asserted without a mechanism or a way to detect them in data; the weekend sentiment routine and the gold-as-dollar-qualifier check are judgement calls with no thresholds. A ruleset can only test the price-action parts.
9. **Ep 105's live trade cannot be reconstructed.** No entry price or exact stop distance is stated; the $10,000+ result is ICT's claim while the trade is still open. It is evidence of process (partials, stop rolls, three-PD-array cancellation), not a verified result.
10. **Performance claims throughout are unverified.** The series contains many claims (student payouts, his son's Topstep runs, "90%+" accuracy framing, levels called "to the tick") with no audited record in the transcripts. A ruleset should treat them as claims, not as expected performance.


## ICT 2024 Mentorship


## Cross-lecture summary (for backtest-ruleset use later)
- **Bias engine:** relative equal highs/lows forming after 7:00am NY time on 15m/5m/1m; whichever side exists is the draw; if both, wait for one to break first.
- **Timing engine:** 7:00–7:30, 8:00–8:30, 9:00–9:30 pre-market ranges (Judas swing = fake move opposite the draw in the first 30 min); 30-min opening ranges after each.
- **Entry tools (in order of preference as taught):** (1) first FVG before a stop run (inversion FVG on return), (2) breaker (last candle of the consecutive run, stop 1–2 ticks beyond extreme), (3) OTE (market-structure shift + 62–72% retracement, 70.5% level).
- **Filters:** only trade FVGs in the direction of the narrative; ignore wicks inside a FVG that contains a volume imbalance; never re-trade a FVG worked multiple times; bodies, not wicks, define levels; do not trade into jagged price; if it is not obvious, do not trade.
- **Risk posture stated:** 1 micro contract, 1 trade/day while learning; never over-leverage; reward multiple >1 (no fixed ratio stated); exit where Fib extensions converge with a real old high/low.
- **Not in these two lectures:** SMT, turtle soup rules, mitigation block rules, Power of Three as a formal sequence, any complete stop/target system, any position-sizing formula.


---

**Student:** Shaun Mansion (discretionary ES/NQ futures day trader)
**Source:** Full auto-caption transcripts fetched with yt-dlp, read in full. No titles, descriptions, or other YouTubers' summaries used.
**Coverage sanity check:** Lecture #3 transcript = 25,255 words for 2:22:58 (~177 wpm). Lecture #4 transcript = 22,924 words for 2:16:59 (~167 wpm). Both in the expected spoken range — full coverage. (Lecture #3's transcript ends mid-sentence as the stream itself ended; nothing after that point exists in the captions.)

---

### Cross-lecture patterns (Lectures 5–6)

1. **One protocol, every session.** The same sequence — mark the gap (NDOG/NWOG/London range) → wait for time → let price engineer initial buy-side and sell-side liquidity by sweeping short-term highs/lows → wait for a pierce + rejection of relative equal highs/lows → enter on a premium array (FVG / order block / etc.) → target the next old inefficiency or liquidity pool — is applied unchanged to Asia (7:00–9:00pm), London (12:00–12:30am range), and New York mornings (7:00/8:00/9:00am starts). Only the clock and the gap reference change.
2. **Time first, price second — and "price" means only two things.** ICT repeats: at the right time, price is either going to an inefficiency or to liquidity (above an old high / below an old low / relative equal highs/lows). Everything else is noise.
3. **Smooth = go there, jagged = already worked.** Restated in both lectures (relative equal highs that are still smooth are the target; once swept they are "made jagged" and lose interest). In Lecture 5 this is applied to ES/YM as well as NQ.
4. **Crossing a level is not failing it.** The NDOG is *supposed* to be crossed back over during liquidity engineering ("coloring outside the lines"); a FVG is *supposed* to be reclaimed sometimes when narrative/time disagree. The model is about the sequence, not about any single level holding.
5. **Halves are the precision tool.** CE (midpoint of a gap), mean threshold (midpoint of an order-block candle), midgap (midpoint of the RTH gap), NWOG midpoint, TGIF 20–30% (and the "gray area" between −1.0 and −1.5 measured moves). ICT's edge, as taught here, is largely "where is halfway, and does price respect only half."
6. **What was NOT taught in Lectures 5–6 (carried gaps):** Turtle Soup as a ruleset (promised, not delivered); SMT rules; mitigation-block rules; breaker rules; Power of Three (not mentioned once); the 40% TGIF variant (acknowledged, not taught); fake-bull-flag identification (referenced, not taught). Any future ruleset must source these from other lectures, not these two.
7. **Process over prediction.** Both lectures hammer the same process rules harder than any pattern: one trade a day, max 1% risk, partials always, stop moves only one way, loss = done, demo 6 months minimum, journal honestly, and do not trade Mondays / pre-CPI-PPI mornings unless the early-window + one-chance conditions are met. ICT frames these as the difference between students who eventually make it and students from 2016 who still are not profitable.
8. **Claims to keep labelled as claims:** "Perfect every single day this week"; "~70% chance" of midgap on gap-downs; CPI/PPI predictions "usually wrong, right twice last year"; the algorithm/manual-intervention framing; Caleb passing a Topstep combine as future proof. None of these are verified results.

## Cross-lecture summary — Lectures 3–4 (for Shaun)

- **The big new tool is NDOG/NWOG.** Mark the 5:00 PM close vs 6:00 PM open gap every day (NDOG) and Friday vs Sunday (NWOG); high/low/CE/quadrants; keep the last 5 of each on a separate layout; they are the strongest magnet for price and the first thing to check for bias at 7:00/8:00/9:00 AM and at 8:30 AM.
- **Bias method:** look where the NDOGs/NWOGs cluster relative to price before the move. Cluster above → expect price to spool up into them; cluster below → expect a draw down. REL/REH are the nearby liquidity; the gaps are the destination.
- **Time is the trigger:** 8:30 AM spools whether or not news is out; the hourly macro is ±10 minutes around the top of the hour; afternoon clean moves come 1:30–3:00 PM (Silver Bullet 2:00–3:00) when the morning had no news; the 1:00 PM bond auction is a usable driver only on news-free mornings.
- **Entries stay the same tools Shaun knows** (FVG, OB, breaker, inversion FVG, SMT) but with refinements: CE-failure = strength/weakness read; FVG inside a breaker is the priority FVG; SMT is a qualifier, not a requirement; after a violent spool, trade the pullback into the FVG/OB on the 15-second chart, not the spool itself.
- **Holding longer:** partial at the first objective, tape-read and journal the rest toward the NDOG/NWOG; <50 handles is a scout, 50+ is intermediate, 100+ is a bigger swing.
- **Process before profit:** weeks/months of observe-and-journal (no demo, then demo, then real money), real stops only, hide the P&L, one model only (find your own handles/day number — 15, 20, 25 or 75 — from the low-end homework, not the perfect trade).

## Cross-lecture notes (11–13)

- **One arc across the three lectures:** L11 teaches the entry (IOED) live; L12 teaches holding (submit to time, lunch + last-hour macros, partials after 3pm); L13 states Caleb's complete simple model (NDOG/NWOG draw + relative equal highs/lows + FVG entry) and the partials doctrine. Read in that order — L12 itself says to watch L11 first.
- **"First side taken is the Judas swing"** (L11) + **"first shall be last"** is the bias logic that sits underneath Caleb's model: whichever side is swept first in the morning, the other side is the draw.
- **The 2024 OTE note:** OTE is mentioned only in passing in L11 (as one of the entry tools Caleb might graduate to). No new OTE levels are stated; the 62–72% range from Lectures 1–7 stands, alongside the unresolved 62–79% vs 62–70% inconsistency from the 2022 notes.
- **Jackson Hole week (Aug 19–23, 2024):** treated like an NFP week — trade Monday, expect volatility Wed–Fri, expect overlapping/redelivered price action and take partials early. The symposium is the reason L12's holding lesson emphasises not strangling the trade.
- **What is still NOT a ruleset:** the IOED has an entry rule but no fixed stop or invalidation; Caleb's model has a draw and a liquidity filter but no stated stop, sizing, or gap-age hard limit; the Reaper FVG is half-taught; bias-less trading has no rules at all. A backtest would need tester choices on: stop placement, invalidation, contract sizing for partials, and the 5-day/5-week gap-age cutoffs.

---

## Cross-lecture patterns (Lectures 16–18)

1. **The first FVG after 9:30 is the day's anchor, twice over.** L16's First Presentation Theory (earliest possible imbalance candle 9:31, carry it until 3:45) and L18's "first FVG after 9:30" rule are the same idea from two angles — L16 shows the low of the day landing on it at 3:45; L18 shows it changing character (support → inversion → reclaimed) through the morning. Same rule, same 9:31 earliest candle, same reason (no 9:30 candle in regular trading hours).
2. **The 70% opening-range-gap claim appears in both L16 and L18** — same rule (gap >30 handles → price trades to the midgap/CE), same ~70% figure, no data shown either time. It is his claim in both lectures, not a verified stat. L17 adds the flip side: a gap under 30–40 handles is anemic — sit still until 10:00.
3. **Halves are the precision tool, again.** ORG midpoint (70% rule), inversion-FVG midpoint, breaker upper/lower half, propulsion-block half (mean threshold), rejection-block close, quadrant targets, partial at the halfway point of a range. The whole three-lecture edge, as taught, is "which half, and does price respect only that half."
4. **Journaling is the through-line.** L16 is the daily annotation routine (screenshot + type out what you saw, every day, on your own charts); L17 adds screenshot-every-"I'm watching this"-moment and log how hard it was to sit still; L18 delivers the positive-only method (write as if you saw it coming, weekend review, reticular activating system). L17 promises an anxiety/panic coping technique and never delivers it as a technique; L18's journaling method is the week's actual coping tool.
5. **Propulsion block, refined across lectures.** L16 introduces it as an accelerator (retest pushes price away); L18 adds the test — the returning candle's body must not breach half (mean threshold) of the order block. Still no standalone definition separating it from a regular order block that respects its half.
6. **"Impeding barriers" are mostly in the trader, not the chart.** L17's title promises a chart concept that never arrives; what ICT actually teaches is that impulsiveness, FOMO, ego, scar tissue, and the need for validation are the barriers — plus two chart conditions that make trading hard (anemic gap, no setup for your model). L18's barriers are different: PD arrays that must not be violated (halves), and the discipline to sit out when price is off-script.
7. **FVGs are verbs, not nouns.** A FVG's role changes as price uses it — support, inversion, reclaim. The first FVG after 9:30 is the day's anchor. A FVG that price cannot even reach the midpoint of, or that gets fully closed through without rejection, is not the signature.
8. **Time spent = accumulation; speed = delivery.** Price lingering inside a PD array or below liquidity = smart money loading. Price moving fast into a level and stopping to the tick = delivery. Meandering inside an inefficiency (bull-flag building) is the wrong behaviour to trade.
9. **One model, one thing, no switching.** All three lectures hammer it: do not abandon your model because it gave no setup today; do not reach for another PD array; backtest ONE thing; start with small runs and partials before adding legs.
10. **What was NOT taught in Lectures 16–18 (carried gaps):** "Impeding Barriers" as a defined concept; SMT rules; Judas swing rules (only as a news-day fake in L16); Power of Three; mitigation-block rules; breaker rules beyond the bullish-breaker half-respect description; Turtle Soup as a ruleset (validation use in L16 only, no stop/sizing); the promised anxiety/panic coping technique from L17; any stop/target rules for the immediate rebalance or the Event Horizon. Any future ruleset must source these from other lectures, not these three.
11. **Claims to keep labelled as claims:** 70% midgap probability; the coin-flip system profitable by year end; $200,000 Friday trade; TDMR doubled in five weeks; "number one day trader on the planet"; gold to 3,600; women-are-better-traders generalisation; the algorithm framing itself; 200+ handles "outlined in advance" on Aug 23. None are verified results.

## Cross-lecture notes (Lectures 19–24 as a block)

- **The week's arc:** Lectures 19–22 are mostly process/psychology and trade management (trailing partials, re-entries, sitting still, post-large-range-day and holiday rules) with the first-presentation FVG and opening-range-gap mechanics repeated daily; Lectures 23–24 are the payoff — a single multi-day Turtle Soup/OSOK trade to the Aug 13 daily FVG, reviewed top-down.
- **Rules that changed or were refined across this slice:** (a) Bearish order block: Lecture 20 gives the change in state of delivery as the LOWEST open of the up-closed-candle series; Lecture 24 adds the validation rule (a later candle must TRADE below that open, need not CLOSE below it) and the stop (OB high + 1 tick). (b) First-presentation FVG: Lecture 19 fixes the earliest formation at 9:31; Lecture 21 adds the 3-day life cycle; Lecture 22 adds trending-day one-chance-only and reclaimed FVGs; Lecture 24 adds FVGs in the 1:30–2:00pm window and the mohawk/one-standard-deviation wick allowance. (c) NFP: 2024 drops (or at least does not restate) the 2023 Mon–Wed-only rule while keeping the do-not-trade-the-release rule. (d) The 70% mid-gap figure is now sourced by ICT to data back to 1987 (Globex).
- **Numbers to carry forward (all ICT's figures, unverified where noted):** ORG mid-gap ~70% (9:30–10:00); 19,694.50/19,694.95 buy-side CE (Aug 29–30); Aug 13 daily FVG (Aug 12 high → Aug 14 low), target area 18,765.25, practical exit 18,770; 5 handles ES / 10–15 handles NQ as the beginner consistency goal; 1% risk, 1 trade/day, demo minimum 6 months (from earlier lectures, not restated in this slice except the demo point in Lecture 20).
- **Things ICT says are NOT real (his words):** inducement, smart money traps, "quarters theory" (the correct name is grading an inefficiency/price swing), candle range theory. Do not build ruleset elements under those names.
- **Unverified performance claims in this slice (do not present as results):** $100,000 in one trade / four days (Lectures 23–24); $25,000–$330,000 per trade; students making "$330,000 a week real money"; 5:1 gearing maths with garbled win-rate percentages (Lecture 20); the 70% mid-gap figure (claimed from 1987 data, no dataset shown).

---

## Cross-lecture summary (Lectures 25–29)

**What is genuinely new in this slice:**
1. **The complete FVG trade (Lecture 28)** — 3-candle numbering, entry at candle 3 high −1 tick / low +1 tick, aggressive stop above/below candle 2, conservative stop above/below candle 1, pyramiding schedule (6+4+2 short / add at upper quadrant, CE, lower quadrant long), grading with 25%/50%/75% quadrants, volume imbalance included in the measurement, ideal = far half of the gap stays open.
2. **The mechanical morning model (Lecture 29)** — gap ≥40 handles (sweet spot 40–100, defer over 200) + first presented FVG (9:31–10:00) → mid-gap target, 70% claimed strike rate, stop above/below candle 2, take 75–80% at mid-gap, runner to full close. This is the most ruleset-ready material in the slice.
3. **Inefficiency grading (Lecture 27)** — a bullish inefficiency should hold in its upper half and never trade to its low; scale in 1 contract at CE + 1 at the lower quadrant, stop 2–3 ticks below the low.
4. **Morning-after-large-range-day rule (Lecture 27)** — do not trade the morning session; come back 1:30pm for the PM session with the two-layer buy/sell-side map.
5. **Wick consequent encroachment (Lecture 26)** — a wick's midpoint is a precise level; bodies building around it signal continuation; wicks graded like FVGs (premium above, discount below).
6. **Missed-entry handling (Lecture 29)** — never chase, never fade out of anger; use the timeframe above your execution timeframe to find a lower-timeframe FVG entry into the same move.
7. **SMT refined (Lecture 29)** — compare candle bodies, not wicks; ES vs NQ is the deciding comparison.
8. **Breaker mean threshold (Lecture 29)** — half the breaker range; below it, no longs; reclaim = bodies staying inside after trading back above.
9. **Psychology protocol (Lecture 25)** — sit still the first 30 minutes, screenshot-and-annotate impulsive feelings, review at noon; breathing reset (exhale ≥2× inhale, 4–5s inhale, hold 4s); market replay is not a substitute for live tape reading.
10. **Dynamic risk (Lecture 26)** — do not move the stop to breakeven until 25% of target is reached; size so a stop-out does not hurt but you still care; start with micros.

**Claims to treat as ICT's claims, not verified results:** the 70% mid-gap strike rate; "1.5–3% a day" from 2–3 small scalps; the $630 / 20-handle live trade (paper account, stated on camera); "100 handles = $1,000 on one mini per week" framing; the algorithm / price-engine / "handshake" model of price delivery; the 19,695 and 19,926 levels as draws (his expectations, not outcomes — neither was traded to inside these lectures).

**Unresolved / flagged for the coordinator:**
- "Mohawk" is used in Lectures 26, 28 and 29 but never formally defined — treat as his slang for a wick colouring outside a PD array's lines.
- OTE inconsistency from earlier lectures (62–79% vs 62–70%) is not addressed anywhere in this slice.
- "Wick pools" (Lecture 29) and the order-block chapter (Lecture 27) are promised for later — not taught here.
- Lecture 28's inversion-FVG "trade it the other way at half size" has no entry trigger stated.
- ICT's own admitted errors in this slice: Lecture 28 — first-FVG misidentification (9:30 candle) and forgetting the "don't take these trades" warning; Lecture 29 — corrects the first-FVG point again.

---

## Cross-lecture notes for the ruleset builder

**New terms defined in this slice (usable in a ruleset):**
- High Resistance Liquidity Conditions (L36) — definition, signatures, and the 2× FVG stop rule.
- Low Resistance Liquidity Run (L36) — definition and the 1-tick-above-CE stop rule.
- Seek & Destroy day (L35) — every high and every low gets taken out. Distinct from high resistance (L36) — do not conflate.
- Time distortion (L32, L33) — price held inside inefficiencies waiting for a time window; algorithmic, not manual (per ICT).
- Breakaway gap (L32) — a FVG price runs through at macro time toward liquidity without returning.
- Balanced price range / BPR (L31) — area created by a stop run above an old high; trapped breakout buyers; price gravitates to opposing liquidity.
- Terminus (L35) — final target where the whole position closes; partials on the way, exit ahead of premium levels.
- Institutional order entry drill (L35) — partial entry into a FVG with relative equal highs + buyside just above. Name/wording [unclear in transcript]; rules incomplete (no stop given).

**Terms NOT defined in this slice (do not use from here):**
- Grey Pools (L30 — no captions, not studied).
- NDOGs beyond the Lecture 5 Asian-session protocol (L34 — no captions, not studied).

**Numbers that recur across the slice (keep as stated, with their gaps):**
- Opening range gap: 70% chance mid-gap is traded in the first 30 minutes. Preferred gap size: 75 handles ideal; under 40 handles = limp/anemic, expect a hard morning.
- First presented FVG: 9:31–10:00 on the 1-minute chart; never the 9:30 candle. Lifecycle ~3 days when extended forward.
- TGIF: Friday (or Monday) retracement of 20–30% of the weekly range.
- 20-handle minimum run filter for a setup (L31).
- $75–$100/day on one micro contract as the beginner goal (L31, L32).
- Macros: 9:50–10:10 spool window; hourly 20-minute windows (10 min before / 10 min after the top of the hour).
- Mini NQ $20/handle; micro NQ $2/handle.
- Stops: low resistance = 1 tick beyond CE; high resistance = 2× FVG range. Breaker stop 1–2 ticks beyond the extreme (prior teaching, not restated here).
- Partials: every time a low (short) / high (long) is taken out, take a partial; on high-resistance days take most of the position off early (6–7 of 10).

**Conflicts / inconsistencies to flag for the ruleset builder:**
- Order block: 2022 definition = a SERIES of same-direction candles; L31 restates it as "two specific price levels" (entry level + add-on level); L35 gives a third framing (down-closed candle, open to mean threshold, rigid). These are not the same definition — do not merge silently.
- OTE: the 62–79% vs 62–70% inconsistency from the 2022 mentorship is NOT resolved in this slice.
- FVG as "upper half stays open" (bearish) / "lower half stays open" (bullish) in L36 vs the earlier "CE must not be violated" framing — related but not identical; keep both as stated.
- ICT's own correction (L36): a reclaimed bullish FVG is NOT an inversion FVG. Any notes elsewhere that label a reclaimed FVG as an inversion need correcting.
- The "70%" mid-gap figure and the "20–30%" TGIF figure are stated without any sample, test or period — treat as ICT's claimed frequencies, not measured ones.

**ICT performance / factual claims in this slice (his words, unverified):**
- 1,400 handles in 2¾ weeks (L31); $34,000 run with private students in one session (L36); high-90% accuracy in private mentorship (L35); Americans cannot legally trade CFDs (L31/L32 — legal claim, not checked); no 2025 paid mentorship (L31); Bitcoin calls (L32); "two seek-and-destroy days never happen in the same week" (L36).

---

## 2024 series wrap-up

Scope note: this wrap-up is written from the lectures actually studied for this file — Lectures 1–7 (from the shared context) and Lectures 43–51 (this slice). Lectures 8–42 were covered by other helpers; their content is not summarised here, so this is a wrap-up of the series' bookends, not a claim about every lecture.

**The 3–5 most important models/concepts the 2024 series teaches:**

1. **Time first, price second.** Everything is organised by time: the three morning windows (7:00, 8:00, 9:00am), the 30-minute pre-market range + 30-minute opening range, hourly macros (10 minutes before to 10 minutes after the top of the hour), the 8:30 algo spool as its own event, the 10:00–11:00 Silver Bullet, the 10:30 range computation feeding the 11:30–1:30 lunch macro, the 1:30–2:00 PM session window, and last-hour trading. The dealing ranges, gaps and PD arrays only matter inside those windows. The 2024 series' distinctive contribution is the pre-market: the overnight range (12:01–4:59am) graded into quadrants, and the 6:00–9:30 pre-market session as a complete trading session in its own right.
2. **High vs low resistance liquidity run conditions — the condition filter.** The single most repeated idea in Lectures 43–49. Low resistance: separated candles, speed and distance, FVGs left partly open, no reclaims, fast runs to target. High resistance: candles overlapping the previous candle's range, deep retracements, FVGs fully closed and reclaimed, targets reached late or not at all. The filter decides whether to trade at all, how much leverage to use, whether to trail stops, and which stop rule applies. The low-resistance recipe: medium/high impact news + not a Monday + a clear draw (clustered gaps) + a 45+ handle opening gap (75 preferred).
3. **Dealing-range grading as the FVG / order block selection rule.** Grade a range (overnight range, or any dealing range) high-to-low into quadrants; when bullish, only FVGs/order blocks at or below the lower quadrant are tradable, entries and pyramiding happen at or below equilibrium, and the institutional order flow entry drill (enter at the FVG candle's low or the upper quadrant + 1 tick, expecting a partial fill) is how you enter in low resistance. This is the series' answer to "how do you pick the right FVG?" — and it replaces picking FVGs by shape alone.
4. **Opening gaps and clustered gaps as the draw on liquidity.** The opening range gap (previous settlement = 4:14pm RTH close; 70% half-gap fill in the first 30 minutes), the new week / new day opening gaps, and the clustering of two overlapping gaps acting as a magnet. Caleb's model — short/long into the highest/lowest level of the clustered gaps with the first low-hanging-fruit objective — is the most ruleset-ready model in the series: entry 1 tick beyond the FVG, stop from candle #1 or #2 by condition, one contract in high resistance, done after the first objective.
5. **The inside day → large range day setup, and the Power of 3 day shape.** A day inside the previous day's range (or ranges compressing below the 3-day average) predicts a large, usually low-resistance range day next; on a bullish one the midnight open sits near the day's low, price manipulates below the open, accumulates around it, then distributes one-directionally to smooth liquidity. The practical edge: know the day before that tomorrow is likely fast, and be positioned pre-market instead of waiting for 10:00 — and do NOT trade the morning after a large range day.

Supporting threads that run through the whole series: session highs/lows (London/Asia/NY AM/NY PM) as an endless supply of draws; SMT divergence as the re-coupling signal in decoupled markets (ES failing to make a lower low while NQ does); volume imbalances as the most flexible PD array (only a balanced range — bodies delivered on both sides — counts as support); news as a smokescreen (trade the runs, never the number); and the discipline layer — 1% risk, 1 trade/day, loss = done, demo minimum 6 months, small daily targets ($100–$250, 10 handles NQ / 5 ES) and "be content with enough."

**Biggest gaps a backtest ruleset would still need filled:**

1. **No displacement definition.** "Displacement" is the trigger for nearly every entry (FVG entries, inversion FVGs, shifts in market structure), but no lecture in this slice defines how big it must be, on what timeframe, or over how many candles. A tester would have to invent a threshold.
2. **Stop-loss rules are incomplete and condition-dependent.** The only exact stops are Caleb's (candle #1 vs #2 high + 1 tick, depending on resistance condition) and the breaker stop (1–2 ticks beyond the extreme, from Lectures 1–7). For the headline Lecture 48 entries (lower-quadrant FVG, IOE drill) no stop placement is stated. The IOE drill implies a very tight stop, but it is never spelled out.
3. **The dealing range is chosen by judgement.** Which high and low define the range, which extremes are discarded as "stop hunts," and how much of a FVG must sit below the lower quadrant ("a portion") are all discretionary. Two testers grading the same morning could pick different ranges.
4. **The inversion FVG no-retest entry is admitted to be unteachable.** ICT says he enters inside an inversion FVG before it proves itself, on conviction, and "I don't have any rules that I could adequately explain to know when it just runs away." Any ruleset must either always wait for the retest (and miss those moves) or invent a rule he does not give.
5. **Resistance classification has no threshold.** High resistance = "every subsequent candle shares the previous candle's range" — but how much overlap, over how many candles, and judged at what point in the session? There is no pre-open test; the classification is often only clear in hindsight. The low-resistance "recipe" is explicitly probabilistic, and the inside-day setup has no stated false-positive rate.
6. **The protracted-overnight model is mentioned but never taught** (Lecture 44: "I have tools for when it's doing the protraction"). A ruleset covering all mornings needs it.
7. **OTE levels conflict across the series** (62–70% vs 62–72% vs 62–79% vs 0.725/0.79 in Lecture 48) with no resolution — a tester must pick one.
8. **Seek & Destroy is never defined.** Named in Lecture 49 as "the aggressive form" of high resistance and used as the title of Lecture 51, but neither lecture defines its entry, stop, or target. Do not build a "Seek & Destroy" ruleset from these lectures.
9. **No position sizing beyond 1% risk, and no target rule beyond "smooth liquidity / clustered gaps."** Targets are draws (a level), not fixed R-multiples, so expectancy testing needs tester-chosen exits.
10. **Coverage gap in this file:** Lectures 8–42 were studied by other helpers, not here. Any series-level claim should be checked against their notes before being treated as complete — in particular, whether the mid-series lectures resolve any of gaps 1–8 above.


## 2025 Lecture Series


### Cross-episode patterns (what repeats in all six)

1. **Opening range = 30 minutes, always.** Midnight 12:00–12:30am, London 1:30–2:00am, NY 7:00–7:30am (kill zone, all instruments), equities 9:30–10:00am, PM 1:30–2:00pm.
2. **Liquidity first, displacement second, FVG third.** Every model here follows that order: raid a pool, displace hard, then the FVG/order block left behind is the trade.
3. **CE (midpoint) is the level that matters most** — for FVGs, wicks, ranges, gaps, and displacements alike. Bodies respecting CE = strength; bodies closing through CE = weakness/failure.
4. **Grade everything with quadrants (25/50/75).** The 20-day range, each daily wick, each gap, each displacement. A PD array is only high-probability when it sits on a quadrant level.
5. **Time and price must agree.** A level without its macro time (3:30am London, 2:50–3:10pm, 9:30 open) is not a trade yet.
6. **Inversion is a core move.** A FVG/order block that price trades through flips sides and becomes the trade in the opposite direction.
7. **Upper half = messy, lower half = strict** (for bullish moves; mirrored for bearish). Stop hunts and wicks through levels are expected above CE; below CE they are warnings.
8. **What ICT does NOT give in any of these six videos:** stop-loss placement, position sizing, exact entry order types, or an invalidation rule for any model. Any future backtest ruleset will have to invent or tester-choose those — they are not ICT's stated rules.
9. **What ICT says he keeps back:** how to pinpoint the exact daily high/low, and exactly where his stops go.

---

### 78. 2025 Lecture Series - SMC Opening Range Gaps (19:26)
https://www.youtube.com/watch?v=uIvlS330qrA

**Core concept(s)**
- The full rule set for the **Opening Range Gap (ORG)** — the dedicated video promised in #82. The key confusion it clears up: the ORG is NOT the new-day opening gap. ORG uses **regular trading hours only**; new-day / new-week opening gaps use electronic trading hours.
- **Premium ORG** = opens higher at 9:30am than the previous day's 4:14pm settlement. **Discount ORG** = opens lower. Classification only determines which way you draw the Fib.
- Gap-size rules: **≥120 handles** = extreme, likely keeps going in the gap direction, gap may stay unfilled; **20–75 handles** = good odds of trading to mid-gap (CE, 50%); **75–120 handles** = grey area, either direction, lean on other analysis.
- The ORG is a **true liquidity void** — zero buying or selling between the settlement price and the open in RTH — so price eventually wants to "do patchwork" and deliver back into it.

**How each concept works (plain terms)**
- Setup: chart toggled to **RTH** (lower-right corner), timezone **New York**. On a 1-min chart, anchor the Fib at the previous day's 4:14pm ET candle close (settlement) and drag to the next day's 9:30am ET open. Premium gap: draw up from settlement to open. Discount gap: reverse it.
- Fib levels: 0 (settlement), 25% (upper quadrant for a premium gap / lower quadrant for a discount gap), 50% (**consequent encroachment / mid-gap**), 75%, 100% (open).
- ≥120 handles (extreme premium gap): "probably going to keep going in the direction of an extreme gap like that." If it ever trades back, it usually stops around the **upper quadrant (25%)**. ICT's interest is ONLY at the upper quadrant; maybe CE later. The gap "could potentially keep the gap unfilled" — it may not come back to settlement at all that day, though it will "eventually at a later time" do so.
- 20–75 handles: likes the odds of it trading to **mid-gap (CE)**.
- 75–120 handles: grey zone — "I may have to just sit on my hands and wait till 10 o'clock and not trade anything at the opening range." Lean on other analysis: price location, economic calendar, seasonal tendencies, current market structure.
- Premium gap 20–75 handles, extra rule: wants to see price run in **pre-market (6:00–9:30am ET)** to an overnight London high, relative equal highs, or some high formed 6:00–9:30am — take buy side first — then trade back down to **minimum CE (50%)**, possibly full gap closure, depending on bullish/bearish bias or range.
- Opening range = first 30 minutes, 9:30–10:00am ET.
- Highlight EVERY gap on your RTH chart — each day's ORG levels stay relevant for days after (price keeps using old ORG levels).

**Chart examples ICT walks through**
- **NQ, Monday January 6, 2025, 1-min RTH:** premium ORG, "a couple hundred handles" (settlement 21,497 at 4:14pm Friday → higher 9:30am open Monday). Price traded higher, then the next day (Tuesday Jan 7) at ~3:00pm traded down into the **upper quadrant** — did not close the gap. ICT notes the same logic was traded the prior evening into the midnight opening range.
- **NQ, Tuesday January 7, 2025:** price broke lower, traded back up into the previous ORG, broke lower again, traded to the upper quadrant of the previous day's ORG, then to CE, then lower quadrant, then **complete closure** of the previous day's premium ORG — using every level in sequence.
- **NQ, Friday January 3, 2025 premium ORG:** market sold off into it — hit the high of the ORG, traded down to CE ("look at the bodies respecting the midpoint"), rallied, broke down, respected the low of the ORG, rallied to take out relative equal highs. CE offered another shorting opportunity mid-gap; lower quadrant, then the low of the gap.
- A very small ORG the next day: opened, traded down, came right back up into it, broke lower. Levels from the previous 24-hour session's ORG still in play.

**How it connects to Shaun's existing model**
- This is the most ruleset-ready material in the slice: ORG size bands (20–75 / 75–120 / 120+) give a concrete pre-open decision tree Shaun can backtest — which gap sizes fill to CE, which stop at the upper quadrant.
- The "run buy side in pre-market 6:00–9:30 first, then trade back to CE" rule is a specific version of Shaun's manipulation-then-move model, with a clock on it.
- The "sit on hands until 10:00" rule for grey-zone gaps reinforces Shaun's patience/discipline rules.

**Stated rules vs unclear/missing (gaps for any future ruleset)**
- Stated: RTH only, NY timezone; anchor 4:14pm close → 9:30am open; premium = gap up, discount = gap down; size bands 20–75 / 75–120 / ≥120 handles with the behaviours above; upper quadrant = 25%, CE = 50%; opening range = 9:30–10:00am.
- Stated: "if it opens higher I like to see it trade to... some high that was formed between 6 o'clock in the morning Eastern Time to 9:30" before trading back to minimum CE.
- Unclear: no entry trigger stated (limit at the quadrant? market on touch? wait for a FVG?); no stop-loss rule; no position sizing; the 75–120 band is explicitly discretionary ("I usually err on the side of what do I see in other analysis"); "eventually price will want to rebalance" has no timeframe — days later counts.
- Note: ICT says the Fib settings are shown on screen (toggle boxes) — the transcript gives the level names but not numeric Fib values beyond 0/25/50/75/100. The "upper quadrant" for a premium gap is 25% up from settlement; for a discount gap the equivalent target is the 25% level down from settlement (he calls it the "lower quadrant" in the discount case) — keep the direction straight when coding.

---

### 77. 2025 Lecture Series - SMC Trading Opening Range Gaps (32:37)
https://www.youtube.com/watch?v=pM8oWrcIJqU

**Core concept(s)**
- Applying the ORG rules from #78 to a live, pre-announced trade: **NFP Friday, January 10, 2025**. ICT had named the target level (20,983.75) on video the night before (Thursday), at the 17:48 mark of the ORG lecture, before either Friday's midnight opening range or ORG existed.
- **Midnight Opening Range (MOR):** the 12:00–12:30am ET range; standard-deviation projections (he cites 0.5 and -0.1 / -1 levels) give a rough idea where the daily high will form — "in close proximity to this extreme at negative-1." Caveat: on NFP/FOMC/CPI days these projections are less precise.
- **First Presented FVG (1st presented FVG):** the first FVG that forms on a 1-min chart from **9:31am onward** — it CANNOT be the 9:30 candle (Caleb's model rule). This video shows it as the entry vehicle inside the 9:30–10:00 opening range.
- **Inversion FVG / discount wick:** when price is below a discount wick, that wick becomes an "inversion premium" — a level to short into even without a gap there.
- **Market Maker Sell Model** (the narrative that framed the NFP call): original consolidation → rally → accumulation → reaccumulation → smart money reversal → low-risk sell → redistribution → second-stage distribution.
- **The daily notepad:** ICT keeps a small yellow notepad with every day's levels written down: ORG levels, MOR, 9:30–10:00 opening range, all quadrants, CE levels, previous day high/low, highest high and lowest low of the previous week, highest high and lowest low of the last 3 days. "It's the secret, it's the source code" — but useless without the prior teachings (bias, draw on liquidity).

**How each concept works (plain terms)**
- NFP setup: Friday's ORG was >120 handles (gap down) → per #78 rules, "not going to fill the gap." Price dropped below the pre-announced 20,983.75 level. The MOR had rallied beyond its -1 projection, broken lower, created a FVG that delivered to its CE and the -0.5 level, then dropped hard.
- Pre-8:30am trade: short 1 micro inside a FVG before NFP; price ran up above it and **stopped him out** (~$60 loss, "not even that"). He re-entered after the stop run — 3 micros — because the pre-announced liquidity pool was "absolutely going to be delivered." ~$1,000 profit in about one minute. Lesson he draws: being stopped out first doesn't invalidate the idea; the draw on liquidity was the plan.
- 9:30–10:00am trade: wait for the **first presented FVG** inside the opening range; short from it with the draw on liquidity at 20,983.75 (the purple level). Entry ~21,123.2, exit below 20,975.75 (below 20,983.75). These were **mini** contracts — "a little bit shy of $12,000 if you had taken that trade." He stresses he is showing his own real-money trade, not telling viewers to copy it.
- If price does NOT respect the levels pre-market: sit on the sidelines, wait for the opening range to complete, then trade **Silver Bullet at 10:00am**.
- 1st presented FVG and inversion FVG were first introduced in 2022 Twitter Spaces (audio only, "blue collar language," performed as a character); much of this model is **Caleb's model** — things ICT says he never intended to teach, now being documented because he's showing live executions.
- Money management aside: he withdrew $60,000 from the AMP account, leaving ~$600 after wire fees, and will grow that $600 "shoestring" account through the series to show what's possible with almost no money. (His claim; the $600 account is a demonstration, not a recommendation to trade with $600.)
- Prop-firm warning repeated: don't look at a big NFP move and think "30 minis × 20 accounts" — you'll pay reset fees; trade 1 micro if you must scratch the itch.

**Chart examples ICT walks through**
- **NQ March 2025, 1-min, NFP Friday Jan 10, 2025:** MOR (12:00–12:30am) high/low with 0.5 / -0.1 / -1 projections; rally beyond -1, break lower, FVG → CE → -0.5 → precipitous drop into pre-announced levels. Pre-8:30 stop-run above the FVG (stopped out), then aggressive drop. 9:30 open: gap down >120 handles; price works the 9:30–10:00 opening range, first presented FVG forms, short to 20,983.75.
- **Same day, 60-min context:** market maker sell model structure — consolidation, rally, accumulation, reaccumulation, smart money reversal, redistribution, second-stage distribution — then the gap down.

**How it connects to Shaun's existing model**
- The 1st presented FVG rule (first FVG from 9:31am, not the 9:30 candle) is a concrete "which FVG?" filter Shaun's model lacks — directly usable.
- The pre-announced-level discipline (name the draw on liquidity the night before, then wait for price to deliver) matches Shaun's DOL concept and is a good journaling habit.
- The stop-out-then-re-enter sequence is a useful psychological note: a stopped-out first attempt doesn't kill the idea if the draw on liquidity hasn't been reached — but note ICT gives no rule for *how many* re-entries are allowed.
- The "if levels aren't respected, wait for Silver Bullet at 10:00" rule is a clean fallback plan.

**Stated rules vs unclear/missing (gaps for any future ruleset)**
- Stated: MOR = 12:00–12:30am ET; projections 0.5 / -0.1 / -1 (daily high near -1); NFP/FOMC/CPI days less precise; ORG >120 handles → gap won't fill; 1st presented FVG = first FVG from 9:31am, never the 9:30 candle; if levels not respected pre-market → wait for Silver Bullet at 10:00am.
- Stated: "I don't want to ride through the 8:30 all the way to 9:30" — he took profit before the open rather than holding through it.
- Unclear: the MOR projection numbers are garbled in the transcript ("0.5 and 0.1 or 0.1... negative-1") — the exact projection set is UNCLEAR from this transcript alone; do not code it without another source. No stop-loss size stated for the NFP trades; no rule for how many times to re-enter after a stop-out; no entry trigger detail for the 1st presented FVG short (limit vs market); the "purple level" 20,983.75 selection logic is asserted, not derived on camera.
- ICT's claims (pre-announcement accuracy, prop-firm most-profitable customers are ICT-based, "$1,000 in one minute") are his claims, unverified. He also says "I'm never going to fully divulge" some of his insight — an explicit honesty flag that the model shown is incomplete by design.

---

### Slice summary (positions 83–69)

**Studied (10 of 13):** #83 Housekeeping, #82 Making Money With SMC Concepts, #78 SMC Opening Range Gaps, #77 SMC Trading Opening Range Gaps, #76 SMC Trade Example 01/14/2025, #75 NQ PreMarket Turtle Soup Short, #74 GBPUSD London Macro, #73 SMC New York NWOG With Forex, #72 SMC Algorithmic Market On Close Macro, #70 Lecture Review Feb 03, 2025.
**Not studied (3 of 13 — no captions in any language):** #81, #71, #69.

**Key new concepts/rules for Shaun's model (from this slice):**
1. **Opening Range Gap (ORG) — the headline addition.** RTH-only gap, prev-day 4:14pm settlement → 9:30am open, Fib quadrants. Size bands: 20–75 handles → trade to mid-gap (CE); 75–120 → grey zone, sit on hands till 10:00; ≥120 → gap likely stays unfilled, only the upper quadrant (25%) is the high-probability draw. Premium = gap up, discount = gap down (determines Fib direction). Pre-market 6:00–9:30am buy-side raid first, then trade back to CE (premium gaps).
2. **New Week Opening Gap (NWOG)** — Friday close → Sunday 6pm ET open (5pm forex), same quadrant treatment; convergence of NWOG + ORG quadrants = stronger support/resistance.
3. **Midnight Opening Range (MOR)** — 12:00–12:30am ET, with standard-deviation projections (daily high near the -1 extension); less precise on NFP/FOMC/CPI days. (Projection numbers garbled in transcript — UNCLEAR, needs another source.)
4. **First Presented FVG, pinned down:** first FVG from 9:31am onward inside the 9:30–10:00 opening range — never the 9:30 candle. The "which FVG?" filter Shaun's model lacked.
5. **Market On Close macro: 3:45–4:00pm ET** — observed, not taught; ICT explicitly refuses to teach it. Do not build a ruleset from #72 alone.
6. **IFVG qualification by bodies, not wicks:** bodies must stay in the lower half / at CE (bearish) or upper half / at CE (bullish); wicks poking through are stop-running ("Mohawk") and do not invalidate. Stop in the lower half of the IFVG (long) / upper half (short).
7. **Balanced Price Range (BPR):** two candles sharing the same space = a stop-placement anchor (stop just above/below that candle's open).
8. **Breakaway gap:** separation between one candle's high and the next candle's low — once price leaves the IFVG through it, it "should not come back"; the stop-justification signal.
9. **"Set the snare" / PD-array failure:** a bearish FVG taken out to the upside (or bullish FVG taken out to the downside) = trap = trade the reversal. A concrete trigger for Shaun's manipulation leg.
10. **Immediate rebalance entry:** retracement to a previous high (long) / previous low (short) while your side is being delivered — "codified to provide continuous price run entry points."
11. **Timing-chart rule:** use whichever 1–5 min chart has the cleanest inefficiency; timeframe is chosen per setup.
12. **Trade-management templates:** staged stop-lowering (NWOG high +1 tick → below CE → below NWOG low); partials at 8:30 low / 10am low / NWOG CE; don't rush the stop to breakeven (costs the best trades); scale size down in high volatility (20-handle stop on Feb 3 vs his normal smaller stop).
13. **Model framing (from #82/#83):** five tenets (one market; time-based delivery; key liquidity pools; inefficiencies that matter; simple entries + low-hanging-fruit targets); NQ micros first ($2/pt), $1,000 minimum live (his opinion), never straight to minis; income goal ~$50–60k/year first year; don't trade every day.
14. **Daily notepad:** ORG levels, MOR, 9:30–10:00 range, quadrants, CE levels, PDH/PDL, highest high / lowest low of the previous week and last 3 days — written down daily before trading.

**Biggest ruleset gaps remaining after this slice:**
- No fixed stop-loss rule anywhere (15 handles in #82 was day-specific; 20 handles in #70 was volatility-adjusted; stops are placed by array structure, not by a number).
- No position-sizing rule beyond "micros first" and "scale down in volatility."
- No entry-trigger precision for most setups (limit at CE vs market on touch vs wait for a candle close — varies by video and is often unstated).
- MOR projection values are UNCLEAR from the transcript; MOC macro is explicitly untaught; Caleb's model (source of the 1st presented FVG) is only partially revealed.
- No exit system beyond "low-hanging fruit + optional runner" — partial splits are never quantified.
- ICT states several times that he is deliberately withholding parts of the model ("I'm never going to fully divulge," "I'm not going to teach this to you") — any ruleset built from this slice is incomplete by his own admission.

---


## 2025 Lecture Series, positions 68–54 (oldest-first)


#### Coverage summary

| Pos | Date | Video | Duration | Words | WPM | Status |
|-----|------|-------|----------|-------|-----|--------|
| 68 | Feb 4, 2025 | SMC Forex Review | 20:37 | 3,372 | 164 | STUDIED |
| 67 | Feb 5, 2025 | NQ Live Execution Using Analysis I Shared In Student's Livestream | 5:21 | — | — | **NOT STUDIED — no captions in any language** (checked default, android, iOS clients) |
| 66 | Feb 5, 2025 | Forex & NQ Review | 47:48 | 7,868 | 165 | STUDIED |
| 65 | Feb 6, 2025* | Algorithmic Price Delivery Continuum | 39:29 | 6,737 | 171 | STUDIED |
| 64 | Feb 12, 2025* | Trading In High Resistance Liquidity Run Conditions With My Lunch Macro | 9:05 | 1,417 | 156 | STUDIED |
| 63 | Feb 13, 2025 | NQ Live Execution Using Analysis I Shared In Telegram | 20:48 | 2,918 | 140 | STUDIED |
| 62 | Feb 2025* | Inner Musings On Trading One Model & My Venom Model [Example Only] | 9:11 | 1,292 | 141 | STUDIED |
| 61 | Feb 19, 2025 | Telegram Commentary Review | 12:48 | 2,070 | 162 | STUDIED |
| 60 | Feb 21, 2025 | Forex GbpUsd Live Execution London Open Killzone | 59:19 | 8,434 | 142 | STUDIED |
| 59 | Feb 21, 2025 | NQ Futures Live Execution With Telegram Commentary | 16:51 | — | — | **NOT STUDIED — no captions in any language** (checked default, android, iOS clients) |
| 58 | Feb 24, 2025 | NQ Futures Live Execution With NY Lunch Macro | 8:09 | 1,105 | 136 | STUDIED |
| 57 | Feb 24, 2025 | NY Lunch Macro Rules & PM Session & Final RTH Hour Of Trading | 27:10 | 4,592 | 169 | STUDIED |
| 56 | Feb 25, 2025 | Telegram Commentary Market Review | 17:56 | 2,983 | 166 | STUDIED |
| 55 | Feb 28, 2025 | NQ Weekly Summary | 1:07:58 | 11,688 | 172 | STUDIED |
| 54 | Mar 22, 2025 | Algorithmic Timing & Journaling | 1:22:21 | 14,321 | 174 | STUDIED |

\* Dates for #65/#64/#62 inferred from surrounding sequence / content (Fed testimony week, Valentine's Day anniversary Feb 14); not stated on-screen in the transcript. Total studied: 13 of 15 videos, ~7h 03m, ~66,800 words.

---

#### Episode: Position 68 — 2025 Lecture Series - SMC Forex Review 02/04/2025
- **Stated:** IFVG valid only if bodies stay out of the far half after leaving; wicks may enter. SIBI/BISI flip role with bias. CE = 50% of wick or gap; mean threshold = 50% of order-block candle range.
- **UNCLEAR / missing:** No stop-loss rule for any of these entries; no rule for *which* SIBI/BISI qualifies (size? timeframe?); no invalidation rule for the equity-pool midpoint target; propulsion block has no formal definition beyond "mess inside the block" — how much imbalance qualifies is unstated.

---

#### Episode: Position 66 — 2025 Lecture Series - Forex & NQ Review 02/05/2025
- **Stated:** ORG definition and naming; discount ORG + bullish DOL = expect a sweep below then a run up (order: sell-side first, then higher). BPR = single down-close + single up-close candle. IFVG lower-half discipline.
- **UNCLEAR / missing:** IMP 24 is *not taught* — no rules at all; cannot be built into a ruleset from this video. No stop-loss distance rule (ICT used a "very small stop" and trailed it aggressively — no numbers). No rule for when a discount ORG *will* close vs defer. The "70% likelihood" style claims about ORG behaviour are ICT's assertions, not measured statistics.

---

#### Episode: Position 65 — 2025 Lecture Series - Algorithmic Price Delivery Continuum
- **Stated:** Cycle HTF→LTF on every new candle close; bearish FVG → study upper half, bullish FVG → study lower half; balanced half never needs to fill; stop in upper quadrant / just above the area; re-enter with half size if stopped out and the imbalanced half is re-tested without the balanced half filling; no FVG forming = high resistance = sit out.
- **UNCLEAR / missing:** No rule for how many candles of back-and-forth make a half "balanced" (how many touches? how much time?). Measuring-gap projection has no exact formula here (refined in #54). No stop rule for the Silver Bullet mentioned in passing. The claim "a FVG forms every 15 minutes" is ICT's assertion; no exception criteria beyond high-resistance conditions.

---

#### Episode: Position 64 — 2025 Lecture Series - Trading In High Resistance Liquidity Run Conditions With My Lunch Macro
- **Stated:** In high-resistance conditions, take partials early; stop to cover costs after first partial; IFVG upper-half exploration invalidates a bearish IFVG short.
- **UNCLEAR / missing:** No rule for *how much* to partial (ICT took 1 contract at a time, position-size dependent); no rule for when to re-enter after being stopped out vs when to quit for the day (he re-entered once, then stopped); lunch macro target selection here is pre-called, not derived on-screen.

---

#### Episode: Position 63 — 2025 Lecture Series - NQ Live Execution Using Analysis I Shared In Telegram 02/13/2025
- **Stated:** First FVG after a news event / in the opening range is the re-entry level; add on taps into the inefficiency; stop below the most recent 1m low; partial at minor buy-side to cover costs; raise stop to CE of the first presented FVG.
- **UNCLEAR / missing:** No rule for *how many* adds or at what spacing (discretionary); no rule for when the washout means "done" vs "re-enter"; position size (15 contracts) is illustrative, not a sizing formula; no R:R target rule beyond the pre-called DOL level.

---

#### Episode: Position 62 — Inner Musings On Trading One Model & My Venom Model [Example Only]
- **Stated:** One model / one instrument / one timeframe; no-trade days are expected; partials at turning-point highs.
- **UNCLEAR / missing:** Venom — no rules at all in this video (do not build anything from the name alone). No rule for *when* a partial is "enough" vs holding for the limit.

---

#### Episode: Position 61 — 2025 Lecture Series - Telegram Commentary Review 02/19/2025
- **Stated:** Gray pool = between the CEs of a premium wick and a discount wick; expect a daily higher low there; if short, exit there; if long, enter there *once price gives a PD array* (i.e. the pool alone is not an entry trigger).
- **UNCLEAR / missing:** Which two wicks? (Any pair? Adjacent? Specific timeframe?) No invalidation rule if price trades through the pool. No rule for the *entry* PD array inside the pool. Only one worked example — no failure example. Do not build a ruleset around this yet.

---

#### Episode: Position 60 — 2025 Lecture Series - Forex GbpUsd Live Execution London Open Killzone 02/21/2025
- **Stated:** Order block = last up/down-close candle on the operative timeframe (5m here), reference = its open; entry at BISI low / IFVG lower half; stop just above CE; lower stop only after a close below the wick CE; partial after first partial → stop to cover costs, then leave the trade alone until target or stop.
- **UNCLEAR / missing:** Which timeframe is "operative" for the order block is discretionary (5m chosen here, 1m rejected). The 3:50–4:10 macro timezone is unstated. No rule for add-on size (750k units added — Forex sizing, not transferable to NQ). No rule for when a Judas swing is "done" vs when the run continues.

---

#### Episode: Position 58 — 2025 Lecture Series - NQ Futures Live Execution With NY Lunch Macro 02/24/2025
- **Stated:** No morning trading after a large down day; lunch macro long needs a one-directional drop with no buy-side run; entry at immediate rebalance / reclaimed BISI low; IFVG lower half must not be re-entered.
- **UNCLEAR / missing:** No stop distance rule (stop "below" — how far is discretionary); no rule for *which* BISI qualifies if several form; the "rules" for target selection are deferred to #57.

---

#### Episode: Position 57 — 2025 Lecture Series - NY Lunch Macro Rules & PM Session & Final RTH Hour Of Trading 02/24/2025
- **Stated:** No trades 9:30–10:30 after a large-range day; lunch macro target = first high (down day) / first low (up day) after 10:00; swing low must hold; MSS needs no close; PM opening range 1:30–2:00 with its own first presented FVG; PM failure to push higher by 1:30 = flip to the sell model; entries inside the order-block candles' range are not chasing.
- **UNCLEAR / missing:** What counts as a "large-range day" (no threshold given). No stop-loss rule for the lunch macro long or the PM short. No rule for *which* PD array to enter the lunch macro on (IFVG, FVG, turtle soup — trader's choice). "70% ORG mid-gap retracement" is an asserted likelihood, not a verified rate. The pseudo market maker model has no formal entry trigger beyond "fails to go higher by 1:30" + inversion behaviour.

---

#### Episode: Position 56 — 2025 Lecture Series - Telegram Commentary Market Review 02/25/2025
- **Stated:** Smooth highs/lows get raided before the real move; IFVG failure to launch = short at the IFVG with CE as the barrier; re-entering the far half of an IFVG ends the trade.
- **UNCLEAR / missing:** No rule for how far the initial raid must go before the reversal is expected; no stop rule beyond the IFVG structure; the squeeze read is discretionary sentiment, not a rule.

---

### Position 55 — 2025 Lecture Series - NQ Weekly Summary 02/28/2025
**Link:** https://www.youtube.com/watch?v=-L9XMj50XG0 — **Duration:** 1:07:58

#### Episode: Position 56 — 2025 Lecture Series - Telegram Commentary Market Review 02/25/2025
- **Stated:** Take one side's liquidity first, then expect the other side; PD-array failure to reach CE/mean threshold = excess in the direction of travel; inside day = spring, release in bias direction; volume imbalance = wicks-only touch; gap grading = close-to-open; breakaway gap = first displacement of the week toward DOL; PM range 1:30–2:00; MOC 3:50–4:00.
- **UNCLEAR / missing:** No threshold for what counts as a "failure" to reach CE (how close is a failure vs a touch?). "70% mid-gap retracement" is asserted, not evidenced. Immediate rebalance has no quantified follow-through rule (which candle, how far). No stop/size rules anywhere in this review.

---

#### Episode: Position 54 — 2025 Lecture Series - Algorithmic Timing & Journaling 03/22/2025
- **Stated:** Sunday 6pm open anchors the week; 75–80% of a large range for turtle soups; breakaway gaps ~20–30% of implied dealing range, measuring gaps ~50%; opening ranges always 30 min (9:30–10:00, 1:30–2:00); first presented FVG chosen by displacement + narrative; Silver Bullet forms daily at 10:00; lunch macro 11:30–1:30; hourly macros :50–:10; NY Killzone 7:00–9:00 (±1h DST); journal macro times, ranges, FVGs, PD arrays, objectives, SD levels, drawdown, duration.
- **UNCLEAR / missing:** Standard-deviation formula for opening-range extensions — **not given**; do not invent one. Timing of *when* breakaway/measuring gaps form — explicitly deferred by ICT. No stop-loss or sizing rules. "Silver Bullet forms every day" and "9 times out of 10" are ICT's assertions, not verified rates. The 2.5 SD level's sign/direction in the transcript is ambiguous.

---

### Cross-video synthesis — new concepts & rules for Shaun (slice 68–54)

#### Episode: Position 54 — 2025 Lecture Series - Algorithmic Timing & Journaling 03/22/2025
- **IMP 24**: no definition, no rules — cannot be tested.
- **Venom**: no rules in this slice.
- **Gray Pool**: one example; which wicks, invalidation, and entry trigger all unstated.
- **Opening-range standard deviations**: levels named (1 / 1.5 / 2.5 SD) but the calculation is never given.
- **Stop-loss distances**: everywhere discretionary ("very small stop", "below the low", "just above CE") — no formula, no tick/point values, no ATR basis.
- **Position sizing**: illustrative only (15 contracts max in #63, 2-contract partials in #57, 750k Forex units in #60) — no sizing formula.
- **"70% ORG mid-gap retracement", "Silver Bullet forms every day", "9 times out of 10 IOFED", "FVG every 15 minutes"**: ICT's asserted frequencies, not verified statistics.
- **3:50–4:10 macro timezone** in #60 is unstated.
- **"Large-range day"** threshold for the no-morning-trading rule is undefined.
- **First presented FVG selection** is ultimately discretionary (displacement + narrative) — needs tester judgement, not a fixed rule.
- **When measuring/breakaway gaps form in time** — explicitly deferred by ICT to a future book.

#### Episode: Position 53 — 2025 Lecture Series - Weekly Option Strategy Intro | 03/28/2025
- STATED: measure CE from open to low of the longest tail (bearish context); Gray Pool = 2+ wick
  CEs; IFVG entry = first FVG after inversion validates, stop above CE; option writing = 1 option,
  ~1 week hold, exit when premium has decayed enough; writer risk exceeds premium.
- UNCLEAR / MISSING: no strike-selection rule (how far above the high?); no premium-size or
  account-size guidance; no exit rule for the option trade (when exactly to buy it back); no
  stop/hedge rule for the writer if price runs through the strike; put/call-ratio tools named but
  not shown. No ruleset can be built from this video alone — it is an intro only, by ICT's own
  statement. ICT cites Don Fishback's "90% odds" options course and Larry Williams as early
  influences (his claims about his own history).

---

#### Episode: Position 52 — 2025 Lecture Series - NQ Futures Review | 04/01/2025
- STATED: ORG = prior 4:14pm settlement to 9:30 open; CE = midpoint; first FVG after open is the
  PD array; below ORG high at 10:00 news = short bias for the move; CE retest after leaving ORG
  = second entry; measuring-gap duplication; Silver Bullet daily 10:00–11:00.
- UNCLEAR / MISSING: no definition of "event horizon" beyond the one worked example; no stop
  distance rule (stop "based on this high" — which high, how far, not quantified); no target rule
  beyond named liquidity levels; no rule for when the first FVG is disqualified (that is pos 49,
  already studied separately). ICT says the 8 core-content day-trading videos are the source
  material — this video adds no new rules, only application.

---

#### Episode: Position 50 — 2025 Lecture Series - NQ NFP Algorithmic Price Delivery | 04/04/2025
- STATED: PM OR = 1:30–2:00 ET; PM first presented FVG is the afternoon PD array; deliver into
  the 3:15–3:45 macro; IFVG = BISI broken through; CE of the IFVG is the turn level; liquidity
  void = no prints at all.
- UNCLEAR / MISSING: how to tell the "prominent" PM FVG from the "too small and insignificant"
  one — no size threshold given; no stop rule; no rule for which daily wick's quadrants to use;
  no entry trigger inside the 3:15–3:45 macro beyond "the candle at 3:45 turning at CE." ICT
  explicitly withholds PM-session details for his book.

---

#### Episode: Position 48 — 2025 Lecture Series - NQ Review & Extraordinary Volatility | 04/09/2025
- STATED: in extraordinary volatility, do not trade, do not chase, lower leverage; a stop loss may
  not protect you in a vertical news move; first FVG + BISI + CE-respect = long entry; exit at the
  short-term high / buyside.
- UNCLEAR / MISSING: no quantified stop or position-sizing rule; the 2-min BISI is admitted as
  possibly mis-annotated ("I may be incorrect... check it on your own chart"); no rule for when
  volatility counts as "extraordinary" vs normal — ICT's judgement call. No new ruleset material
  beyond the risk stance.

---

#### Episode: Position 47 — 2025 Lecture Series - Turtle Soup Deferred Entry With -Rejection Block
- STATED: breaker = last down candle before a run higher, full range incl. wicks; BISI traded
  through = bearish IFVG; entry at the rejection block (up-close candle) after price leaves the
  IFVG; targets = old hourly low / 18,080 / 17,700.
- UNCLEAR / MISSING: what exactly counts as a rejection block (which candle's close? how far from
  the IFVG?); no stop rule given for this entry; no rule for how long to wait ("deferred" = how
  many candles?); ICT says the full detail is reserved for his book. The demo-account disclosure
  means the execution is illustrative, not a live result.

---

#### Episode: Position 46 — 2025 Lecture Series - NQ Heavy Manipulation Review
- STATED: PD arrays expire (20/40/60-day lookback); PDAs reusable; OB + SIBI (+ IFVG) = IOE
  drill model; hard stop always, no mental stops; PM OR = 1:30–2:00, PM first FVG; macros
  10:50–11:10, 2:50–3:10.
- UNCLEAR / MISSING: the third PD array in the "three arrays" trio is not unambiguously named;
  no stop-placement rule beyond "3 ticks above the high" for this one trade; no quantified rule
  for recognising "manual intervention" in real time (back-and-forth wicks is descriptive, not a
  threshold). No new entry rule — this is mostly a risk/behaviour lesson.

---

#### Episode: Position 45 — 2025 Lecture Series - NQ Review April 24, 2025
- STATED: 60-min FVG traded through = IFVG; 15-sec OB long premarket; entry near/above the CE
  midpoint of the daily volume imbalance.
- UNCLEAR / MISSING: no stop, no target rule beyond "this little gap in here" / the buyside above;
  the $300–400 "guarantee" is ICT's loose description of banking partial profit, not a rule.
  Very thin video — 4:50, mostly recap.

---

#### Episode: Position 44 — 2025 Lecture Series - NQ April 28, 2025 Review
- STATED: –0.5 Fib of opening range = high-of-day projection; PM OR 1:30–2:00, obvious
  displacement FVG only; 3:15–3:45 macro for the PM delivery; gaps (NWOG/ORG) are draws, reusable
  within 20/40/60 days; SIBI below = bearish FVG again; FVG extended forward flips to IFVG.
- UNCLEAR / MISSING: which low→high defines "the opening range" for the –0.5 Fib (first 30 min?
  premarket range? — ICT says "this low to this high" on the chart without a session definition);
  no stop rule for the Mission Possible trades; no threshold for "obvious" vs "tiny crack" FVGs.

---

#### Episode: Position 43 — 2025 Lecture Series - NQ April 30, 2025 Review
- STATED: wick quadrants 25/50 (CE)/75 + high/low as targets; premium wick → discount wick once
  price goes above it; Venom = SIBI sweep below sellside + absorption candles + BISI displacement;
  entry = buy stop over displacement high OR limit at its open; stop = just below BISI CE; if
  price returns to/below BISI CE, it is not a Venom (invalidate); NFP-week last-hour avoidance.
- UNCLEAR / MISSING: how many "absorption" candles below the low qualify (a "few" — no number);
  no target rule for the Venom long (ICT exited early, no objective named); no position-size rule;
  ICT admits the full Venom model has more components he is withholding for the book.

---

#### Episode: Position 42 — 2025 Lecture Series - NQ May 01, 2025 Review
- STATED: Gray Pool = CE/midpoint of discount wick(s), projected forward; entry at the low of the
  pool; immediate rebalance = candle high retested by the next candle, then run; bullish OB =
  two consecutive down-close candles; IFVG validation = retest holds above the low/lower half
  after news; premium/discount via Fib from entry array to draw, 50% line.
- UNCLEAR / MISSING: Gray Pool — is it ONE wick's CE or does it require two+ (pos 53 says two or
  more; this video uses the singular)? Which wick(s) qualify (which timeframe, which candle)?
  No stop rule for the Gray Pool entry; no rule for which of the 3 entry methods to prefer.
  ICT says "81 ways" to enter — no enumeration. The 19,822.50 CE and 19,996.25 levels are
  day-specific, not rules.

---

#### Episode: Position 41 — 2025 Lecture Series - NQ AM Session May 05, 2025 Review
- STATED: wick = 5 levels (high, upper quadrant, CE, lower quadrant, low/open); CE 19,980 as
  discount array; 8:00am low intact = bullish, lost = deeper daily retracement; SIBI long —
  no return to lower half before buyside.
- UNCLEAR / MISSING: no stop rule for the long; the ~20,235 level is given approximately ("19,000
  or is it 20,235 or something like that") — do not treat as a precise level; no PM-session content
  in this video despite the promise.

---

#### Episode: Position 40 — 2025 Lecture Series - ICT Gauntlet & NQ AM Session May 07, 2025 Review
- STATED: Gauntlet = first (lowest) SIBI in the breaker leg that ran to liquidity; entry on the
  return into it after price trades above it; stop one tick below the low (for the 9:30
  liquidity trade); first relative equal highs from the open = target; daily bullish FVG close
  below = negation; PM/FOMC stay-away.
- UNCLEAR / MISSING: Gauntlet details deliberately withheld for the book (which SIBI counts when
  several exist? how far back in the leg? stop placement for the Gauntlet entry itself?); no
  rule for choosing between the Gauntlet, Silver Bullet, and Turtle Soup entries when all present;
  the "103,000" figure is ambiguous and unverified; narrative-vs-bias lecture not delivered here.

---

### Cross-video summary — what is NEW in this slice

| Concept | First appears | Ruleset-ready? |
|---|---|---|
| Premium/discount wick consequent encroachment (CE = 50% of wick, open→low or high→open); wick treated as a gap; graded 25/50/75 + high/low | Pos 53, then everywhere | YES — measure, project forward, trade the rejection/retest |
| Gray Pool (2+ wick CEs; entry at the low of the pool) | Pos 53 (named), Pos 42 (defined/worked) | PARTLY — singular vs 2+ ambiguity; no stop rule |
| The Gauntlet (first/lowest SIBI in a breaker leg; entry on return) | Pos 40 | PARTLY — core definition stated, details withheld for book |
| Turtle Soup deferred entry with –Rejection Block (wait for IFVG to be left, enter at the up-close rejection-block candle) | Pos 47 | PARTLY — trigger candle described, no stop/wait rule |
| Weekly option strategy (write SPX calls above expected weekly high; 1/week, ~1 week hold) | Pos 53 | NO — intro only, no strike/exit/stop rules |
| PM opening range 1:30–2:00 ET + PM first presented FVG + 3:15–3:45 macro delivery | Pos 50, 44, 46 | YES — times + array + macro window stated |
| Negative 0.5 Fib projection of opening range = high-of-day | Pos 44 | PARTLY — range definition (which low→high) unclear |
| Immediate rebalance (candle high retested by next candle, then run) | Pos 42 | YES — simple, stated as "the rules" |
| 7:00–9:30am premarket liquidity pools; first relative equal highs/lows from the 9:30 open as target | Pos 40 | YES — simple pre-open routine |
| Liquidity void = true no-print gap (FVG is NOT a void) | Pos 50, 48 | YES — definitional correction |
| 8:00am low as AM-session bullish invalidation | Pos 41 | YES — simple session rule |
| PD arrays expire: 20/40/60-day lookback; reusable, not one-and-done | Pos 46, 44 | YES — journaling rule |
| NFP-week discipline (trade Mon–Tue; tape-read Wed–Fri; no last-hour Wed/Thu; Fri NFP = carnival ride for new traders) | Pos 43, 42 | YES — calendar rule |
| SIBI reclaims bearish character once price goes below it (and mirror for BISI) | Pos 44 | YES — polarity rule |
| IFVG validation: retest must hold above the low / not enter lower half (after news) | Pos 42 | YES — confirmation filter |
| FVG with a wick laying over it (no body inside) revisited "90% of the time" | Pos 47 | NO — ICT's unverified % claim |
| Silver Bullet "every single day... without fail" 10:00–11:00 | Pos 52 | NO — ICT's claim, not a rule |

### Recurring gaps across the slice (for any future ruleset)
- **No stop-loss rules** for the new entries (Gray Pool, Gauntlet, rejection block, –0.5 Fib trade).
  The only quantified stops in the slice: "one tick below the low" (pos 40 liquidity trade),
  "3 ticks above the high" (pos 46, one trade), "just below BISI CE" (pos 43 Venom).
- **No position-sizing rules** anywhere in the slice; contract counts (4 contracts) are ICT's own
  size, not a rule.
- **No displacement definition** — still undefined, same as in the 2022–2024 notes.
- **No exit/target system** beyond named liquidity levels (relative equal highs/lows, wick CE,
  daily volume imbalance high, NWOG quadrants).
- **"Obvious" vs "too small" FVG** is judged by eye (pos 50, 44) — no size threshold.
- **Deliberately withheld material:** PM-session details, full Venom model, Gauntlet details,
  narrative-vs-bias lecture — all reserved for ICT's forthcoming book (Vol 1, "before Christmas"
  2025 per pos 47) or a later lecture. Do not invent these.
- **ICT's own admissions in this slice:** Apr 30 trade exited early against his own outline;
  Apr 23 short stopped out (~$2,200, his words); May 7 executions were squeezed around family
  time; the Apr 15 (pos 47) trade was on a paper/demo account; live calling of PD arrays ends
  after May 2025 because others resell his calls.

### Cross-video patterns in this slice (May 12 – June 21, 2025)

1. **One anchor level dominates the whole slice: the Feb 24, 2025 daily CIBBY** (with its CE ≈ 21,981 = the premium wick's CE, and 22,103 as the weekly wick CE). ICT references it in nearly every video from June 4 onward. For Shaun: a single higher-timeframe level, tracked for weeks, beats a fresh level every day.
2. **The 1st presented FVG, three flavours:** (a) Monday's 9:31 1-min FVG extended all week (Pos 39); (b) the 9:30 candle itself when it raids RTH highs on the open (Pos 34); (c) the PM session 1:30–2:00 version (Pos 38, 39). All three are "which FVG?" filters Shaun was missing.
3. **The opening range gap (ORG) CE rule, stated twice:** 70% likelihood of a pullback to the 50% of the settlement-to-open gap, by 10:00am ET (Pos 34, Pos 26). Most repeated testable rule in the slice.
4. **Range extension by half or full measure:** -0.5 / -1.0 Fib extensions of any range (Pos 28); -1.5 SD projection of the opening range (Pos 34). One principle, several applications.
5. **NFP-week calendar rules, stated three times:** Monday of NFP week is the setup day; done by 7:00am ET after Wednesday; Wednesday/Thursday = time distortion; NFP Friday 8:30am = the "carnival ride" (Pos 31, Pos 29, Pos 38 context).
6. **Bodies vs wicks, stated in nearly every video:** bodies tell the narrative, wicks do the damage; a wick poke ("mohawk") past a level is allowed, a body close through it is not.
7. **FVG character change:** a FVG that was bearish becomes bullish (and vice versa) once price trades through it and retests — inversion in action (Pos 34, Pos 33, Pos 26).
8. **Deliberately withheld material (hard gaps, do not guess):** the Friday 10:12am FVG's PDA (Pos 32); the ultra-tight-stop PD array, family only (Pos 27); the propulsion block's exact mean-threshold definition is garbled (Pos 30).
9. **Journaling as the method:** Storytellers = hindsight narrative journaling, annotate in-chart, one obvious setup/day for beginners, compare your notes to his video after (Pos 32, Pos 31). Plus the two-most-recent-15-min-FVGs canvas as the daily study drill (Pos 32).
10. **End of live callouts:** pre-market live pointing ends May 2025; from June, reviews are after-the-fact and Telegram becomes study notes (Pos 34, Pos 33). Journaling project last week of June 2025 (Pos 33).

### Gaps for any future ruleset (from this slice)

- **Venom model:** entry candle identity ambiguous between the 5-min and 1-min descriptions; CIBBY-then-BISSY sequence unclear; no sizing, no invalidation beyond the stop. Needs the April 3 Venom tutorial (Pos 51, outside this slice).
- **9:30-candle-as-1st-presented-FVG:** the criteria are shown by example (raid on RTH relative equal highs + premium gap open) but no checklist is stated.
- **Stops:** only three concrete stop rules in the whole slice — Venom (below the piercing candle), Pos 37 (half the wick — which wick is unclear), Pos 27 (1–2 ticks beyond the level that must hold; the precise version is withheld). No sizing rules except ICT's unverified 4.5–5% forex-compounding claim (Pos 32), which contradicts his 1% teaching elsewhere.
- **Market Maker Buy/Sell Models, Unicorn, Silver Bullet:** named repeatedly, never fully specified in this slice.
- **Event horizon:** "respectable amount of range" between PD arrays is not quantified (Pos 30).
- **IOFED:** named in one sentence only (Pos 33).
- **Propulsion block:** mean-threshold definition garbled in transcript (Pos 30).
- **Pos 35 (May 16, Advanced 1st Presented FVG Trade):** not studied — no captions. A ruleset built from this slice is missing whatever it taught.


---

### Cross-video themes in this slice (positions 25–14)

1. **The all-time-highs week (Sep 16–19) is one continuous lesson.** #24 sets the principles, #23 applies them on FOMC day, #22 on Thursday premarket/regular session, #21 is the live Friday trade, #20 is the Friday lecture (TGIF exception). Read them in order — they reference each other constantly (24,735, the premium wick, the volume imbalance, the 1st presented FVG).
2. **Grade every wick.** The single most repeated instruction in the slice: run a Fib over premium and discount wicks, mark 25/50/75, transpose the levels to the trading timeframe, and watch which wick price respects. #24 introduces it, #15 gives the selection procedure (plot them all, watch live), #16 adds "pick the longer one", #14 relaxes the Fib-direction fuss.
3. **Bodies vs wicks is the tape-reading rule.** Bodies must respect a level; wicks may poke through. Repeated in #19, #20, #21, #23, #24.
4. **Inversion FVG upper-half rule (forex).** DXY's bullish inversion FVG is the running thread of #19 → #16 → #14: stay in the upper half, midpoint is the line in the sand, lower quadrant kills the read. The Sep 24 video claims it played out "to the tick".
5. **FVG selection keeps getting refined.** 1st presented FVG (after displacement, inside the opening range) → prefer the pronounced displacement gap over a one-tick gap (#17) → the first one that formed after the open, "not using 9:30" (#15) → a FVG reused twice breaks on the third touch (#20/#21).
6. **Friday rules.** TGIF = 20–30% (up to 40%) weekly-range retracement, *except* at all-time highs (#20); Friday trades take low-hanging-fruit objectives only (#21); the market "cools the jets" into the weekend.
7. **New named patterns in this slice:** FOMC two-stage delivery (#23); unfinished business (#23); Venom (#23); reclaimed vs inversion FVG distinction (#22); lunch macro = first prominent sell-side after 10:00am when bullish (#22); market-maker sell model phases (#22); intermediate-term high = two lower short-term highs each side, Larry Williams structure (#17); breakaway gap defined live = gap inside a consolidation or at a HTF PD array midpoint (#16); measuring gap ≈ halfway (#18/#16/#14); propulsion block = candle to halfway, no close below it (#19); Judas swing (#14); shoulder block (#18).
8. **Gaps for any future ruleset (recurring across the slice):** no stop-loss placement or distance rule in any video; no position sizing anywhere; no exact entry trigger (limit at CE vs market on touch) stated; no quantified probabilities except the 70% opening-range-CE figure (#18, ICT's claim) and the 90% inversion-FVG figure from the earlier teaching lectures; the intermediate-term high and the "tear off lower" have no confirmation trigger; wick selection is explicitly discretionary ("no hard and fast rule", #15); the FOMC two-stage model has no directional rule for which way Stage 1 goes.
9. **ICT performance claims in this slice (his claims, not verified):** nobody can pick a bull-market top; the DXY inversion-FVG call "proving authorship" / "delivering to the tick"; the 70% opening-range-CE likelihood; authorship/originality claims (coined the terms before 1996, Wyckoff would take notes, "no one can promise profitability"); his own trade in #23 got stopped out before the objective, and in #21/#20 he admits deviating from his own stop rule mid-trade — worth keeping as evidence his rules are discretionary in practice.

#### Episode: Position 13 — Focus On Index Futures, September 25, 2025 (12:18)
- **Stated:** grade the longest wick; use upper/lower quadrant + CE; FVG flips character when traded through; bodies respect levels, wicks may overshoot.
- **Gaps / UNCLEAR:** no entry trigger, stop, or target rule given in this video (it is a review, not a model tutorial); the "24,000" level quote is garbled in the transcript.

---

#### Episode: Position 12 — Focus On Forex & Index Futures, September 29, 2025 (23:20)
- **Stated:** ~80% inversion-FVG formation pattern; stop just above the inversion FVG for the short; mid-range = no trade; don't short ATHs without experience.
- **Gaps:** no fixed stop distance (just "right there"); no target rule beyond "next pool of liquidity"; the 80% figure is his claim, unverified.

---

#### Episode: Position 11 — ICT Suspension Block & Review, September 30, 2025 (22:25)
- **Stated:** suspension block = one candle, volume imbalance both ends; wicks crossing over irrelevant; grade quadrants/CE; flips character like an inversion FVG.
- **Gaps:** no entry/stop/target rules given; no definition of "volume imbalance" beyond the gap between one candle's close and the next candle's open (clarified in Pos 09); ICT says there are more arrays he is NOT sharing — UNCLEAR what they are.

---

#### Episode: Position 10 — ICT NQ Futures Tape Reader Session, October 1, 2025 (1:02:24)
- **Stated:** NY time; 4:14pm close / 9:30 open define the ORG; NDOG 5pm→6pm; 70% retrace to CE by 10am; scale out at stacked levels; observe for months before trading live/funded.
- **Gaps:** no stop-loss rule; no entry trigger beyond "long the sweep below the low" (turtle soup, implied not specified); 70% figure unverified; no rule for when the ORG is small vs large.

---

#### Episode: Position 09 — ICT Forex & Futures Market Review, October 3, 2025 (29:00)
- **Stated:** suspension-block anchoring; longest-wick selection; lower-low + imbalance → likely inversion FVG; prominent displacement for 1st presented FVG; never move stops until structure breaks.
- **Gaps:** Venom not defined; swing-projection Fib settings only partially given ("standard deviation +2" — exact TradingView setup UNCLEAR); no entry/stop numbers.

---

#### Episode: Position 08 — ICT Forex & Futures Market Review, October 4, 2025 (16:58)
- **Stated:** TGIF weekly-range percentages; carry big ORGs forward a day; CFD ORG construction via 4:14pm/9:30am.
- **Gaps:** no TGIF entry/stop rule in this video (model taught in 2024 lectures); EURUSD quadrant labels garbled in transcript.

---

#### Episode: Position 07 — Advanced ICT Liquidity Concepts, October 11, 2025 (1:14:02)
- **Stated:** breakaway/measuring gap = unfilled inefficiency between two quadrant levels; PDAs valid up to 60 days; keep today + 3 prior ORGs; inversion breaker uses mean threshold; bodies-above-ATH staging; never pick tops; don't chase; don't hold overnight.
- **Gaps:** no entry/stop/target for the distribution short (it is a read, not a model); no displacement definition (standing gap from 2022/2023 notes); OTE 62–79% vs 62–70% inconsistency from earlier mentorship still unresolved.

---

#### Episode: Position 06 — ICT Secret To Selecting Algorithmic PD Arrays, October 14, 2025 (2:22:46)
- **Stated:** FVG must sit on a quadrant level; unfilled FVG = strength; never buy full closure; kill the long below the upper quadrant; unfinished business = wick-only liquidity take; keep 20 days of opening prices; NY killzone 7–10am; don't trade consolidations.
- **Gaps:** NO stop-loss distance, NO position sizing, NO target rule beyond "next liquidity / 70.5 / NWOG high" (context-dependent); the "secret" is a filter, not a complete model; gold $5k and seasonal fall-low are his views, not rules; several price quotes garbled in auto-subs.

---

#### Episode: Position 05 — ICT Forex & Futures Market Review, October 15, 2025 (18:45)
- **Stated:** suspension-block CE used = no retest wanted; shared PDA value → pick a different wick; opening range is 30 min; macro 7:50–8:10am.
- **Gaps:** no entry/stop/target rules (review format); two price quotes ambiguous in transcript (25,250; 24,672.50 quadrant label self-corrected in-video).

---

#### Episode: Position 02 — ICT General Market Commentary, November 14, 2025 (3:38:32)
- **Stated:** SMR = purge; low-risk entry = inversion FVG else first FVG; 70.5 objective; purge & revert 3-day high; cut half on body close below CE; trail stops under swing lows; 2nd-stage never stop-hunted; SMT hierarchy; volume-imbalance vs void distinction.
- **Gaps:** no position sizing; no fixed stop distance (stops are structural, distances vary); 70.5 and purge-&-revert hit rates are his claims, unverified; "never stop-hunted" is an absolute claim — treat as his rule, not a verified fact; no rule for when a model is invalidated beyond the CE-body-close / unicorn stop-hunt conditions.

---

#### Episode: Position 01 — ICT General Market Commentary, November 24, 2025 (1:35:48)
- **Stated:** NWOG defined, keep ~5 weeks; BPR = overlapping one-candle buy/sell delivery; 1st presented FVG earliest 9:31; minor pools = first-30-min range; consolidation midpoint = bullish/bearish line in the sand; scale out per target; trail stops under swing lows.
- **Gaps:** no Silver Bullet entry/stop/target numbers in this video (model taught in 2024 lectures); 70% ORG claim unverified; "260 handles" is his claim; no rule for how far above the BPR to target if it breaks through.

---

### Cross-video synthesis (positions 13–01)

#### Standing gaps (still unresolved after this slice)
- **No displacement definition anywhere** — ICT uses "displacement" constantly but never defines it (same gap as in 2022/2023 notes).
- **No position sizing, no fixed stop distances, no fixed targets** — stops/targets are always structural (CE, swing low, next liquidity, 70.5).
- **No Silver Bullet stop-loss rule** (restated in Pos 01/06 by reference only).
- **No entry trigger for the market-maker model** beyond "back above the SMR candle's open" and the FVG itself.
- **OTE inconsistency unresolved:** 62–79% (Pos 07) vs 62–70% (2023 notes) vs 0.725/0.79 (2024 notes).
- **"Never stop-hunted" (unicorn) and the 70%/80% figures are absolute claims by ICT, unverified.**
- Venom model mentioned once (Pos 09) but not defined here; "more [arrays] that I'm not going to share" (Pos 11) — UNCLEAR.
- Several price quotes garbled by auto-subs (flagged UNCLEAR inline).


## 2026 ICT Smart Money Concept Lecture


#### Episode: Position 143 — From Vision To Execution
- "Cibby" never defined (see glossary).
- No stop-loss rule stated for the first-presented-FVG idea; no position sizing.
- No definition of "time distortion" beyond the name.
- Admin notes (not trading rules): first book drops June 2026; live streaming resumes Feb 10, 2026; he says "don't buy it [the book]" — everything is free on YouTube.

#### Episode: Position 142 — ICT 2026 Smart Money Concepts Lecture | January 02, 2026
- No fixed stop-loss distance rule (only "give it ~3 handles" as a guideline, and "don't strangle it").
- No rule for WHEN the buy-side inefficiency does NOT exist — then the right-side FVG is acceptable (he says so, but no selection rule between multiple right-side FVGs).
- The "70%" figure is his claim from experience, not a shown backtest.

#### Episode: Position 141 — ICT 2026 Smart Money Concepts In Action | January 06, 2026
- No entry trigger rule stated beyond "went long on the very next candle" after the wick — discretionary.
- No stop distance, no sizing (demo account).

#### Episode: Position 140 — ICT 2026 Smart Money Concepts Lecture | January 12, 2026
- The "80% likely" and "70%" figures are his experience claims, not shown backtests.
- No stop-loss rule for the pre-market first-presented-FVG setup (only "use stop losses" in general).
- No rule for choosing between two smooth levels of similar quality (he picks "the most obvious" — discretionary).

#### Episode: Position 139 — ICT 2026 Smart Money Concepts Lecture | January 13, 2026
- No sizing formula beyond "trade one" and the overleveraging gut-check.
- No rule for how far above/below candle #1 the stop goes ("one tick" is implied by #134, not stated here).
- "Cibby" appears again without definition (see glossary).

#### Episode: Position 136 — How Do I Engage Markets When I Don't Have An Initial Bias?
- No rule for how to decide "bullish" vs "bearish" from the first-hour range beyond "upper half = bullish focus" — discretionary.
- 16ths on the fib: mentioned once, never shown.
- No stop distance rule (only "wider in volatility").

#### Episode: Position 135 — ICT Technical Review | NQ Futures March | February 03, 2026
- No entry trigger specified for the SMT-qualified short (which PD array, which timeframe) — discretionary.
- No stop rule given in this video.

#### Episode: Position 134 — ICT 2026 Smart Money Concepts Lecture | February 10, 2026
- The "stop-loss game" is explicitly withheld — the biggest known gap in this slice.
- No rule for which of several REL pools is THE draw when both sides are equally smooth (he picks "the smoothest" — discretionary).
- No take-profit rule beyond "one tick below the pool" for beginners.

#### Episode: Position 133 — ICT 2026 Smart Money Concepts Lecture | February 11, 2026
- No stop rule in this video.
- "70%" and "100+ handles ideal" are his experience claims.
- The exact fib levels he writes manually are shown on screen, not enumerated in the transcript — the quadrant/eighth structure is known, the specific levels for the day are not recoverable from text.

#### Episode: Position 132 — ICT 2026 Forex & Futures Commentary | February 17, 2026
- No entry/stop rules in this commentary video — it is levels + bias only.
- The "unicorn" is named but its full rule set is not given here (first/second stage distribution are described, not defined with entry/stop rules).

#### Episode: Position 131 — ICT 2026 Smart Money Concepts Lecture | February 23, 2026
- No rule for sizing the "build another entry" after the first short (he says one contract, then build — no add rule).
- The 9:30-candle FVG special case is explicitly withheld ("there's very specific things… I don't want to talk too much about it").
- "100% strike rate" for key-level + time + PD array is his claim, contradicted by his own stopped-out examples in the same video — record as claim only.

#### Episode: Position 129 — ICT 2026 Smart Money Concepts Lecture | February 27, 2026
- "Cameron… he's got the 51%" — garbled in the transcript (51% of what is unclear: win rate? no-losing-days? — recorded as UNCLEAR, do not cite as a stat).
- No rule for how many legs / how far to trail (discretionary: "stop being greedy").
- No sizing rule for the HFT setups beyond one micro.

#### Episode: Position 128 — ICT 2026 Smart Money Concepts Lecture | February 28, 2026
- No rule for distinguishing "trending" vs "consolidation" day in real time beyond the shape of the morning (discretionary).
- The 40%/60% TGIF numbers are stated, not backtested in the video.
- Crude $152 and "melt into the lows all summer" are forecasts/opinions, not rules.

#### Episode: Position 127 — ICT 2026 Market Commentary | March 08, 2026
- Bitcoin is announced at the end ("now I'll look at Bitcoin") but the transcript ends with GBP/USD — the Bitcoin section is NOT in the transcript (possibly cut off in captions or in the video itself). Do not claim it was covered.
- "Only three individual companies that make up [the Dow]" — his loose phrasing; the Dow has 30 components. Noted, not corrected in the notes beyond this flag.
- No intraday entry/stop rules in this video — weekly levels and bias only.

#### Episode: Position 126 — ICT 2026 Micro Emini S&P 500 Live Trade Execution | March 09, 2026
- "This is the CV that I'm using as an inversion fair value gap" — "CV" is unclear in the transcript (possibly "CB" / candle body / CIBI). Recorded as stated, meaning UNCLEAR.
- No rule for when the IFVG fails beyond the body-close invalidation.
- The $176 morning and $1,000 assignment are his claims/demo results, not verified.

#### Episode: Position 138 — ICT 2026 Smart Money Concepts Lecture | January 29, 2026 (1:43:51)
- "Sibby / cibby" never defined — same open item as #143/#139. Do not use as a ruleset term.
- No stop-loss rule for the beginner cookie-cutter trade beyond "frame risk" / "realistic stop" — no distance, no anchor (contrast #139, which states FVG stops: long below candle #1's low, short above candle #1's high — **#138 does not restate that rule**).
- No position-sizing formula; "three micros" is a suggestion, not a risk model (contrast #134's 0.25–0.5% / $2,500-per-micro model).
- No definition of "time distortion" or of the unnamed discount PD array he alludes to (the one he would use if the wick had stayed below 26,161.25) — he explicitly says he will not teach it.
- No selection rule when multiple SIBI PD arrays exist, or for when the SIBI low is never reached.
- "One micro can make a surgeon's salary in a year" and "base hits make millionaires" are HIS claims, not verified results. The 26,122.50 "to the tick" level match and the "200 handles" style claims elsewhere are likewise his, not verified.
- The "first Tuesday of February" start is a personal parameter, not a tested rule.

### Cross-video themes worth carrying into the master notes / future ruleset
1. **Displacement now HAS a definition** (#140): a run through a high/low at a specific time. First presented FVG must displace; <10 handles in NQ is ~80% likely NOT it (#140); SIBI immediately right of a wick is not a valid FVG — grade the wick instead (#129).
2. **Session vs kill zone** (#140): Asia 7pm–5am (KZ 7–9pm), London 2–5am KZ (sweet spot 4am), pre-market 7–9am, NY 9:30–4:00. Hunt liquidity across the whole session, not just kill zones.
3. **RTH opening range gap is the backbone**: prev settlement (4:14pm, or 5:00pm) → 9:30 open; grade with quadrants + eighths; CE 70% by 10:00am; gaps stay valid for days after filling; gradient levels on the gap ARE the PD arrays (#128).
4. **First presented FVG rules accumulated**: after Turtle Soup or session start; 9:31–10:00 window in the opening range (earliest 9:32); keep on chart 20 days; stop at candle #1 (one tick beyond); buy FVG high/upper quadrant, don't wait for CE; enter sub-minute FVGs in the lower half; stops on the HTF high in high volatility.
5. **Regime filter — high vs low resistance liquidity runs** (#133/#128): bar-coding = stand down; porous + inefficiencies = trade. Inside-day (body) compression precedes expansion (#131). TGIF: 20–30% weekly range, 40% min / 60% extreme in consolidation weeks (#128).
6. **Lunch macro** (#128): 11:30–13:30 → the 10:00 low (consolidation day) or first low after 11:30 (trending day); PM opening range 13:30–14:00. Don't trade 11:30–13:30 if new (#143).
7. **SMT bounded** (#135/#131): qualifier only, never a selection/timing tool; use ONLY at liquidity runs / volatility injections / opening range. Method: line chart by high (bearish) / low (bullish) (#127).
8. **Risk model** (#134): 0.25–0.5% risk (max 1%) for two years; ±$2,500 equity = ±1 micro; one micro only while learning; $50/day base-hit drill → $1,000/4 weeks (#126). Overleveraging gut-check (#139). Never let a stop go stale (#142). One-contract stop rolling via displacement (#129).
9. **Event horizon** (#129): midpoint between two key PD arrays is a draw; break below = sustained run likely.
10. **Volume imbalance neutralization** (#128): dead once a later candle body fully covers it. Suspension block: volume imbalance top AND bottom; CE is the bias trigger (below = bearish, above + outside = inversion/bullish) (#136/#135).
11. **Explicitly withheld / unknowable**: the "stop-loss game" (he will never teach it, #134); the 9:30-candle FVG special case (#131); 16ths on the fib (hinted once, #136); "cibby" (undefined); "CV" (#126); what is in the 82 PD arrays (he jokes 81/82); the Zircon model (#137, silent); the Feb 24 CISD trade (#130, no captions).
12. **ICT's own admissions**: generally wrong on CPI/PPI direction (#139/#129) — sit out 8:30 news, then target pre-move liquidity. First book June 2026, Vol. 1 with a 60-minute-range chapter (#134); he says "don't buy it." Live streaming resumed Feb 10, 2026. He trades demo in Jan–Feb and starts real money around the first Tuesday of February; January is the yearly candle's accumulation phase.
13. **Performance claims (HIS claims, unverified)**: $2,100 paper in a holiday trade (#143); 200+ handles Jan 2 (#142); ~150-handle morning run Jan 12 (#140); Cameron ~30% in 2 weeks on micros, ~$3,000, real account (#131); $60–80k swings directing his kids' trading of his account (#129); "millions" by veteran students (multiple videos); 70%/80%/90% figures throughout are experience claims, not shown backtests.

---

#### Episode: Position 125 — ICT 2026 Market Commentary, Mar 09, 2026 — 1:23:46
- **Stated:** propulsion-block validation (above opening price), mean-threshold
  invalidation, retracement must stay in upper half; inversion FVG must trade
  to its lower end.
- **UNCLEAR:** no stop-loss rule given for a propulsion-block trade; no stated
  target beyond the general draw on liquidity.
- **Assignment given:** one micro contract only. **Next-day plan stated:** wait
  for 9:30 opening range, first FVG, then Silver Bullet at 10am, PM session if
  nothing. ES level 6847.5 flagged as an upside concern.
- **Opinions (not rules):** Bitcoin going to zero, max 127k.

---

#### Episode: Position 124 — ICT 2026 Market Commentary, Mar 10, 2026 — 45:16
- **Stated:** SIBI conditional logic; first presented FVG needs displacement;
  upper-half respect for discount arrays in bullish flow.
- **UNCLEAR:** no stop or target rule attached to the SIBI conditional; "high
  resistance liquidity run conditions" named but the exact conditions are not
  enumerated here.

---

#### Episode: Position 123 — ICT 2026 New York Lunch Algorithmic Theory, Mar 11, 2026 — 27:40
- **Stated:** lunch window ends 1:30pm; PM opening range 1:30–2:00pm; carry the
  pre-take FVG to the next day and fade the trade into it.
- **UNCLEAR:** no stop-loss rule for the next-day fade; no stated criteria for
  how far into the FVG price must trade before the short is valid.
- **Opinion:** triple witching / historic put holdings holding the market in
  range.

---

#### Episode: Position 122 — ICT 2026 Market Commentary, Mar 13, 2026 — 47:03
- **Stated:** mitigation-block reclassification; parent/propulsion hierarchy;
  volume-imbalance definition; wick-CE short trigger.
- **UNCLEAR:** no rule for how far a mitigation block may be traded into
  before it is invalid; no stop rule for the wick-CE short.
- **Opinions:** seasonal — spring ranges loosen, summer volatile; crude >130
  expectation. Rollover note: March H → June M.

---

#### Episode: Position 121 — ICT 2026 EOD Market Review, Mar 13, 2026 — 47:50
- **Stated:** immediate-rebalance delivery window (same day or next day);
  complex-reversal invalidation (trade below it on day 2); wick-CE rules.
- **UNCLEAR:** "institutional order flow entry drill" is named only — no steps
  given. No stop/target rules for the pseudo model 2022.

---

#### Episode: Position 120 — ICT 2026 Market Commentary, Mar 17, 2026 — 42:43
- **Stated:** rollover-week light volume; notepad method; first presented FVG
  at 9:32 with upper-half sensitivity; body close below wick CE to open sell
  side.
- **UNCLEAR:** the "smooth edges made jagged" drill is named, not detailed.

---

#### Episode: Position 119 — ICT 2026 Market Commentary, Mar 19, 2026 — 1:33:22
- **Stated:** inversion FVG validation steps; range-reset reclassification;
  event-horizon partial (~25% off, 20% runner).
- **UNCLEAR:** no stop rule for the inversion FVG entry; the runner's exit is
  not defined (exits remain his admitted weakness).
- **Risk management stated:** manage risk, take profits at intermediate /
  long-term highs; don't trade FOMC days.

---

#### Episode: Position 118 — ICT 2026 Market Commentary, Mar 21, 2026 — 1:03:08
- **Stated:** time-distortion direction (up when noisy, down when high
  resistance); SIBI body rule.
- **UNCLEAR:** no threshold for when to switch timeframes; no exit system
  (admitted weakness).
- **Opinions:** EUR/GBP tend higher into May, decline in summer; June–July
  small tendency higher.

---

#### Episode: Position 117 — ICT 2026 Market Commentary, Mar 25, 2026 — 30:06
- **Stated:** volume imbalance defined by bodies, wicks don't cancel it;
  explicit invalidation triggers.
- **UNCLEAR:** "best-of-best setups" is a standard, not a rule — no criteria
  given for what qualifies.

---

#### Episode: Position 116 — ICT 2026 Market Commentary, Mar 27, 2026 — 1:53:05
- **Stated:** FVG candle-count test (1–2 max); suspension-block body rule;
  breakaway-gap definition; peel 1 of 2 on a warning sign; stop one tick
  above the high.
- **UNCLEAR:** "warning sign" that triggers peeling is not defined; no rule
  for when a run counts as "in a hurry" vs lethargic.

---

#### Episode: Position 115 — ICT 2026 1st Hour Dealing Range, Mar 28, 2026 — 1:26:30
- **Stated:** FHDR window (9:30–10:30); 70% CE rule; 75% projection exit;
  3-candle trailing stop; first presented FVG after FHDR break.
- **UNCLEAR:** the projection's exact construction (standard-deviation-like)
  is not specified precisely enough to code; no stop rule for the FHDR-break
  entry itself beyond the trailing stop.

---

#### Episode: Position 114 — ICT 2026 Market Commentary, Apr 06, 2026 — 54:22
- **Stated:** turtle soup plan with two targets and a stop; swing high/low by
  bodies; wick-obstacle body rule.
- **UNCLEAR:** "stop above the gap" — which gap, and how far above, is not
  pinned down; no rule for position size.

---

#### Episode: Position 113 — ICT 2026 Market Review, Apr 06, 2026 — 2:10:42
- **Stated:** premium-gap SOP with 70%-by-10:00 CE rule; three-PD-arrays
  warning; wick salience over nearby FVG.
- **UNCLEAR:** "shark bite" sizing and exit are not specified; no rule for
  what counts as a PD array "giving up its strength" beyond the count of three.

---

#### Episode: Position 112 — ICT 2026 Opening Range Tape Reading, Apr 07, 2026 — 39:19
- **Stated:** demand follow-through within two candles; stop-placement filter;
  2 months of tape reading before trading a model.
- **UNCLEAR:** the difficulty rating (8/10) is subjective with no scoring
  rubric; no rule for exactly when the "both sides cleared" narrative is
  confirmed vs still in progress.
- **His claims:** "No one can promise to turn you into a profitable trader
  (those who claim so are liars)"; wins on a day like this = lottery /
  happenstance.

---

#### Episode: Position 111 — ICT 2026 Market Review, Apr 07, 2026 — 49:52
- **Stated:** reclaimed FVG upper-half body rule; "give up the whole range =
  fluff, stay out for weeks"; don't trade without stop losses (a 1-min
  400-handle candle ends accounts).
- **UNCLEAR:** no rule for how much of the range must be given up to count as
  "fluff"; the ceasefire/market-manipulation narrative is his interpretation
  and speculation, stated as such by him.
- **Opinions (not rules):** May all-time highs for index futures on a new Fed
  chair; crude still bullish; his geopolitical interpretation of the 2-week
  ceasefire (people moved away from targets so strikes can follow later).
  He says explicitly he is speculating and is not militarily trained.

---

#### Episode: Position 110 — ICT 2026 OR Tape-reading, Apr 08, 2026 — 50:04
- **Stated:** draw-first rule; 6–8 weeks tape reading then 6–8 weeks paper
  minimum; journal as KPI; retracement must stay below the lower quadrant
  after breaking a suspension-block low; protect the stop and stop for the day.
- **UNCLEAR:** no objective test for "the majority of the time" your draw
  plays out (what percentage counts as consistent?); the difficulty of the
  day is judged by feel, not a rubric.

---

#### Episode: Position 109 — ICT 2026 Market Review, Apr 08, 2026 — 25:39
- **Stated:** first presented FVG at 9:30/9:31; bodies-out-of-upper-half rule;
  FVG-before-the-low-taken rule; failure-to-reach-a-level = bearish.
- **UNCLEAR:** no stop rule attached to the FVG stay-open entry; no
  definition of how many candles of "staying open" confirm the read.

---

#### Episode: Position 108 — ICT 2026 Tape-Reading Opening Range, Apr 10, 2026 — 31:15
- **Stated:** decoupling lowers probability; rejection-block line in the sand;
  inversion FVG upper-half rule; first FVG must show its hand within 1–2
  candles; don't chase CPI.
- **UNCLEAR:** no threshold for how much disagreement counts as decoupling;
  no rule for how far below the rejection block price must stay to remain
  "heavy."

---

### Slice summary — new concepts and rules (125–108)

**New named concepts in this slice:**
1. **Propulsion block** (125) — last down-close candle in a down-close series;
   validated by trading above its opening price; mean threshold must not be
   breached; retracement stays in the upper half.
2. **Mitigation block** (122) — an OB consumed in a run to liquidity becomes a
   mitigation block on return, not a buying OB.
3. **NY Lunch Algorithmic Theory** (123) — lunch window ending 1:30pm ET;
   carry the FVG formed immediately before a lunch liquidity take to the next
   day and fade the trade into it.
4. **First Hour Dealing Range (FHDR)** (115) — 9:30–10:30 ET range, graded and
   projected downward; 75% level as realistic exit; 3-candle trailing stop;
   first presented FVG after the FHDR breaks is the one to trade.
5. **Time distortion** (118) — go up in timeframe when low-TF action looks
   like noise; go down when high-TF resistance needs detail. Plus "time
   distortion inside inefficiencies" (116): 1–2 candles max inside a valid FVG.
6. **Immediate rebalance** (121/122) — DXY daily pattern; strongest PD array
   per ICT; complex reversal if it fails on day 2.
7. **Decoupling** (108) — the three averages disagreeing = messy price action,
   lower probability, lower precision.
8. **"Phil"** (113/114) — manual intervention personified; fade it.

**Reusable rules / SOPs:**
- Premium gap protocol (113): premium open → expect a trade down to CE by
  10:00 (70%); low-hanging fruit = 9:30 open / first-minute low.
- 70% rule: price tries for the CE of the RTH ORG in the first 30 min (115);
  same 70% framing in 112 (discount gap, CE hit immediately).
- FVG stay-open / bodies rule (109, 110, 111): bodies must not enter the
  upper half of a bearish FVG (or lower half of a bullish one); wicks may tag;
  strongest when nothing touches it.
- Wick salience (113, 108): a wick next to an FVG is the more salient array;
  stops must account for the wick.
- Inversion FVG validation (119): below the BISI, close below its low
  (bodies), retrace to midpoint with bodies below; first FVG touch after
  trading below the low again = entry.
- Three PD arrays breaking = you're offside — reduce or close (113).
- Turtle soup plan (114): run above relative equal highs → pullback → target
  1 = BISI midpoint, target 2 = 9:30 open; stop above the gap.
- Swing highs/lows by bodies, not wicks (114).
- Draw-first rule (110): determine where price is likely to go before any
  setup; the study journal is the KPI.
- Learning sequence (110/112): 6–8 weeks tape reading only (no demo/paper/
  prop), then minimum 6–8 weeks paper trading; OBS screen recording to review
  sessions; market replay is inferior.
- Event-horizon partial exits (119): ~25% off at the event horizon, 20%
  runner.
- SIBI if-then logic (124): an unfilled SIBI implies the sell side will be
  taken; a filled one implies it won't.

**Carried-forward gaps (still unresolved in this slice):**
- No displacement definition anywhere.
- No stop-loss rule for most new entries (propulsion block, lunch FVG fade,
  inversion FVG, FHDR break); exits remain ICT's admitted weakness.
- No exit system; the 20% runner's exit is undefined.
- "Institutional order flow entry drill" (121) named, never defined.
- OTE conflicts from earlier rounds remain unresolved.
- Difficulty ratings (e.g. 8/10 in 112) and "consistency" thresholds for the
  learning sequence are subjective — no rubric given.

**Context caveat:** videos 108–113 sit inside an extreme event-driven climate
(US/Iran, Strait of Hormuz, CPI week). Several calls are explicitly "don't
trade this" advice and ICT himself steps back from live trading into pure
education in video 111. Rules stated in that climate should be re-checked in
normal conditions before being built into a ruleset.

---

#### Episode: Position 107 — ICT 2026 Futures Weekend Review | April 11, 2026
- **Stated:** toggle rollover adjustment only to find volume imbalances; suspension block = bodies not connecting + wicks overlapping; CE = 50% of the range (close-to-open for suspension blocks, including bracketing imbalances); RTH ORG half-gap hit 70% in first 30 min (ICT's claim); discount ORG (CE above open) → long bias to half-gap, CE below open → short bias; bodies must not breach a PD array's CE in the direction against the bias; Judas swing = opening fake run opposite the real move; TGIF = Friday retrace into 20–30% of weekly range (stated, not defined in detail here).
- **UNCLEAR:** exactly which toggle states (rollover on/off, settlement on/off) correspond to which view — he demonstrates it visually on screen but the transcript alone cannot pin down a settings recipe; "octane levels" beyond quadrant/octant/halves are named but no full Fib settings list is given in words (he says "screenshot that" while showing settings on screen — **the transcript does not capture the Fib settings**); no stop-loss distance, no position sizing, no entry trigger (limit vs market) for the ORG half-gap idea in this video.
- **GAPS for a ruleset:** the 70% ORG stat has no sample, timeframe, or market scope stated (which days? NQ only?); no rule for what to do if price reaches CE in the first candle vs later; no rule for when the ORG bias is invalidated; no definition of "manual intervention" that a backtest could detect.
- **ICT's performance claims (his claims, not verified):** 33–34 years' experience; "I'm telling you with facts and details where it's going to go"; a standing **$5 million challenge** to anyone who can prove he copied his logic from another source (he says he did not learn from Chris Lori — he says Lori paid him to improve Lori's teaching; unverified); claims his live calls go where he says "most of the time". He also says he uses **16 different models** and may use one he hasn't taught yet.
- **New-student guidance (not a trading rule):** learn the first 60 minutes (9:30–10:30) first, then the first 30; look for 20–40 handle moves offered "dozens of times" intraday rather than chasing 200–500 handle home runs; practice entries (OB and FVG strategies) to desensitise fear of entering; collect a baseline sample over **6–8 weeks** of one thing (win rate, failures, largest drawdown before stop-out, time to target). He promises follow-up lectures that week on journaling and on entry drills with limit/market orders (see positions 103/101 in this slice).

---

#### Episode: Position 106 — ICT 2026 Futures Opening Range Tape-Reading | April 13, 2026
- **Stated:** sit still when 50/50 or when risk can't be framed; reclaimed FVG judged by body close vs CE (above = bullish, below = bearish); bodies must stay out of the opposing half; next-FVG entry on the lower timeframe; stop below the low in the worked example; high-probability buy-side pool = highest high with a slightly lower high to its right; target 70%+ strike rate for a developed model (ICT's aim, not a verified result).
- **UNCLEAR:** no fixed definition of "minor" buy-side/sell-side (how many handles, what timeframe's swing); the high-probability pool rule has no distance threshold for "slightly lower"; no rule for how long to wait at a crossroads before withdrawing interest; "rejection block" is named but not defined here.
- **GAPS for a ruleset:** no entry trigger precision beyond "the next FVG" (which candle, what confirmation); no stop distance beyond "below the low"; no sizing; no rule for when the NWOG/RTH ORG read expires intraday.
- **ICT's performance claims (his claims, not verified):** 2M+ YouTube subscribers, "tens of thousands each month"; says his calls happen in real time, "not after the fact", and that other live streamers are guessing; says he has never taken a funded-firm deal. **Opinions, not facts:** expects markets to become "much, much more violent and one-sided" then cleaner once a new Fed chair arrives in May 2026 (he says the chair is "part of the club" running Trump); claims other mentors' live-chat emoji enthusiasm is a sentiment indicator marking short-term highs/lows.

---

#### Episode: Position 105 — ICT 2026 Futures Opening Range Tape-Reading | April 14, 2026
- **Stated:** TGIF = Thu 1pm ET → Fri final hour, 20–30% weekly-range retracement (40% rare outlier); TGIF deferred = if no retracement by Friday close, expect it Monday; Judas projection = open-to-low drop added above the open on bullish days; news high/low are the levels, content ignored; low-hanging fruit = closest target first; short the weakest average (lower highs + broken lows); bullish FVG continuation = bodies stay out of the lower half after closing above the midpoint.
- **UNCLEAR:** TGIF — "a whole lot of things have to be implemented for you to determine exactly when it's going to start" (his words) — the *timing* trigger within Thu 1pm–Fri close is not given here; whether the 20–30% is measured from the high or from the full range in both directions is described loosely; the Judas projection has no stated invalidation (what if price drops more than the open-to-low?); no rule for how far below sell-side price can go ("how far can it go below the sell side… that's the information you're getting when you do this" — i.e. grade the wick, no number).
- **GAPS for a ruleset:** no stop, sizing, or entry trigger for TGIF or the Judas projection; no definition of when a week "counts" as having retraced (wick vs body to 20%?); no threshold for "slightly lower" in six-sister comparisons.
- **ICT's performance claims (his claims, not verified):** says the Saturday targets were hit exactly as called ("stick it right up your ass… it did exactly what I said. All targets"); repeats the $5M challenge; says his logic is found nowhere else. **Opinions, not facts:** expects the market to keep rushing up toward the highs ahead of a new Fed chair in May 2026; calls the market "highly, highly manipulating".

---

#### Episode: Position 104 — ICT 2026 Futures Review | April 14, 2026
- **Stated:** lunch macro can start 10:30 (half of 10:00–11:00), lunch session 11:30–1:30; macro default = run to sell-side (bullish context); strong-bullish = only last 1–2 trailed lows, bearish = lowest low after 10:00; turtle soup = buy-side run at macro time after insufficient retracement → short, target dealing-range lows; BISI/SIBI gap takes precedence, ideal objective = CE of the wick; bearish OB = up-close candle whose open is traded back through; bearish inversion = bodies stay in lower half, upper half must give way.
- **UNCLEAR:** the mini-equivalents for his micro sizing (10 micros = "two minis" per ICT, inconsistent with contract spec); whether the macro's sell-side default also flips in a bearish day (implied, not stated); what counts as an "insufficient" retracement (no measurement given).
- **GAPS for a ruleset:** no stop-loss rule for the turtle-soup short (stop above the high is implied, never stated); no sizing rule; no rule for when the macro window closes (11:10 in the example is just when it happened); no entry trigger precision (market orders at the OB — no limit price given).

#### Episode: Position 103 — ICT 2026 Entries & Drills | April 15, 2026
- **Stated:** drills = demo only, 1 micro, 1:1, 10–15 handle targets, 2–3/hour, 15+ min/day; CE as a stop (one example); stop above the high for shorts; high-resistance = shared ranges/barcode, low-resistance = free-running with many inefficiencies; relative equal highs must be taken "to it and through it" with acceleration; stop-hunt half-leg projection = next threshold; wick CE body rule; four MMSM per hour (one per 15-min interval).
- **UNCLEAR:** Silver Bullet is named but not defined here; which FVGs qualify for drills (any FVG? only the first? — he enters several, some "sloppy"); the exact stop placement varies by example (CE vs above high vs below low) with no selection rule.
- **GAPS for a ruleset:** no rule for when a drill FVG is valid vs "too sloppy" (he skips some for being too small, no size threshold given); no MMSM rules; no definition of "time distortion" resolution beyond "price must leave it".
- **Honesty note:** TradingView paper trading malfunctioned during this session (a stop didn't execute, a limit didn't fill). ICT closed the long manually and counted it as a stop-out. Drill outcomes in this video are therefore partly platform-affected, and he says so on stream.
- **ICT's performance claims (his claims, not verified):** says every profitable trader practices outside their live account; rates the morning 9/10 difficulty; says 18 months is a realistic timeline to taking money out.

---

#### Episode: Position 102 — ICT 2026 Asian Session Short Review | April 14, 2026
- **Stated:** 9:50–10:10 macro = hunt setups in that window; wick Fib needs only CE + low; bearish FVG entry between wick CE and the wick; inversion confirmed by bodies outside the FVG on the return/break; partials at swing low, inside gap, final limit at annotated low.
- **UNCLEAR:** why 9:50–10:10 (no derivation); the video's date (see date note); what makes the deeper liquidity pool "too shallow" vs the chosen low (judgement call, no measurement).
- **GAPS for a ruleset:** no stop placement stated for this short; no sizing; no rule for choosing the final target low vs the deeper pool.



---

#### Episode: Position 101 — ICT 2026 Entries & Drills Part 2 | April 16, 2026
- **Stated:** premium gap (open > prior 4:14pm settlement) = shorts only; 70% to half-gap in first 30 min; -0.5 Fib projection beyond full gap fill; pre-session FVG (7:00–9:30) as entry anchor; 9:30 open is always a retestable level; line in the sand = high above (bears) / wick CE after a closing-basis low break; 1:1 model viable for a skilled reader.
- **UNCLEAR:** "intermediate hours opening range gap" — undefined; which FVG at the open to avoid vs use (judgement, no rule); whether the -0.5 projection applies symmetrically to discount gaps (not demonstrated).
- **GAPS for a ruleset:** no stop rule for the ORG short (stop above the high is implied, never stated); no sizing; no rule for when the 70% read expires (first 30 min only?); daily-range calculations promised but not delivered here.
- **Honesty note:** TradingView paper-trading lag (30–40 sec fills) again corrupted the live drill — ICT could not enter/manage as intended, though the called levels still played out. His frustration with the platform is on record in the video.
- **ICT's performance claims (his claims, not verified):** 34 years' experience ("November 5th this year"); "tens of thousands of instances" of these patterns seen across all markets; says no other school of thought teaches the -0.5 projection.

---

#### Episode: Position 100 — ICT 2026 Futures Market Review | April 17, 2026
- **Stated:** event horizon = halfway between two liquidity pools; premium sensitivity = lower half (bearish), discount sensitivity = upper half (bullish); ORG exploration below the gap → -0.5 standard-deviation projection; time distortion → go up a timeframe; 9:30 open is a retestable level.
- **UNCLEAR:** no threshold for when TGIF is overridden by a "freight train" (judgement); no rule for the Friday ETH-through-level scenario (just a watch item).
- **GAPS for a ruleset:** no entry/stop/sizing in this review (it's a levels briefing, and he announces a switch to verbal call-outs instead of live demo entries).
- **ICT's performance claims (his claims, not verified):** daily high 26,562.75 called live "to the tick" (he cites a community member's timestamped notes as verification — not independently verified here); says he coined all these concepts in **1997** and no book before that taught them; claims $300–400B/day runs through CME products; says the market is "absolutely AI autonomously driven algorithmically" and "rigged to the tits" (his framing).

---

#### Episode: Position 99 — ICT 2026 Futures Market Review | April 18, 2026
- **Stated:** bolo = rejection block + CE of lower wick; do not trade in it; not even a wick touch is acceptable; keep stops outside it; propulsion block = two down-close candles, no body below the parent OB's mean threshold; OB bodies must stay above mean threshold; AAA inversion FVG = no CE touch + no bodies on it; resting stop = fixed until target.
- **UNCLEAR:** CISD — only a working description ("the change in the state of delivery is this candlestick's opening price"); which candle qualifies is not defined in words; the bolo's exact boundaries (rejection block edge vs CE — which edge of the rejection block?) are shown on chart, not specified in words.
- **GAPS for a ruleset:** no entry rule for the bolo (by design — it's defensive); no stop distance for propulsion blocks; no rule for when a manual intervention is expected vs algorithmic delivery (his distinction is asserted after the fact).
- **ICT's performance claims (his claims, not verified):** says his pre-vacation calls (draw into relative equal lows, then aggressive acceleration above the inversion FVG to relative equal highs) played out exactly; says the Friday stop run was manual intervention targeting his publicly declared resting stop (his claim).

---

#### Episode: Position 98 — ICT 2026 Lecture: Trading ATH In The ICT PD Array Matrix | April 20, 2026
- **Stated:** ATH matrix = toggle continuous contract on, use old wick CE + ORG CE + TGIF 20% as the matrix; premium wick = above candle / above price, discount wick = below; TGIF: Friday → Monday → abandon by Tuesday; discount gap at ATH: allow full closure + exploration above ORG high as discount support; candle close below lowest octant = probably no full gap closure; first presented FVG = the one before displacement that takes the swing low; inversion entry zone = CE to low of wick; bolo = stop must sit outside it, if touched you're wrong, don't re-enter; re-add only after a 20–30 handle retracement.
- **UNCLEAR:** premium/discount wick has two overlapping definitions (candle-relative vs price-relative); which average leads (NQ vs ES) is judged by proximity, no measurement given.
- **GAPS for a ruleset:** full stop-loss management deliberately not taught; no sizing; no entry trigger beyond "at CE of the wick" (limit vs market not specified); no rule for how far above the ORG high an ATH exploration can go before the discount-support read fails.
- **ICT's performance claims (his claims, not verified):** says the Oct 30 wick CE and TGIF levels framed the day; says this matrix lesson was on his "never teach" list since BabyPips 2010–2012. **Opinions, not facts:** weekend geopolitical sentiment "probably going to be the opposite" because someone trades on it; claims the administration/others are insider trading (his opinion).

---

#### Episode: Position 97 — ICT 2026 Low Probability Tape-reading | April 21, 2026
- **Stated:** low-probability (Fed/news) = observe only, no real-money participation; first utilization validates an FVG — carry it forward; inversion requires a body outside the FVG + return; mohawk wicks are permissible; OB series rule (last candle if largest or smallest, first/lowest if uniform); real liquidity = bodies; premium sensitivity = bodies only in lower half (bearish), discount = bodies only in upper half (bullish).
- **UNCLEAR:** the OB series rule as stated has an odd edge: last candle is used whether largest OR smallest, first only if uniform — the boundary between "uniform" and "smallest/largest" is judgement; "starter position" size is not quantified.
- **GAPS for a ruleset:** no stop/sizing for the between-FVGs entry; no threshold for when news makes conditions "low probability" vs normal (Fed speeches are named, but no calendar rule).
- **ICT's performance claims (his claims, not verified):** none of substance in this video beyond the Monday-trade recap; says he feels singled out by platform issues (his feeling, not verified).

---

#### Episode: Position 96 — ICT 2026 Futures Market Review | April 21, 2026
- **Stated:** 81 entry models exist (bolo/BPR are defensive, not entry); BPR protects stops like a bolo; if a defensive array fails, expect a structure shift the other way; FVGs can revert to first utilization after inversion; three RTH ORGs suffice for intraday; body just below the ORG low → lower prices later in the day; engineered buy-side = relative equal highs left behind.
- **UNCLEAR:** what the 81 entry models are (not listed); which three ORGs count when sessions overlap (he uses shaded boxes for Mon/Tue/Fri ORGs).
- **GAPS for a ruleset:** no enumeration of the 81; no stop/sizing; no rule for when a BPR is "formed" (how many touches?).
- **ICT's performance claims (his claims, not verified):** says his 26,695 target was tweeted that morning and hit; says the afternoon MES move was manual, not algorithmic (his claim).

---

#### Episode: Position 95 — ICT 2026 Fading Run To ATH Using MMSM | Judas Swing | April 22, 2026
- **Stated:** short the failed ATH run (Judas swing) from the suspension block; bodies must stay below wick CE; body above wick high = bail half; too many candles inside a SIBI without dropping = expect a rip up, peel off; limit touched-not-filled = take a market partial; "never go wrong taking profits".
- **UNCLEAR:** no formal MMSM definition (entry trigger, displacement requirement, stop distance, target selection beyond "sell-side below"); micro-to-mini equivalents as stated by ICT (20 micros = "two minis", 30 = "three minis") are inconsistent with contract spec (10 MNQ = 1 NQ mini) — his sizing words don't match the math.
- **GAPS for a ruleset:** no stop distance (stop above the wick high is implied, never stated as a rule); no sizing rule; no rule for how many candles inside a SIBI is "too many"; no MMSM buy-model counterpart in this video.
- **ICT's performance claims (his claims, not verified):** none of substance; he says he was "getting lucky" in this trade and that "Phil" (manual intervention) was active.

---

#### Episode: Position 93 — ICT 2026 Futures Review | April 24, 2026
- **Stated:** wait for the daily high to book, then short it to a pre-posted target; three drives above buy-side = short setup; body in lower half after CE touch = confirmation, no confirmation = "BS"; take a partial on every new lower low near target; peel partials when candles share range; no normal-size positions over the weekend; one micro once or twice a week in volatile conditions.
- **UNCLEAR:** no stop distance for the three-drives short (stop "really high up" — no level); no rule for how far below the high the third drive must form, or what counts as a "drive" (how many candles / how much separation); Wed's "stop-through but not a loss" statement is contradictory as given.
- **GAPS for a ruleset:** three drives has no formal definition (number of drives, minimum separation, displacement requirement); no target rule beyond "draw on liquidity below" / 26,805 terminus; no Thursday-high rule (when exactly in the afternoon).
- **Non-trading content (recorded, not a concept):** a long PSA about online drama, stalking, people coming to his house, and dialling back his "Stone Cold Steve Austin" persona to "Mr. Rogers" — he says he felt "the Lord" laid it on him to be more careful. Also geopolitical views (Middle East escalation, aircraft carriers, a prediction that a nuclear weapon will be used in his lifetime and markets will gap down) — his opinions, not trading rules, and not verified. He also says X is his only social media (no Instagram/TikTok) and that he posts levels on X in advance as "watermarks" against impersonators.
- **ICT's performance claims (his claims, not verified):** back-to-back ATH shorts Wed and Thu to target 26,805; "I smashed it this week… it's a murder scene".

---

#### Episode: Position 92 — ICT 2026 Trading MNQ Futures & CFD US100 | April 28, 2026
- **Stated:** gray pool = between two wicks' CEs, split in half, no bodies in it, sharp drop expected from it; time stop = 2–3 candles of no progress; body close below a minor sell-side wick's CE = enough to trust the move lower; bodies out of the upper half of an inversion FVG; event horizon between two lows = partial zone; stop above the high, kept wide in volatility.
- **UNCLEAR:** "lower quadrant 75 level" — which range's 75% is not specified; "654 club" slang unexplained; exact sell-side target numbers are garbled in the transcript (CFD vs futures prices differ); the morning TGIF long's entry trigger is only sketched (Judas swing → daily bullish OB → propulsion block → gaps → 30% weekly range).
- **GAPS for a ruleset:** gray pool has no formal construction rule (which two wicks qualify, how far apart, minimum size); no stop distance; no sizing rule; no rule for when a gray pool is invalidated beyond "bodies in it".
- **Contradiction flagged:** in this video ICT says he posted the lay-of-the-land "first on my Instagram account, that is my actual official Instagram" — but in pos 93 he said "I don't post anything on Instagram. I don't post anything on TikTok and I don't have any other social media." Both statements are in the transcripts; recorded as contradictory, not resolved.
- **ICT's performance claims (his claims, not verified):** the CFD trade "proved" his theory transfers to CFDs; says he has made "bad calls" recently (his own admission).

---

#### Episode: Position 91 — ICT 2026 Futures Review & RTH ORG Commentary | April 29, 2026
- **Stated:** FOMC day — trade by 10:30 or sooner, then sidelines; inexperienced = no executions on FOMC day; discount gap → trade lower after a quarter-gap retracement; don't short retail-obvious resistance; if-then-else model logic; micro-structure inversion run as a 15s/30s model; stop below the rejection block for a three-PD-array run; use the longest wick when measuring a wick-gap.
- **UNCLEAR:** the "quarter" retracement of a discount gap (lower quadrant) has no exact trigger for the gap-and-go continuation; the mid-May "looser price action" expectation is his opinion (after Powell's last meeting), not a rule; his "12 laptops" line is a joke ("That's the secret, folks") — not a real claim.
- **GAPS for a ruleset:** no entry trigger for the FOMC-morning long beyond "bodies stay out of the lower half of the inversion SIBI"; no stop distance beyond "below the rejection block"; no definition of what makes resistance "too obvious" (judgement call).
- **ICT's performance claims (his claims, not verified):** "90% of retail traders lose money" (his statistic); says he will review the FOMC evening session at 5:00pm ET (not in this slice).








---

#### Episode: Position 89 — Turning Loss Into Gain - Market Alchemy
- **Stated:** stop below the entry candle's low; bodies stay in upper half of bullish IFVG; re-enter same narrative after a stop-out only if the draw is unchanged; take partials at new highs; roll stop to cover costs.
- **GAP:** no fixed definition of "too many candles" / how slow is too slow (deliberately left as feel); no rule for *which* IFVG to re-enter at after a stop-out vs when to quit for the day; no sizing rule beyond "scale off half if you're <1 year in and feeling the tug-of-war."
- **ICT claims (unverified):** 50,000 viewers joined an unadvertised Saturday live stream in under 5 minutes and the stats never reflected it (throttling claim); "30-plus years of experience."

---

#### Episode: Position 88 — Market Alchemy - Trading ATH
- **Stated:** lunch macro 11:30–1:30 ET; setup forms in first hour; target = first low after 10:00am; discount ORG retest = long on first touch in a bull market; measure SDs of the ORG on wicks AND bodies ("blend the two").
- **GAP:** no rule for *which* SD level turns (he tried 6.5, then 7, then 7.5, then 8 — it was found by trial on the day, hindsight-fitted in the video); no rule for when a discount gap fails vs holds; Zerocon completely undefined (name only); no stop-loss rule stated for the ATH short.
- **ICT claims (unverified):** 34 years' experience; a $5M bounty for anyone who finds this material published anywhere before he taught it; "upper 1.5% bracket" precision.

---

#### Episode: Position 87 — Tapereading \ Practice Session Final Hour ES
- **Stated:** final-hour macros 3:15–3:45; smooth edges = REL highs/lows on lower TF; stop below the low, raise it as price climbs.
- **GAP:** no entry trigger stated beyond "accumulating… snap up"; "too clean / spoofs" never explained; no target rule beyond "relative equal highs up here."

---

#### Episode: Position 86 — Oil Review & General Commentary
- **Stated:** BISI retest = bearish IFVG entry, stop above high; close below a wick's CE → likely to take the wick's low.
- **GAP:** no rule for which quadrant/octant level matters (he just notes "it got to a quadrant or octant, then sells off"); no entry timing beyond the retest.
- **ICT claims (unverified):** gold/silver topped because of a Hunt-Brothers-style intervention; BTC "would not go any higher than" $127,000.

---

#### Episode: Position 85 — NQ Futures Review & Commentary \ May 27, 2026
- **Stated:** FVG qualifies as future IFVG only if low or CE respected on first use; gap fill's lowest threshold = prior session low; −2 SD projection method; short only in lower half when bearish; buffer entry at CE; prop = micros + small wins; 2 yrs expenses + $100k before full-time.
- **GAP:** order-block "things you have to incorporate" never listed; no rule for how slow is "too slow" (time confirmation is feel); no stop rule for the climax-reversal short beyond generic "use a stop loss."
- **ICT claims (unverified):** standard deviations "pinpointed the high of the day" on a prior live stream; Fed-chairman narrative call made twice on X Spaces; "over $150,000 in potential demo profits" across the June 7 ideas (stated in #74, same theme).

---

#### Episode: Position 84 — NQ Futures Review & Commentary \ May 28, 2026
- **Stated:** grade two pools, equilibrium = midpoint; short premium side of the range; IFVG must sit on a gradient level; 9:50–10:10 macro is a run window; halfway-point cross = continuation signal.
- **GAP:** which gradient levels count (Fib? quarters? octants?) — he says "gradient levels" generically; no rule for how long to wait out the 7:00–10:00 "tomfoolery."

---

#### Episode: Position 82 — NQ Futures Review & Commentary \ June 02, 2026
- **Stated:** 6:00am earliest trusted runs; IFVG needs a close, order block doesn't; breaker = high/low/higher high; stage sequence for the sell model.
- **GAP:** no rule for when a fast move skips second-stage redistribution (he just notes it happens); no stop rule stated for this trade; no sizing rule beyond "small position, two contracts."

---

#### Episode: Position 81 — NQ Futures Review & Commentary \ June 03, 2026
- **Stated:** first presented FVG = the one created by the displacement candle that takes the buy side; SMT = correlated-market divergence; lunch setup forms first hour, may deliver first hour, be willing to hold into second hour.
- **GAP:** no objective test for "which FVG is first presented" beyond the narrative/displacement link (judgment call); no stop rule stated.

---

#### Episode: Position 80 — Futures Review & Commentary \ June 07, 2026
- **Stated:** close below wick CE → likely take wick's low; bodies stay in IFVG after leaving it on a close (mohawk allowed).
- **GAP:** no rule for how far below CE the close must be (one tick? a body?); "stop hunt" exception is judgment — no test for when a sweep is a stop hunt vs a genuine break.
- **ICT claims (unverified):** silver "they want it below $50"; 401(k) fleecing; "private equity" hints.

---

#### Episode: Position 79 — ICT Reaper FVG - Long NQ Terminus Daily V.I. \ June 08, 2026
- **Stated:** nested IFVG + BISI = Reaper long; target = daily VI (lower portion is enough); no body below the previous candle's wick low; stop to the VI low after partials.
- **GAP:** no definition of "Reaper" beyond this one example (the short-side mirror is shown in #78, not here); no rule for how many contracts to stagger or where exactly to layer limits (he layers by feel); no entry trigger beyond "watch how it pops up in here."
- **Note:** title says "Reaper FVG" but ICT never defines the term in this video — the definition is inferred from the nested-array structure. UNCLEAR whether "Reaper" = the nesting itself or something more specific. (#78 later calls nested FVGs + breaker "a variant of a reaper.")

---

#### Episode: Position 78 — Futures Commentary \ June 09, 2026
- **Stated:** IFVG validation = trade through + fail to leave a body + close back through; volume imbalance = next open beyond prior close; RTH ORG CE as a target; small risk + long holds in high volatility.
- **GAP:** "variant of a reaper" is never formally defined (what makes it a variant vs the real thing?); no stop rule for the nested-FVG short beyond "my stop was nowhere near that" (he allowed a run up to sweep a minor buy side); the emotional-extremes tell is not a rule.
- **ICT claims (unverified):** volatility "never been like this in history"; "I'm not trading prop" / "it's not Mr. Reset around here" (account claims).

---

#### Episode: Position 77 — Futures Market Commentary \ June 18, 2026
- **Stated:** pick the closest pool as the low-hanging-fruit objective; bodies not touching CE = weak; DXY direction sets EUR/GBP/crude direction; HTF bias before intraday.
- **GAP:** "easiest draw" has no threshold (how close is close enough?); no rule for when the teeter-totter breaks (e.g. crude moving on its own news).
- **ICT claims (unverified):** crude "$20,000 per contract" move; NQ Sept ATH 31,100 expectation; "fade the Cheeto" political claims.

---

#### Episode: Position 76 — Teaching Calub Complex Opening Range Delivery \ June 22, 2026
- **Stated:** reclaim of a bearish FVG = bullish IFVG; event horizon = 50% between minor buy side and old high; stop below the low, then under the IFVG.
- **GAP:** no rule for *when* to flip from short to long (he does it by feel/tape-reading); "complex opening range" never defined as a model — this video is a single live example, not a ruleset. "Calub" in the title is Caleb, his son (transcript confirms).

---

#### Episode: Position 75 — Futures Commentary & Motivational Lecture \ June 24, 2026
- **Stated:** event horizon = 50% between two pools (Fib, keep only 0.5); close below EH → next low likely; bearish market retraces only lower half of prior day's range; sell-stop entry on failure to reach a level; 2 videos/day max; 60 min tape reading/day; never share KPIs/statements.
- **GAP:** no rule for *which* two lows/highs to anchor event horizon to (he picks by feel/narrative); no stop rule for the sell-stop failure entry; the "2–6% a month" compounding claim is aspirational, not a rule.
- **ICT claims (unverified):** 2.5M followers; "high 90% accuracy" on daily-chart calls behind the paywall; "I've made many a millionaire"; compounding math ($1k → $1M+ in 10 years); 33 years trading; "toughest market conditions I've seen in three decades."

---

#### Episode: Position 74 — Enigma FVG Projections & Protractions & Review \ June 27, 2026
- **Stated:** volume imbalance = next open beyond prior close; 1.25 projection of displacement range (body = low-hanging fruit, close = extreme); CE of the two projections = retracement point; wicks take precedence over bodies; CE of a wick must close below it for high-probability continuation; discount/premium wick depends on price's position relative to it.
- **GAP:** the 1.25 factor is asserted, never derived — WHY 1.25 and not 1.0/1.5/2.0 is UNCLEAR; which displacement range to measure (which candle's open-to-low) is chosen by narrative/feel; no rule for when the projection fails (no invalidation stated); "Enigma" as a whole has no written spec — he says the books will contain it.
- **ICT claims (unverified):** "over a half a million dollars" in potential demo profits from the June 7 ideas; DXY high "to the tick" at 101.80; "nobody else out there telling you about this stuff before I did"; 50,000-viewer live stream that dropped to ~1,600 (throttling claim, repeated).

---

#### Episode: Position 73 — Futures Market Review \ Lecture On Shadows Validating PD Arrays
- **Stated:** FVG valid iff first-presented OR anchored to quadrant/octant; shadow = overlap of two imbalances, gradeable; CISD validated by trading above the OB open (no close needed); wick off a CISD: body below CE invalidates bullishness; if you can argue both sides, don't trade; summer: 1–2 setups/week.
- **GAP:** "first presented" still partly judgment (Tuesday: he picks the more prominent displacement FVG over an earlier smaller one — prominence is subjective); no rule for *which* range to grade quadrants/octants from when several overlap; 16ths mentioned but not demonstrated; no stop rule for the shadow trade itself.
- **ICT claims (unverified):** crude "$24,000 in movement"; gold/silver "$60,000" runs; "students… are the highest paid ones in the prop firm industry."

---

#### Episode: Position 72 — Missed Entry How To Navigate The Same Trade Idea
- **Stated:** limit just above CE, don't chase; entries in lower half of bearish OB; close below wick CE = follow-through confirmation; failure to close below wick CE = warning of reversal; no re-entry once the model (SMR → distribution → redistribution) has completed.
- **GAP:** "rejection block" never defined; no rule for how long to leave an unfilled limit before cancelling it; no sizing rule beyond the 3-off/6-runner split in this example.
- **ICT claims (unverified):** employment numbers "fake" since the Obama era.

---

### Cross-video synthesis — new concepts/rules for the future ruleset

#### Biggest remaining gaps for a ruleset (across the slice)
- **No displacement definition** (still — carried over from earlier rounds). "Displacement" is used constantly but never measured.
- **ORG SDs:** which SD turns is found by trial on the day (6.5 → 7 → 7.5 → 8 in #88); no selection rule.
- **Enigma 1.25 factor:** asserted, never derived; which displacement range to measure is narrative-chosen; no invalidation stated.
- **"First presented" FVG:** partly judgment (prominence/displacement link); no objective test.
- **Reaper:** never formally defined; "variant of a reaper" (#78) vs the real thing is unexplained.
- **Speed/time confirmation:** "fewer candles," "too many candles," "too slow" are all feel — no thresholds.
- **No exit system beyond partials/event horizon:** partials at new highs, at EH, at pools — but no rule for *which* partial schedule, and no runner-management rule beyond "raise stop to the VI low."
- **No sizing formula** anywhere in the slice (only examples: 2 contracts, 20 contracts, 24 micros).
- **"Too clean / spoofs" (#87), "rejection block" (#72), "Zerocon" (#88)** — named but undefined.
- **No stop-loss rule** for most setups beyond "below the candle low / below the wick CE / above the high" in individual examples.

#### Episode: Position 71 — Weekend US Holiday Volume Protocol
- **Stated:** Don't trade live on the Monday after a weekend US bank holiday (major/bank-closing holidays only, not e.g. St Patrick's Day). "Enough is not trading at all on a day like today. That's the right answer."
- **Stated:** If price closes below a wick's CE, expect a return to that low (normal conditions).
- **GAP:** No precise definition of which holidays count beyond "would close the banks if on a weekday." No quantified threshold for "light volume."
- **GAP:** Event horizon construction is loose/by hand ("very, very loosely determined") — no fixed rule for which two reference points to pick.

---

#### Episode: Position 70 — Post US Holiday Monday Followup
- **Stated:** Monday after a weekend US bank holiday = no-touch day (no live, no demo — tape-read only).
- **Stated:** Only participate when the idea is one-sided with few opposing factors; mid-range opens = no trade.
- **GAP:** "Sustained run" through the lows vs a shallow poke is judged by eye — no candle-count or distance threshold given here (contrast position 66's 5-candle rule inside FVGs).
- **GAP:** No rule for when "normal" participation resumes — "Tuesday or Wednesday" is a feel, not a test.

---

#### Episode: Position 69 — Analysis Delivering On NQ
- **Stated:** Take the bulk off at the low-hanging-fruit objective; runner only for the best case.
- **Stated:** Close below CE of an FVG = continuation lower.
- **GAP:** No stop-loss placement rule given for this entry (beyond the general "above the level" practice elsewhere).
- **GAP:** No definition of how far "best case" extends — it is the next inefficiency/liquidity pool, chosen case by case.

---

#### Episode: Position 68 — One Shot - One Kill Trade Setup Review
- **Stated:** If you can't frame an idea from the daily chart, sit on your hands.
- **Stated:** Don't hold over the weekend (gap risk).
- **Stated:** OTE = swing low, trade through, retrace (Model 2022).
- **GAP:** No stop-loss rule for One Shot One Kill; no sizing rule.
- **GAP:** No displacement definition (known gap from earlier rounds — still not defined here).
- **GAP:** Lunch macro entry trigger is descriptive ("show willingness to take out opposing liquidity") — no hard entry rule.
- **UNCLEAR:** Which up-close candle counts as "the" order block when several consecutive up-close candles exist — he says "if it's the largest one, consecutive candles make one order block," but the selection rule when candles are similar size is not spelled out.

---

#### Episode: Position 67 — Market Review & NQ Futures Trade Recap 07/08/2026
- **Stated:** RTH ORG CE has ~70% likelihood of being traded to between 9:30–10:00 ET.
- **Stated:** Breaker = high, low, higher high; define with the lowest body, not the wick.
- **Stated:** Close below a wick's CE = continuation lower.
- **GAP:** The market-maker-model exception (when it will/won't clear the original consolidation) is described by one example (straight run from 9:30 into NDOG) — no general rule for distinguishing the two cases in advance.
- **GAP:** No stop rule for the unicorn entry; no sizing.
- **UNCLEAR:** "If it's bullish it will not do that" — ambiguous whether "it" refers to the sell model or price; the transcript is genuinely muddled here. Flagged, not resolved.

---

#### Episode: Position 66 — How To Probe Low Probability RTH Opening Ranges 07/13/2026
- **Stated:** New traders: don't trade Mondays except NFP week (always trade that Monday).
- **Stated:** Don't trade the AM session on CPI/PPI/Fed days; prefer PM.
- **Stated:** Max 5 candles inside an inefficiency; 1–2 ideal; 3+ degrades probability.
- **Stated:** Don't sell in a discount / buy in a discount.
- **Stated:** RTH ORG CE ~70% by ~10:00.
- **GAP:** Probe sizing is "one contract/micro" but no rule for when a probe becomes a full position (he never scales the probe up in this video).
- **GAP:** No definition of "low probability" beyond the news calendar + Monday — no checklist.
- **UNCLEAR:** Whether the 5-candle rule applies to all FVGs or only to probed/low-probability ones — he states it generally here, but all his examples are in this probing context.

---

#### Episode: Position 65 — Part 2: How To Probe Low Probability RTH Opening Ranges 07/14/2026
- **Stated:** Find the higher low from a daily key level, not from intraday structure alone.
- **Stated:** Don't hold positions into CPI/PPI; stops won't save you.
- **GAP:** No rule for how far below a daily imbalance price may probe before the level is invalid ("how far can it go" is answered only in hindsight here).
- **UNCLEAR:** Two different "unicorn" definitions in this slice (breaker+FVG vs 2nd-stage distribution + OB in a macro). Unresolved.

---

#### Episode: Position 64 — Trading Complex Opening Ranges With Fed Impact 07/14/2026
- **Stated:** No trades before 10:00 when the Fed chair speaks at 10:00.
- **Stated:** Displacement below a key low should ideally be a single candle, not several.
- **Stated:** Bodies must stay below a wick's CE for the bearish read to hold.
- **GAP:** No quantified stop distance ("just above the high") and no rule for when to move the stop to breakeven beyond "after a body below the low."
- **GAP:** Event horizon is "ballparked" — no fixed construction rule.

---

#### Episode: Position 63 — Post CPI NQ Futures Commentary — Monday Analysis Delivered - 07/15/2026
- **Stated:** A PD array's role is set by its first utilization; if price closes through it the wrong way, it flips (inversion); it can flip back (reclaim).
- **Stated:** Don't trade CPI/PPI/FOMC/NFP.
- **Stated:** Wait for the market to come to your levels (sniper), don't chase.
- **GAP:** Institutional order flow entry drill: no entry trigger, no stop, no target specified — just "partial entry, not even to CE, on a strong reaction."
- **GAP:** Chain of custody has no formal sequence rules (how many arrays, which types) — it's a narrative frame, not a checklist.
- **UNCLEAR:** "Toothpick/chopstick" support — a single candle holding up a structure — no rule for how to trade it (he only says his attention is there).

---

#### Episode: Position 62 — Post PPI NQ Futures Commentary — Weekly Analysis Delivered - 07/15/2026
- **Stated:** In a bearish premium array, build shorts between the lower quadrant and upper octant; price must not reach CE.
- **Stated:** If-then parameters in advance for news: either direction first, then the other — wait, don't predict the initial run ("I've been right a few times, but wrong more times than not trying to predict the initial run… in 33 years").
- **Stated:** Take a contract off the moment concern appears; or bail entirely.
- **GAP:** No stop-loss rule for the pyramid (his stop was above the swing high by implication, never stated as a rule).
- **GAP:** No sizing rule for pyramiding (how many adds, at what spacing).
- **UNCLEAR:** The "spread did not permit" stop execution — his explanation, not verifiable from the transcript.

---

#### Episode: Position 60 — Trade Explanation AM Session & Hangman PD Array 07/16/2026
- **Stated:** Hangman = bodies just above CE (suggesting continuation) + wick above CE + rejection lower. Trade the rejection.
- **Stated:** A PD array is back in sync only after opposing liquidity is taken AND price closes back below it (bearish case).
- **Stated:** High-probability ideas must anchor to a weekly or daily key level / draw on liquidity.
- **GAP:** No rule for distinguishing a "real" liquidity draw from a "suspect" one (29,538 call was judgement, not a test).
- **GAP:** Hangman: no stop rule, no target rule, no timeframe restriction stated.
- **GAP:** Lunch macro "targets the 10:00 low" — no entry trigger specified for trading it.

---

#### Episode: Position 59 — Midnight ET Principles In Relationship To PreMarket Session
- **Stated:** Pre-market = 7:00–9:00am ET; London kill zone ends ~4:40am (in this example).
- **Stated:** With an unfinished daily draw and little time left (Friday), expect price to go straight to the draw in the pre-market session, skipping nearby highs/midnight open.
- **Stated:** OB change in state of delivery does not require a close through the OB.
- **GAP:** No rule for when the midnight open DOES act as the draw vs when it is skipped — "many times not going to do that" is frequency language, not a test.
- **GAP:** No entry/stop/target for trading the midnight-open sequence itself.
- **UNCLEAR:** The "20,512" minor sell-side pool figure in the transcript conflicts with the 28,512 daily lows discussed everywhere else in the week; treated here as a likely spoken slip, not a separate level.

---

#### Episode: Position 58 — NQ Futures Weekly Range Market Wizardry
- **Stated:** TGIF: Friday retraces 20–30% of the weekly range (high of week → Friday low) after piercing the low.
- **Stated:** Mon–Wed hardest (news); after Wed PM, low-resistance conditions expected Thu/Fri.
- **Stated:** A wick whose CE price opens above is a premium array price should not go to (bodies above CE invalidate).
- **GAP:** TGIF has no entry rule — it's a forecasting/close-location tool, not a trade setup. No stop/target for trading the retracement.
- **GAP:** No rule for which day forms the weekly high (here Wednesday — because of PPI; not generalised).
- **UNCLEAR:** Whether TGIF applies on weeks without a Friday low pierce-and-reclaim, or only after that sequence — not addressed.

---

#### Episode: Position 57 — Futures General Commentary - July 20, 2026
- **Stated:** No bias by 10:00 → look to the 10:00 Silver Bullet (first presented FVG to a smooth low).
- **Stated:** Seasonal tendency (crude, July→Oct) with failure = bearish signal.
- **GAP:** Silver Bullet entry/stop/target not restated here (defined in earlier rounds: 10:00–11:00am NY window, displacement into untapped liquidity, enter on return, min ~5 handles — still no stop rule).
- **GAP:** No rule for how far is "too smooth" or when a smooth high becomes the week's draw vs today's.
- **NOTE:** Transcript ends abruptly during the copper segment; the video may continue beyond the captions available. Treated as studied on the available transcript.

---

#### Episode: Position 56 — NQ Futures Trade Review - July 20, 2026
- **Stated:** Short zone = between upper quadrant and CE of the measured range; bodies must not touch CE; wick must not touch the upper quadrant.
- **Stated:** RTH ORG CE usually by 10:00; later is acceptable on no-news days.
- **Stated:** Don't copy trades; don't publish your stop.
- **GAP:** No stop distance rule (stop was above the swing high by practice, not by stated rule).
- **GAP:** No rule for how many contracts to add in the zone or at what spacing.
- **UNCLEAR:** "Immediate rebalance" to a low — used but not defined as a distinct concept from a normal retracement.

---

#### Episode: Position 55 — Trading In High Resistance Liquidity Run Conditions - July 21, 2026
- **Stated:** High-resistance conditions = many candles sharing a small range + repeated failure to launch + stops run; prescription: don't trade live (tape-read/demo), or trade small with a defined stop point.
- **Stated:** Confirmation of a break = bodies below the low; wicks only = expect retracement.
- **Stated:** Morning bias: gap direction; target = RTH ORG CE (~70% by 10:00).
- **Stated:** Keep size low; know when to stop.
- **GAP:** No quantified threshold for "many candles in a small range" (contrast the 5-candle FVG rule in position 66 — that one is quantified; this one is by eye).
- **GAP:** No rule for when high-resistance conditions end (he watches for the range break + stretched-out candles, but no trigger is formalised).
- **UNCLEAR:** "Defensive PD array" — named but never defined; unclear how it differs from a normal first presented FVG.

---

#### Episode: Position 54 — Reviewing High Resistance Liquidity Run Conditions - July 21, 2026
- **Stated (Caleb's model):** Gap direction = first-hour bias; target = RTH ORG CE; minimum 20–30 handles of range; don't trade if CE is only 10–15 handles away; first presented FVG must NOT be formed from the 9:30 candle when gapping.
- **Stated:** If price overcomes a bearish first presented FVG to the upside, it becomes a bullish inversion FVG — flip the bias.
- **GAP:** No stop-loss rule in Caleb's model (ICT's own stops were "above the fill" / above the level — by practice, not by rule).
- **GAP:** No rule for how many re-entries are acceptable after stop-outs (ICT re-entered 3+ times; no limit stated).
- **GAP:** No exit rule beyond the half-gap target — partials were discretionary ("took one off cuz I felt like…").

---

### Cross-video synthesis — key new concepts & rules for the ruleset

#### Unresolved inconsistencies / gaps carried forward (do NOT resolve by inventing)
- **"Unicorn" has two definitions:** (a) breaker + FVG at the same location (65); (b) 2nd-stage distribution inside a macro + bearish order block (67). Unresolved.
- **OTE % still unresolved** from earlier rounds (62–70% vs 62–79% vs 0.725/0.79) — not addressed in this slice.
- **No displacement definition** anywhere in this slice (known gap — still open).
- **No exit system** (ICT: exits are his weakness — restated implicitly by discretionary partials everywhere; no fixed rule).
- **No stop-loss rule** stated as a rule anywhere in this slice (stops are "above the high/level" by practice; Caleb's model has none).
- **No sizing rules** (pyramiding amounts/spacing, probe-to-full scaling — all discretionary).
- **"Suspect" vs real liquidity draws** (60: 29,538) — judgement call, no test.
- **Market Maker Sell Model exception** (67): when the original consolidation will/won't be swept — described by one example only.
- **TGIF scope** (58): only shown after a Friday pierce-and-reclaim; unclear if it applies otherwise.
- **5-candle FVG rule scope** (66): stated generally but only demonstrated in probing context.
- **Event horizon construction** is by hand/ballpark throughout — no fixed reference-point selection rule.
- **"20,512" figure** in position 59 conflicts with 28,512 everywhere else that week — treated as a likely spoken slip.

#### Coverage summary

| Pos | Video | Result |
|-----|-------|--------|
| 53 | Nasdaq Futures Trade Review & Commentary – July 22, 2026 | STUDIED |
| 52 | Silent Long Form Asian Short 07/22/2026 | NOT STUDIED — silent video, no captions in any language |
| 51 | ICT Chain Of Custody Of Price | STUDIED |
| 50 | Chain Of Custody Of Price With Daily Inefficiencies | STUDIED |
| 49 | Chain Of Custody Of Price With RTH ORG | STUDIED |
| 48 | Full Trade Entry To Premature Close Due To Family Emergency [Silent] | NOT STUDIED — silent video, no captions in any language |
| 47 | Predicting Session Low & High With Executions | STUDIED |
| 46 | ICT Algorithmic Time & Price Grids | STUDIED |
| 45 | Market Review NQ July 31, 2026 | STUDIED |
| 44 | Part 1 — High Precision Secrets To Intraday Price Action | STUDIED |
| 43 | Part 2 — High Precision Secrets To Intraday Price Action | STUDIED |
| 42 | ICT Price Action Chronicles – The Science Of Anticipation In Price Action | STUDIED |
| 41 | Case Study With NonFarm Payroll & NQ Futures — August 07, 2026 | STUDIED |
| 40 | Navigating High Resistance Liquidity Run Conditions | STUDIED |
| 39 | How To Frame Sessions In High Resistance Liquidity Run Conditions | STUDIED |
| 38 | AM Session Review & Course Correction | STUDIED |
| 37 | ES Day Trade Review With 1min & 15Sec Timeframe | STUDIED |
| 36 | Whats So Smart About My Concepts? | STUDIED |

**Studied: 16 of 18. Not studied: 2 (both silent, no captions).**

---

#### Episode: Position 53 — Nasdaq Futures Trade Review & Commentary – July 22, 2026
- **Stated:** CE of the RTH ORG is the recurring target; ~70% fill before 10:00am ET (ICT's claim); wick above IFVG midpoint is OK, body above midpoint is not; a premium PD array that cannot be traded to = bearish, cannot be touched = extremely bearish.
- **UNCLEAR / gaps:** no stop-loss rule for the short stated; no rule for how far below CE to place the final partial ("just below"); no definition of "event horizon" beyond taking partials at levels; the 70% figure is asserted, not sourced; no rule for when a high-resistance liquidity run condition starts/ends — only that it is hard to trade.
- **ICT's claims (his, unverified):** $5 million bounty "if you can find out where this information comes from if it ain't from mine"; the last month and a half as testimony to consistency; his X/Twitter posts about coming moves are delayed/shadow-banned (his observation, unverified).

---

#### Episode: Position 51 — ICT Chain Of Custody Of Price
- **Stated:** anchor implied ranges off bodies, never wicks; no bodies in the upper half of a bearish SIBI/FVG; bearish OB validated by a trade through the open; measuring gap → acceleration, no deep retracements; below halfway → consolidate-and-drop or straight down; wick-only liquidity runs are insignificant, bodies required; Monday's first presented FVG carried all week; timeframe multiples of 4.
- **UNCLEAR / gaps:** no stop-loss placement rule for the chain-of-custody short (only that he "managed a stop loss" in the trade); no position-sizing rule; no fixed rule for how many gradient levels price must respect before the thesis is wrong; no definition of how far "premium sensitivity" allows price to flirt above a level ("coloring outside the lines" is allowed but unquantified); the 28,941-to-the-tick match is presented as evidence of precision, but no rule says how exact a match must be to count.
- **ICT's claims (his, unverified):** "two months now of just an amazing clinic on price action"; calling every candlestick on X "with a high degree of accuracy"; "the only guy on the planet" who tells you where measuring gaps form before they form; "nobody else is teaching you that" (daily wick CE); the market is "run by an algorithm" / "source code"; next week he gives "nothing in advance" — students must do it themselves (a teaching decision, not a rule).

---

#### Episode: Position 50 — Chain Of Custody Of Price With Daily Inefficiencies
- **Stated:** take partials at each gradient level (lowest octant, lowest quadrant, octant below CE, CE); sit out when price meanders between octants/quadrants in a narrow range; swing stop must not sit below the volume imbalance; bodies outside the upper half of a bearish SIBI = likely much lower.
- **UNCLEAR / gaps:** no fixed partial sizes (how much of the position at each level); no rule for how many re-entries after a stop-out are acceptable; no definition of "a lot of time" meandering before sitting out; no stop rule for the intraday version (only the swing version is stated).

#### Episode: Position 49 — Chain Of Custody Of Price With RTH ORG
- **Stated:** grade all inefficiencies; candle #2 must touch a gradient level; two levels touched = high probability; breakaway gap at CE never retested; RTH ORG = 9:30 open to prior 4:14pm last print; Fib on the higher of open/close.
- **UNCLEAR / gaps:** "when time and price agree" is never defined as specific times in this video (which times count is left to earlier teachings); no stop rule; no rule for how many gradient levels must agree before a trade is "high probability" vs merely acceptable; the exact open/close values are garbled in auto-subs and should be verified on a chart, not quoted as precise levels.

---

#### Episode: Position 47 — Predicting Session Low & High With Executions
- **Stated:** entry at/below the wick midpoint in a deep-discount suspension block; MMBM stages (accumulation, reaccumulation, run to terminus); retail bear flag failing = higher probability of a move up; bodies unable to leave the inversion FVG = bullish.
- **UNCLEAR / gaps:** no stop-loss rule stated for the MMBM long; no rule for how many probes (1-2-3 shown, but no fixed count) confirm the model vs invalidate it; no rule for when the "session high = 9:30 open" prediction does NOT apply (it worked this session; no failure condition given); the exact CE level (27,665.5) is from auto-subs and should be verified on chart before use.

---

#### Episode: Position 46 — ICT Algorithmic Time & Price Grids
- **Stated:** grid = graded levels × macro boundaries; LRLR vs efficient delivery definitions; longest wick = body floor; big-wick half-retest rule (body must not breach, wick-through OK); stop below CE for wick buys; failure-to-reach-CE + approaching macro → short the IFVG; PD array valid only when anchored to an octant/quadrant.
- **UNCLEAR / gaps:** the Fib levels on the wide inefficiency are garbled in auto-subs ("87, 50, and 62… no, 87 and 75… no, 25") — do not quote them as levels; no rule for which macro boundaries count as grid verticals beyond "top of the hour" and the named macros; no position-sizing rule; the ~200-handles-in-10-minutes figure is ICT's on-the-fly estimate, not a measured stat.

---

#### Episode: Position 45 — Market Review NQ July 31, 2026
- **Stated:** pre-market range = 7:00–9:00am ET high-to-low; 0.5 projection beyond it; time (macro/8:30) must agree with price and PD array; volume-imbalance gaps anchor via the defining candle, not the creating candle; measuring gap at range midpoint → continuation after a 50% breach; RTH ORG CE 70% by 10:00am.
- **UNCLEAR / gaps:** tension — position 49 says a breakaway gap "never trades back up into it," position 45 shows a bullish breakaway gap that *does* trade back down into it and rallies; no rule reconciles the two (possibly direction-dependent, but ICT never says so); only the 0.5 projection is given — other "standard deviations" are referenced but not listed; "one more division" beyond octants/quadrants is teased ("Christmas coming") but not taught; the ~$23,000 result and the 28,723 level are ICT's claims/values from auto-subs — verify on chart before quoting; no stop rule for the session-high short.

---

#### Episode: Position 44 — Part 1: High Precision Secrets To Intraday Price Action
- **Stated:** 7:00–9:00am ET range, Fib low-to-high, -0.5 = projected daily high; PD arrays must touch a graded level after 9:00; run begins 9:01; 3-day lookback for intraday; two agreeing projections = high-probability daily low; NDOGs — Monday and Friday matter.
- **UNCLEAR / gaps:** the NDOG "Monday and Friday" rule is asserted without explanation of why or how to use it; no stop rule for the session-high short; the -0.5 projection is the only projection level given here (other "standard deviations" referenced in position 45 but not listed); the 2.75-handle miss is ICT's own figure; price values (28,723, 28,400.75, 28,124.25, etc.) come from auto-subs — verify on chart before quoting as exact levels.
- **ICT's claims (his, unverified):** "34 years this November" looking at markets this way; the projected high hit within 2.75 handles; "PhD level of information… upper 1%"; "nobody else's methodology expected a run starting here up to there and then aim for 28,400"; he is not monetized on X (his claim).

---

#### Episode: Position 43 — Part 2: High Precision Secrets To Intraday Price Action
- **Stated:** ORG extension ladder -0.2/-0.5/-1.0; 75–80% off at CE; bulk off at full gap closure; stop above wick CE, then roll to FVG CE, then above FVG high; immediate rebalance must be the very next candle; BISI before REH taken out = bearish IFVG; fulcrum = equal swing past the low.
- **UNCLEAR / gaps:** the 75–80%-off-at-CE figure conflicts slightly with "take a partial at half gap" earlier in the same video (partial vs most of the position) — ICT never reconciles the two; no rule for how many contracts at each ladder rung beyond the 3-micro example; the fulcrum projection has no stated invalidation; the -0.2 level is named but its exact derivation (20% of what range) is not spelled out beyond "negative 20" of the ORG.
- **ICT's claims (his, unverified):** "34 years this November"; winding down by June 2028; "I'm the only person that has this information in his head"; Larry Williams quote — "you're never right in this business."

---

#### Episode: Position 42 — ICT Price Action Chronicles: The Science Of Anticipation In Price Action
- **Stated:** NFP-week clean window Mon–Wed to ~11:00am; rejection block = highest up-close price in a swing high; stop just under the CE, roll up after a close above halfway, then to breakeven-plus; never move a stop back once raised; small open gap portion = unwillingness to go lower = strength; last inefficiency on the run = the one to use.
- **UNCLEAR / gaps:** no rule for how far below the CE the initial stop sits ("just under" is unquantified); no sizing rule for the "toss in one contract" feeler vs the main position; the NFP/fundamentals claims are ICT's opinions, not rules; the "too smooth" read has no threshold (how many days / how far above = too smooth).
- **ICT's claims (his, unverified):** NFP data "isn't trustworthy"; fundamentals don't drive index futures; started trading Nov. 5, 1992; "nobody else thought that way before" about the upper half of a gap.

---

#### Episode: Position 41 — Case Study With NonFarm Payroll & NQ Futures — August 07, 2026
- **Stated:** NFP range = 7:00–8:30am; BPR = BISI + SIBI sharing a range, high-to-low of both; -2.05 SD = exhaustion into the macro on NFP; partial just above halfway, never below; 3 contracts max / light leverage on report days; beginners stay out Thu/Fri of NFP week.
- **UNCLEAR / gaps:** only the -2.05 level is named — the full SD ladder (which levels exist between -0.5 and -2.05) is not listed; no rule for when the NFP two-stage delivery does *not* reverse (no invalidation for the short side after the turn); the 29,604.75/29,604.25 values are from auto-subs — verify on chart.
- **ICT's claims (his, unverified):** this is his last trade example on X; his birthday is August 8, turning 54 at 7:11pm ET (his statement).

---

#### Episode: Position 40 — Navigating High Resistance Liquidity Run Conditions
- **Stated:** midnight open = strong DOL; build 4 + 2 (kiss of IFVG high) + 2 (deep end); stop at candle low ±1–2 ticks, then raise to IFVG low minus a tick; no bodies below a wick's CE; close above the candle open (874) = resume higher; partial-on-a-stop to reduce mental load.
- **UNCLEAR / gaps:** "high resistance liquidity run conditions" is never defined in this video — only demonstrated (formidable resistance at the midnight open + messy price action); no definition of when the condition starts or ends; the live contract counts are inconsistent in commentary (7 built, 5 off, then "two contracts" stopped — treat as approximate); no rule for how far below the midnight open the first partial should sit ("just below" only).

---

#### Episode: Position 39 — How To Frame Sessions In High Resistance Liquidity Run Conditions
- **Stated:** electronic hours trend / RTH ranges in event weeks; Mon/Tue reserved when CPI/PPI are Wed/Thu; first 30 min of premarket and first 30 min of RTH = opening ranges (first hour when no big events); grade the 7:00–7:30 range low→high and carry levels forward; IFVG valid when it sits on graded levels; close below halfway of a wick = likely to take out that low; midnight open must be annotated on the chart ("I don't care what you're trading… midnight opening price, you got to know what that is").
- **UNCLEAR / gaps:** the PM-session block is named in garbled auto-subs ("dispassion block" — possibly "displacement block") and referred back to the start of the video without a definition — do not quote the term; no threshold for how "held" RTH must be before you sit out vs trade one session; no rule for which of AM/PM gets the trending aberration; the 0.375 octant level (0375) is used as a key level without explaining why that octant matters here.
- **ICT's claims (his, unverified):** "99.9% of the questions you have are going to get resolved just by going through the process" of the channel in order; the content is released in the order he discovered it.

---

#### Episode: Position 38 — AM Session Review & Course Correction
- **Stated:** project the retracement leg's Fib (wicks only) for a downside limit; use the last down-close candle's open when it coincides with a liquidity pool; bodies must not give up half of that candle; close above the SIBI low = long continuation; accumulate only after the low is actually taken out.
- **UNCLEAR / gaps:** the gray pole's exact construction (which wicks, which Fib levels) is shown, not stated — do not build a ruleset from it yet; no rule for how to tell in advance whether the premarket will be permitted to trend or not (only observed after the fact); the "one directional movement" line is garbled in auto-subs — not quoted as a rule.
- **ICT's claims (his, unverified):** none of substance in this short review beyond the framing above.

---

#### Episode: Position 37 — ES Day Trade Review With 1min & 15Sec Timeframe
- **Stated:** fulcrum point = low-to-high swing projects the same distance down; exit just ahead of the draw (limits above the relative equal lows, not into the suspension block); BISI becomes a premium array when bearish; bodies must not touch the IFVG's CE (wick-through OK); 1:50–2:10pm macro.
- **UNCLEAR / gaps:** the fulcrum point's exact anchor (which low, which high) is shown on the chart, not stated as a selection rule; no rule for when to use the fulcrum projection vs a liquidity-pool target; the 15-second timeframe adds no new rule — it is the same levels at finer resolution ("it gives the illusion that it's moving faster when it's not moving any faster at all").
- **ICT's claims (his, unverified):** "pulled out the equivalent of 30k in price action" in the NQ morning session; ES bodies respect levels "to the tick"; "nobody's ever stepped up" to beat his concepts; he will wind down over 2 years to focus on what he wants to teach (restated here).

---

#### Episode: Position 36 — Whats So Smart About My Concepts?
- **Stated:** draw first, entries second; weekly range fulfilled (both sides taken) = done for the week; never trade the 8:30 CPI/PPI candle — enter 8:32–8:33; two-stage CPI delivery; breaker = two consecutive down-close candles, enter midpoint→low at graded levels (mean threshold, lower octant, lowest quadrant, lower octant, low); stop above the validating SIBI candle's high; NWOG has no expiry; wick grading at 0.625 octant.
- **UNCLEAR / gaps:** "prominent price leg" selection for the dealing range is by eye ("doesn't it look obvious to you? It stands out") — no objective prominence rule; the five breaker levels are listed but their exact percentages are not stated (only the 0.625 wick octant is named); no rule for when a breaker is invalidated vs merely delayed; the "50, 60 times a day" scalp claim has no entry/exit specification beyond the NWOG-low example.
- **ICT's claims (his, unverified):** "I literally destroyed it… if you were doing the math, you'd see six figures" this week; students "made millions of real dollars" at 50–55% strike rates; "you didn't see anybody else today give you that and tell you in advance where it was going to go."

---

---

### Cross-video synthesis (this slice only)

**New concepts defined for the first time in this slice:**
1. **Obsidian** (Pos 31): two opposing wicks, second wick higher (bearish); trade/build between their CE levels. Bullish mirror image NOT defined.
2. **Seek & Destroy profile** (Pos 24, 23, 22): whipsaw megaphone — high, low, higher high, lower low, then reach for the high; most likely day 1 of Jackson Hole Symposium; ICT advises beginners to watch it, not trade it. Still no backtestable entry rules.
3. **"Cork"** (Pos 24, 23): sloppy, slightly-upward-sloping square block below a high; slow bleed, then a pop through the high.
4. **Suspension block defined** (Pos 23): a BISI/SIBI with a volume imbalance at BOTH the high and the low.
5. **First presented FVG — Monday & Friday** (Pos 25): the 9:31 1-min FVG (9:30 candle skipped); keep the last two weeks' Monday and Friday ones; ICT claims they repeatedly mark session/daily/weekly highs and lows.
6. **The five pillars / five matrices** (Pos 19): monthly/weekly/daily macro keys; NWOG matrix (rolling 5 weeks); NDOG matrix; first presented FVG matrix; RTH ORG matrix — each on its own TradingView layout.
7. **"Shadow"** (Pos 19): overlap of two nested RTH ORGs; an order block anchored to a shadow is a strong level.
8. **Wick as a gap** (Pos 25, 34): grade any wick with a fib (body high → wick high); bodies must stay below/above its CE.
9. **FVG reclaim hierarchy** (Pos 27): best = never returns; then returns to the low and sells off; then wick touches CE, body stays in lower half; worst acceptable = "Mohawk" wick poking above, closing back down.
10. **FVG character flips on closes** (Pos 27): bearish FVG → close above = inversion FVG → close back below = returns to original bearish character.
11. **Pyramiding rule** (Pos 23): longs only at/below equilibrium of the range; shorts only at/above; no adds after price breaches equilibrium toward target.
12. **Weekly profiles / life cycle of price** (Pos 34): weekly schematics matched to the economic calendar (e.g. consolidation midweek rally); TGIF = Friday retracement to 20–30% of the weekly range (40% extreme).
13. **Continuous contract first** (Pos 34): analysis begins on the continuous contract (monthly chart); front-month checked for agreement.
14. **Learning path** (Pos 22): log observations → backtest for a couple of months (no trading, not even demo) → demo min 3 months (2 if really good) → live only when emotionally neutral about outcomes.

**Rules restated or refined across the slice:**
- 7:00–9:00 pre-market rule: trending 7–9 → AM session consolidates (Pos 30); consolidation in 7–9 → AM trends (Pos 29); on 8:30 news days grade 7:00–8:30 (Pos 29); a liquidity run (~40 min pop) is not a trend (Pos 28); if a key level is traded to during 7–9, AM gets harder (Pos 30). Session alternation: consolidation → trend → consolidation across Asia/London/NY (Pos 29); rarely three trending sessions in a row (Pos 25).
- ORG rule: 70% likelihood of trading to mid-gap (CE) by 10:00 ET (Pos 25); bearish premium gap: partial at the pre-drop low, then mid-gap; never demand full closure (Pos 25, 20).
- Monday NWOG framework: if NWOG is untouched through Asia and London, trade toward it (Pos 32).
- Trade management: partials early to fund the trade; trail stops to wick CEs; "right is not required for profitability" (Pos 32); lowest hanging fruit first, runner as bonus (Pos 18); stop anchored to first stage distribution vs tight trailing — both used, no selection rule (Pos 18 vs 32).
- Bodies vs wicks (throughout): bodies are the real volume; wicks may do damage; a level holds when bodies cannot reach its CE.
- FVG/order-block validity: must be anchored/tethered to a key level or an octant (Pos 29, 28).
- Macros named in this slice: 9:50–10:10 (Pos 34, 24); 10:50–11:10 into lunch (Pos 30); 2:50–3:10 and 3:15–3:45 final hour (Pos 23); MOC last 10 minutes (Pos 23); 6:50–7:10am (Pos 19).
- Calendar rules: Jackson Hole week = expect weird/manipulated price action, don't over-leverage, beginners tape-read only (Pos 28, 24, 22); NFP week: brand-new traders done by 11:00am Wednesday; Thursday/Friday are high-resistance liquidity-run days (Pos 19, 18); September seasonally weak, seasonal low Sep/Oct, rarely Nov, rally into first week of Feb (Pos 19); quarterly shifts = the big moves (Pos 19, not taught here).
- "One shot, one kill": 1–3 day hold using the monthly/weekly/daily premium-discount read (Pos 19).

**Open gaps for any future ruleset (carried from / confirmed in this slice):**
- No displacement definition anywhere in this slice (same gap as 2022–2024).
- No stop-loss rule for: Obsidian entries; Seek & Destroy; Silver Bullet (Pos 34); the high-of-day short beyond "above the wick CE" (Pos 25); the 7–9 consolidation trades.
- No sizing formula; position sizes in the videos (6 contracts, 10 contracts, 2 contracts) are ICT's own and unexplained.
- "Event horizon" is used for at least three different midpoints (daily range 50% in Pos 34; midpoint between two lows in Pos 30; midpoint between inversion FVG high and wick middle in Pos 23) — not one defined term.
- Obsidian bullish version undefined; "suspension block" named in Pos 34 but only defined in Pos 23; Seek & Destroy has a profile but no entry rules; the -0.5 and -2.5 negative extensions are shown but their anchor rules are not stated cleanly.
- Pyramiding re-measurement in Pos 23 is post-hoc; the strict version (original range only) should be treated as the rule until ICT states otherwise.
- ICT's performance claims (specific handles, dollar figures, "33/34 years," "2.3 million followers," "never wrong about where it's going") are his claims, recorded as such, not verified results. His claims about market manipulation, fake data, and other educators are his opinions, not verified.
- Price levels throughout are as transcribed from auto-captions and appear systematically garbled in the 29,xxx–30,xxx range (see note at top); verify against charts before using any level.

---

#### Episode: Position 17 — My Model On NQ NFP Friday — 29:07
- STATED: avoid NFP weeks after 11:00 a.m. Wed ET; wait the first hour on NFP Friday in a holiday week; entry at RTH ORG high / daily inefficiency high; target NFP liquidity + first presented FVG + 20–30% weekly range.
- GAPS / UNCLEAR: no fixed stop distance (discretionary trailing); no position-sizing rule; no rule for which "first presented FVG" counts as the target when several exist; the $6,470 result is his claim only.

---

#### Episode: Position 16 — How New Students Should Start Part 4 | Pillars Of Daily Log Entries — 30:24
- STATED: 7:00–9:00 a.m. ET window; RTH ORG = 4:14 p.m. close → 9:30 open; CE = middle of gap; Silver Bullet = first FVG at/after 10:00 a.m. ET on 1-min; 3 screenshots/day; 20 min/day; 2 weeks per pillar.
- GAPS / UNCLEAR: the 70% CE-by-10am figure is explicitly unverified (his estimate); no entry/stop/target rules for the pillars — this is a logging exercise, not a tradeable model yet; no rule for what counts as "trending" vs "consolidating" in the 7–9 window (judgement call).

---

#### Episode: Position 15 — NFP Review & New Student Encouragement — 59:08
- STATED: TGIF = 20–30% weekly-range retracement, Thu 1 p.m. → Fri; lunch macro latest start 11:30 a.m. ET, retrace into 10:00-hour high/low; bodies in upper half of PD array = bullish order flow; a liquidity run can count on bodies alone without taking the wicks.
- GAPS / UNCLEAR: TGIF timing window is vague (Thu 1 p.m. to Fri close, no precise trigger); no stop/sizing rules; the "bodies count as a run" rule has no threshold (how much higher must bodies be? unstated).

---

#### Episode: Position 14 — How To Engage Price After Holiday Volume Days — 17:29
- STATED: after a holiday go in light (1 contract, paper); SIBI close above CE → likely back to 9:30 open; take a partial at every new low if none taken yet.
- GAPS / UNCLEAR: suspension block is never defined beyond "volume imbalance at both ends" (what counts as both ends? unstated); no fixed stop rule beyond "just above the second wick high"; no rule for when to switch back from paper to live after a holiday.

---

#### Episode: Position 13 — NQ Futures Review & 1st Presented Reflection FVG — 33:04
- STATED: displacement = candle clears the high/low as part of a run; with-displacement FVG outranks plain first FVG; reflection FVG = first SIBI after a BISI first presented FVG, and only then; entry on wick-through + close below, stop above wick high, invalidation = body close above wick CE.
- GAPS / UNCLEAR: no target rule for the reflection FVG itself (exit used a separate suspension-block CE); "macro-delivered" strengthening is qualitative, no definition of which macro; the 4th market phase is unnamed in this transcript (and in pos 16 only three are named: expansion, reversal, consolidation).

---

#### Episode: Position 12 — How New Students Should Start Part 5 | Back Testing Properly — 46:56
- STATED: no market replay — record live/delayed data (Win+Alt+R); 6 weeks back + 6 weeks forward; FVG entry at CE or 1 tick below, stop high + 1 tick; discount gap = open below prior settle, premium = above; dealing/opening range = 30 min; lunch macro seeks a 10:00-hour low.
- GAPS / UNCLEAR: the −1.0 fib projection construction is not fully explicit (anchor settle→open is stated, but exactly which end the −1.0 extends from is ambiguous in the transcript); no fixed stop for Silver Bullet entries beyond the general FVG rule; the 3:1/5:1 claim is his assertion, not a measured result.

---

#### Episode: Position 11 — NQ Dec Futures September FOMC Trade Review — 14:40
- STATED: FOMC two-stage delivery; inside days precede expansion; inversion FVG = inefficiency formed before a high/low sweep; FOMC sweet spot 2:40–2:50 p.m. ET; no volume imbalance → use wick high.
- GAPS / UNCLEAR: no stop rule stated for this trade; entry trigger (limit vs market) not stated; "two-stage delivery" timing for FOMC is not specified here (see pos 4 for the 2:00 / 2:30 version).

---

#### Episode: Position 8 — NQ AM Session Low Of Day Long Review — 53:30
- STATED: ORG quadrants/octants — failure to reach lower quadrant = weakness; bodies below lowest octant = bearish; SD projections −1/−1.5/−2 off the ORG; macro = last 10 min of hour + first 10 min of next; 9:30 open acts as a magnet; daily high/low forms only at inefficiency or liquidity.
- GAPS / UNCLEAR: no fixed stop distance (stop below the inversion FVG / below the low — discretionary); the "macro will spool in the last 10 minutes" claim is his assertion, not a rule with an invalidation; IOFED is named but not defined as a standalone rule here.

---

#### Episode: Position 7 — NQ December Commentary 09/29/2026 — 8:56
- STATED: session windows (London 2–5 a.m., pre-market 7–9 a.m., AM 9:30–11 a.m., lunch 11:30 a.m.–1:30 p.m.); a run counts as valid when bodies go below the level, not just wicks.
- GAPS / UNCLEAR: commentary only — no entry/stop/target rules; the forward look (Monday's ORG CE) is an expectation, not a setup.

---

#### Episode: Position 6 — NQ December Asian Session Execution 09/29/2026 — 32:40
- STATED: double tap — chest partial (half off) + head-shot runner; stagger exits to fund the position; stop below FVG candle #2's low; three defensive PD arrays define viability; Asia is slow unless event-driven.
- GAPS / UNCLEAR: event-horizon construction not defined in this video (two pools of liquidity, midpoint — which pools, and how the midpoint is measured, unstated); "optimum" of the RTH ORG is undefined in the transcript; no rule for how much to add on pullbacks (he added 3 contracts — discretionary).

---

#### Episode: Position 5 — NQ AM Session Review 09/30/2026 — 13:35
- STATED: NFP-week Wednesday lockout for new/impulsive traders; small-range compression above a level → large-range candles; entry above wick high ≈ buy stop at that high.
- GAPS / UNCLEAR: stop location not stated; "failure swing bullish FVG" never defined in this transcript; "out last octant" exit is as captioned and ambiguous.

---

#### Episode: Position 4 — NonFarm Payroll October 2026 Lecture — 41:20
- STATED: never position before NFP; wait 15–20 min after 8:30; on news days frame 7:00–8:30 (not 7:00–9:00); event horizon = midpoint of post-news high and an older daily high; fade = short the event horizon, target engineered sell-side below; bank partials on the way; two-stage delivery for news events.
- GAPS / UNCLEAR: no fixed stop rule for the fade (stop "above here" — discretionary); which older daily high qualifies as the anchor is discretionary (June 22 chosen here, no selection rule stated); the event-horizon definition is inconsistent across this slice (pos 6: between two liquidity pools; pos 2: between a posted level and the initial high; here: post-news high + old daily high) — treat as context-dependent, not one fixed formula.

---

#### Episode: Position 2 — Market Review On NQ December Price Delivery — 18:35
- STATED: TGIF carry-over to Monday (Tuesday if Monday is a holiday), 20–30%, up to 35–40%; wick takes precedence over a gap to its left; bodies at/above FVG midpoint = bullish order flow; risk initially to wick CE.
- GAPS / UNCLEAR: event-horizon definition differs from pos 4 and pos 6 (see pos 4 gaps); no stop rule beyond "risk to CE"; the 35%/40% extension has no stated trigger (retracement depth is read after the fact).

---

#### Episode: Position 1 — NQ Futures Price Action Commentary — 56:31
- STATED: swing confirmation — candles 4 and/or 5 after the swing should agree with the bias; settlement toggle — keep the setting with the widest volume imbalance / longest wick; NDOGs + RTH ORGs kept 2 weeks, Mon + Fri of last 2 weeks; pre-market 7–9 a.m. consolidation = a dealing range for SD projections; charts on NY time; wick CE as premium/discount array.
- GAPS / UNCLEAR: the candle-count rule is loose ("4 and/or 5", no exact trigger); the CE-of-two-CEs construct has a single example and no stated invalidation; the election "fluff" is a tendency claim, not a rule; −0.5 SD was first misspoken as −1.5 in the transcript, so treat the level with care.

---

### Cross-video notes (for the ruleset builder)
- **Event horizon is defined three different ways in this slice** — pos 6 (between two liquidity pools, partial just shy of midpoint), pos 2 (midpoint of a posted level and the initial post-open high), pos 4 (midpoint of a post-news short-term high and an older daily high). Treat it as a context-dependent midpoint tool, NOT one fixed formula, until a single definition is confirmed in another video.
- **Suspension block** is used as a target/exit in pos 11, 13, 14 ("volume imbalance at both ends") but never fully defined in this slice — needs a dedicated video or it stays UNCLEAR.
- **RTH ORG toolkit, consolidated:** gap = prev-day 4:14 p.m. ET settle → 9:30 open; CE = middle; quadrants + octants (failure to reach lower quadrant = weakness; bodies below lowest octant = bearish); SD projections −1/−1.5/−2/−2.5 off the gap; discount gap = open below settle, premium = above; CE reached by 10:00 a.m. ~70% (his unverified estimate).
- **Recurring stated rules:** Silver Bullet = first FVG at/after 10:00 a.m. ET; lunch macro latest start 11:30 a.m.; macro window = last 10 min of the hour + first 10 min of the next; NFP: no trade before, wait 15–20 min, avoid NFP weeks after 11 a.m. Wed, new/impulsive traders lock out from NFP-week Wednesday; after a holiday, go light/paper/1 contract; never market replay — record live/delayed data instead; opening/dealing range = 30 min (9:30–10:00).
- **Recurring gaps (no rule stated anywhere in this slice):** no position-sizing formula; no fixed stop distance for most models (stops are "above the wick high" / "below the FVG low" — discretionary); no exit system beyond partials/double-tap (chest/head-shot) and low-hanging-fruit targets; displacement itself still has no numeric definition (a candle "takes out the high/low" — by how much is unstated); the 4th market phase is unnamed in this slice.
- **ICT performance/profit claims in this slice (his claims, NOT verified):** +$6,470 NFP Friday short; $33,800 September FOMC; "just less than $25,000" October NFP fade in under 30 min; $60,000 day Sept 28 (incl. +$6,990 pre-session scalp); 34 years trading; $5M challenge to critics; "81 PD arrays"; setups "generally 3:1, 5:1 by default"; 70% CE-by-10am.

---


## Market Maker Primer Course


### 12. ICT Forex — Understanding The ICT Judas Swing (14:07)
https://www.youtube.com/watch?v=xJMbva8SjzE

**Core concept(s)**
- **The Judas swing.** A false run that traps traders who don't know the true direction of the day, then reverses into the real move. Named after the Judas goat that leads sheep to the slaughterhouse but turns away at the door.
- **Hunt window: midnight–5:00am NY.** The Judas swing forms inside the London session window and creates the high or low of the day.
- **It is NOT just any move past the open.** The specific sequence matters: first the *wrong-side* trap, then the run past the midnight open to the other side of the Asian range. A small dip below the open alone is not a Judas swing.
- **If it doesn't form, stay out.** "If you don't see this phenomenon take place it's probably better for you to stay out of the marketplace" — for London setups, this is one of the highest-probability conditions to wait for.

**How each concept works (plain terms)**
- **Bullish Judas swing:** (1) tight Asian range; (2) initial pop *above* the Asian range high — trips buy stops, breakout longs get in; (3) price drops *below* the midnight opening price; (4) drops *below* the Asian range low (a sweep of ~10–20 pips). That whole move below the open *is* the Judas swing. It creates the low of the day inside the London session, and then price expands higher for the rest of the day.
- **Bearish Judas swing:** mirror — (1) tight Asian range; (2) initial drop *below* the Asian range low — trips sell stops, breakout shorts get in; (3) price runs *above* the midnight opening price; (4) runs *above* the Asian range high (~10–20 pips). That run is the Judas swing; it creates the high of the day, then price "quickly accelerates going lower in the New York session."
- Telltale confirmation: after the Judas high/low forms, price moves aggressively away from it. Slow, lethargic movement on the trap side and energetic movement on the real side is characteristic.
- You need the higher-timeframe bias *first* — the Judas swing only tells you *when* within London, not *which* direction. Without the bias, the same price action could be read either way.
- It will not form every day. Across the four dollar majors (EURUSD, GBPUSD, AUDUSD, USDJPY) it shows up a few times a week.

**Chart examples ICT walks through**
- **EURUSD, bullish:** Asian range marked, midnight NY delineated, midnight opening price drawn out to ~11:00am. Pop above the Asian range high, drop below the open, drop below the Asian range low = bullish Judas swing; low of the day forms in London, then expansion higher.
- **USDCAD, bearish:** same structure reversed — drop below the Asian range low first, then run above the midnight open and above the Asian range high = bearish Judas swing; high of the day forms, then aggressive move lower in New York. ICT notes the run above the high also takes out the buy stops of shorts who sold the breakdown.

**How it connects to Shaun's existing model**
- The Judas swing is the formal name for the sweep leg of Shaun's model: the fake-out past the range/open that traps the wrong side before displacement. In Shaun's terms: manipulation → displacement → entry.
- The "pop one side, sweep the other side, then go" sequence is the same as the Asian-range rules in episode 11, tightened into a named pattern with a time window (midnight–5am NY).
- For ES/NQ: the equivalent would be an overnight-range fake-out before the NY open — but ICT's window is London hours; the ES/NQ translation (e.g. pre-market/overnight Judas) is not stated and would need to be defined separately.

**Stated rules (exactly as ICT states them) vs unclear/missing**
- "First and foremost you start hunting the Judas swing at midnight New York time… and it ends at 5:00 a.m. New York time."
- Bullish: "a pop above the Asian range high, then a drop below the opening price at midnight and then below the Asian range low — when that occurs that's the actual Judas swing."
- Bearish: "we want to see price initially drop down below the Asian range [low]… then climb above the opening price at midnight and then go through the Asian range high — once it does that that's a Judas swing."
- Sweep size: "10, 20 pips type of scenario."
- **Unclear/missing:** no entry trigger is given (buy the low? buy the break back above the range? buy the OTE retracement?) — episode 11's entries are the closest thing, but they aren't restated here; no stop-loss rule for a Judas trade; no rule for what counts as "tight" Asian range (same gap as episode 11).

**Homework if ICT assigns any**
- Backtest/study it in hindsight: "go through the charts and find many examples of this very thing… a large sampling of data, say three or four months, and pick a couple pairs." Demo-trade it or paper-trade it and see how it works.

---

### Cross-episode threads (for later ruleset work)

- **One weekly objective, then stop:** new traders 20–30 pips/week (ep. 1); ICT himself 50–75 pips/week (eps. 6, 11). Hitting the objective ends the week.
- **Risk rule (ep. 2) governs everything:** max 2% per trade, halve after each loss (2% → 1% → 0.5%), step back up only after recovering 50% of the drawdown at each tier. Never average down.
- **The daily range is built by four killzones (eps. 4–7):** Asia (open–midnight NY), London open (2–5am NY), New York open (7–9am NY), London close (10am–noon NY). Together they define open/high/low/close — the Power of 3.
- **Power of 3 / AMD (ep. 10) is the master pattern; the weekly bias (ep. 8), time & price (ep. 9), Asian range (ep. 11) and Judas swing (ep. 12) are the same pattern at different scales and windows.**
- **Entry toolkit named across the course:** OTE (62–70.5% Fib), order blocks (retrace to the candle's low/high), stop-raid targets 10–20 pips beyond equal highs/lows, swing projections (measured moves), partial profits at 100-pip intervals (ep. 8). "Reflection," "Grail," and "Stinger" are named in ep. 3 but never defined in eps. 1–12.
- **What is NOT in eps. 1–12:** no SMT (mentioned nowhere in these transcripts), no FVG/displacement entry rules as such (displacement is implied by "range expansion" but not formalised), no rules for determining the higher-timeframe bias (repeatedly deferred to the paid mentorship), no ES/NQ-specific timings or point values — all numbers are Forex pips.

### Cross-episode threads — episodes 13–24 (for later ruleset work)

- **OTE zone conflict — unresolved across the course.** Ep. 1: 62%–70.5%. Ep. 5 example: 70.5%–79% retracement. Ep. 16: Fib drawn to the 70.5% and 79% levels. Ep. 18 (the fullest specification): 62%–79% zone, 70.5% "sweet spot," fill aimed at 62%. Any future ruleset must pick one zone as a tester choice — ICT never reconciles them.
- **First-profit / partial rules differ by context.** Ep. 8: partials at 100-pip intervals, ~80% off. Ep. 18: first scale must give ≥2:1 vs. risk, then −127%/−162%/symmetrical swing. Ep. 19: exit at the institutional level just *before* the Fib confluence cluster, leave a tail. Ep. 24: swing trade 50/50, day trade 75–80% off at first objective. These are different rules for different trade types, not one rule — a ruleset must state which one it uses.
- **Stop handling — nuance, not contradiction.** Eps. 11/15: "I do not trail my stop, I take partials." Ep. 24: trail behind swing lows, but *only after* price leaves the consolidation. Combined reading: no trailing inside consolidation; trailing allowed once the move has left it.
- **Risk system, complete across eps. 2 + 15.** Ep. 2: max 2%, halve after each loss (2% → 1% → 0.5%), step back up after recovering 50% of the drawdown at each tier. Ep. 15 adds: soft start at the lowest leverage unit, step up only above starting equity, drop to the lowest unit after *any* loss, drop to the lowest unit after *5 consecutive wins* (win-set cycle), never martingale, never risk twice your reward. Together this is the most complete, ruleset-ready system in the Primer.
- **Bias stack.** Ep. 13 (daily bias: swing breaks + previous-day high/low) + ep. 14 (key swing points: which session makes the extreme) + ep. 8 (weekly bias) form the bias framework; ep. 16 (SMT) is the confirmation tool for it; eps. 21–22 (COT) are the higher-timeframe filter; ep. 24 (10/20 EMA) is the mechanical fallback filter.
- **Bodies, not wicks — course-wide convention.** Ep. 18 (Fib anchors), ep. 19 (swing measurement), ep. 22 (inside days, range contraction) all measure on candle bodies only.
- **Institutional levels (20/50/80/full figure) from ep. 18 + target selection ep. 19:** exits are picked at the nearest 20/50 level *before* a Fib confluence cluster, not at the cluster's far edge.
- **The ATM (ep. 17) is the only fully self-contained pattern in eps. 13–24:** stop run → structure break → retracement to the broken swing point → stop-run target, with defined stop and multi-timeframe risk refinement. It is the closest thing to a ready-made ruleset entry in this slice.
- **What is NOT in eps. 13–24:** no new killzone times; no FVG/displacement entry rules as such (displacement is implied by "impulse leg" / "range expansion" but never formalised); no rule for determining the higher-timeframe bias beyond DXY-mirror (ep. 13), COT (eps. 21–22) and the EMA filter (ep. 24) — institutional order flow is still deferred to the paid mentorship; "Reflection," "Grail," and "Stinger" (named in ep. 3) are still never defined; no ES/NQ-specific timings or point values anywhere — all numbers are Forex pips.

---


## "Ends..." Series


## Series-wide summary for backtest purposes

**What is backtestable from this series (stated exactly):**
- Instrument: E-mini S&P 500 (ES), 1 contract. Case-study account $25k, $4/trade commission.
- Sessions: AM 9:30–11:30 NY, PM 1:30–3:30 NY only. One setup per day max; one winning setup per week then stop (catch-up: a second setup allowed the following week if the prior week had zero trades).
- Bias: longs only if weekly candle expected to draw to premium (expand higher); shorts only if expected to draw to discount (expand lower).
- News: medium/high-impact news days only, trade after the news hits (morning preferred; PM/FOMC more volatile).
- Entry: liquidity raid of previous week/day/session high (shorts) or low (longs) → displacement → market structure shift → FVG in the displacement leg → limit order at FVG high (longs) / FVG low (shorts); drop 5→1 min to find an FVG permitting a 4-point stop, else no trade; never chase.
- FVG width rules: 1-min FVG ≤5 handles usable for continuation entries while DOL unreached; FVG >5 handles → enter at consequent encroachment (50% of gap) with 4-point stop.
- Exit: 5.25 points (21 ticks), full close, no partials; hard 4-point (16-tick) stop, never moved.
- Re-entry: one retry per idea using the FVG high/low retest; second stop-out = done for the week.

**What is NOT defined (do not invent for a backtest):** how to determine weekly premium/discount bias; what counts as "medium/high impact" news and which calendar; equilibrium measurement; pool priority when multiple pools trigger; what makes a setup "significant"; which DOL qualifies for the 1-min FVG rule; the exact losing-trade count wording (see Part 4 note).

**What this series is mostly about:** money psychology and business structure (Parts 1–2), not chart tactics. Its core trading message is: trade a tiny fixed target for one bill at a time, keep the job until you make 2× your monthly ends for a year with $100k available, and treat each account as a single-purpose storefront.


## 2016–2017 Core Content


### Month 01 summary (for ruleset builders)

- Foundation sequence: consolidation → expansion → retracement or reversal (never consolidation → retracement/reversal).
- Valuation is the whole game: equilibrium (50%) = fair value; below = discount (buy); above = premium (sell). Best entries in the OTE zone 62%–70.5%–79%.
- Swing definition: 3 candles (not Williams' 5); 4th candle must confirm direction before watching for the retracement.
- Liquidity: stops pool above old highs / below old lows; clean/equal highs/lows are the tell. Trade low-resistance runs, avoid high-resistance runs.
- FVG here is an EARLY, loose definition (fast one-way move, gap between bracketing up-candles) — NOT the later 3-candle definition.
- Order block here is the EARLY definition (single last candle before the move) — NOT the later series-of-candles definition.
- Time matters: protraction/Judas moves at midnight NY, 7am NY, 8pm NY (and London 4pm GMT mentioned).
- Homework that carries forward: daily price-action log with fixed chart histories (daily 9–12 mo, 4H 3 mo, 1H 3 wks, 15-min 3–4 days), marking clean highs/lows and daily/weekly high-low times.
- Biggest ruleset gaps across Month 01: no entry triggers, no stop-loss rules beyond "below the swing low", no sizing, no bias rule (except "most recent structure break" and "most recent swing break at equilibrium"), no re-anchor rule when a Fib level fails.

---

### Month 02 summary (for ruleset builders)

- Risk system (the most concrete in these three months): max 2% risk/trade, 1% optimal; 3:1 minimum R:R, 5:1 target; mean threshold (order-block candle midpoint) as stop reference; refine entries down timeframes to shrink stops (20 → 17 → ~8 pips on the same idea).
- Scaling system: half off at 3R, runner to higher-timeframe liquidity pools (9R–15R in the example); breakeven after 2R; pay yourself — partials are not weakness.
- Loss recovery: halve risk on re-entry after a stop-out (2% → 1% → 0.5%); 2R on the re-entry repays the loss; take it off or lock it in; never increase risk after a loss.
- Expectancy: 30–50% accuracy is the design point; 50% + 5:1 + 1% risk = 20%/month in ICT's hypothetical math (unverified, assumes full-R wins).
- Traps: false flags (fail at premium/discount) and false breakouts (run one side's stops, expand the other way) — both are traded by fading the obvious retail pattern, with the higher-timeframe premium/discount context as the filter.
- Big structural addition: the 7-factor alignment model (big picture 2-of-4 + intermediate 2-of-3 + short-term 3-of-3) and SMT as a correlation concept (Dollar Index SMT, correlated-pair SMT) — EARLY VERSION, no formal rules yet.
- Biggest ruleset gaps across Month 02: no entry confirmation trigger anywhere; no rule for when an idea is dead (re-entry cap, false-breakout failure); the % return claims assume full-R wins and no losing streaks beyond the examples.

---

### Month 03 (November 2016) — Institutional order flow, sponsorship, SMT, and fading retail patterns

### Month 03 summary (for ruleset builders)

- Timeframe map: monthly = position, weekly = swing (1–2 trades/quarter), daily = short-term (ICT's preferred chart), ≤4H = day trading (exit by 2pm NY). Start on the daily even if you plan to day-trade.
- ICT trades only three setups: (1) trade inside the range / void fill, (2) order block, (3) turtle soup stop run. Everything else is a variation.
- Institutional order flow: read the market as alternating bullish/bearish zones between monthly/weekly order blocks and liquidity pools; define levels by candle BODIES, not wicks; every one-way move must be rebalanced (voids fill); mitigation blocks = old order blocks revisited to unwind positions.
- Sponsorship checklist (longs): HTF displacement + discount or sell-side run + buy-side liquidity above + time-of-day (London open low / NY session low). Immediacy test: no fast dynamic response = no sponsorship = cut the trade. Sponsored levels should hold — no return to origin after structure breaks.
- New tools: NY midnight opening price as a defended level; Power of Three in its early form (buy near/below the daily open on up days, exit near the close); monthly-range method (most recent up + down candles define the range; violation activates the order block).
- SMT is formally defined here (M03-5): "Smart Money Tool or Technique" — divergence between DXY and a foreign currency. Symmetrical = trend continues, don't fade; non-symmetrical = reversal likely, stalk it. Same logic extended to bonds vs DXY and 10y vs 30y (M03-6), with a 3–4 month quarterly shift rhythm.
- Retail-pattern traps: trendlines (phantoms — fade the obvious third touch), false flags, false breakouts, head & shoulders (fade the neckline break when HTF order flow disagrees; the head is the first target).
- Biggest ruleset gaps across Month 03: no entry triggers for the sponsorship model; no stop rules for fading patterns; breaker and mitigation block are introduced but only loosely defined (formal definitions come in 2023); SMT has no timing/threshold rules.

---

### Overall summary — Core Content Months 01–03 (24 videos, ~10h 48m)

**What this slice is:** the foundation layer of ICT's teaching (Sep–Nov 2016). Everything later builds on it, and several concepts appear here in EARLY forms that differ from their later definitions — flagged throughout, not overwritten:
- Order block: single last candle before the move (later: series of same-direction candles).
- FVG: loose gap between bracketing up-candles around a fast move (later: precise 3-candle formation).
- OTE: 62%–70.5%–79% (later mentorships give 62–70% and 62–79% inconsistently — the inconsistency originates here, with 70.5% as the middle level).
- Breaker / mitigation block: introduced functionally, not formally defined (formal definitions in 2023).
- SMT: "Smart Money Tool or Technique", DXY-vs-currency divergence on the daily chart (later: formal failure-to-confirm definition, also ES vs NQ).
- Power of Three: buy near/below the daily open, exit near the close (later: accumulation–manipulation–distribution).
- Protraction/Judas windows: midnight NY, 7am NY, 8pm NY (+ London 4pm GMT mentioned) — differ from later killzones.

**The system in one paragraph (as taught here):** Price is delivered by banks in four conditions (consolidation → expansion → retracement/reversal). Value is equilibrium (50%); buy at discount (below, ideally OTE 62–79%), sell at premium (above). Liquidity (stops) sits above old highs and below old lows; trade low-resistance runs toward it, fade the obvious retail patterns (flags, breakouts, trendlines, head & shoulders) when higher-timeframe order flow disagrees. Frame ideas on monthly/weekly/daily, refine entries down timeframes to shrink stops, risk 1% (max 2%), demand 3:1 minimum (5:1 target), scale out at 3R and let a runner go to the next liquidity pool, halve risk when re-entering after a loss, and only take trades where 7 factors align (big picture 2-of-4 + intermediate 2-of-3 + short-term 3-of-3). A trade that doesn't move immediately has no sponsorship — cut it.

**Cross-month ruleset gaps (for the coordinator):** no entry confirmation trigger is defined anywhere in these 24 videos; no stop rule beyond "below the swing low / below the order block / below the mean threshold"; no position-sizing formula beyond the % risk caps; no bias rule beyond "most recent structure break" and the SMT/7-factor models; no invalidation rule for re-entries, false breakouts, or monthly blocks; no displacement definition (any strong impulsive move counts); no OTE level justification for 70.5%.

**Coverage:** 24/24 videos studied from full English auto-generated transcripts. 0 not studied. No duplicates found. Word counts vs duration all in the 115–183 wpm range (see header). All chart examples in these videos are FX (USD/CHF, AUD/USD, EUR/USD, GBP/USD, USD/JPY, USD/CAD, NZD/USD, DXY, bonds) — no ES/NQ examples exist in this slice.

---

### 12. ICT Mentorship Core Content - Month 04 - ICT Fair Value Gaps FVG — https://www.youtube.com/watch?v=FgacYSN9QEo — 17:57

**Core concept(s):**
1. **Fair value gap (2016 definition):** "A range in price delivery where one side of the market liquidity is offered," typically confirmed with a liquidity void on the lower-timeframe charts in the same range of price. NOTE: this is NOT the 2022 definition (precise 3-candle formation where candle 3 must not retrace to candle 1). Here the FVG is defined by what the neighbouring candles already traded: the pocket left between the traded ranges on either side of the gap-creating candle.
2. **How the pocket is found:** Take the down candle that creates the FVG. The candle to its LEFT had buy-side liquidity offered from its low up to its close (it came off its low) — that range is already traded, so it is not part of the gap. The up-close candle to its RIGHT had buy-side offered from its open to its high — also already traded. The untraded pocket between those two traded ranges is the FVG (in the example: 105.00 down to 104.75, ~25 pips; the left candle's 105.15–105.00 range is excluded).
3. **FVG on a lower timeframe = liquidity void:** On the timeframe you are studying, the gap is a FVG; drop down and the same range will many times appear as a liquidity void (multiple candles creating the open space).
4. **Price can gap to create a literal vacuum:** A FVG can also form as an actual price gap (vacuum of trading) — the overlap between FVG, vacuum block and liquidity void is the point of the video.
5. **Fill expectation:** Price will eventually want to trade back up into the gapped area and fill it in. The fill completes the idea.
6. **Range-bound context:** Into the end of the trading year / holidays, trading is range-bound — that is when this style (looking for stops and FVGs) is the trading to do.

**How each concept works (plain terms):**
- **Finding a FVG (bearish/down-candle example):** On the daily chart, find a down candle with a pocket beside it. Mark the low of the candle to the left and the high of the candle to the right. Between those two reference points, only sell-side liquidity has been offered in the down candle — the buy side was never offered in the pocket. That pocket is the FVG.
- **The trade (example):** On the 4H chart, price runs below a previous low (turtle soup — sell stops below the low are taken), then trades back up. Above are equal highs (buy stops above them) and the FVG. Price trades back up, closes the FVG, and the idea is complete. The move was well over 100 pips and took about two days.
- **Overlap — pool + FVG + void on the 5-min chart (EUR/USD, Dec 19):** Price pierces 104.75 a second time — a run above an old high (liquidity pool, buy stops) and straight into the FVG. On the lower timeframe this creates a liquidity void. A gap forms between candles (close 104.72 → next open 104.70): sell at 104.70 on a limit (or live as it hits), because the bodies close the gap perfectly — "efficiency in terms of price delivery."
- **The 104.55 level (same session):** From that candle's low up to its close, buy-side was offered; from the next candle's open (104.63) to its high (104.74) buy-side was offered — then all downside. Price trades up, hits 104.55 twice ("perfect delivery"), sell there, targeting a run below the 104.15–104.10 sell stops. Once price breaks the low, it is all sell-side until it comes back to 104.55 — "a full block of delivery, deficiency up and down, both ranges on both sides of the delivery of price, buy and sell side, have been offered."
- **Reversal:** Everything shown is reversed for buy-side liquidity runs where the market comes back and closes a FVG below the marketplace to seek sell-side liquidity.

**Chart examples ICT walks through:**
- **EUR/USD, daily:** Blue-shaded FVG ~20–25 pips (105.00 to 104.75). Left candle: down close, came off its low (low-to-close = buy-side offered, 105.15–105.00). Right candle: up close, open-to-high = buy-side offered. The pocket between is the FVG.
- **EUR/USD, 4H:** Same levels; price runs below the previous low (sell stops), then trades back up through the equal highs and closes the FVG. Move >100 pips in ~2 days, end of 2006 into the holidays.
- **EUR/USD, 5-min, Dec 19:** 104.75 pierced a second time (run on the pool + FVG fill); gap 104.72 → 104.70; sell at 104.70; then a significant break lower through the sell stops mentioned earlier.
- **EUR/USD, 15-min:** First time into 104.75 closes the FVG; second time runs the previous high (104.77; candle high 104.78 — one pip above). Gap from close 104.72 to open 104.70; up candle's close 104.72 = exactly the high of the gap candle's close — "the bodies of the candle completely close in here."
- **EUR/USD, 5-min, 104.55 level:** Low 104.55 traded up to the close (buy-side offered); price hits 104.55 twice, then sells off to the 104.15–104.10 sell stops below the lows.

**How it connects to Shaun's existing model:**
- **FVG definition drift — FLAG:** The 2016 FVG is defined by neighbouring candles' traded ranges (low-to-close on the left, open-to-high on the right), NOT by the 2022 3-candle rule (candle 3 must not retrace to candle 1). A ruleset built from this material must use this version and not import the 2022 rule. The two definitions will often mark different ranges on the same chart.
- **FVG = DOL:** The FVG above equal highs is the upside objective after a turtle-soup run below the low — the same "sweep then fill the gap" sequence Shaun trades, here on daily/4H in forex.
- **Efficient delivery:** The "bodies close the gap perfectly" idea is the 2016 version of consequent encroachment / balanced price — price is "efficient" when both sides have been offered in a range.
- **Overlap:** FVG, void, vacuum and pool are presented as overlapping views of the same price action, not separate patterns — the same 104.75 level is simultaneously a pool run, a FVG fill and (on lower TF) a void.

**Stated rules (exactly as ICT states them):**
- "A fair value gap is a range in price delivery where one side of the market liquidity is offered and typically confirmed with a liquidity void on the lower time frame charts in the same range of price."
- "We're going to expect price to eventually want to trade back up into that little gapped area" (fill expectation).
- "If we're studying a specific time frame, the gap occurs on the time frame you're looking at... on a lower time frame it would many times appear as a liquidity void."

**Unclear / missing:**
- No entry, stop or target rule for trading INTO a FVG (the video is about identifying and filling FVGs, not entering at them — the entries shown are the 104.70/104.55 gap sells, which are pool/void entries, not FVG entries).
- No rule for how long a FVG stays valid, or how much of it must fill to count as "closed."
- No rule for distinguishing a FVG that will fill from one that will be left open (breakaway gap) — "breakaway gaps and measuring gaps" are deferred to the December study notes (not part of this study).
- The 105.15/105.00/104.75 levels are as captioned; the left candle's traded range (105.15–105.00) vs the gap (105.00–104.75) is ICT's own delineation and is not independently verifiable from the transcript alone.

**Homework if ICT assigns any:**
- None stated explicitly; more FVG/void/pool overlap scenarios promised in the PDF file and the Christmas-week supplementary teachings.

---

### Month 04 summary

Month 04 is the liquidity-and-blocks month: it defines the full 2016 vocabulary — external/internal range liquidity, low/high-resistance runs, order blocks (single-candle, biggest-body, near support, validated by a later candle through its high), mitigation blocks, breaker blocks, rejection blocks, reclaimed blocks, propulsion blocks, vacuum blocks, liquidity voids, liquidity pools, FVGs (neighbour-range definition), divergence phantoms, and double tops/bottoms as measured-move objectives. Cross-cutting rules: entries at internal range liquidity, exits at external range liquidity; mean threshold (50% of a candle body) as the quality/invalidation line; 40+ pip swings minimum (20 pips = no trade); 10–20 pip stop runs with 30–50 pip stops and a 25-pip invalidation on 15/30-min pool runs; one setup per week is enough; never trust double tops/bottoms; use indicators only to read retail sentiment. Biggest ruleset gaps carried forward: no displacement definition (only the 2–3x OB-height rally rule), no stop rule for most block types, OB definition conflicts with the 2022 series definition, and FVG definition conflicts with the 2022 3-candle rule.

---

#### Episode: 1. Quarterly Shifts & IPDA Data Ranges
- **Stated:** anchor = first trading day of most recent closed month; lookback 60/40/20 trading days; cast forward 20/40/60; frame off the range low if trading higher, the range high if trading lower; quarterly shift every 3–4 months.
- **Gaps / UNCLEAR:** no entry trigger, stop loss, or position sizing anywhere in this lesson; no rule for how to tell a shift will be a consolidation vs a deep retracement vs a full reversal; no definition of what counts as a "market structure break" (how many candles, close vs wick); the transcript says "once we identified where the market structure starts to break down that means a kilo was broken" — "kilo" is garbled auto-caption, meaning UNCLEAR (probably "key low"); the 20/40/60-day lines "nailing" highs is shown on selected examples only — no hit-rate or failure cases given; the claim that price is engineered to the pip by a central-bank algorithm is ICT's claim, not verified.

---

#### Episode: 2. Open Float
- **Stated:** buy stops sit above weekly/monthly/3-/6-/12-month highs; sell stops below the equivalent lows; the side that keeps getting raided + the side that keeps failing to make new ground = bias.
- **Gaps / UNCLEAR:** no entry, stop, or target rule — this is a bias tool only; no threshold for "failure to make new ground" (how many pips short of the old high counts as a failure); no rule for when a pool is considered exhausted; the question he poses ("how do I know it will stop just above the old high and reverse vs keep going?") is answered only qualitatively via the tug-of-war read, not with a trigger.

---

#### Episode: 3. Using IPDA Data Ranges
- **Stated:** look back / cast forward 20/40/60 trading days from the 1st of the shift month; OI drop of 15%+ at support = bullish (short covering); OI rising in consolidation = commercials building shorts; if 60-day pools are cleared both sides, target the next high/low outside 60 days; bullish OB = last down candle before the move up (its high/open is the level); mean threshold = 50% of the range (open-to-close of the displacement candle here).
- **Gaps / UNCLEAR:** the 15% OI threshold has no defined measurement window (15% over what period?); no entry/stop/sizing rules — the lesson is diagnostic; no rule for distinguishing a "significant" OI drop from noise; the central-bank-as-counterparty mechanics are ICT's claims (he says he learned them from unnamed people, "you're never going to meet these people") — record as his claims, not verified; no rule for when a cast-forward window "expires" without a shift (consolidation is allowed, but no criteria for consolidation vs reversal are given).

---

#### Episode: 4. Defining Open Float Liquidity Pools
- **Stated:** open float window = 60 back + 60 forward from the 1st of the month; pools at 20/40/60-day highs/lows; repeated raids on one side = order-flow direction; a switch in which side gets raided = probable quarterly shift; deep discount (below the 60-day low) can still bounce 150–200 pips before rolling over.
- **Gaps / UNCLEAR:** no entry/stop/target rules; no definition of a pool being "taken" (wick through vs body close vs daily close); no rule for how far outside the 60-day window to look when pools are cleared; the month-by-month CAD walkthrough is hindsight — no live calls are shown being made from the pools alone.

---

#### Episode: 5. Defining Institutional Swing Points
- **Stated:** only two turn types; breaker = short-of-level, then one more drive through the interim high/low, reject, break the interim swing; failure swing = fail to retest the level, break the interim swing; trade the retest of the broken swing, stop just beyond the swept high/low; swing high/low = 3-candle Williams pattern; no time limit between legs.
- **Gaps / UNCLEAR:** no displacement requirement stated (later mentorships require displacement before entry — not here); no rule for *which* PD array qualifies as "the level" (any OB/FVG/void/old high counts, with no ranking in this lesson); no guidance on how far short of the level price must fall to count as "falling short" vs just not reaching it; no stop distance beyond "just above/below" the swept level; no win-rate or failure evidence — the "only two ways" claim is asserted, not demonstrated; demo-account practice is explicitly prescribed before live money.

---

#### Episode: 6. Using 10 Year Notes In HTF Analysis
- **Stated:** price/yield inversion; yields up → DXY up, yields down → DXY down; 10Y seasonal (Jan–Feb high, Jun–Jul low, Dec high); DXY seasonal (Jun–Jul high, Oct–Nov low); tandem = consolidation, opposition = trend.
- **Gaps / UNCLEAR:** the seasonal charts' source and exact sample period are not stated in the transcript; no entry/stop rules; no threshold for what counts as "moving in tandem" vs a minor divergence; the Nov 2016 example leans heavily on the election as the catalyst — no rule for separating a seasonal move from a news-driven one.

---

#### Episode: 7. Qualifying Trade Conditions With 10 Year Yields
- **Stated:** mirror-image symmetry is the baseline; a break in symmetry ("cracked correlation") confirms an underlying move; blend with quarterly-shift concepts; ICT's time horizon is ~3 months, with most trades completing in about half that.
- **Gaps / UNCLEAR:** "interest rate triad" is mentioned as another way to qualify, but **not defined** in this lesson (deferred); no entry/stop rules; no threshold for how large a divergence must be to count as "cracked".

---

#### Episode: 8. Interest Rate Differentials
- **Stated:** buy high yield vs low yield; need a strong difference, not necessarily the extremes; confirm with seasonal and/or OI plus DXY direction; avoid exotic pairs (e.g. EUR/CHF given as an example of an exotic to avoid — ICT's characterisation).
- **Gaps / UNCLEAR:** no entry, stop, or sizing rules — this is a pair-selection and bias framework only; no minimum differential threshold (how many bp of difference is "strong"?); the rate board is Jan 2017 and stale by construction — the *method* is the durable part, not the numbers.

---

#### Episode: 9. How To Use Intermarket Analysis
- **Stated:** the four groups and their correlation signs; 6–12 month lead/lag for bonds↔commodities and bonds↔stocks; CRB/GS indices and their weightings; "three of four confirm" as a rule of thumb.
- **Gaps / UNCLEAR:** purely conceptual — no charts, no worked examples, no thresholds for what counts as "confirming"; the "three of four" guide is explicitly rough ("probably"), not a rule; no guidance on what to do when groups conflict beyond "be cautious".

---

#### Episode: 10. How To Use Bullish Seasonal Tendencies In HTF Analysis
- **Stated:** 40y vs 15y agreement = strong tendency; CAD Mar–Jun bullish / Sep–Dec bearish (futures); invert for USD-first pairs; crude Mar–Jun bullish; only trade with the prevailing HTF predisposition.
- **Gaps / UNCLEAR:** no entry/stop/target rules; the 2008–2016 USDCAD walkthrough is selective (some years "strong", some "weak" with no pip counts given for most); no rule for how much of the seasonal window must elapse before declaring it failed.

---

#### Episode: 11. How To Use Bearish Seasonal Tendencies In HTF Analysis
- **Stated:** NZD bearish windows (Jan–Feb, mid-Feb–mid-Mar, May–Jun/Jul, mid-Aug–Sep/Oct) and bullish windows (Mar–Apr, Jun–Jul, Sep–Oct, late Nov–early Dec); use the bearish move to locate the bullish quarterly low; only trade with supporting technicals; macro events override.
- **Gaps / UNCLEAR:** no entry/stop/target rules; pip counts are ICT's own figures from the charts (not independently verified); no rule for which bullish window to favour when several are in play; no formal definition of "macro override" (when exactly does an event cancel the seasonal?).

---

#### Episode: 12. Ideal Seasonal Tendencies
- **Stated:** ideal = opposed seasonals at the same time of year; one trending side is sufficient; calendar the windows.
- **Gaps / UNCLEAR:** no entry/stop/target rules; no ranking between pairs when several ideal windows overlap in the same months (e.g. March–May is ideal for AUD, NZD, GBP and CAD simultaneously); no failure criteria.

---

#### Episode: 13. Money Management
- **Stated:** allocate 30% of equity; risk 1% of that 30% per trade (2% max for experienced/managed); min 3:1 R:R; max ~15% annual drawdown target; 20–25%/yr return target; ~2 HTF setups/year; hold ≥3 months (homework); intraday stop ~30–35 pips; no early breakeven moves on HTF trades.
- **Gaps / UNCLEAR:** no position-sizing formula beyond the % rule (no pip-value / lot-size worked example); no criteria for *when* a trader graduates from 1% to 2% risk; no quantified rule for how much partial to take at resistance (half? a third? a quarter? — he lists options without choosing); the 2%-management-fee / performance-bonus discussion is business advice, not a trading rule; the "18–20% per year" figure appears alongside "20–25%" without reconciling which is the target.

---

#### Episode: 14. Defining HTF PD Arrays
- **Stated:** range = old high to old low; equilibrium = 50%; hierarchy order (mitigation → breaker → void → FVG → OB → rejection block → old high/low) on monthly, weekly and daily; breaker takes precedence over all higher arrays; rejection block = just beyond candle bodies.
- **Gaps / UNCLEAR:** the hierarchy is asserted, not evidenced (no statistics, no failure examples); no rule for when an array is "spent" / used up; the distinction between mitigation block and breaker is thin in the transcript (breakers are "basically mitigation blocks" but lower/higher in different passages — the ordering is consistent, the definitions overlap); no rule for how close price must come to an array to count as "traded to it"; no entry/stop rules in this lesson (those come in Lessons 16–18).

---

#### Episode: 15. Trade Conditions & Setup Progressions
- **Stated:** at premium/discount extremes expect equilibrium first; progression daily → weekly → monthly when an array fails; OB from consecutive down candles starts at the highest open; buy discount targeting premium arrays (mitigation → breaker → void → FVG → OB → rejection → old high), sell premium targeting discount arrays.
- **Gaps / UNCLEAR:** no stop-loss rules in this lesson (deferred to Lesson 18); no rule for how many times an OB can be retested before it is considered spent; no rule for when the progression *ends* (what if the monthly array fails too?); the 118.61/118.66 weekly OB precision is presented as proof of the model, but it is a single selected example.

---

#### Episode: 16. Stop Entry Techniques For Long Term Traders
- **Stated:** buy stop at open of closed daily down candle; sell stop at open of closed daily up candle; candle must be closed; HTF PD array must be the draw; roll the order to each new down/up candle if unfilled; re-add at the same open after partials; stop below the most recently created swing low (long) — details deferred to Lesson 18.
- **Gaps / UNCLEAR:** no stop-distance rule in this lesson (only "below the swing low"); no rule for which down candles qualify beyond HTF context + (from Lesson 17) a daily PD array — the daily-PD-array filter is only mentioned in passing in Lesson 17, not defined here; no maximum number of roll-forwards; no rule for when to stop rolling (e.g. once price reaches premium).

---

#### Episode: 17. Limit Order Entry Techniques For Long Term Traders
- **Stated:** buy limit at close of closed daily down candle; sell limit at close of closed daily up candle; candle must be closed; next candle must trade beyond the close to fill; requires HTF PD-array draw + preferably a daily PD array; best after structure has already broken in the HTF direction.
- **Gaps / UNCLEAR:** no stop-loss rule (deferred to Lesson 18); whether a fill requires only a *touch* below the close or a close below it is not specified (a limit order fills on any trade through the price, but ICT does not say this explicitly — UNCLEAR as stated); no rule for how many down candles in a row to keep placing limits on; no guidance on position size per entry when multiple fills occur.

---

#### Episode: 18. Position Trade Management
- **Stated:** workflow order; ≤1% risk; trailing stop below/above the 40-day extreme, tightening to the 20-day extreme after 50% of the expected range; re-check daily; never breakeven early; aim for the middle of the move, not the extremes.
- **Gaps / UNCLEAR — one real inconsistency:** the switch point is stated **two different ways**. In the lesson's summary text he says tighten to the 20-day lookback once price has moved **50%** of the range; in the spoken walkthrough of the long example he also says "once we get half the range" — but in the *bearish/short summary* and in one passage of the long discussion he says tighten once the move is **three quarters (¾)** of the way. Both 50% and ¾ appear in the transcript for the same rule. Flagged UNCLEAR — a future ruleset must pick one and test it; do not present either as settled.
- **Other gaps:** no quantified partial-profit rule (take some off at logical levels, amounts unspecified); no rule for exiting at the objective vs trailing through it if price keeps going; no rule for what to do if the monthly/weekly objective is never reached (when to abandon the trade).

---

### Open questions / gaps carried forward (for the ruleset builder)

- No backtestable entry trigger exists for the quarterly shift / IPDA range ideas alone — they are bias and timing frameworks; entries come from Lessons 16–17.
- The 50% vs ¾ trailing-stop switch point is inconsistent inside Lesson 18.
- The 15% OI-drop threshold has no defined measurement window.
- No rule for when a PD array is "spent" after being traded to, or how many retests it survives.
- No rule for what counts as a pool being "taken" (wick vs body close vs daily close).
- No formal "macro override" rule for seasonals, though 2008 is given as the example.
- No displacement concept in this month — entries are candle-open/close based, not displacement-based. A ruleset must not import displacement into Month 05 entries.

---

### Month 06 summary

Month 06 is the swing-trading month: a complete, gate-by-gate model for 2+ week trades with 200–500 pip objectives. Screening (trending monthly/weekly, no lethargic markets, rotation every ~3 months) → hallmarks checklist (HTF trend, clear institutional order flow, rates, COT, obvious PDAs, seasonals, intermarket) → classic approach (PD Array Matrix, premium/discount spectrums, buy/sell programs, displacement → retracement → expansion, buy/sell every 4H array, scale out at HTF opposite arrays, 3:1 minimum R:R, 50%-size failure protocol) → bull/bear sequentials with nested-array rules and breaker-avoidance conditions → risk/reward (3:1 leverage, 1.5% risk, ~6 trades/year, 10R examples) → explosive-market hallmarks (4 asset classes, intermarket, COT 12-month midpoint zero, OI ±10–15%, seasonals, volatility contraction, contrarian headlines, Williams %R 15-period) → the Million Dollar Swing Setup flowchart (seasonal gate first, then 7 more gates, entry-by-array-type table, and the most detailed trade-management rules in the study: 1/3, 1/4 + 20–30%, breakeven only after first profit, 50% add-back, 75–80% exit, trail below the last 4H low). Biggest ruleset gaps: seasonal/COT/OI have no ES/NQ application as taught; IPDA data ranges undefined; January entry techniques referenced, not taught; "buy every array" vs "cherry-pick only the obvious" is an unresolved tension.

---

### Month 07 summary

Month 07 is the short-term trading / One Shot One Kill month: it turns the Month 04 vocabulary and Month 06 swing model into a weekly procedure. Short-term = one week / a few days; the weekly range is the backbone; opposing PD arrays define the trade range (monthly premium → weekly discount target and vice versa); HTF ladder monthly → weekly → daily → 4H → 1H execution; eleven weekly range profiles (Classic Tuesday/Wednesday Low/High, Consolidation Thursday Reversal, Consolidation Midweek Rally/Decline, Wednesday Weekly Reversal, and Seek & Destroy — defined here for the first time anywhere in the mentorships: neutral/low-probability, Mon–Thu consolidation running shallow stops both ways, then one intra-week extreme run and expansion into Friday, typically around rate announcements/NFP, avoid in July/August); manipulation templates (target array must be a lesser timeframe than the entry array; targets = Fib 127/168 extensions and/or 100% symmetrical price swing overlapping a lesser-TF PD array; swing grading first grade → equilibrium → third grade → Terminus, generally no stop run at third grade; the reflection pattern); the PD-array hierarchy (premium: bearish mitigation → breaker → void → FVG → bearish OB → rejection block → old high/low, and the mirror in discount; usually only 2–4 arrays exist); low-resistance runs in consolidations and in trends (range graded from highest/lowest candle bodies into halves and quadrants, fractal; 4H is ICT's OSOK chart, Ctrl+Y weekly dividers, 1H for day-by-day refinement, nothing below 1H for OSOK; 30–50 pips/week to start, graduating to 50–75 then 75–100; "don't get pip drunk" chasing Friday; 30–50% of the weekly range done by Wednesday's London close; Power of Three in the weekly range; weekly prep ritual every Sunday); intraweek reversals (the #1 telltale is speed + magnitude on Monday/Tuesday, well above the 5-day average daily range — the whole weekly range can form in one day; the secret is overlapping models — every intraweek reversal is two disciplines at odds, and the higher-timeframe discipline always wins; price unwilling to leave premium; Market Maker Buy profile; Wednesday/Thursday reversals generally form every month; the 4H is the lowest HTF array level); and the OSOK model itself (the first end-to-end 12-step procedure: quarterly shift → HTF arrays → rates → seasonals → swing analysis → weekly profile → manipulation template → premium/discount → volatility signal → COT → opposing-array low-resistance run → Fib confluence → intermarket confirmation; ICT's hand-drawn commercial hedging program — commercials only, 12-month rollback, re-zeroed line, construction deferred to June; seasonal lines must agree; weekly Judas swing; small-portion Monday entry; "come hell or high water stick to that until it no longer makes sense," with video 29 as the invalidation). Worked cases: USD/JPY 104.35 → 118.60/118.70; GBP/USD Feb–Mar 2017 (100-pip rally off a daily bullish OB mean threshold; two yellow-shaded weeks, Mar 14–15 FVG + breaker long; the 200+ point Tue→Wed drop to the daily bullish OB mean threshold and reversal); EUR/USD last week of March 2017 (ICT's called high 109.08 vs actual 109.09, called low 106.50 vs actual 106.55 — his claims, not verified). Biggest ruleset gaps: no stop-loss rule anywhere in the OSOK procedure or for the 4H/1H entries; the hedging-program construction is deferred to June and not specified; the weekly-high Fib projection level is not stated; "well above" the 5-day ADR has no threshold; no selector for which weekly-profile template to expect; the 76% Mon–Wed figure and the EUR/USD call accuracy are ICT's claims, not verified results; seasonal/COT/rates have no ES/NQ application as taught.

---

#### Episode: M08-1. Essentials To ICT Daytrading (46:37)
- Stated: target 65–70% of the daily range; ~2 setups/day; FOMC/NFP = no trade; Sunday-open filter with PD-array override; London 1–5am, NY 7–10am, London close 10am–12pm, true day midnight–3pm NY.
- Stated: Tuesday 77% (bullish weeks, low of week) / 70% (bearish weeks, high of week) — ICT's own statistics, unverified.
- **Unclear/missing:** No displacement definition (same gap as the later mentorships). No exact stop-loss rule in this lesson (stops come in M08-7). No rule for how far above/below Sunday's open the "Judas" move should go before the filter triggers. No rule for what counts as a "big range" Monday in pips — qualitative only.

---

#### Episode: M08-2. Defining The Daily Range (10:44)
- Stated: the five time windows above, all in NY time regardless of daylight savings.
- **Unclear/missing:** No entry rules in this lesson (definitions only). The example chart's instrument is not named in the captions.

---

#### Episode: M08-3. Central Bank Dealers Range (16:30)
- Stated: CBDR 2–8pm NY; <40 pips usable, 20–30 ideal; SD = CBDR range; sell-day high ≤3 SDs above (ideal ≤2), buy-day low ≤3 SDs below (ideal ≤2); 4 SDs = high-impact news or NY reversal.
- **Unclear/missing:** No rule for which SD (1, 2, or 3) to expect on a given day — decided by bias + PD arrays. No stop-loss rule here. Bodies vs wicks is a preference, not a rule ("no real tenable end-all answer").

---

#### Episode: M08-4. Projecting Daily Highs & Lows (30:02)
- Stated: CBDR must be <40 pips (ideally 20–30) or skip the day; count the SDs used for the London extreme; project that total range to the other side; PD arrays override projections; 2pm NY usually caps the high/low.
- **Unclear/missing:** No rule for choosing between 1, 2, or 3 SDs in advance — it's read after the London move. No stop rule. The "Sunday + Monday candle blended" measurement (used to project a level in one example) is shown once without a general rule.

---

#### Episode: M08-5. Intraday Profiles (21:56)
- Stated: the four profiles with exact filters (CBDR <40, Asian 20–30, midnight move vs 2am move, 1–2 SDs, 15m PD array entry, high/low 2–4am).
- **Unclear/missing:** No stop-loss or target rules in this lesson (they come in M08-7). No rule for how far the delayed 2am retracement should go. No definition of "small little move down after midnight" tolerance for the Normal profile (how much counter-move invalidates it?).

---

#### Episode: M08-6. When To Avoid The London Session (34:33)
- Stated: the ten avoid-conditions above; the ideal-conditions (clear PD-array respect, ADR not recently exceeded); "if in doubt, sleep in and trade New York."
- **Unclear/missing:** "Multiple" news drivers is not quantified beyond "two events" in examples. No threshold for what counts as "extreme whipsaw" after FOMC. No rule for how many days after a >2× ADR day to stay out (he says "typically" the next day — one day only, implied).

---

#### Episode: M08-7. High Probability Daytrade Setups (30:55)
- Stated: full long/short checklists, stop distances, scaling ladder, ideal days Mon–Wed, 2–4am entry window, 15m/5m execution.
- **Unclear/missing:** "Seasonal periods" and "quarter expected bullish/bearish" are referenced but the specific seasonals are in earlier months' content, not defined here. Position sizing is not given (risk % per trade not stated here). "If very bullish/bearish" (the 1-SD aggressive entry) has no objective trigger — discretionary. The 20–30 pip first scale and 60–80% at ADR assume a ~100-pip ADR forex pair; no guidance for other ADR sizes.

---

#### Episode: M08-8. Integrating Daytrades With HTF Trade Entries (23:42)
- Stated: entry at 0 GMT ±10–20 pips; stop = 5-day ADR; target = HTF PD array; split position half/half; requires the prior day to have respected a daily discount (long) or premium (short) array; best Mon/Tue/Wed with bullish/bearish quarterly/seasonal context.
- **Unclear/missing:** No rule for when to move the stop or take partial profits on this HTF version (it's "let it rip"). No maximum ADR size (a 90–100 pip stop is accepted as normal here). No guidance for ES/NQ equivalents of "0 GMT" (the futures overnight open / 5pm CT open would be the analogue — UNCLEAR, not stated by ICT).

---

---

#### Episode: M09-1. The Sentiment Effect (12:48)
- Stated: the buy/sell condition lists; 50–60 pips ideal range to target; sharp reaction required at the 15m array; Williams %R 10-period on 15m for sentiment only.
- **Unclear/missing:** No numeric threshold for Williams %R (no level given for "most bearish/bullish"). No stop-loss or target rules in this lesson. "Sufficient range" is a preference (50–60), not a hard filter.

---

#### Episode: M09-2. Filling The Numbers (28:58)
- Stated: four levels per system; take 75–80% off after four fill; leave a runner; pivot definitions (M-levels are midpoints); CBDR low/high = level 1; Asian range high/low = level 1; float = 3pm–midnight NY range, halved, half-range = 1 SD; must enter short above float equilibrium / long below it.
- **Unclear/missing:** No rule for choosing which system to trust on a given day (explicitly unknowable in advance — ICT says so). No stop-loss rules. The pivot indicator is referenced as a download from the mentorship forum (not available here — the indicator itself is not in these notes). "Four levels" is a rule of thumb, not a hard cap.

---

#### Episode: M09-3. 20 Pips Per Day (18:55)
- Stated: Method 1 (Asian, Yen/Aussie/Kiwi, up to midnight NY, 5m, probe ±5 pips beyond short-term high/low, 20 target / 20 stop); Method 2 (NY up to 10am, London must have posted the daily high/low, 5-day ADR pending, probe a 5m short-term high/low, 20/20).
- **Unclear/missing:** No rule for which short-term high/low qualifies (how many candles back? how "short-term"?). No position sizing. No rule for when to skip Method 2 if London's extreme is weak. The 20-pip figure is not adapted to other instruments.

---

#### Episode: M09-4. Trading In Consolidations (21:14)
- Stated: trade only in the direction of daily/4h order flow; fade breakouts against HTF bias; first target = equilibrium of the consolidation.
- **Unclear/missing:** No stop-loss rule, no entry trigger precision (how far beyond the old high/low before fading? how long to wait?). No rule for how long a consolidation must be to count. No chart examples with real instruments in this lesson.

---

#### Episode: M09-5. Trading Market Reversals (37:02)
- Stated: the eight reversal types; the "NY only reverses at a HTF array" rule; London-close scalp conditions (ADR exceeded 1.25–1.33×, 10am–noon, ~20% retracement); refer to the last 3 days' highs/lows; equal-highs raid 10–20 pips above.
- **Unclear/missing:** No stop-loss or entry-trigger rules (how far beyond the high/low before entering? what confirms the reversal — a close back inside? a displacement candle?). No target rules beyond "30/60/80 pips" as typical bounce sizes. The eight are listed but the lesson's own count is loose — the captions present previous-day, intra-week, intermediate-term, NY, and London close as the five groups with long/short variants making eight.

---

#### Episode: M09-6. Bread & Butter Buy Setups (32:06)
- Stated: the two engine models; scalp parameters (≤1–2h, 15–30 pips, 5m, ~1/session, 1:1, 0.5–1% risk); kill-zone-only scalping; London 40–60% of range before 5am; NY 8:20 CME Judas; ADR-high-before-10am → take 80% off; London close 10:30am–1pm, 10-pip risk above the high, 20–30% range target, max ~20 pips; Asia 15–20 pips, full exit.
- **Unclear/missing:** No stop-loss rule for the London/NY scalp entries themselves (only the London-close 10-pip rule is given). No rule for which discount array to use when several overlap. The "40–60% of daily range in London" is an observation, not a trigger.

---

#### Episode: M09-7. Bread & Butter Sell Setups (27:54)
- Stated: offset distribution / redistribution definitions; ADR doubling when ADR ≤60 pips + impulse/capitulation conditions; exit bulk 15 pips before ADR; ADR filled before NY + later news = ADR exceeded; London close 10:30am–1pm, 10-pip risk, 20–30% range target.
- **Unclear/missing:** The 60-pip threshold and 15-pip buffer are forex-specific (EUR/USD-scale); no conversion guidance for other instruments. No stop rule for the London/NY scalp entries. "Capitulation" is described qualitatively, not defined.

---

#### Episode: M09-8. ICT Day Trade Routine (58:08)
- Stated: the routine order; 20/40/60-day lookbacks (skip Sundays); quarterly shift every ~3 months; Monday often skipped; Tuesday–Thursday is the meat of the weekly range; 33-pip Judas framework on ~100-pip ADR; ADR <60 → big-range day likely; ADR met early → leave a runner.
- **Unclear/missing:** No specific entry trigger at the 15m level beyond "SDs + PD array + opening price" confluence. No stop rule in this lesson. The weekly-profile forecast method is explicitly non-systematic ("I have never been able to create a systematic approach for forecasting weekly profiles" — he estimates ~60% likelihood after Monday, ~70% after Tuesday).

---

---

#### Episode: 1. Commitment Of Traders (COT)
- **Stated:** futures only; commercials only; 6- and 12-month highest-high/lowest-low range; extremes (1/2/4-year) = reversal signal; blend program + hedging + order flow + PD arrays.
- **GAPS / UNCLEAR:** No numeric threshold for what counts as a "nodule" (how big a bump qualifies?); no rule for how far back the 6/12-month window rolls (calendar vs rolling?); no stop-loss, entry trigger, or sizing for a COT-based trade; the "quarterly shift every ~3 months" is asserted, not defined with dates; the 1.00 JPY level explanation promised at the end is not actually delivered in the transcript.

---

#### Episode: 2. Relative Strength Analysis — Accumulation & Distribution
- **Stated:** compare each commodity to the Dollar Index; leader = fails to make lower low (long) / fails to make higher high (short); confirm with broken short-term highs/lows, shallow retracements, larger up-close (or down-close) candles, order-block support.
- **GAPS / UNCLEAR:** No rule for how much of a failure swing counts (how many points / what timeframe — charts shown are daily/weekly but timeframe is never stated as a rule); no entry trigger, stop, or target; no rule for when a "sympathetic" move is good enough to trade; the per-contract dollar figures ICT quotes are inconsistent in scale and unverified — do not use them as expectancy figures.

---

#### Episode: 3. Commodity Seasonals Tendencies — My Personal Favorites
- **Stated:** both 15-yr and 40-yr lines must agree; trade the nearby contract; if seasonal fails, read it as opposite information; blend with COT hedging programs and discount arrays.
- **GAPS / UNCLEAR:** No entry/stop/target rules at all — this is a bias tool only; no definition of how close is "close enough" for a seasonal high/low to count as hit; no rule for position sizing or how many contracts; the 5-year weekly charts are shown unmarked — ICT deliberately does no markups so the student must judge validity themselves.

---

#### Episode: 4. Premium Vs. Carrying Charge Market
- **Stated:** check delivery months every 2–3 weeks; premium = nearby > next month out (and ideally further months cheaper still); spread above zero = premium, larger spread = stronger; bullish spread divergence at a discount array/order block = buy; bearish spread divergence at highs = reduce/trail.
- **GAPS / UNCLEAR:** No threshold for how big a premium must be to count as "strong" (6.50 in cotton is given as an example, not a rule); no stop-loss or invalidation for the divergence setup; no rule for how many months out to check; no target rule beyond "parabolic".

---

#### Episode: 5. Open Interest Secrets & Smart Money Footprints
- **Stated:** the four trend rules + two consolidation rules above; must be at HTF support/resistance or discount/premium array; compare actual OI to multi-year seasonal average; use barchart.com for total OI/volume, pricecharts.com/CRB Trader for the seasonal average.
- **GAPS / UNCLEAR:** No numeric threshold for how far above/below the seasonal average matters; no entry trigger or stop rule; no timeframe rule for which OI chart to use (daily shown, but not specified as a rule); the "couple times a year" frequency means this is a filter, not a system.

---

#### Episode: 6. Bond Trading — Basics & Opening Range Concept
- **Stated:** ZB specs; true day 8am–3pm; opening range 8–9am; prefer signals 8:20am+; 5–8 tick targets, 16 ticks good, 32 ticks large; avoid FOMC/NFP.
- **GAPS / UNCLEAR:** No stop-loss rule; no rule for how to define the range exactly (bodies vs wicks — he says "bodies but also incorporate wicks", which is ambiguous); no rule for when a stop-run reversal is confirmed vs just a deeper range break; no position-sizing.

---

#### Episode: 7. Bond Trading — Split Session Rules
- **Stated:** session times; AM volume advantage; runner/measured-move idea; skip PM if AM fulfilled the range.
- **GAPS / UNCLEAR:** No numeric definition of "large degree of the average daily range" (what % of ADR = done?); no stop/target rules for the turtle-soup or order-block entries shown; "equal distant measured moves" asserted but no measurement rule given (measured from what to what?).

---

#### Episode: 8. Bond Trading — Consolidation Days
- **Stated:** small opening range = ≤12 ticks; scalp 5–10 ticks; trade before 11:00am/noon; PM only if AM hasn't run stops; avoid auction-day AM and 2:00pm rate-driver PM; limits larger than targets.
- **GAPS / UNCLEAR:** No rule for how to tell in advance that a day WILL be a consolidation day vs just looking quiet (the causes listed are probabilistic, not a checklist with a threshold); no stop-loss rule for the scalps; no definition of "small range" on the daily chart (vs the 12-tick opening-range rule, which is defined).

---

#### Episode: 9. Bond Trading — Trending Days
- **Stated:** the four-part recipe; 8:00–8:30am trigger window; trade AM only on FOMC days; bond up = dollar down / foreign currencies up (and reverse).
- **GAPS / UNCLEAR:** No rule for how much divergence between maturities counts (how many ticks?); no entry/stop/target for the bond trade itself (this lesson is mostly about using bonds as a filter for FX trades); no rule for which maturity leads; the "small ranges" contraction has no numeric definition (how many days? how small?).

---

#### Episode: 10. Index Futures — Basics & Opening Range Concept
- **Stated:** ES specs; true day 9:30–4:00; opening range 9:30–10:30; highest volume 9:30–10:00; wide range → expect violation later in the day.
- **GAPS / UNCLEAR:** No definition of what counts as "extended/wide" vs normal range (no tick/point threshold); no stop-loss, entry trigger, or target rules — this is a levels lesson, not a setup; no rule for which reference point inside the range to prefer when several exist.

---

#### Episode: 11. Index Futures — AM Trend
- **Stated:** AM session 9:30–12:00; true-day high/low tends 9:30–10:30; SMT window 5:00–9:30am; one index fails to confirm = signal; two entry styles (buy on stop / turtle soup); don't force unclear SMT.
- **GAPS / UNCLEAR:** No stop-loss placement rule for either entry style (where does the stop go on a buy-on-stop? how far below the low on a turtle soup?); no target rule (hold to 10:30–11:00am? to noon? — "anticipated continuing up to noon" is vague); no rule for which index to trade when the divergence is in a different index than the one traded; bearish side has no worked example; no definition of how large a "failure" must be (1 tick? a swing?).

---

#### Episode: 12. Index Futures — PM Trend
- **Stated:** PM 1:00–4:00pm; move usually starts ~2:00pm; last hour makes the opposite end of the range; SMT window noon–3:00pm.
- **GAPS / UNCLEAR:** No entry/stop/target rules specific to the PM session (entries are the same order-block/FVG/turtle-soup tools); no rule for distinguishing a PM continuation from a PM reversal in advance; "400 points" afternoon move figure is stated without a timeframe/contract context — treat as his claim.

---

#### Episode: 13. Index Futures — Projected Range & Objectives
- **Stated:** the eight profiles and their conditions; lunch = consolidation with shallow retracements (except trending days); PM runs lunch-hour extremes or intraday extremes depending on the HTF-array filter; use #1/#2 only mid-swing before HTF opposing arrays are reached.
- **GAPS / UNCLEAR:** No rule for deciding IN ADVANCE which of the eight profiles applies (it's a classification, not a prediction rule — ICT presents it as "how I forecast", but the forecast step itself is judgement: HTF bias + whether HTF arrays are near); no stop-loss, entry trigger, or position-sizing for any profile; no numeric definition of "shallow" retracement; no rule for what counts as "mid-swing" vs "approaching a HTF array" (how near is near?).

---

#### Episode: 14. Index Futures — Index Trade Setups
- **Stated:** SMT windows; hold times (10:30–11:00am AM, 3:00–4:00pm PM, ~2:00pm for consolidation profiles); 15/60-min PD arrays as objectives; nested HTF filter for which extreme the PM session runs.
- **GAPS / UNCLEAR:** Still no stop-loss rule anywhere (where is the stop on an AM long? on a PM short?); no entry trigger precision (is entry at the order block touch, on a close, on a stop-run?); no position sizing; "hold for time of day" conflicts with taking profits at the 15/60-min array if it is reached early — ICT allows a two-stage move but doesn't say when to take partials vs hold; the June 23 example is described from charts ICT is pointing at, so exact levels aren't recoverable from the transcript alone.

---

#### Episode: 15. Stock Trading — Seasonals & Monthly Swings
- **Stated:** month-by-month bias table; trade stocks mainly Feb–May and Oct–Dec; reduce size/activity May–Oct; use index SMT to confirm accumulation/distribution.
- **GAPS / UNCLEAR:** No entry/stop/target rules (this is a bias lesson; entries come in lessons 16–18); no rule for how to weight the seasonal when the market disagrees (ICT says aberrations happen, but gives no decision rule); the "leadership losing highs" observation is asserted without a defined measure.

---

#### Episode: 16. Stock Trading — Building Buy Watchlists
- **Stated:** two filters; 2–4 stocks; Feb–May and Oct–Jan windows; avoid Verizon/GE/Coca-Cola (+ Microsoft/Intel per ICT's view); prefer clean old highs for low-resistance runs; use call options for the trade (detail in lesson 18).
- **GAPS / UNCLEAR:** No numeric rule for "too extended" (how far above structure = eliminated?); no entry trigger, stop, or target for the stock/option trade; no rule for how to compare "affordable" call options; the January Dow lower low is a single reference point — no rule for which index low to compare against if the Dow makes several lower lows.

---

#### Episode: 17. Stock Trading — Building Sell Watchlists
- **Stated:** two filters; May–Jul (and Jan) short windows; 2–4 stocks; prefer stocks with a rally to sell into; "if it's not obvious, no divergence".
- **GAPS / UNCLEAR:** No entry/stop/target rules; no rule for how high the rally-to-sell must go (which premium array?); the 2015 examples are all shown in hindsight with no losing examples discussed.

---

#### Episode: 18. Stock Trading — Using Options [NOTE: actual content is valuation / CANSLIM stock selection]
- **Stated:** CANSLIM thresholds (C ≥25% accelerating; A ≥25% × 3 yrs, ROE ≥17%; N = something new, 75% IPO'd within 8 yrs; S = price >$20, low float; L = leader; I = ≥10 funds, 2–3 quarters rising sponsorship; M = confirmed uptrend only); calendar buy/sell windows; use IBD.
- **GAPS / UNCLEAR:** No options content despite the title — no strike/expiry selection, no Greeks, no position sizing for options; no money-management rules (explicitly deferred to the fall session); no per-stock targets (deferred); the 75% / 80% / "3 out of 4" statistics are O'Neill/IBD's claims as relayed by ICT, not verified here; "confirmed uptrend" is not defined as a rule in this video (ICT points to his other timing tools).

---

#### Episode: 19. Importance Of Multi-Asset Analysis
- **Stated:** risk-on/risk-off mapping; 2-of-4 is not symmetry, 3-of-4 starting to align is interesting; no-trade rule when intermarket picture is unclear and objectives are met.
- **GAPS / UNCLEAR:** No defined checklist for "behaving as it should" per asset class (no thresholds — it's judgement); no rule for how often to check (ICT says "periodically"); no weighting (is bonds > stocks?); the "3 of 4" idea is a heuristic, not a tested rule.

---

### Cross-video synthesis (Month 10 as a whole)

**The month's arc:** Commodities (COT → relative strength → seasonals → premium/spread → open interest) → Bonds (opening range → split sessions → consolidation → trending) → Index futures (opening range → AM trend → PM trend → projected ranges → setups) → Stocks (seasonals → buy lists → sell lists → CANSLIM valuation) → Multi-asset synthesis.

**Concepts that appear here in early form (note the differences from later mentorships):**
- **Order block:** already defined as a series of same-direction candles (last down-close candle(s) before the move up / last up-close candle(s) before the move down) — consistent with the 2022 definition, but here it is used with "last two down-close candles" phrasing and without the later "series" formalisation. No displacement requirement is stated in this month.
- **SMT:** used in THREE forms here — (a) commodity vs Dollar Index (video 2), (b) index vs index across ES/NQ/Dow (videos 11, 12, 14, 15), (c) stock vs index (videos 16, 17). The later mentorships narrow SMT mainly to ES vs NQ; the multi-form usage here is the original, broader version.
- **Turtle soup:** used freely (run below/above an old low/high, then reverse) — same meaning as later, but no entry/stop formalisation in this month.
- **OTE:** NOT taught in this month. (The 62–79% / 62–70% OTE levels from later mentorships do not appear here; ICT instead uses "equilibrium" of a range and FVG/order-block entries.)
- **FVG / liquidity void:** used throughout ("fill in a fair value gap", "close the liquidity void") with the same meaning as later, but no 3-candle formation rule is stated in this month.
- **Killzones / macros:** NOT defined in this month. Time windows are described functionally (8:00–9:00am bond open, 9:30–10:30am index open, 5:00–9:30am SMT window, lunch noon–1:00pm, 2:00pm PM start, 3:00pm bond close) without the killzone names. The 5:00–9:30am window is once called "like a killzone".
- **Judas swing:** used in the bond lessons (the early counter-trend move before the real direction) — same meaning as later.
- **Displacement:** mentioned once (video 9, "the displacement that's caused by smart money") but never defined in this month.
- **Premium/discount:** used both as PD arrays (price location) AND as futures-curve premium (video 4) — ICT explicitly warns not to confuse them.

**Most ruleset-ready material for Shaun's ES/NQ model:**
1. **Videos 11–14 (index AM/PM trend, projected ranges, setups)** — session timing, SMT windows (5:00–9:30am; noon–3:00pm), the eight projected ranges, 15/60-min PD arrays as objectives, the nested HTF-array filter, and "hold for time of day" (10:30–11:00am AM; 3:00–4:00pm PM). Biggest gaps: no stop-loss rules, no precise entry triggers, no sizing.
2. **Video 10 (index opening range 9:30–10:30am)** — range high/low as liquidity levels, wide-range → expect violation.
3. **Video 6–9 (bonds)** — the intermarket trigger (5/10/30-yr divergence at 8:00–8:30am) and the consolidation→expansion regime read, adaptable as a filter.
4. **Video 2 (relative strength / SMT vs dollar)** — the leader-vs-sympathetic distinction.

**Recurring gaps across the whole month (for any future ruleset):** no stop-loss rules anywhere; no position sizing; no precise entry triggers (entries are described as "trade into the order block / FVG" without a confirmation rule); no numeric thresholds for divergences, ranges, or extremes; performance figures (per-contract dollars, win claims) are ICT's claims, unverified, and in a few cases internally inconsistent in scale — do not use them as expectancy inputs.

**ICT claims recorded as his claims (not verified):** feeder cattle move "over $199,000 per contract"; live cattle "$122,000 per contract"; cotton "over $88,000 per contract"; silver to "27s maybe even 28" within ~18 months; bonds the "least manipulated" market; fall 2017 "salad days" forecast; lean hogs 2014 "Millionaire Maker"; CANSLIM statistics (75% of winners IPO'd within 8 years; institutions = 80% of stock volume; 3 of 4 stocks follow the market).

**Homework ICT assigns in this month (for the record):**
- Video 5: study OI vs seasonal average on pricecharts.com/CRB Trader; contrast study of bond-expansion-down days.
- Video 9: pull individual days on barchart.com; compare 5/10/30-yr lows at 8:00–8:30am NY vs FX moves.
- Video 11: study many days of ES/NQ/Dow intraday action on barchart.com for AM-trend consistency.
- Video 17: run the buy/sell watchlist process on the Nasdaq 100.
- Video 19: re-study the month, draw parallels between asset classes, ahead of the August top-down templates.

---

#### Episode: M11-1. Commodity Mega-Trades (40:14)
- Stated: the universe list; premium/backwardation check; dollar inverse rule of thumb; relative-strength leader selection (fail to make lower low = accumulate; fail to make higher high = distribute); one leader per sector; allocate heaviest to the strongest leaders; options for defined-risk practice.
- **Unclear/missing:** No entry trigger, stop, or target rules — ICT says the process is refined in the August PDFs. No threshold for what counts as "premium" in the delivery curve. No rule for how much open-interest decline qualifies. The 2016 homework review is not in this video.

---

#### Episode: M11-2. Forex & Currency Mega-Trades (22:34)
- Stated: quarterly shift + seasonal + DXY confirmation required; seven majors only; relative-strength via futures highs/lows or overlay; strongest-vs-weakest cross construction.
- **Unclear/missing:** No entry/stop/target rules (deferred to August PDFs). No threshold for "strong" vs "weak" beyond the qualitative highs/lows description. No rule for when a cross trade is exited.

---

#### Episode: M11-3. Stock Mega-Trades (53:30)
- Stated: 6–9+ month duration; earnings = quarterly shift; fall (Sep–Oct) seasonal low; IBD composite ≥98; price preferably $25–80 (min ~$20–25); index SMT divergence (NASDAQ higher low vs Dow/S&P lower low) as the entry timing; stock must ALSO make a higher low; reject lower-low stocks, gapped-away stocks, extended stocks.
- **Unclear/missing:** No entry trigger beyond the divergence + consolidation (no stop rule, no position sizing, no exit rule — options/Greeks deferred to August). No rule for how long after the divergence the stock remains buyable.

---

#### Episode: M11-4. Bond Mega-Trades (43:58)
- Stated: May–June seasonal low focus; 5y/10y/30y SMT divergence as confirmation; HTF discount array entry; hold into Sep–Oct; ~$10k/contract qualifies as a mega-trade; don't over-trade bonds.
- **Unclear/missing:** No entry trigger or stop rule (deferred to August PDFs). No rule for distinguishing a "late" seasonal low (July) from a failed one in advance. 2012/2013 show the setup can fail even with divergence present — ICT gives no filter for dud years.

---

---

#### Episode: M12-1. Long Term Top Down Analysis — Monthly (54:11)
- Stated: the 9-step monthly process; 9–18 month trend window; rounding rule (premium down, discount up to nearest 5/10/0); quarterly shift every ~3–4 months; forecast ~3 months.
- **Unclear/missing:** No entry/stop rules at this timeframe (that's the lower timeframes' job). The interest-rate source (investing.com) is given but no threshold for what differential is "enough." The inflation/deflation check is referenced to January content, not defined here.

---

#### Episode: M12-2. Intermediate Term Top Down Analysis — Weekly to Daily (48:47)
- Stated: the 9-step weekly process; COT 12-month (or 6-month) range halved, commercials only; sentiment three legs; Williams %R weekly 20/14/10, choose the best-fitting; market-profile tree; weekly PD arrays + rounding rule.
- **Unclear/missing:** No numeric threshold for "extremely large" COT net holding. No rule for which Williams %R period to use other than "whichever fit best historically" (curve-fitting risk — noted, not resolved by ICT). No entry/stop rules at this level.

---

#### Episode: M12-3. Short Term Top Down Analysis — Daily to 4H (32:34)
- Stated: COT 12-month halved; OI ±15% at HTF arrays; daily order-flow rules (down-close support / up-close break = bullish); weekly profile shapes (bullish: Tue low → Thu NY high; bearish: Tue high → Thu NY low); Sunday + Monday-midnight opens as weekly references; daily breaker-to-breaker trading zone; PD arrays + rounding.
- **Unclear/missing:** No chart examples in this lesson. No stop/entry rules. The weekly-profile forecast is admittedly non-systematic (60%/70% likelihood estimates are ICT's own, unverified). No rule for which breaker counts when several exist on the daily.

---

#### Episode: M12-4. Intraday Top Down Analysis — 4H to 5m (1:05:33)
- Stated: the full intraday process list; CBDR ±1–3 SDs + 15–60m array overlap; Asian range entry preferences + retest rule; float = (CBDR+Asian range)/2 as 1 SD; ADR + Fib 127%/162% extensions overlapping 15m/60m arrays; the three bullish + three bearish patterns with exact stage descriptions; OTE 62/70.5/79 with FVG + short-term low + OB confluence; breaker re-entry/pyramid rule; 10–11am NY position collapse; exit ~10 pips before projected extremes.
- **Unclear/missing:** No stop-loss distances for patterns #1–3 (the gold example gives a specific stop — below the next discount array, 4 points below entry — but no general rule). No position-sizing rule. No rule for how many SDs of float to expect. The patterns assume you already know the HTF bias — the lesson gives no standalone entry signal without it. The "can't automate" claim is ICT's opinion, not a tested fact.

---

---

### Cross-lesson synthesis (Months 08, 09, 11, 12, for the ruleset builder)

**The full ICT 2017 system in one paragraph:** Monthly bias (seasonals + quarterly shift + rates + profile + inter-market + structure/SMT + PD arrays → calibrated levels) → weekly bias (relative strength + COT commercials + sentiment + profile + inter-market + structure/order flow + PD arrays → levels) → daily bias (COT + open interest ±15% at HTF arrays + daily order flow + weekly-profile forecast via the calendar + SMT + daily breakers + PD arrays → levels) → intraday (day of week + true day + kill zones + CBDR/Asian/float SDs + ADR + Fib extensions → entries on the only two patterns: OTE fair-value longs/shorts and turtle-soup stop raids, with the breaker as re-entry/pyramid).

**Numbers that recur and can be turned into testable rules:**
- Kill zones (NY): London 1–5am (core 2–4am), NY 7–10am, London close 10am–12pm, true day midnight–3pm, Asian 8pm–midnight, CBDR 2–8pm, CME open 8:20am, London lunch 5–7am.
- CBDR <40 pips usable, 20–30 ideal; SD = CBDR range; extremes usually 1–2 SDs, max 3, 4 = news/NY reversal.
- Asian range 20–30 pips ideal (≤20 for high-probability setups in M08-7).
- ADR: 5-day; target 65–70% of daily range; scale 60–80% off at ADR; exit bulk 15 pips before ADR; ADR ≤60 pips → doubling possible; ADR unfilled at NY open → expansion still coming; ADR filled before NY + later news → ADR exceeded.
- Tuesday: ~77% low-of-week on bullish weeks, ~70% high-of-week on bearish weeks (ICT's stats, unverified).
- Avoid London: prior day >2× 5-day ADR; 3 consecutive closes; FOMC whipsaw; NFP Friday; pre-holiday; multiple high/medium news; CBDR >50; Asian >40; trending from 8pm.
- Stops (forex, M08-7): 30 pips (CBDR overlap / stop raids), 40 pips (Asian-range runs), 10 pips beyond the day's extreme (first OB retracement), else 50% of 5-day ADR from the Asian extreme. Don't move to breakeven before 40–50% of the daily range.
- Scaling: first scale 20–30 pips, then every 2 SDs, previous day high/low ±5–15 pips, 50% of 60m range, 60–80% at ADR, prior week/month extremes, 5am, pre-7am, 10–11am.
- OTE: 62% / 70.5% / 79% retracement + FVG + short-term low/high (stop raid) + OB = four confluences.
- Filling the numbers: four levels per system (pivots / CBDR SDs / Asian SDs / float half-ranges); 75–80% off after four fill.
- London close scalp: ADR exceeded 1.25–1.33×, 10:30am–1pm, 5m failure swing + OB, 10-pip risk, 20–30% of daily range target, max ~20 pips.
- NY reversal only at a HTF (4h) discount/premium array; otherwise NY = continuation of London.
- Mega-trades: quarterly shift (~3 months) + seasonal + DXY confirmation + relative strength (fail to make lower low / higher high) + SMT + COT commercials (12-month range halved) + sentiment fade; one leader per sector; strongest-vs-weakest cross for FX; IBD composite ≥98 + index SMT for stocks; May–June low + 5y/10y/30y SMT for bonds; ~$10k/contract bar for bonds.

**Honest gaps across the whole slice (for any future ruleset):**
- No displacement definition anywhere in these 24 videos (same gap as the 2022/2023 mentorships).
- No universal stop-loss rule for the two core patterns (only the forex-specific distances in M08-7 and the gold example's array-based stop).
- No position-sizing formula (0.5–1% risk is given only for scalps).
- No rule for choosing in advance which "filling the numbers" system the day will use, which CBDR SD (1/2/3) the extreme will reach, or which weekly profile will unfold (ICT admits the last one is non-systematic).
- All pip figures are forex-calibrated (mostly EUR/USD–scale, ~100-pip ADR); nothing in these lessons converts them to ES/NQ points.
- ICT's statistical claims (Tuesday 77%/70%, "98% accurate" daily calls, mega-trade dollar figures, "can't automate") are his claims, not verified results.
- The Williams %R period choice (20/14/10) is "whichever fit best historically" — a curve-fitting risk ICT does not address.
- Two different meanings of "float" appear (3pm–midnight range halved, vs pending orders above/below price) — the M12-4 definition is the precise one.

---