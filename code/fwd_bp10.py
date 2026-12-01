"""NQ 10 AM breakout-pullback - forward test (from Dec 2 2026). Usage: python3 fwd_bp10.py NQ_1m.json NQ_1h.json
JSON = TradingView get_ohlcv output (rows under 'bars', or format=columns). Same rules as the 2018-2026 backtest
(code/bp10.py, candidate: or30 / 1m MSS / to 11:00 / ADR stop / hold):
 range = 9:30-10:00 ET high/low.
 After 10:00, price takes one side (the sweep extreme keeps updating as price pushes further).
 Pullback trigger = a 1m close through the last 3-bar swing point formed before the extreme
   (for a break of the HIGH: close below the last swing low before the high; for a break of the LOW: close above the last swing high).
 Trade WITH the break: break of high -> LONG, break of low -> SHORT. Entry = open of the next 1m bar. Trigger must close by 11:00 ET.
 Stop = 0.15 x ADR10 (avg full-session 18:00-17:00 range of the prior 10 sessions). No target. Flat 13:25 ET. One trade a day.
 Cost 1 pt. Sizing: $100 risk (paper) -> MNQ count = floor(100 / (stop pts x $2)).
"""
import json, sys, numpy as np, pandas as pd

TICK, FLAT, WEND = 0.25, 805, 660


def ld(p):
    j = json.load(open(p)); b = j['bars']
    b = pd.DataFrame(b) if isinstance(b, list) else pd.DataFrame({k: b[k] for k in ('t', 'o', 'h', 'l', 'c')})
    b['dt'] = pd.to_datetime(b.t, unit='s', utc=True).dt.tz_convert('America/New_York')
    b['m'] = b.dt.dt.hour * 60 + b.dt.dt.minute; b['td'] = (b.dt + pd.Timedelta(hours=6)).dt.date
    return b


def find(m, o, h, l, c):
    rm = (m >= 570) & (m < 600)
    if rm.sum() < 20: return None, 'incomplete 9:30-10:00 data'
    RH, RL = h[rm].max(), l[rm].min(); st = {-1: None, 1: None}
    for i in np.flatnonzero(m >= 600):
        if m[i] + 1 > WEND: break
        if h[i] > RH and (st[-1] is None or h[i] > st[-1][0]): st[-1] = (h[i], i)
        if l[i] < RL and (st[1] is None or l[i] < st[1][0]): st[1] = (l[i], i)
        for d in (-1, 1):  # d = direction of the pullback trigger (backtest convention)
            if st[d] is None: continue
            ext, ei = st[d]; ok = False
            for k3 in range(ei - 1, max(1, ei - 30), -1):
                if k3 + 1 >= len(c): continue
                if d == -1 and l[k3] < l[k3 - 1] and l[k3] < l[k3 + 1]: ok = c[i] < l[k3]; break
                if d == 1 and h[k3] > h[k3 - 1] and h[k3] > h[k3 + 1]: ok = c[i] > h[k3]; break
            if ok:
                j = i + 1
                if j >= len(m) or m[j] >= FLAT: return None, 'trigger too late'
                if (o[j] - (ext - d * TICK)) * d <= 0: st[d] = None; continue
                return dict(j=j, d=-d, RH=RH, RL=RL, ext=ext, trig_t=m[i]), None
    return None, None


m1 = ld(sys.argv[1]); h1 = ld(sys.argv[2])
D = h1.groupby('td').agg(h=('h', 'max'), l=('l', 'min'), n=('o', 'size')); D = D[D.n >= 20]
adr10 = (D.h - D.l).rolling(10).mean().shift(1)
for td, g in m1[(m1.m >= 540) & (m1.m <= FLAT)].groupby('td'):
    if pd.Timestamp(td).dayofweek > 4: continue
    g = g.reset_index(drop=True); m, o, h, l, c = (g[k].values for k in ('m', 'o', 'h', 'l', 'c'))
    if (m >= 600).sum() == 0: continue
    if td not in adr10.index or np.isnan(adr10[td]): print(f'{td} NQ BP10: not enough history for ADR10'); continue
    adr = adr10[td]; t, why = find(m, o, h, l, c); live = m[-1] < FLAT - 1
    if t is None:
        if why: print(f'{td} NQ BP10: NO TRADE ({why})'); continue
        st = 'still watching' if (live and m[-1] < WEND) else 'NO TRADE (no break + pullback trigger by 11:00 ET)'
        print(f'{td} NQ BP10: {st}'); continue
    d, j = t['d'], t['j']; e = o[j]; R = 0.15 * adr; sp = e - d * R
    side = 'LONG' if d == 1 else 'SHORT'; brk = 'high' if d == 1 else 'low'
    n = int(100 // (R * 2))
    head = (f"{td} NQ BP10: {side} (broke range {brk}; range {t['RL']:.2f}-{t['RH']:.2f}, pullback trigger "
            f"{t['trig_t'] // 60}:{t['trig_t'] % 60:02d}) entry {g.dt[j]:%H:%M} @ {e:.2f}, stop {sp:.2f} ({R:.1f} pts = 0.15 x ADR10 {adr:.0f})")
    res = None; how = None
    for q in range(j, len(m)):
        if m[q] >= FLAT: res = o[q]; how = 'time exit 13:25'; break
        if (d == 1 and l[q] <= sp) or (d == -1 and h[q] >= sp): res = sp; how = 'stopped'; break
    if res is None:
        if live: print(f'{head} - trade still open'); continue
        res = c[-1]; how = 'last bar'
    pts = (res - e) * d - 1.0; r = pts / R
    print(f"{head} -> {how} @ {res:.2f} = {r:+.2f}R = ${r * 100:+.0f} at $100 risk ({n} MNQ = ${pts * 2 * n:+.0f} actual)")
