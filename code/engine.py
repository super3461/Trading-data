import pandas as pd, numpy as np

COST = 1.0  # points per round trip (MNQ: ~$1.2 comm + ~1-2 ticks slippage)

def load(name):
    df = pd.read_csv(f'/home/claude/data/{name}.csv')
    df['dt'] = pd.to_datetime(df.t, unit='s', utc=True).dt.tz_convert('America/New_York')
    df['td'] = (df.dt + pd.Timedelta(hours=6)).dt.date          # trading day (18:00 start)
    df['hm'] = df.dt.dt.hour * 100 + df.dt.dt.minute
    df = df.reset_index(drop=True)
    return df

def sim(df, sigs, cost=COST):
    """sigs: list of dicts with i (bar index where order becomes active), d (+1/-1),
    entry (price; None = market at open of bar i), limit (bool), stop, target (None ok),
    exit_hm (flatten at open of first bar with hm>=exit_hm on same td), expire_hm (limit cancel)."""
    o, h, l, c = df.o.values, df.h.values, df.l.values, df.c.values
    hm, td = df.hm.values, df.td.values
    out = []
    n = len(df)
    for s in sigs:
        i, d, stop, tgt = s['i'], s['d'], s['stop'], s.get('target')
        lim = s.get('limit', False)
        ex = s.get('exit_hm', 1600); exp = s.get('expire_hm', ex)
        day = td[i]
        entry = None; j = i
        # fill
        while j < n and td[j] == day:
            if hm[j] >= exp and not (j == i and not lim):
                break
            if not lim:
                entry = o[i]; break
            p = s['entry']
            if (d == 1 and l[j] <= p) or (d == -1 and h[j] >= p):
                entry = min(p, o[j]) if d == 1 else max(p, o[j]); break
            j += 1
        if entry is None:
            continue
        risk = (entry - stop) * d
        if risk <= 0:
            continue
        res = None; k = j
        while k < n:
            if td[k] != day or (hm[k] >= ex and k > j):
                res = o[k] if td[k] == day else c[k-1]; break
            if d == 1:
                if l[k] <= stop: res = min(stop, o[k]) if k > j else stop; break
                if tgt is not None and h[k] >= tgt and (k > j or c[k] >= tgt): res = max(tgt, o[k]) if k > j else tgt; break
            else:
                if h[k] >= stop: res = max(stop, o[k]) if k > j else stop; break
                if tgt is not None and l[k] <= tgt and (k > j or c[k] <= tgt): res = min(tgt, o[k]) if k > j else tgt; break
            k += 1
        if res is None:
            res = c[n-1]
        pts = (res - entry) * d - cost
        out.append(dict(dt=df.dt[j], td=day, d=d, entry=entry, stop=stop, exit=res,
                        risk=risk, pts=pts, R=pts / risk, tag=s.get('tag', '')))
    return pd.DataFrame(out)

def stats(t, label='', split=None):
    if len(t) == 0:
        return dict(label=label, n=0)
    w = t[t.pts > 0]; L = t[t.pts <= 0]
    pf = w.pts.sum() / max(1e-9, -L.pts.sum())
    eq = t.pts.cumsum(); dd = (eq - eq.cummax()).min()
    r = dict(label=label, n=len(t), win=round(len(w)/len(t)*100, 1), avgR=round(t.R.mean(), 3),
             PF=round(pf, 2), pts=round(t.pts.sum(), 1), avg_pts=round(t.pts.mean(), 2),
             maxDD=round(dd, 1), avg_risk=round(t.risk.mean(), 1))
    if split is not None:
        a = t[pd.to_datetime(t.td) < pd.Timestamp(split)]; b = t[pd.to_datetime(t.td) >= pd.Timestamp(split)]
        r['IS_avgR'] = round(a.R.mean(), 3) if len(a) else None
        r['OOS_avgR'] = round(b.R.mean(), 3) if len(b) else None
        r['OOS_n'] = len(b)
    return r

def daily_levels(df):
    """per trading day: prior day RTH-agnostic high/low (full session), midnight open, etc."""
    g = df.groupby('td').agg(H=('h', 'max'), L=('l', 'min'), O=('o', 'first'), C=('c', 'last'))
    g['PDH'] = g.H.shift(1); g['PDL'] = g.L.shift(1); g['PDC'] = g.C.shift(1)
    return g

def sim_bars(df, sigs, cost=COST, max_bars=50):
    """multi-day: limit or market; exit at stop/target or after max_bars from fill (close)."""
    o, h, l, c = df.o.values, df.h.values, df.l.values, df.c.values
    n = len(df); out = []
    busy_until = -1
    for s in sorted(sigs, key=lambda x: x['i']):
        i, d, stop, tgt = s['i'], s['d'], s['stop'], s.get('target')
        if i <= busy_until or i >= n: continue
        exp = s.get('expire', 10)
        entry = None; j = i
        if not s.get('limit'):
            entry = o[i]
        else:
            p = s['entry']
            while j < n and j < i + exp:
                if (d == 1 and l[j] <= p) or (d == -1 and h[j] >= p):
                    entry = min(p, o[j]) if d == 1 else max(p, o[j]); break
                j += 1
        if entry is None: continue
        risk = (entry - stop) * d
        if risk <= 0: continue
        res = None; k = j
        while k < n:
            if k - j >= max_bars: res = o[k]; break
            if d == 1:
                if l[k] <= stop: res = min(stop, o[k]) if k > j else stop; break
                if tgt is not None and h[k] >= tgt and (k > j or c[k] >= tgt): res = max(tgt, o[k]) if k > j else tgt; break
            else:
                if h[k] >= stop: res = max(stop, o[k]) if k > j else stop; break
                if tgt is not None and l[k] <= tgt and (k > j or c[k] <= tgt): res = min(tgt, o[k]) if k > j else tgt; break
            k += 1
        if res is None: res = c[n-1]; k = n-1
        busy_until = k
        pts = (res - entry) * d - cost
        out.append(dict(dt=df.dt[j], td=df.td[j], d=d, entry=entry, stop=stop, exit=res, bars=k-j,
                        risk=risk, pts=pts, R=pts/risk, tag=s.get('tag', '')))
    return pd.DataFrame(out)

def atr(df, n=14):
    tr = np.maximum(df.h - df.l, np.maximum(abs(df.h - df.c.shift()), abs(df.l - df.c.shift())))
    return tr.rolling(n).mean()
