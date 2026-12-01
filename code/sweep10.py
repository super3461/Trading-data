"""10 AM range sweep model (Shaun, 2026-12-01).
Range = the 9:00-10:00 ET hourly candle ('h1') or the 9:30-10:00 opening range ('or30').
After 10:00, wait for a sweep of the range high or low, then an entry trigger back the other way:
  close  - a bar closes back inside the range
  cisd   - a bar closes through the open of the run of same-colour candles that made the sweep extreme
  ifvg   - an FVG formed in the sweep leg (within 15 bars before the extreme) is closed through
  mss    - a bar closes through the last 3-bar swing point formed before the sweep extreme
  both   - CISD and IFVG have both happened
Triggers are read on 1m or 5m bars. Entry = open of the next 1m bar after the trigger bar closes.
Stop = sweep extreme +/- 1 tick. Exits are simulated on 1m bars; same-bar stop+target counts as a stop.
Targets: opposite side of the range (skip if it's < 1R / < 1.5R away), or fixed 1R / 1.5R / 2R / 3R.
Entries 10:00 -> 11:00 or 12:00 ET; flat 13:25 ET (12:25 Texas). One trade per day.
Control 'follow': same entry bar, but trade the opposite way (with the sweep) using the same stop distance
and the same R target - checks whether the reversal direction actually matters.
Costs: 1 pt NQ, 0.5 pt ES per trade.
"""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np, pandas as pd
from load_data import load

TICK = 0.25
FLAT = 13 * 60 + 25
COST = {'NQ': 1.0, 'ES': 0.5}


def days_of(mkt):
    df = load(mkt)
    df = df[(df.m >= 540) & (df.m <= FLAT)]
    out = []
    for td, g in df.groupby('td'):
        m = g.m.values
        if (m < 600).sum() < 40 or (m >= 600).sum() < 150:
            continue
        out.append((td, m, g.o.values, g.h.values, g.l.values, g.c.values))
    return out


def bars5(m, o, h, l, c):
    """5m bars from 1m; returns arrays plus index of the last 1m bar in each 5m bar."""
    k = m // 5
    idx = np.r_[np.flatnonzero(np.diff(k)), len(k) - 1]
    st = np.r_[0, idx[:-1] + 1]
    O = o[st]; C = c[idx]
    H = np.maximum.reduceat(h, st); L = np.minimum.reduceat(l, st)
    M = k[st] * 5
    return M, O, H, L, C, idx


def find_trade(day, rng_kind, tf, trig, wend):
    td, m, o, h, l, c = day
    r0 = 540 if rng_kind == 'h1' else 570
    rm = (m >= r0) & (m < 600)
    if rm.sum() < 20:
        return None
    RH, RL = h[rm].max(), l[rm].min()
    if tf == 5:
        M, O, H, L, C, last1 = bars5(m, o, h, l, c)
    else:
        M, O, H, L, C = m, o, h, l, c
        last1 = np.arange(len(m))
    st = {-1: None, 1: None}  # -1: high swept -> short ; 1: low swept -> long
    for i in np.flatnonzero(M >= 600):
        if M[i] + tf > wend:
            break
        if H[i] > RH and (st[-1] is None or H[i] > st[-1]['ext']):
            st[-1] = dict(ext=H[i], ei=i, cisd=False, ifvg=False)
        if L[i] < RL and (st[1] is None or L[i] < st[1]['ext']):
            st[1] = dict(ext=L[i], ei=i, cisd=False, ifvg=False)
        for d in (-1, 1):
            s = st[d]
            if s is None:
                continue
            ei = s['ei']
            # CISD level: open of the run of sweep-direction candles ending at the extreme bar
            k = ei
            if d == -1:
                while k - 1 >= 0 and C[k - 1] > O[k - 1]:
                    k -= 1
                cisd_now = C[i] < O[k]
            else:
                while k - 1 >= 0 and C[k - 1] < O[k - 1]:
                    k -= 1
                cisd_now = C[i] > O[k]
            # IFVG: sweep-direction FVG within 15 bars before/at the extreme, closed through after the extreme
            ifvg_now = False
            if i > ei:
                for k2 in range(ei, max(2, ei - 15) - 1, -1):
                    if d == -1 and L[k2] > H[k2 - 2] and C[i] < H[k2 - 2]:
                        ifvg_now = True; break
                    if d == 1 and H[k2] < L[k2 - 2] and C[i] > L[k2 - 2]:
                        ifvg_now = True; break
            s['cisd'] |= cisd_now; s['ifvg'] |= ifvg_now
            if trig == 'close':
                ok = (C[i] < RH) if d == -1 else (C[i] > RL)
            elif trig == 'cisd':
                ok = cisd_now
            elif trig == 'ifvg':
                ok = ifvg_now
            elif trig == 'both':
                ok = s['cisd'] and s['ifvg'] and (cisd_now or ifvg_now)
            else:  # mss: close through the last 3-bar swing low (shorts) / high (longs) before the extreme
                ok = False
                for k3 in range(ei - 1, max(1, ei - 30), -1):
                    if k3 + 1 >= len(C):
                        continue
                    if d == -1 and L[k3] < L[k3 - 1] and L[k3] < L[k3 + 1]:
                        ok = C[i] < L[k3]; break
                    if d == 1 and H[k3] > H[k3 - 1] and H[k3] > H[k3 + 1]:
                        ok = C[i] > H[k3]; break
            if ok:
                j = last1[i] + 1  # next 1m bar
                if j >= len(m) or m[j] >= FLAT:
                    return None
                e = o[j]
                sp = s['ext'] - d * TICK
                R = (e - sp) * d
                if R <= 0:
                    st[d] = None
                    continue
                return dict(td=td, j=j, d=d, e=e, sp=sp, R=R, RH=RH, RL=RL, rr_opp=((RL if d == -1 else RH) - e) * d / R)
    return None


def exit_pts(day, t, tgt_px, d, sp):
    td, m, o, h, l, c = day
    e = t['e']
    for q in range(t['j'], len(m)):
        if m[q] >= FLAT:
            return o[q] - e if d == 1 else e - o[q], 0
        if (d == 1 and l[q] <= sp) or (d == -1 and h[q] >= sp):
            return (sp - e) * d, 0
        if tgt_px is not None and ((d == 1 and h[q] >= tgt_px) or (d == -1 and l[q] <= tgt_px)):
            return (tgt_px - e) * d, 1
    return (c[-1] - e) * d, 0


TARGETS = ['opp', 'opp_min1', 'opp_min1.5', '1R', '1.5R', '2R', '3R']


def evaluate(day, t, tgt, cost, follow=False):
    d, e, R = t['d'], t['e'], t['R']
    if follow:  # control: same entry, opposite direction, mirrored stop, same R multiple target
        d = -d; sp = e - d * R
    else:
        sp = t['sp']
    if tgt.startswith('opp'):
        if follow:
            return None
        mn = {'opp': 0, 'opp_min1': 1, 'opp_min1.5': 1.5}[tgt]
        if t['rr_opp'] <= 0 or t['rr_opp'] < mn:
            return None
        tp = t['RL'] if d == -1 else t['RH']
    else:
        tp = e + d * float(tgt[:-1]) * R
    pts, hit = exit_pts(day, t, tp, d, sp)
    return (pts - cost) / R, hit


if __name__ == '__main__':
    rows, trades = [], []
    for mkt in ['NQ', 'ES']:
        D = days_of(mkt); print(mkt, len(D), 'days', flush=True)
        for rk, tf, trig, wend in itertools.product(['h1', 'or30'], [1, 5], ['close', 'cisd', 'ifvg', 'mss', 'both'], [660, 720]):
            T = [(day, find_trade(day, rk, tf, trig, wend)) for day in D]
            T = [(a, b) for a, b in T if b]
            for tgt in TARGETS:
                for follow in ([False, True] if not tgt.startswith('opp') else [False]):
                    res = []
                    for day, t in T:
                        r = evaluate(day, t, tgt, COST[mkt], follow)
                        if r is None:
                            continue
                        res.append((t['td'], r[0], r[1], t['R'], t['d'] if not follow else -t['d']))
                    if len(res) < 30:
                        continue
                    X = pd.DataFrame(res, columns=['td', 'R', 'hit', 'risk', 'dir'])
                    X['y'] = pd.to_datetime(X.td).dt.year
                    yrs = X.groupby('y').R.sum()
                    eq = X.R.cumsum(); dd = (eq - eq.cummax()).min()
                    nyr = len(X) / 8.8
                    rows.append(dict(mkt=mkt, rng=rk, tf=f'{tf}m', trig=trig, until=f'{wend // 60}:00', tgt=tgt,
                                     side='follow' if follow else 'fade', n_yr=round(nyr), win=round((X.R > 0).mean() * 100),
                                     avgR=round(X.R.mean(), 3), t=round(X.R.mean() / X.R.std() * np.sqrt(len(X)), 2),
                                     r1822=round(X[X.y <= 2022].R.mean(), 3), r2326=round(X[X.y >= 2023].R.mean(), 3),
                                     green=f'{(yrs > 0).sum()}/{len(yrs)}', maxDD_R=round(dd, 1),
                                     usd_yr_150=round(X.R.mean() * nyr * 150), med_risk=round(X.risk.median(), 1)))
                    if not follow:
                        X['key'] = f"{mkt}|{rk}|{tf}m|{trig}|{wend}|{tgt}"; trades.append(X)
            print(mkt, rk, tf, trig, wend, len(T), flush=True)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'strategy-tests')
    pd.DataFrame(rows).to_csv(os.path.join(out, 'sweep10_results.csv'), index=False)
    pd.concat(trades).to_csv('/tmp/claude-0/-home-claude/d2155c9f-adfe-5b08-9fbb-8520827b7a33/scratchpad/sweep10_trades.csv', index=False)
    print('done')
