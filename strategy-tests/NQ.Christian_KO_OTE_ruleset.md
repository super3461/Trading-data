# NQ.Christian — KO + OTE Model — Backtest Ruleset

**For Claude. Built Nov. 24, 2026 from one TikTok video + the creator's bio link page. Shaun hands this file to Claude himself.**

## Creator

- **NQ.Christian** — TikTok @nq.christian — https://www.tiktok.com/@nq.christian
- 10.5K followers, 62 following, 859.9K total likes (checked Nov. 24, 2026).
- Bio, verbatim: "22 / Futures Trader / Creator of KO + OTE model / ✅ Use code: "CK" on all prop firms / ⬇️ Learn how I trade NQ / 🔗 nq1.net"
- Site: nq1.net — "NQ1 | Precision Entry Model". Sells a members-only Discord with live signals + the NQ1 OTE indicator: FREE $0 preview (sample breakdowns), MONTHLY $99.99/mo, LIFETIME $499.99 one-time. Prop-firm affiliate code "CK": Lucid Trading (50% OFF), Alpha Futures (25% OFF), Tradeify (40% OFF), FundedNext (40% OFF). Nothing was bought, joined, or signed up for.

## Read this before you backtest it

This ruleset is built from **ONE 1-minute-46-second video** and the creator's landing page. It is far thinner than the other rulesets in this folder, and the gaps below are bigger than the rules. Do not fill them silently — every gap is a tester choice, and the choices change the result.

- **No win rate, no losing trades, no account statement.** The only numbers shown are a TradingView position tool on one trade he calls "the A plus picture perfect example of it that happened today." A 10.62 RR on one cherry-picked, in-hindsight trade implies a very low win rate and says nothing about the many trades that would hit the 15-point stop.
- **No position sizing rule.** No risk % per trade, no contracts-per-account rule, no $ risk. The position tool shows "Qty: 8.333" with no explanation.
- **No rule for choosing between the two entries.** He presents a limit-order entry and a confirmation entry as if they are interchangeable ("you didn't really lose anything by waiting for the extra confirmation") — no condition is given for when to use which.
- **No session window beyond "New York session."** No start/stop clock time, no rule for which days to trade, no news/FOMC rule, no daily loss limit, no max trades per day.
- **"Opposing point of liquidity" is never defined as a selection rule.** No rule for which liquidity pool is the target when several are nearby, and no rule for what to do if price stalls before reaching it.
- **The 10 AM line itself is disputed in his own comments.** A commenter ("Grandma Birdie", Oct. 27) asked: "Why am I not seeing any prior day 10am line that you're using for the trade?" He replied only with a shushing-face emoji sticker. Another commenter (Abe, Oct. 26) wrote ".95 ote never seen anyone use this."
- **His headline claims are unverified.** "Most trading mentors are going to charge between $5 and $10,000 for the information I'm going to teach you in this video for completely free" / "people charge tens of thousands of dollars for this exact strategy" — no mentor is named. nq1.net claims "over 6 figures in payouts", "500+ Members Joined", "5.0 Rating", and shows trade screenshots (+$13,125.00, +$1,006.00, +$4,740.00) plus 32 student payout-proof images — all self-published on his own site, not independently verified. The site's own footer disclaimer: "Trading futures involves substantial risk of loss and is not suitable for all investors. Past performance is not indicative of future results. NQ1 provides education, tools, and market analysis for informational purposes only — trade signals posted in the Discord are educational examples of the model, not personalized advice."
- **This is an ICT-style model in different words.** Prior-day open line, OTE Fibonacci, order blocks, liquidity targets — the same concepts as ICT/SMC, renamed "KO + OTE". Nothing in the video is a new market mechanism.

## Concepts (his words, as heard)

- **Key open (KO) line:** the previous New York session's 10 AM open price, drawn as a horizontal line. "Go back to the previous New York session, you're going to mark out your 10 AM key open line." He says he has an indicator that marks it out, or you can mark it manually.
- **OTE (optimal trade entry):** a Fibonacci range drawn low-to-high after price broke a previous high. Levels shown on screen: 0.5 (29,252.00), 0.705 (29,218.00), 0.786 (29,204.75), 0.88 (29,189.00), 0.95 and 1 (29,169.25).
- **Rejection order block CE:** a rejection order block whose consequent encroachment (CE) aligns with the 0.95 OTE level, plus a tap of the 10 AM line. That alignment is the confirmation version of the entry.
- **Opposing point of liquidity:** the target — a liquidity pool on the opposite side of the entry. Which pool is never specified as a rule.

## The rules

### Setup

1. **Instrument: NQ (Nasdaq-100 futures).** STATED. All examples are NQ on TradingView.
2. **Chart: 1-minute.** STATED. "On the 1-minute chart, in NQ."
3. **Session: New York session.** STATED. No clock window given — MISSING (start/stop time, which days, news days).
4. **Mark the previous day's 10 AM key open line.** STATED. Prior New York session's 10 AM open price. Mark it manually or with his indicator. Whether the line is the 10:00 AM candle open, the 10 AM hourly open, or something else is never pinned down — MISSING (exact definition).
5. **Wait for price to come back to the 10 AM line.** STATED (implied by both entries). No rule for how many times the line can be tapped, or when it stops being valid — MISSING.

### Entry Model A — limit at the line (STATED)

6. Set a limit order right at the 10 AM line. STATED.
7. Stop loss: 15, 20, or 25 points. STATED as options — "I used [a] 15 point stop" in the example. No rule for which of the three to use when — MISSING.
8. Target: "an opposing point of liquidity." STATED. Which liquidity pool, and what to do if several qualify — MISSING.
9. No confirmation required before the limit fills. STATED (by contrast with Model B).

### Entry Model B — confirmation: rejection order block CE + 0.95 OTE + 10 AM tap (STATED)

10. After price breaks a previous high, draw the OTE Fibonacci range low-to-high. STATED.
11. Wait for a rejection order block whose CE aligns with the 0.95 OTE level, plus a tap of the 10 AM line. STATED.
12. Enter on that alignment. STATED. Exact trigger (touch of the CE, close through it, wick) is never pinned down — MISSING.
13. Stop loss and target for Model B are not restated in the video — MISSING (assumed same 15/20/25-point stop and opposing-liquidity target as Model A, but that is an assumption, not a stated rule).

### Choosing between the models

14. **No selection rule is ever given.** STATED as a gap: he says both versions "basically offered the exact same RR, almost a 10.62, one was a 10.45. So you didn't really lose anything by waiting for the extra confirmation." A backtester must test Model A and Model B separately and must not assume they are equivalent.

### Risk, sizing, exits, limits

15. **Stop loss: 15/20/25 points (see rule 7).** No fixed distance, no buffer, no hard-vs-manual, no order type — MISSING.
16. **Take profit: opposing liquidity only (see rule 8).** No partials, no runner rule, no fixed-R alternative — MISSING.
17. **Position sizing: NO RULE STATED.** MISSING. The position tool shows "Qty: 8.333" with no explanation.
18. **Daily limits: NOT STATED.** No max trades, no daily loss limit, no stop-after-win rule — MISSING.
19. **When NOT to trade: NOT STATED.** No news/FOMC/holiday rule — MISSING.
20. **Closing line: "if you guys are able to apply this every single day in the markets, you will see a shit ton of improvement over the next year in your trading."** A motivational claim, not a rule. No track record is shown to support it.

## On-screen numbers (TradingView chart, not a brokerage statement)

- Position-tool box: "Target: 159.25 (0.546%) 637, Amount: 3654.17"; "Closed PnL: 159.25, Qty: 8.333, Risk/reward ratio: 10.62"; "Stop: 15.00 (0.051%) 60, Amount: 750". A second setup is said in the audio to be 10.45 RR, but only the 10.62 box was clearly legible on screen.
- Chart top: "O 29,266.25 L 29,225.25 C 29,245.75 -16.00 (-0.05%)". Chart dated "Mon 26 Oct '26".
- These are a charting tool's hypothetical target/stop calculation for one cherry-picked trade. Treat them as the claim, not the evidence.

## What Claude has to decide

| Decision | Variants to test separately |
|---|---|
| 10 AM line definition | 10:00 AM 1-min candle open vs 10 AM hourly open vs prior-day 10 AM session open |
| Entry model | Model A (limit at line) vs Model B (rejection OB CE + 0.95 OTE + tap) — test separately, never blended |
| Stop distance | 15 pts vs 20 pts vs 25 pts |
| Target | Nearest opposing liquidity pool vs fixed-R (e.g. 2R, 3R) vs the 10.62 RR example's implied target |
| Model B trigger | Touch of the CE vs candle close through it vs wick through it |
| Position sizing | Fixed 1 contract vs 1% risk per trade (tester-chosen; he states none) |
| Session window | NY open through 11 AM vs full NY session vs 10 AM–12 PM — tester-chosen, he states none |
| Line validity | Line valid all session vs invalid after first tap vs invalid after first stop-out |

## Copy-paste prompt for Claude

> Backtest this NQ day-trading ruleset from the file above. It is built from ONE 1-minute-46-second TikTok video, so it is a skeleton, not a complete system. Do NOT invent rules silently: for every gap in the "Read this before you backtest it" section and the MISSING items, test the listed variants separately and report each variant's result on its own. Test Entry Model A (limit at the prior-day 10 AM key open line, 15/20/25-point stop, target opposing liquidity) and Entry Model B (rejection order block CE at the 0.95 OTE level plus a 10 AM tap) as separate systems. Report win rate, average win/loss, profit factor, max drawdown, and number of trades for each variant, after realistic NQ commissions and slippage. The creator's claimed 10.62 RR comes from one cherry-picked in-hindsight trade — report what the variants actually produce, and say plainly whether any variant survives costs.

## Sources

- Video: https://www.tiktok.com/@nq.christian/video/7701089706984901902 (1:46, posted Oct. 26, 2026; 194 likes, 9 comments, 96 favorites, 11 shares at viewing). Caption: "SAVE this video before it gets deleted #daytrading #trading #business #success #motivation". Shared via https://www.tiktok.com/t/ZTPpXhFwS/
- Creator profile: https://www.tiktok.com/@nq.christian
- Landing page: https://nq1.net/ ("NQ1 | Precision Entry Model") — read only, nothing joined or paid.
- Watched in full twice, with sound, Nov. 24, 2026. No other videos of his were watched for this ruleset — if more of his page is checked later, add them here.
