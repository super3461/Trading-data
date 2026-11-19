# trading-data (private)

1-minute data for Shaun's backtests, 2018 – Oct 2026. Source: Dukascopy (free CFD feed; tracks the futures).

| Folder | What |
|---|---|
| `m1/<MARKET>/<MARKET>_1m_<YEAR>.csv.gz` | 1-minute bars, columns `t,o,h,l,c` (t = unix seconds UTC). Markets: NQ, ES, YM, GOLD_XAU, SILVER_XAG |
| `sessions/` | One row per trading day: daily OHLC, 9:30–16:00 OHLC, 9:30/10:00/midnight opens, Asia/London/NY-AM highs and lows (same as the claude.ai project's `data/sessions/`) |
| `load_data.py` | `load('NQ')` → DataFrame with New York time, minute-of-day, trading day; `resample(df,'5min')` |
| `ict-notes/` | Full ICT mentorship study notes (all series, 4 MB master file) + rules digest + backtest queue. Start with `ict-notes/README.md` |
| `code/` | Backtest scripts from the research chat (engine, 10 AM model, ORB, noise band, etc.) + live forward-test scripts |

**Use in a new Claude chat:** ask Claude to attach `super3461/trading-data`, clone it, then `from load_data import load`.

**Notes:**
- Times are converted to New York time; the trading day runs 18:00 → 17:00 ET.
- Prices are CFD bid prices. They track MNQ/MES almost perfectly bar-to-bar (≈0.999 correlation) but sit at a different price level from the futures.
- Flat bars (o=h=l=c, no trades) were removed.
- **Look-ahead warning:** when building "unfilled FVG" zones, a zone may only be treated as dead once the bar that broke it has CLOSED. See the project doc `daily-fvg-ltf-ifvg-backtest-and-lookahead-fix.md`.
- **To add new months:** on the ROG run `npx -y dukascopy-node -i usatechidxusd -from YYYY-MM-DD -to YYYY-MM-DD -t m1 -f csv` (instruments: usatechidxusd, usa500idxusd, usa30idxusd, xauusd, xagusd), upload to Claude, and ask it to append the data to this repo.
