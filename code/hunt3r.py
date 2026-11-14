"""Hunt for 3R setups on NQ 1m 2018-2026. Builds one row per (day, setup) with features known before entry
and outcome (did 3R hit before stop, by 15:55). Then searches filters on train (2018-2022) and checks test (2023-2026)."""
import sys
sys.path.insert(0, '/home/claude/bt')
import numpy as np, pandas as pd, itertools
from engine import load

SYM = sys.argv[1] if len(sys.argv) > 1 else 'NQ1M'
COST = {'NQ1M': 1.0, 'ES1M': 0.5}[SYM]
df = load(SYM + '_1m')
df['m'] = (df.hm // 100) * 60 + df.hm % 100
o, h, l, c, m = df.o.values, df.h.values, df.l.values, df.c.values, df.m.values

# per-day context
days = []
for td, g in df.groupby('td', sort=True):
    idx = g.index.values
    gm = m[idx]
    rth = idx[(gm >= 570) & (gm < 960)]
    on = idx[(gm >= 1080) | (gm < 570)]          # overnight 18:00-9:30
    if len(rth) < 300 or len(on) < 300: continue
    days.append(dict(td=td, i_rth=rth, on_h=h[on].max(), on_l=l[on].min(), on_o=o[on[0]],
                     rth_o=o[rth[0]], rth_h=h[rth].max(), rth_l=l[rth].min(), rth_c=c[rth[-1]]))
D = pd.DataFrame(days)
D['pdh'] = D.rth_h.shift(); D['pdl'] = D.rth_l.shift(); D['pdc'] = D.rth_c.shift(); D['pdo'] = D.rth_o.shift()
D['rng'] = D.rth_h - D.rth_l
D['atr'] = D.rng.rolling(14).mean().shift()
D['sma20'] = D.rth_c.rolling(20).mean().shift()

def outcome(i_entry, d, e, st, tgt_R, end_i):
    R = (e - st) * d
    if R <= 0: return None
    t = e + d * tgt_R * R
    for k in range(i_entry, end_i + 1):
        if d == 1:
            if l[k] <= st: return -1 - COST / R
            if h[k] >= t: return tgt_R - COST / R
        else:
            if h[k] >= st: return -1 - COST / R
            if l[k] <= t: return tgt_R - COST / R
    return ((c[end_i] - e) * d - COST) / R

rows = []
for _, r in D.iterrows():
    if np.isnan(r.atr): continue
    rth = r.i_rth; mm = m[rth]
    end_i = rth[mm <= 955][-1]
    base = dict(td=r.td, atr=r.atr)
    gap = (r.rth_o - r.pdc) / r.atr
    ctx = dict(gap=gap, on_rng=(r.on_h - r.on_l) / r.atr, open_vs_pd=('above_pdh' if r.rth_o > r.pdh else 'below_pdl' if r.rth_o < r.pdl else 'inside'),
               pd_dir=np.sign(r.pdc - r.pdo), pd_rng=(r.pdh - r.pdl) / r.atr, trend20=np.sign(r.rth_o - r.sma20),
               on_dir=np.sign(r.rth_o - r.on_o), dow=pd.Timestamp(r.td).dayofweek, open_in_on=(r.rth_o - r.on_l) / max(1e-9, r.on_h - r.on_l))
    # setups
    for orm in [5, 15, 30]:
        orw = rth[(mm >= 570) & (mm < 570 + orm)]
        after = rth[(mm >= 570 + orm) & (mm < 690)]
        if len(orw) < orm * 0.6 or len(after) == 0: continue
        H, L = h[orw].max(), l[orw].min()
        first_dir = np.sign(c[orw[-1]] - o[orw[0]])
        or_sz = (H - L) / r.atr
        after = rth[(mm >= 570 + orm) & (mm < 690)]   # entries until 11:30
        # A) candle-direction entry at OR end
        if first_dir != 0:
            d = int(first_dir); e = o[after[0]]; st = L if d == 1 else H
            for tg in [3.0]:
                res = outcome(after[0], d, e, st, tg, end_i)
                if res is not None:
                    rows.append({**base, **ctx, 'setup': f'dir{orm}', 'd': d, 'or_sz': or_sz, 'stop_atr': abs(e - st) / r.atr, 'R': res})
        # B) breakout stop order, stop other side, and stop at mid
        for i in after:
            up, dn = h[i] > H, l[i] < L
            if up and dn:
                break
            if up or dn:
                d = 1 if up else -1; e = max(H, o[i]) if d == 1 else min(L, o[i])
                for sm in ['opp', 'mid']:
                    st = (L if d == 1 else H) if sm == 'opp' else (H + L) / 2
                    res = outcome(i, d, e, st, 3.0, end_i)
                    if res is not None:
                        rows.append({**base, **ctx, 'setup': f'brk{orm}_{sm}', 'd': d, 'or_sz': or_sz, 'stop_atr': abs(e - st) / r.atr,
                                     'R': res, 'entry_min': int(m[i] - 570)})
                break
T = pd.DataFrame(rows)
T['year'] = pd.to_datetime(T.td).dt.year
T['with_pd'] = (T.d == T.pd_dir).astype(int)
T['with_trend'] = (T.d == T.trend20).astype(int)
T['with_on'] = (T.d == T.on_dir).astype(int)
T['with_gap'] = (np.sign(T.gap) == T.d).astype(int)
T['win'] = (T.R > 1).astype(int)
T.to_pickle(f'hunt_{SYM}.pkl')
print(T.groupby('setup').agg(n=('R', 'size'), win3R=('win', 'mean'), avgR=('R', 'mean')).round(3))
