"""Asia ATM v2: after 8 PM ET only. Range sweep -> needs CISD + IFVG before entry.
Bearish (high swept):
  CISD  = a candle closes below the open of the first candle in the up-run (consecutive bullish candles)
          that made the sweep high.
  IFVG  = a bullish FVG (low[k] > high[k-2]) formed within LOOK bars before/at the sweep, and price
          closes below its bottom (high[k-2]) -> inverted.
  Entry = next bar open once both are true (any order), still inside entry window.
  Stop  = sweep high + buffer.  Target = other side of range / mid / 2R.  Flat at exit time.
Bullish mirrors it."""
import sys; sys.path.insert(0, '/home/claude/bt')
from atm import data, W, COSTS, BUF
from engine import *

LOOK = 12

def run(sym, tf, rs, re_, es, ee, ex, tgt='opp', rr=2.0, need=('cisd', 'ifvg'), stopm='sweep'):
    df = data(sym, tf)
    o, h, l, c, w, td = df.o.values, df.h.values, df.l.values, df.c.values, df.w.values, df.td.values
    out = []
    for day, g in df.groupby('td', sort=False):
        idx = g.index.values; ww = w[idx]
        rm = (ww >= rs) & (ww < re_)
        if rm.sum() == 0: continue
        H, L = h[idx[rm]].max(), l[idx[rm]].min()
        win = idx[(ww >= es) & (ww < ee)]
        if len(win) == 0: continue
        state = {1: None, -1: None}   # per direction: dict(ext, sweep_i)
        trade = None
        for i in win:
            if i + 1 >= len(df) or td[i + 1] != day: break
            # update sweeps
            if h[i] > H:
                s = state[-1]
                if s is None or h[i] > s['ext']: state[-1] = dict(ext=h[i], si=i)
            if l[i] < L:
                s = state[1]
                if s is None or l[i] < s['ext']: state[1] = dict(ext=l[i], si=i)
            for d in (-1, 1):
                s = state[d]
                if s is None: continue
                si = s['si']
                if d == -1:
                    # CISD: open of first candle in bullish run ending at/just before sweep candle
                    k = si
                    while k > 0 and c[k] <= o[k] and k > si - 3: k -= 1   # sweep candle may be bearish wick
                    run_start = k
                    while run_start - 1 > 0 and c[run_start - 1] > o[run_start - 1]: run_start -= 1
                    cisd_lvl = o[run_start]
                    cisd = any(c[m] < cisd_lvl for m in range(si, i + 1))
                    # IFVG: bullish FVG in [si-LOOK, si], inverted by a close below its bottom after si
                    ifvg = False; ztop = None
                    for k2 in range(si, max(2, si - LOOK) - 1, -1):
                        if l[k2] > h[k2 - 2]:
                            bot = h[k2 - 2]
                            if any(c[m] < bot for m in range(max(k2 + 1, si), i + 1)): ifvg = True; ztop = l[k2]; break
                    stop = s['ext'] + BUF[sym] if stopm == 'sweep' or ztop is None else ztop + BUF[sym]
                else:
                    k = si
                    while k > 0 and c[k] >= o[k] and k > si - 3: k -= 1
                    run_start = k
                    while run_start - 1 > 0 and c[run_start - 1] < o[run_start - 1]: run_start -= 1
                    cisd_lvl = o[run_start]
                    cisd = any(c[m] > cisd_lvl for m in range(si, i + 1))
                    ifvg = False; zbot = None
                    for k2 in range(si, max(2, si - LOOK) - 1, -1):
                        if h[k2] < l[k2 - 2]:
                            top = l[k2 - 2]
                            if any(c[m] > top for m in range(max(k2 + 1, si), i + 1)): ifvg = True; zbot = h[k2]; break
                    stop = s['ext'] - BUF[sym] if stopm == 'sweep' or zbot is None else zbot - BUF[sym]
                ok = ('cisd' not in need or cisd) and ('ifvg' not in need or ifvg)
                if not ok: continue
                e = o[i + 1]; R = (e - stop) * d
                if R <= 0: state[d] = None; continue
                t = (H if d == 1 else L) if tgt == 'opp' else ((H + L) / 2 if tgt == 'mid' else e + d * rr * R)
                if (t - e) * d <= 0: state[d] = None; continue
                trade = (i + 1, d, e, stop, t, R); break
            if trade: break
        if not trade: continue
        j, d, e, stop, t, R = trade; res = None; k = j
        while k < len(df) and td[k] == day:
            if w[k] >= ex and k > j: res = o[k]; break
            if d == 1:
                if l[k] <= stop: res = min(stop, o[k]); break
                if h[k] >= t: res = max(t, o[k]) if k > j else t; break
            else:
                if h[k] >= stop: res = max(stop, o[k]); break
                if l[k] <= t: res = min(t, o[k]) if k > j else t; break
            k += 1
        if res is None: res = c[k - 1]
        pts = (res - e) * d - COSTS[sym]
        out.append(dict(td=day, d=d, entry=e, risk=R, pts=pts, R=pts / R))
    return pd.DataFrame(out)

if __name__ == '__main__':
    pd.set_option('display.width', 260)
    rows = []
    ranges = {'range 6-8 PM': ('18:00', '20:00'), 'range 7-8 PM': ('19:00', '20:00'), 'range 6-7 PM': ('18:00', '19:00')}
    windows = {'entry 8-11 PM, flat 1 AM': ('20:00', '23:00', '1:00'), 'entry 8 PM-1 AM, flat 3 AM': ('20:00', '1:00', '3:00')}
    for (rn, (a, b)), (wn, (es, ee, ex)) in [(r, w) for r in ranges.items() for w in windows.items()]:
        for sym in ['MGC1', 'MNQ1', 'MES1']:
            for tf in ['5m', '15m', '30m', '1h']:
                for tgt in ['opp', 'rr', 'mid']:
                    t = run(sym, tf, W(a), W(b), W(es), W(ee), W(ex), tgt=tgt)
                    if len(t) == 0: continue
                    dol = t.pts.sum()
                    rows.append(dict(setup=f'{rn} | {wn}', sym=sym, tf=tf, tgt=tgt, n=len(t), win=round((t.pts > 0).mean() * 100),
                                     avgR=round(t.R.mean(), 3), pts=round(dol, 1)))
    r = pd.DataFrame(rows); r.to_csv('atm2_results.csv', index=False)
    print(r.pivot_table(index=['setup', 'tgt'], columns=['sym', 'tf'], values='avgR').round(2).to_string())
    print(r.pivot_table(index=['setup'], columns=['sym', 'tf'], values='n', aggfunc='max').to_string())
    print('\nmean avgR by tf/sym'); print(r.pivot_table(index='tf', columns='sym', values='avgR').round(3))
