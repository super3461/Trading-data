"""Candle Range Theory tester on 1h bars with custom HTF candles.
C1 = range candle, C2 sweeps exactly one side and closes back inside, trade in C3 toward the opposite side."""
from engine import *
import itertools, sys
pd.set_option('display.width', 250)
COSTS = {'MNQ1': 1.0, 'MES1': 0.5, 'MGC1': 0.3}

def build(df, K, A):
    loc = df.dt.dt.tz_localize(None)
    hrs = ((loc - pd.Timestamp('2020-01-01')).dt.total_seconds() // 3600).astype(int)
    df = df.copy(); df['b'] = (hrs - A) // K
    g = df.groupby('b').agg(o=('o', 'first'), h=('h', 'max'), l=('l', 'min'), c=('c', 'last'),
                            n=('o', 'size'), i0=('o', lambda s: s.index[0]), start=('dt', 'first'))
    return df, g

def run(sym, K, A, entry='open', tgt='opp', hold=None, buf=0.0, filt=None, slots=None, tf='1h'):
    df = load(sym + '_' + tf)
    bph = {'1h': 1, '30m': 2, '15m': 4, '5m': 12}[tf]
    df, g = build(df, K, A)
    o, h, l, c = df.o.values, df.h.values, df.l.values, df.c.values
    gb = g.index.values; gs = set(gb)
    hold = (hold or K) * bph
    out = []
    for b in gb:
        if b + 1 not in gs or b + 2 not in gs: continue
        c1, c2, c3 = g.loc[b], g.loc[b + 1], g.loc[b + 2]
        if c1.n < (K - 1) * bph or c2.n < (K - 1) * bph or c3.n < 1: continue
        if slots is not None and c3.start.hour not in slots: continue
        swept_hi = c2.h > c1.h; swept_lo = c2.l < c1.l
        if swept_hi == swept_lo: continue                 # inside bar or double purge
        if not (c1.l < c2.c < c1.h): continue            # must close back inside
        d = -1 if swept_hi else 1
        rng = c1.h - c1.l
        if filt == 'doji' and abs(c1.c - c1.o) > 0.5 * rng: continue
        if filt == 'bigsweep' and (c2.h - c1.h if d == -1 else c1.l - c2.l) < 0.1 * rng: continue
        stop = (c2.h + buf) if d == -1 else (c2.l - buf)
        target = (c1.l if d == -1 else c1.h) if tgt == 'opp' else ((c1.h + c1.l) / 2 if tgt == 'mid' else None)
        i = int(c3.i0)
        j_end = i + hold  # bars allowed
        j = i
        if entry == 'open':
            e = o[i]
        elif entry == 'cisd':  # first LTF (1h) close beyond prior bar in trade direction, enter next open
            e = None
            # include the c2 last bar as reference
            while j < min(j_end, len(df) - 1):
                if (d == 1 and c[j] > h[j - 1]) or (d == -1 and c[j] < l[j - 1]):
                    j += 1; e = o[j]; break
                if (d == 1 and l[j] <= stop) or (d == -1 and h[j] >= stop): break
                j += 1
            if e is None: continue
        if (e - stop) * d <= 0: continue
        if target is not None and (target - e) * d <= 0: continue
        R = (e - stop) * d
        res = None; k = j
        while k < len(df) and k < j_end + (j - i):
            if d == 1:
                if l[k] <= stop: res = min(stop, o[k]); break
                if target is not None and h[k] >= target: res = max(target, o[k]) if k > j else target; break
            else:
                if h[k] >= stop: res = max(stop, o[k]); break
                if target is not None and l[k] <= target: res = min(target, o[k]) if k > j else target; break
            k += 1
        if res is None: res = c[min(k, len(df)) - 1]
        pts = (res - e) * d - COSTS[sym]
        out.append(dict(td=df.td[j], slot=int(c3.start.hour), d=d, risk=R, pts=pts, R=pts / R))
    return pd.DataFrame(out)

if __name__ == '__main__':
    rows = []
    for sym in ['MNQ1', 'MES1', 'MGC1']:
        for (K, A), entry, tgt, filt in itertools.product([(4, 2), (4, 1), (1, 0)], ['open', 'cisd'], ['opp', 'mid'], [None, 'doji']):
            for hold in ([K] if K == 4 else [1, 3]):
                t = run(sym, K, A, entry, tgt, hold=hold, filt=filt)
                if not len(t): continue
                for slot, gg in t.groupby('slot'):
                    s = stats(gg.assign(td=gg.td), '', '2026-01-01')
                    rows.append(dict(sym=sym, K=K, A=A, entry=entry, tgt=tgt, filt=filt, hold=hold, slot=slot,
                                     n=s['n'], win=s['win'], avgR=s['avgR'], PF=s['PF'], IS=s['IS_avgR'], OOS=s['OOS_avgR']))
    r = pd.DataFrame(rows); r.to_csv('crt_results.csv', index=False)
    print(r.groupby(['sym', 'K', 'A']).avgR.describe().round(3))
