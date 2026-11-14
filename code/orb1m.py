"""ORB on 1-minute data (NQ1M / ES1M), 2018-2026.
modes:
  break  : stop order at OR high/low (first touch), one trade per day
  close  : 1m (or 5m) candle CLOSES beyond OR -> enter next bar open
  fade   : price breaks OR, then a 1m close back inside -> enter opposite (One-Two Punch)
  candle : Zarattini 5-min ORB: direction of first OR candle, enter at OR end, stop at the other side
stop: 'opp' (other side of OR) | 'mid' (OR midpoint) | 'ext' (fade: beyond breakout extreme)
tgt : R multiple (float) or None (hold to exit time) or 'opp' (fade: other side of OR)
"""
import sys
sys.path.insert(0, '/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
COSTS = {'NQ1M': 1.0, 'ES1M': 0.5}
BUF = {'NQ1M': 2.0, 'ES1M': 0.5}

def mins(hm): return (hm // 100) * 60 + hm % 100

def prep(sym):
    df = load(sym + '_1m')
    df['m'] = mins(df.hm.values)
    return df

def run(df, sym, or_min=15, mode='break', stop='opp', tgt=2.0, last_entry='11:00', exit_t='15:55', start='9:30'):
    sh, sm = map(int, start.split(':')); s0 = sh * 60 + sm
    le = int(last_entry.split(':')[0]) * 60 + int(last_entry.split(':')[1])
    ex = int(exit_t.split(':')[0]) * 60 + int(exit_t.split(':')[1])
    cost = COSTS[sym]; out = []
    for day, g in df[(df.m >= s0) & (df.m <= ex)].groupby('td', sort=False):
        m = g.m.values; o = g.o.values; h = g.h.values; l = g.l.values; c = g.c.values
        orm = (m >= s0) & (m < s0 + or_min)
        if orm.sum() < or_min * 0.6: continue
        H, L = h[orm].max(), l[orm].min(); R0 = H - L
        if R0 <= 0: continue
        idx = np.where((m >= s0 + or_min) & (m < le))[0]
        if not len(idx): continue
        trade = None
        if mode == 'candle':
            i0 = idx[0]; first_o = o[orm][0]; first_c = c[orm][-1]
            if first_c == first_o: continue
            d = 1 if first_c > first_o else -1
            e = o[i0]; st = (L if d == 1 else H) if stop == 'opp' else (H + L) / 2
            trade = (i0, d, e, st)
        elif mode == 'break':
            for i in idx:
                up, dn = h[i] > H, l[i] < L
                if up and dn:  # both in one minute: count as loss
                    trade = ('both', 0, 0, 0); break
                if up or dn:
                    d = 1 if up else -1
                    e = max(H, o[i]) if d == 1 else min(L, o[i])
                    st = (L if d == 1 else H) if stop == 'opp' else (H + L) / 2
                    trade = (i, d, e, st); break
        elif mode == 'close':
            for i in idx:
                if i + 1 >= len(c): break
                if c[i] > H or c[i] < L:
                    d = 1 if c[i] > H else -1
                    e = o[i + 1]
                    st = (L if d == 1 else H) if stop == 'opp' else (H + L) / 2
                    trade = (i + 1, d, e, st); break
        elif mode == 'fade':
            broke = 0; ext = None
            for i in idx:
                if broke == 0:
                    if h[i] > H: broke = 1; ext = h[i]
                    elif l[i] < L: broke = -1; ext = l[i]
                    else: continue
                else:
                    ext = max(ext, h[i]) if broke == 1 else min(ext, l[i])
                if i + 1 >= len(c): break
                if (broke == 1 and c[i] < H) or (broke == -1 and c[i] > L):
                    d = -broke; e = o[i + 1]
                    st = ext + BUF[sym] if d == -1 else ext - BUF[sym]
                    trade = (i + 1, d, e, st); break
        if trade is None: continue
        if trade[0] == 'both':
            out.append(dict(td=day, d=0, risk=R0, pts=-R0 - cost, R=(-R0 - cost) / R0)); continue
        j, d, e, st = trade
        R = (e - st) * d
        if R <= 0: continue
        if tgt == 'opp': t = L if d == -1 else H
        elif tgt is None: t = None
        else: t = e + d * tgt * R
        if t is not None and (t - e) * d <= 0: continue
        res = None; k = j
        while k < len(c):
            if m[k] >= ex: res = o[k]; break
            if d == 1:
                if l[k] <= st: res = min(st, o[k]) if k > j else st; break
                if t is not None and h[k] >= t: res = max(t, o[k]) if k > j else t; break
            else:
                if h[k] >= st: res = max(st, o[k]) if k > j else st; break
                if t is not None and l[k] <= t: res = min(t, o[k]) if k > j else t; break
            k += 1
        if res is None: res = c[-1]
        pts = (res - e) * d - cost
        out.append(dict(td=day, d=d, risk=R, pts=pts, R=pts / R))
    return pd.DataFrame(out)

if __name__ == '__main__':
    sym = sys.argv[1]
    df = prep(sym)
    rng = np.random.default_rng(1)
    rows = []
    grid = []
    for orm in [5, 15, 30]:
        for mode in ['break', 'close']:
            for stop in ['opp', 'mid']:
                for tgt in [1.0, 2.0, 3.0, None]:
                    grid.append((orm, mode, stop, tgt))
        for tgt in ['opp', 1.0, 2.0]:
            grid.append((orm, 'fade', 'ext', tgt))
    for tgt in [None, 2.0, 5.0, 10.0]:
        grid.append((5, 'candle', 'opp', tgt))
    for orm, mode, stop, tgt in grid:
        t = run(df, sym, orm, mode, stop, tgt)
        if len(t) < 50: continue
        t['y'] = pd.to_datetime(t.td).dt.year; yr = t.groupby('y').R.mean()
        p = 0
        for _ in range(2000):
            bal = peak = 0
            for _d in range(500):
                bal += rng.choice(t.R.values) * 200; peak = max(peak, bal)
                if bal >= 1250: p += 1; break
                if bal <= peak - 1000: break
        rows.append(dict(sym=sym, OR=orm, mode=mode, stop=stop, tgt=str(tgt), n=len(t), win=round((t.pts > 0).mean() * 100),
                         avgR=round(t.R.mean(), 3), gross=round(t.R.mean() + COSTS[sym] / t.risk.mean(), 3),
                         yrs_pos=f'{(yr > 0).sum()}/{len(yr)}', risk=round(t.risk.mean(), 1), eval_pass=round(p / 20),
                         by_year=' '.join(f'{y % 100}:{v:+.2f}' for y, v in yr.items())))
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(f'orb_{sym}.csv', index=False)
