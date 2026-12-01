"""NQ 10 AM range BREAKOUT model (follow-up to sweep10.py, which showed continuation beats reversal).
Range = 9:30-10:00 ET ('or30') or the 9:00-10:00 hourly candle ('h1').
Signal: first 5m (or 15m) bar after 10:00 that CLOSES beyond the range high (long) / low (short).
Entry: open of the next 1m bar. One trade a day (first break only).
Stops: 'mid' = range midpoint, 'opp' = other side of the range, 'bar' = breakout bar's far extreme,
       'adr' = 0.15 x ADR10 (prior 10 days' full-session range) from entry.
Targets: 1.5R / 2R / 3R, or 'hold' (no target, flat 13:25 ET). Entries until 11:00 or 12:00 ET.
Filter: 'none' or 'skipbig' (skip the day after an RTH range > 1.5x its 20-day average - the noise-area filter).
Exits on 1m bars; same-bar stop + target = stop. Costs 1 pt NQ / 0.5 pt ES.
"""
import sys, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np, pandas as pd
from load_data import load

FLAT = 13 * 60 + 25; COST = {'NQ': 1.0, 'ES': 0.5}


def day_feats(mkt):
    s = pd.read_csv(os.path.join(HERE, '..', 'sessions', f'{mkt}_daily_sessions_2018_2026.csv'), parse_dates=['date']).set_index('date')
    adr10 = (s.h - s.l).rolling(10).mean().shift(1)
    rr = s.rth_h - s.rth_l
    big = rr.shift(1) > 1.5 * rr.rolling(20).mean().shift(1)
    return pd.DataFrame({'adr10': adr10, 'big': big})


def days_of(mkt):
    df = load(mkt); df = df[(df.m >= 540) & (df.m <= FLAT)]
    out = []
    for td, g in df.groupby('td'):
        m = g.m.values
        if (m < 600).sum() < 40 or (m >= 600).sum() < 150:
            continue
        out.append((td, m, g.o.values, g.h.values, g.l.values, g.c.values))
    return out


def signal(day, rk, tf, wend):
    td, m, o, h, l, c = day
    rm = (m >= (540 if rk == 'h1' else 570)) & (m < 600)
    if rm.sum() < 20:
        return None
    RH, RL = h[rm].max(), l[rm].min()
    post = np.flatnonzero(m >= 600)
    k = (m[post] - 600) // tf
    for b in np.unique(k):
        sel = post[k == b]
        if 600 + (b + 1) * tf > wend:
            return None
        C = c[sel[-1]]
        d = 1 if C > RH else (-1 if C < RL else 0)
        if d:
            j = sel[-1] + 1
            if j >= len(m) or m[j] >= FLAT:
                return None
            bar_ext = l[sel].min() if d == 1 else h[sel].max()
            return dict(td=td, j=j, d=d, e=o[j], RH=RH, RL=RL, bar_ext=bar_ext)
    return None


def run_trade(day, s, stop, tgt, adr, cost):
    td, m, o, h, l, c = day
    d, e = s['d'], s['e']
    sp = {'mid': (s['RH'] + s['RL']) / 2, 'opp': s['RL'] if d == 1 else s['RH'], 'bar': s['bar_ext'],
          'adr': e - d * 0.15 * adr}[stop]
    R = (e - sp) * d
    if not R > 0:
        return None
    tp = None if tgt == 'hold' else e + d * float(tgt[:-1]) * R
    res = None
    for q in range(s['j'], len(m)):
        if m[q] >= FLAT:
            res = o[q]; break
        if (d == 1 and l[q] <= sp) or (d == -1 and h[q] >= sp):
            res = sp; break
        if tp is not None and ((d == 1 and h[q] >= tp) or (d == -1 and l[q] <= tp)):
            res = tp; break
    if res is None:
        res = c[-1]
    pts = (res - e) * d - cost
    return dict(td=td, d=d, risk=R, pts=pts, r=pts / R)


if __name__ == '__main__':
    rows = []; keep = {}
    for mkt in ['NQ', 'ES']:
        D = days_of(mkt); F = day_feats(mkt)
        for rk, tf, wend in itertools.product(['or30', 'h1'], [5, 15], [660, 720]):
            S = [(day, signal(day, rk, tf, wend)) for day in D]
            S = [(a, b) for a, b in S if b]
            for stop, tgt, filt in itertools.product(['mid', 'opp', 'bar', 'adr'], ['1.5R', '2R', '3R', 'hold'], ['none', 'skipbig']):
                T = []
                for day, s in S:
                    ts = pd.Timestamp(day[0])
                    if ts not in F.index or np.isnan(F.adr10[ts]):
                        continue
                    if filt == 'skipbig' and bool(F.big[ts]):
                        continue
                    r = run_trade(day, s, stop, tgt, F.adr10[ts], COST[mkt])
                    if r:
                        T.append(r)
                X = pd.DataFrame(T); X['y'] = pd.to_datetime(X.td).dt.year
                yrs = X.groupby('y').r.sum(); eq = X.r.cumsum()
                rec = X[X.y >= 2024]
                rows.append(dict(mkt=mkt, rng=rk, tf=f'{tf}m', until=f'{wend // 60}:00', stop=stop, tgt=tgt, filt=filt,
                                 n_yr=round(len(X) / 8.8), win=round((X.r > 0).mean() * 100), avgR=round(X.r.mean(), 3),
                                 t=round(X.r.mean() / X.r.std() * np.sqrt(len(X)), 2),
                                 r1822=round(X[X.y <= 2022].r.mean(), 3), r2326=round(X[X.y >= 2023].r.mean(), 3),
                                 r24=round(rec.r.mean(), 3), green=f'{(yrs > 0).sum()}/{len(yrs)}',
                                 maxDD_R=round((eq - eq.cummax()).min(), 1), med_risk=round(X.risk.median(), 1),
                                 long_avgR=round(X[X.d == 1].r.mean(), 3), short_avgR=round(X[X.d == -1].r.mean(), 3)))
                keep[(mkt, rk, tf, wend, stop, tgt, filt)] = X
            print(mkt, rk, tf, wend, len(S), flush=True)
    R = pd.DataFrame(rows); R.to_csv(os.path.join(HERE, '..', 'strategy-tests', 'brk10_results.csv'), index=False)
    pd.to_pickle(keep, '/tmp/claude-0/-home-claude/d2155c9f-adfe-5b08-9fbb-8520827b7a33/scratchpad/brk10_trades.pkl')
    print('done')
