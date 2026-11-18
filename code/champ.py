"""tradewchamp 15-min ORB skeleton backtest (NQ, ES), 2018-2026, Dukascopy 1m.
Range = 9:30-9:45 ET high/low; mid = control point. Entries 9:45-12:00 ET, flat 12:00 ET.
Max 3 attempts/day; stop for the day after a trade reaches its final target.
Models:
  INV  - Inverse ORB: sweep beyond range extreme (TICK / C1 = 1m close / C15 = 15m close), then back inside
         (TOUCH = trades back to the edge -> fill at edge; CLOSE = 1m close back inside -> fill at close).
         Trade opposite the sweep. Stop: beyond low/high of day (sweep extreme) + 1 tick.
         Exits: CP = half at control point, stop to BE, rest at opposite range extreme; 2R; 3R.
  WORB - 15m close outside, limit back at the range edge, trade the breakout direction. Stop RANGE (opposite extreme) or MID.
  CB   - enter at the 15m close outside, breakout direction. Stop RANGE or MID.
Bias (WAVE replacement, NOT his tool): NONE (all setups), ORACLE (hindsight: only trades in the direction of
9:45->12:00 move; upper bound), RANDOM (coin flip per day).
"""
import pandas as pd, numpy as np, sys, pickle, itertools
from multiprocessing import Pool
SPEC = {'NQ': dict(cost=1.0, tick=0.25, minr=3.0, pv=2.0), 'ES': dict(cost=0.5, tick=0.25, minr=1.0, pv=5.0)}

def load(sym):
    df = pd.read_csv(f'/home/claude/data/{sym}1M_1m.csv')
    dt = pd.to_datetime(df.t, unit='s', utc=True).dt.tz_convert('America/New_York')
    m = dt.dt.hour * 60 + dt.dt.minute
    df = df.assign(d=dt.dt.date, m=m)
    df = df[(df.m >= 570) & (df.m < 720)]
    days = []
    for d, g in df.groupby('d'):
        if len(g) < 140 or g.m.iloc[0] != 570: continue
        days.append((d, g.m.values, g.o.values, g.h.values, g.l.values, g.c.values))
    return days

def simday(day, model, p1, p2, ex, bias, sp, rng_dir):
    d, m, o, h, l, c = day
    r = m < 585
    hi, lo = h[r].max(), l[r].min(); mid = (hi + lo) / 2; tk = sp['tick']
    i0 = int(np.argmax(~r))
    trades = []; pos = 0; att = 0; done = False
    arm = {1: False, -1: False}     # INV: armed after sweep on that side (1 = long setup after low sweep)
    lim = {1: False, -1: False}     # WORB: limit armed
    lod, hod = l[r].min(), h[r].max()
    for i in range(i0, len(m)):
        last = (i == len(m) - 1)
        if pos != 0:
            # manage
            hs = (l[i] <= st) if pos == 1 else (h[i] >= st)
            if hs:
                xp = st if ((pos == 1 and o[i] >= st) or (pos == -1 and o[i] <= st)) else o[i]
                pts += rem * ((xp - en) * pos); trades.append((d, pos, en, R0, pts - sp['cost'], tp_hit)); pos = 0
            else:
                if ex == 'CP' and not half and ((pos == 1 and h[i] >= mid) or (pos == -1 and l[i] <= mid)):
                    pts += 0.5 * (mid - en) * pos; rem = 0.5; half = True; st = en
                hit = (h[i] >= tp) if pos == 1 else (l[i] <= tp)
                if hit:
                    pts += rem * (tp - en) * pos; trades.append((d, pos, en, R0, pts - sp['cost'], True)); pos = 0; done = True
                elif last:
                    pts += rem * (c[i] - en) * pos; trades.append((d, pos, en, R0, pts - sp['cost'], False)); pos = 0
            lod = min(lod, l[i]); hod = max(hod, h[i])
            if done or att >= 3: break
            continue
        if done or att >= 3 or last: break
        entry = None
        bar15 = ((m[i] - 570) % 15 == 14)   # last minute of a 15m bar -> 15m close known at c[i]
        if model == 'INV':
            # arm on sweep
            if p1 == 'TICK':
                if l[i] < lo: arm[1] = True
                if h[i] > hi: arm[-1] = True
            elif p1 == 'C1':
                if c[i] < lo: arm[1] = True
                if c[i] > hi: arm[-1] = True
            elif p1 == 'C15' and bar15:
                if c[i] < lo: arm[1] = True
                if c[i] > hi: arm[-1] = True
            lod = min(lod, l[i]); hod = max(hod, h[i])
            # trigger on a later bar: handled by checking arm state that was set on a previous bar
            for dd in (1, -1):
                if not prev_arm[dd]: continue
                if p2 == 'TOUCH':
                    if dd == 1 and h[i] >= lo + tk: entry = (1, max(lo + tk, o[i]) if o[i] > lo + tk else lo + tk); break
                    if dd == -1 and l[i] <= hi - tk: entry = (-1, hi - tk if o[i] >= hi - tk else o[i]); break
                else:
                    if dd == 1 and c[i] > lo: entry = (1, c[i]); break
                    if dd == -1 and c[i] < hi: entry = (-1, c[i]); break
            if entry:
                dd, en_ = entry
                if dd == 1 and p2 == 'TOUCH' and o[i] > lo + tk: en_ = o[i]
                stp = (lod - tk) if dd == 1 else (hod + tk)
                arm[dd] = False
        elif model == 'WORB':
            for dd in (1, -1):
                if lim[dd]:
                    if dd == 1 and l[i] <= hi: entry = (1, min(o[i], hi)); break
                    if dd == -1 and h[i] >= lo: entry = (-1, max(o[i], lo)); break
            if entry:
                dd, en_ = entry; lim[dd] = False
                stp = (lo - tk if p1 == 'RANGE' else mid - tk) if dd == 1 else (hi + tk if p1 == 'RANGE' else mid + tk)
            if bar15 and not entry:
                if c[i] > hi: lim[1] = True
                if c[i] < lo: lim[-1] = True
            lod = min(lod, l[i]); hod = max(hod, h[i])
        elif model == 'CB':
            if bar15 and i + 1 < len(m):
                if c[i] > hi: entry = (1, c[i])
                elif c[i] < lo: entry = (-1, c[i])
            if entry:
                dd, en_ = entry
                stp = (lo - tk if p1 == 'RANGE' else mid - tk) if dd == 1 else (hi + tk if p1 == 'RANGE' else mid + tk)
            lod = min(lod, l[i]); hod = max(hod, h[i])
        if model == 'INV':
            prev_arm_next = dict(arm)
        if entry:
            if bias == 'ORACLE' and dd != rng_dir[0]: entry = None
            elif bias == 'RANDOM' and dd != rng_dir[1]: entry = None
        if entry:
            R0 = abs(en_ - stp)
            if R0 >= sp['minr'] and ((dd == 1 and en_ > stp) or (dd == -1 and en_ < stp)):
                en = en_; st = stp; pos = dd; att += 1; pts = 0.0; rem = 1.0; half = False; tp_hit = False
                if ex == 'CP':
                    tp = hi if dd == 1 else lo
                    if (dd == 1 and tp <= en) or (dd == -1 and tp >= en): tp = en + dd * 2 * R0
                    if (dd == 1 and mid <= en) or (dd == -1 and mid >= en): half = True  # no TP1 available
                else:
                    tp = en + dd * (2 if ex == '2R' else 3) * R0
                # same-bar stop check for limit/touch fills
                if model != 'CB' and not (model == 'INV' and p2 == 'CLOSE'):
                    if (dd == 1 and l[i] <= st) or (dd == -1 and h[i] >= st):
                        trades.append((d, dd, en, R0, (st - en) * dd - sp['cost'], False)); pos = 0
        if model == 'INV':
            prev_arm.update(prev_arm_next)
    return trades

def run(args):
    sym, model, p1, p2, ex, bias = args
    days = pickle.load(open(f'/home/claude/bt/champ_{sym}.pkl', 'rb')); sp = SPEC[sym]
    rng = np.random.default_rng(7); out = []
    for day in days:
        d, m, o, h, l, c = day
        i0 = int(np.argmax(m >= 585))
        od = 1 if c[-1] > c[i0 - 1] else -1
        rd = 1 if rng.random() < 0.5 else -1
        global prev_arm
        prev_arm = {1: False, -1: False}
        out += simday(day, model, p1, p2, ex, bias, sp, (od, rd))
    T = pd.DataFrame(out, columns=['d', 'dir', 'e', 'R0', 'pts', 'tp'])
    T['R'] = T.pts / T.R0; T['y'] = pd.to_datetime(T.d).dt.year
    # tag whether trade agreed with the day's 9:45-12:00 direction (for break-even WAVE accuracy)
    dd = {day[0]: (1 if day[5][-1] > day[5][int(np.argmax(day[1] >= 585)) - 1] else -1) for day in days}
    T['aligned'] = T.d.map(dd) == T.dir
    return args, T

if __name__ == '__main__':
    for sym in ['NQ', 'ES']:
        pickle.dump(load(sym), open(f'/home/claude/bt/champ_{sym}.pkl', 'wb'))
    jobs = []
    for sym in ['NQ', 'ES']:
        for bias in ['NONE', 'ORACLE', 'RANDOM']:
            for p1, p2, ex in itertools.product(['TICK', 'C1', 'C15'], ['TOUCH', 'CLOSE'], ['CP', '2R', '3R']):
                jobs.append((sym, 'INV', p1, p2, ex, bias))
            for p1, ex in itertools.product(['RANGE', 'MID'], ['2R', '3R']):
                jobs.append((sym, 'WORB', p1, '-', ex, bias)); jobs.append((sym, 'CB', p1, '-', ex, bias))
    with Pool(2) as P: res = dict(P.map(run, jobs))
    pickle.dump(res, open('/home/claude/bt/champ_res.pkl', 'wb')); print('done', len(res))
