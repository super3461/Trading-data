"""4H Power of 3 (AMD) backtest on 1m/5m data, NQ1M / ES1M 2018-2026.
For each 4H candle (CME grid 18,22,2,6,10,14 ET or forex grid 17/21,1,5,9,13):
  bias: 'prev' (prior 4H candle color), 'daily' (prior session close vs open), 'ema' (prior 4H close vs 4H EMA50),
        'crt' (prior 4H candle swept the one before it and closed back inside -> reverse), 'none' (either side).
  manipulation: price trades beyond the 4H open AGAINST the bias (bull: below open) by >= min_d*ATR4h and
                <= max_d*ATR4h (shallow), inside the first `win` minutes.
  entry: LTF CISD back in bias direction (close beyond the open of the run of opposite candles that made the
         manipulation extreme) -> enter next bar open, entry must be within first `win` minutes.
  stop: beyond manipulation extreme + buf.  target: 'close' (exit at 4H close), float R, 'prev' (prior 4H high/low).
"""
import sys
sys.path.insert(0, '/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
COSTS = {'NQ1M': 1.0, 'ES1M': 0.5}
BUF = {'NQ1M': 2.0, 'ES1M': 0.5}

def prep(sym, tf, anchor=18):
    df = load(f'{sym}_{tf}')
    loc = df.dt.dt.tz_localize(None)
    df['b4'] = ((loc - pd.Timedelta(hours=anchor)).dt.floor('4h') + pd.Timedelta(hours=anchor))
    g = df.groupby('b4').agg(O=('o', 'first'), H=('h', 'max'), L=('l', 'min'), C=('c', 'last'),
                             i0=('o', lambda s: s.index[0]), i1=('o', lambda s: s.index[-1]), n=('o', 'size'))
    g['slot'] = g.index.hour
    tr = np.maximum(g.H - g.L, np.maximum((g.H - g.C.shift()).abs(), (g.L - g.C.shift()).abs()))
    g['atr'] = tr.rolling(14).mean().shift(1)
    g['ema'] = g.C.ewm(span=50).mean().shift(1)
    # daily bias from previous trading day (18:00 start)
    df['td2'] = (df.dt + pd.Timedelta(hours=6)).dt.date
    d = df.groupby('td2').agg(dO=('o', 'first'), dC=('c', 'last'))
    d['dbias'] = np.sign(d.dC - d.dO).shift(1)
    g['td2'] = [ (x + pd.Timedelta(hours=6)).date() for x in g.index ]
    g = g.join(d['dbias'], on='td2')
    g['pbias'] = np.sign(g.C - g.O).shift(1)
    g['ebias'] = np.sign(g.C.shift(1) - g.ema)
    # crt: prior candle (k-1) swept candle k-2 one side and closed back inside -> bias toward other side
    H1, L1, C1 = g.H.shift(1), g.L.shift(1), g.C.shift(1)
    H2, L2 = g.H.shift(2), g.L.shift(2)
    crt = np.where((H1 > H2) & (L1 >= L2) & (C1 < H2) & (C1 > L2), -1, np.where((L1 < L2) & (H1 <= H2) & (C1 > L2) & (C1 < H2), 1, 0))
    g['cbias'] = crt
    g['pH'] = g.H.shift(1); g['pL'] = g.L.shift(1)
    return df, g

def run(sym, df, g, bias='prev', min_d=0.1, max_d=0.6, win=150, tgt='close', step=5):
    o, h, l, c = df.o.values, df.h.values, df.l.values, df.c.values
    cost, buf = COSTS[sym], BUF[sym]
    nwin = win // step
    out = []
    for b, r in g.iterrows():
        if r.n < 0.5 * 240 / step or np.isnan(r.atr): continue
        if bias == 'prev': dirs = [int(r.pbias)] if r.pbias in (1, -1) else []
        elif bias == 'daily': dirs = [int(r.dbias)] if r.dbias in (1, -1) else []
        elif bias == 'ema': dirs = [int(r.ebias)] if r.ebias in (1, -1) else []
        elif bias == 'crt': dirs = [int(r.cbias)] if r.cbias in (1, -1) else []
        else: dirs = [1, -1]
        if not dirs: continue
        i0, i1 = int(r.i0), int(r.i1); O = r.O; A = r.atr
        trade = None
        ext = {1: None, -1: None}; exti = {1: None, -1: None}
        for i in range(i0, min(i1, i0 + nwin)):
            for d in dirs:
                # manipulation against d
                if d == 1 and l[i] < O and (ext[1] is None or l[i] < ext[1]): ext[1] = l[i]; exti[1] = i
                if d == -1 and h[i] > O and (ext[-1] is None or h[i] > ext[-1]): ext[-1] = h[i]; exti[-1] = i
                if ext[d] is None: continue
                depth = (O - ext[d]) if d == 1 else (ext[d] - O)
                if depth < min_d * A or depth > max_d * A: continue
                si = exti[d]
                # CISD level: open of first candle in the opposite run ending at the extreme candle
                k = si
                if d == 1:
                    while k - 1 >= i0 and c[k - 1] < o[k - 1]: k -= 1
                    lvl = o[k]
                    ok = c[i] > lvl and i >= si
                else:
                    while k - 1 >= i0 and c[k - 1] > o[k - 1]: k -= 1
                    lvl = o[k]
                    ok = c[i] < lvl and i >= si
                if ok and i + 1 <= i1:
                    trade = (i + 1, d, o[i + 1], ext[d] - buf if d == 1 else ext[d] + buf); break
            if trade: break
        if not trade: continue
        j, d, e, st = trade
        R = (e - st) * d
        if R <= 0: continue
        if tgt == 'close': t = None
        elif tgt == 'prev': t = r.pH if d == 1 else r.pL
        else: t = e + d * tgt * R
        if t is not None and (t - e) * d <= 0: t = None if tgt == 'prev' else t
        res = None
        for k in range(j, i1 + 1):
            if d == 1:
                if l[k] <= st: res = min(st, o[k]) if k > j else st; break
                if t is not None and h[k] >= t: res = max(t, o[k]) if k > j else t; break
            else:
                if h[k] >= st: res = max(st, o[k]) if k > j else st; break
                if t is not None and l[k] <= t: res = min(t, o[k]) if k > j else t; break
        if res is None: res = c[i1]
        pts = (res - e) * d - cost
        out.append(dict(b=b, slot=int(r.slot), d=d, risk=R, pts=pts, R=pts / R))
    return pd.DataFrame(out)

if __name__ == '__main__':
    sym, tf, anchor = sys.argv[1], sys.argv[2], int(sys.argv[3])
    step = {'1m': 1, '5m': 5}[tf]
    df, g = prep(sym, tf, anchor)
    rows = []
    for bias in ['prev', 'daily', 'ema', 'crt', 'none']:
        for (mn, mx) in [(0.1, 0.6), (0.05, 1.5)]:
            for tgt in ['close', 2.0, 'prev']:
                t = run(sym, df, g, bias, mn, mx, 150, tgt, step)
                if not len(t): continue
                t['y'] = pd.to_datetime(t.b).dt.year
                for slot, s in list(t.groupby('slot')) + [('ALL', t)]:
                    yr = s.groupby('y').R.mean()
                    rows.append(dict(sym=sym, tf=tf, grid=anchor, bias=bias, depth=f'{mn}-{mx}', tgt=str(tgt), slot=slot, n=len(s),
                                     win=round((s.pts > 0).mean() * 100), avgR=round(s.R.mean(), 3),
                                     gross=round(s.R.mean() + COSTS[sym] / s.risk.mean(), 3), yrs_pos=f'{(yr > 0).sum()}/{len(yr)}',
                                     risk=round(s.risk.mean(), 1)))
                print(bias, mn, mx, tgt, len(t), round(t.R.mean(), 3), flush=True)
    pd.DataFrame(rows).to_csv(f'po3_{sym}_{tf}_{anchor}.csv', index=False)
