"""ICC (Indication -> Correction -> Continuation) backtest on NQ, 24h.
Indication: HTF candle CLOSES beyond the last confirmed HTF fractal swing (N=2) -> leg from origin
            (extreme between broken swing and break bar) to peak (running extreme until correction starts).
Correction: LTF price retraces to the 50% of the leg (discount/premium). Leg dies on LTF close beyond origin,
            on a new HTF indication, or after EXP HTF bars.
Continuation triggers (LTF):
  BOS    - after zone touch, LTF closes beyond the latest confirmed LTF swing (N=2) formed during correction
  ENGULF - after zone touch, LTF candle closes beyond prior candle's extreme in trend direction
  LIMIT  - limit at the 50% level; stop at origin
Stop: correction extreme (BOS/ENGULF) / origin (LIMIT). Targets: 2R, 3R, PEAK (indication extreme).
One position at a time, cost 1 NQ pt round trip, $2/pt (1 MNQ).
"""
import pandas as pd, numpy as np, sys, pickle
from multiprocessing import Pool
COST = 1.0; N = 2; EXP = 30

def bars(m1, rule):
    g = m1.resample(rule, label='left', closed='left', offset='18h' if rule in ('4h',) else None)
    b = g.agg({'o': 'first', 'h': 'max', 'l': 'min', 'c': 'last'}).dropna()
    return b

def pivots(h, l, n=N):
    m = len(h); ph = np.zeros(m, bool); pl = np.zeros(m, bool)
    for i in range(n, m - n):
        if h[i] == h[i-n:i+n+1].max() and h[i] > h[i-n:i].max(): ph[i] = True
        if l[i] == l[i-n:i+n+1].min() and l[i] < l[i-n:i].min(): pl[i] = True
    return ph, pl

def htf_events(H, dur):
    h, l, c = H.h.values, H.l.values, H.c.values; ph, pl = pivots(h, l)
    ev = []; lastH = None; lastL = None  # (idx, level, broken)
    for k in range(len(H)):
        p = k - N                      # pivot confirmed at bar k (after its close... use k-1 close to be safe)
        if p >= 0 and ph[p]: lastH = [p, h[p], False]
        if p >= 0 and pl[p]: lastL = [p, l[p], False]
        if lastH and not lastH[2] and c[k] > lastH[1]:
            lastH[2] = True; org = l[lastH[0]:k+1].min()
            ev.append((H.index[k] + dur, 1, org, h[k], k))
        if lastL and not lastL[2] and c[k] < lastL[1]:
            lastL[2] = True; org = h[lastL[0]:k+1].max()
            ev.append((H.index[k] + dur, -1, org, l[k], k))
    return ev

def run(args):
    htf, ltf, trig, tgt, sym = args
    global COST
    COST = {'NQ':1.0,'GC':0.3,'SI':0.01}[sym]; MINR = {'NQ':3,'GC':0.5,'SI':0.01}[sym]
    m1 = pickle.load(open(f'/home/claude/bt/icc_m1_{sym}.pkl', 'rb'))
    dur = pd.Timedelta(htf)
    H = bars(m1, htf); L = bars(m1, ltf) if ltf != '1min' else m1
    ev = htf_events(H, dur)
    t = L.index.values; o, h, l, c = L.o.values, L.h.values, L.l.values, L.c.values
    lph, lpl = pivots(h, l)
    evt = np.array([e[0].to_datetime64() for e in ev]); ei = 0
    leg = None; pos = 0; trades = []
    lsh = None; lsl = None
    exp_ns = EXP * dur
    for j in range(len(t)):
        # LTF pivot confirmations (pivot at j-N confirmed at close of j-1 -> usable at bar j)
        p = j - N - 1
        if p >= 0 and lph[p]: lsh = (p, h[p])
        if p >= 0 and lpl[p]: lsl = (p, l[p])
        # new HTF indications known at bar start
        while ei < len(ev) and evt[ei] <= t[j]:
            e = ev[ei]; ei += 1
            if pos == 0:
                leg = dict(d=e[1], org=e[2], pk=e[3], pki=j, touched=False, cx=None, t0=e[0], done=False)
        # manage open position
        if pos != 0:
            hit_s = (l[j] <= st) if pos == 1 else (h[j] >= st)
            hit_t = (h[j] >= tp) if pos == 1 else (l[j] <= tp)
            if hit_s or hit_t:
                if hit_s:
                    xp = o[j] if ((pos == 1 and o[j] < st) or (pos == -1 and o[j] > st)) else st
                else:
                    xp = o[j] if ((pos == 1 and o[j] > tp) or (pos == -1 and o[j] < tp)) else tp
                pts = (xp - en) * pos - COST
                trades.append((et, t[j], pos, en, xp, R0, pts, pts / R0))
                pos = 0; leg = None
            continue
        if leg is None or leg['done']: continue
        d = leg['d']
        if t[j] - leg['t0'].to_datetime64() > exp_ns: leg = None; continue
        # invalidation
        if (d == 1 and c[j] < leg['org']) or (d == -1 and c[j] > leg['org']): leg = None; continue
        if not leg['touched']:
            if (d == 1 and h[j] > leg['pk']) or (d == -1 and l[j] < leg['pk']):
                leg['pk'] = h[j] if d == 1 else l[j]; leg['pki'] = j
            mid = (leg['org'] + leg['pk']) / 2
            if (d == 1 and l[j] <= mid) or (d == -1 and h[j] >= mid):
                leg['touched'] = True; leg['mid'] = mid; leg['cx'] = l[j] if d == 1 else h[j]
                if trig == 'LIMIT':
                    en = min(o[j], mid) if d == 1 else max(o[j], mid)
                    st = leg['org']; R0 = abs(en - st)
                    if R0 < MINR: leg = None; continue
                    tp = en + d * (2 * R0 if tgt == '2R' else 3 * R0 if tgt == '3R' else abs(leg['pk'] - en))
                    if tgt == 'PEAK' and abs(leg['pk'] - en) < R0 * 0.5: leg = None; continue
                    pos = d; et = t[j]; leg['done'] = True
                    # same-bar stop check
                    if (d == 1 and l[j] <= st) or (d == -1 and h[j] >= st):
                        pts = (st - en) * d - COST; trades.append((et, t[j], d, en, st, R0, pts, pts / R0)); pos = 0; leg = None
                continue
            continue
        # touched: update correction extreme
        leg['cx'] = min(leg['cx'], l[j]) if d == 1 else max(leg['cx'], h[j])
        fire = False
        if trig == 'BOS':
            sw = lsh if d == 1 else lsl
            if sw is not None and sw[0] >= leg['pki'] and ((d == 1 and c[j] > sw[1]) or (d == -1 and c[j] < sw[1])): fire = True
        elif trig == 'ENGULF':
            if j > 0 and ((d == 1 and c[j] > h[j-1] and c[j] > o[j]) or (d == -1 and c[j] < l[j-1] and c[j] < o[j])): fire = True
        if fire:
            en = c[j]; st = leg['cx'] - 0.25 * d; R0 = abs(en - st)
            if R0 < MINR or (d == 1 and en >= leg['pk']) or (d == -1 and en <= leg['pk']): continue
            tp = en + d * (2 * R0 if tgt == '2R' else 3 * R0 if tgt == '3R' else abs(leg['pk'] - en))
            if tgt == 'PEAK' and abs(leg['pk'] - en) < R0 * 0.5: continue
            pos = d; et = t[j + 1] if j + 1 < len(t) else t[j]; leg['done'] = True
    T = pd.DataFrame(trades, columns=['entry_t', 'exit_t', 'dir', 'e', 'x', 'R0', 'pts', 'R'])
    T['y'] = pd.to_datetime(T.entry_t).dt.year
    return (htf, ltf, trig, tgt, sym), T

if __name__ == '__main__':
    syms = sys.argv[2].split(',')
    for sym in syms:
        df = pd.read_csv(f'/home/claude/data/{sym}1M_1m.csv')
        idx = pd.to_datetime(df.t, unit='s', utc=True).dt.tz_convert('America/New_York').dt.tz_localize(None)
        m1 = pd.DataFrame({'o': df.o.values, 'h': df.h.values, 'l': df.l.values, 'c': df.c.values}, index=idx)
        m1 = m1[~m1.index.duplicated()].sort_index()
        pickle.dump(m1, open(f'/home/claude/bt/icc_m1_{sym}.pkl', 'wb'))
    jobs = [(a, b, tr, tg, sym) for sym in syms for a, b in [('4h', '15min'), ('1h', '5min'), ('15min', '1min')]
            for tr in ['BOS', 'ENGULF', 'LIMIT'] for tg in ['2R', '3R', 'PEAK']]
    with Pool(int(sys.argv[1])) as P:
        res = dict(P.map(run, jobs))
    pickle.dump(res, open(f'/home/claude/bt/icc_res_{"_".join(syms)}.pkl', 'wb'))
    print('done', len(res))
