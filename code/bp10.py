"""NQ 10 AM breakout-PULLBACK model. Uses sweep10.find_trade to find: range taken after 10:00, then a
counter-trigger (MSS / IFVG / CISD against the break = the pullback). Then trade WITH the break.
Entry: open of the next 1m bar after the trigger bar (same as sweep10).
Stops: 'mirror' = same distance as entry->sweep extreme (what sweep10's control used)
       'pb'     = the pullback extreme (lowest low for longs / highest high for shorts from the sweep bar to entry) - 1 tick
       'mid'    = range midpoint (skipped if on the wrong side)
       'adr'    = 0.15 x ADR10 from entry
Targets: 2R, 3R, 'ext' (back to the sweep extreme, needs >= 1R), 'hold' (flat 13:25 ET).
"""
import sys, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np, pandas as pd
import sweep10 as S
from brk10 import day_feats

FLAT = S.FLAT; TICK = 0.25


def bp_trade(day, t, stop, tgt, adr, cost):
    td, m, o, h, l, c = day
    d = -t['d']; e = t['e']; ext = t['sp'] + t['d'] * TICK  # sweep extreme
    # pullback extreme: from the first bar beyond the range up to entry
    j = t['j']
    beyond = np.flatnonzero((m >= 600) & ((h > t['RH']) if d == 1 else (l < t['RL'])))
    i0 = beyond[0] if len(beyond) else j - 1
    pbx = l[i0:j].min() if d == 1 else h[i0:j].max()
    sp = {'mirror': e - d * abs(ext - e), 'pb': pbx - d * TICK, 'mid': (t['RH'] + t['RL']) / 2,
          'adr': e - d * 0.15 * adr}[stop]
    R = (e - sp) * d
    if not R > 0:
        return None
    if tgt == 'ext':
        tp = ext
        if (tp - e) * d < R:
            return None
    elif tgt == 'hold':
        tp = None
    else:
        tp = e + d * float(tgt[:-1]) * R
    res = None
    for q in range(j, len(m)):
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
        D = S.days_of(mkt); F = day_feats(mkt)
        for rk, tf, trig, wend in itertools.product(['or30', 'h1'], [1, 5], ['mss', 'ifvg', 'cisd'], [660, 720]):
            TT = [(day, S.find_trade(day, rk, tf, trig, wend)) for day in D]
            TT = [(a, b) for a, b in TT if b]
            for stop, tgt in itertools.product(['mirror', 'pb', 'mid', 'adr'], ['2R', '3R', 'ext', 'hold']):
                T = []
                for day, t in TT:
                    ts = pd.Timestamp(day[0])
                    if ts not in F.index or np.isnan(F.adr10[ts]):
                        continue
                    r = bp_trade(day, t, stop, tgt, F.adr10[ts], S.COST[mkt])
                    if r:
                        T.append(r)
                if len(T) < 50:
                    continue
                X = pd.DataFrame(T); X['y'] = pd.to_datetime(X.td).dt.year
                yrs = X.groupby('y').r.sum(); eq = X.r.cumsum()
                rows.append(dict(mkt=mkt, rng=rk, tf=f'{tf}m', trig=trig, until=f'{wend // 60}:00', stop=stop, tgt=tgt,
                                 n_yr=round(len(X) / 8.8), win=round((X.r > 0).mean() * 100), avgR=round(X.r.mean(), 3),
                                 t=round(X.r.mean() / X.r.std() * np.sqrt(len(X)), 2),
                                 r1822=round(X[X.y <= 2022].r.mean(), 3), r2326=round(X[X.y >= 2023].r.mean(), 3),
                                 r24=round(X[X.y >= 2024].r.mean(), 3), green=f'{(yrs > 0).sum()}/{len(yrs)}',
                                 maxDD_R=round((eq - eq.cummax()).min(), 1), med_risk=round(X.risk.median(), 1),
                                 pts_yr=round(X.pts.sum() / 8.8)))
                keep[(mkt, rk, tf, trig, wend, stop, tgt)] = X
            print(mkt, rk, tf, trig, wend, len(TT), flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(HERE, '..', 'strategy-tests', 'bp10_results.csv'), index=False)
    pd.to_pickle(keep, '/tmp/claude-0/-home-claude/d2155c9f-adfe-5b08-9fbb-8520827b7a33/scratchpad/bp10_trades.pkl')
    print('done')
