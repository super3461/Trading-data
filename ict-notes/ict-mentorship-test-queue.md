# ICT Mentorship — backtest queue (built Nov. 18, 2026)

Source: `video-notes/ict-mentorship/ict-master-rules-digest.md` (all ~566 ICT videos, condensed), plus the 2022 Eps 1–15 and Ep 28 notes.
Filter used: only ideas ICT states precisely enough to code, that fit Shaun's constraints (NQ/ES, entries before 12:30 PM CT, ideally 4+ trades a week, ~3R, survivable on a 25K–50K prop eval), and that the project has **not** already tested.

## Already tested in this project (don't redo)
- Mechanical BOS/MSS + FVG in the NY session: dead on NQ, one ES pocket that looks like noise (`bos-fvg-ny-backtest.md`).
- OTE (`ote-backtest.md`), quarterly theory/SSMT (dead), gap fade toward the prior close (dead), IFVG models (`dodgy-ifvg…`, `daily-fvg-ltf-ifvg…`), GS Gap continuation, 9:30 CRT, Asia ATM (dead on everything).
- Survivors so far: noise area on NQ (confirmed), 10 AM body model (+0.39R, being forward-tested; the original doesn't fully reproduce).

## Queue — ranked by how codable × how well it fits Shaun

| # | Idea (ICT source) | What ICT states exactly | What we have to choose (tester choices) | Fit |
|---|---|---|---|---|
| 1 | **"Ends..." series ES model** | ES; AM 9:30–11:30, PM 1:30–3:30; raid of prior week/day/session high or low → displacement → MSS → FVG in the leg; limit at the FVG edge; drop 5m→1m until an FVG allows a 4-pt stop; FVG >5 handles → enter at CE; **target 5.25 pts, stop 4 pts, never moved**; one retry; 1 setup/day | Displacement threshold; which pool if several; skip his "news days only" and "weekly bias" filters in the base run, then add them | Most fully specified model in the whole library. 1.3R target, not 3R — but tight stops = cheap on a prop eval. Morning half fits his hours. |
| 2 | **Silver Bullet 10:00–11:00** (2023+, 2025–26) | First FVG formed at/after 10:00 ET; trade toward the nearest draw | Stop (ICT never gives one: test far side of FVG vs candle 1 extreme); target (nearest pool vs fixed 2R/3R); direction filter | Daily frequency, inside his window. Overlaps his 10 AM model — test whether it adds trades or just duplicates them. |
| 3 | **RTH opening-range gap → CE by 10:00** (2024, 2026) | Gap = prior 4:14 PM settle → 9:30 open; CE = midpoint; claim: CE is hit by 10:00 ~70% of the time | Minimum gap size; trade direction from the open toward the CE | A quick stats check first (is 70% real on 2018–26 NQ/ES?). If yes, it becomes a bias/target filter, not a standalone strategy. The full-fill gap fade is already dead — this is different (half-fill, time-boxed). |
| 4 | **Inside day → large-range day** (2024) | Day inside the prior day's range (or ranges compressing below the 3-day average) → next day large range, usually one-directional, midnight open near the extreme | Define "large" (vs ADR); direction from the midnight open | Stats check, then a day filter: trade the noise area / 10 AM model only (or bigger) on these days. |
| 5 | **High vs low resistance filter** (2024 Lectures 43–49) | Low resistance: candles not overlapping, FVGs left partly open, fast runs. Low-resistance recipe: medium/high-impact news + not Monday + 45+ handle opening gap (75 preferred) | Candle-overlap % threshold, measured on the first 30 min | A filter for models we already have (does it lift the 10 AM model?). |
| 6 | **Relative-strength leader (Ep 28) / SMT** | Buy the stronger of ES vs NQ; target the buy stops by NY lunch | Strength measure (distance from the session high in ADR units) | Cheap add-on: when the 10 AM model fires on both, take only the leader. |
| 7 | **Calendar no-trade rules** | No trading the Monday after a US bank-holiday weekend; NFP week stops Wed 11:00; skip the morning after a large-range day | None — fully stated | Pure risk filters. Test on existing models: do they remove losers or winners? |

## Do NOT build (too vague to code honestly)
Market Maker Model (original consolidation is "a knack"), Unicorn (two conflicting definitions), Seek & Destroy (never defined), Enigma, Reaper, Venom, event horizon (three definitions), "first presented FVG" as judgement. Also no universal displacement definition exists anywhere in ~437 hours, so every displacement rule is our choice and must be tested at several thresholds.

## Library-wide gaps to keep in mind
No displacement definition, no universal stop rule, OTE range inconsistent (62–70 / 62–79 / 0.725–0.79), risk % contradicted (1% vs 5%), no exit system (ICT says exits are his weakness). All performance numbers are his claims.

## Suggested order
Stats checks first because they're quick (#3, #4), then #1 (fully specified), then #2, then filters #5–7 layered on the 10 AM model and the noise area.
