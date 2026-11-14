"""ATM-style liquidity sweep reversal.
Range = high/low of [rs, re). During entry window [es, ee): price sweeps one side (trades beyond it) and a bar
CLOSES back inside the range -> enter opposite at next bar open. Stop beyond sweep extreme (+buf), target opposite
side / mid / rr. Flat at exit time. Times in minutes after 18:00 ET (w)."""
import sys; sys.path.insert(0, '/home/claude/bt')
from engine import *
COSTS = {'MNQ1': 1.0, 'MES1': 0.5, 'MGC1': 0.3}
BUF = {'MNQ1': 2.0, 'MES1': 0.5, 'MGC1': 0.5}

def wrap(hm):
    m = (hm // 100) * 60 + hm % 100; return (m - 18 * 60) % (24 * 60)
def W(hhmm):  # '19:30' -> w
    h, m = map(int, hhmm.split(':')); return ((h * 60 + m) - 18 * 60) % 1440

_cache = {}
def data(sym, tf):
    k = (sym, tf)
    if k not in _cache:
        df = load(f'{sym}_{tf}'); df['w'] = df.hm.apply(wrap); _cache[k] = df
    return _cache[k]

def run(sym, tf, rs, re_, es, ee, ex, tgt='opp', rr=2.0, min_rng=0.0):
    df = data(sym, tf)
    o, h, l, c, w, td = df.o.values, df.h.values, df.l.values, df.c.values, df.w.values, df.td.values
    out = []
    for day, g in df.groupby('td', sort=False):
        idx = g.index.values; ww = w[idx]
        rmask = (ww >= rs) & (ww < re_)
        if rmask.sum() == 0: continue
        H, L = h[idx[rmask]].max(), l[idx[rmask]].min(); rng = H - L
        if rng <= min_rng: continue
        hi_sw = lo_sw = False; ext_hi = -1e18; ext_lo = 1e18
        trade = None
        for i in idx[(ww >= es) & (ww < ee)]:
            if h[i] > H: hi_sw = True; ext_hi = max(ext_hi, h[i])
            if l[i] < L: lo_sw = True; ext_lo = min(ext_lo, l[i])
            if i + 1 >= len(df) or td[i + 1] != day: break
            if hi_sw and c[i] < H and c[i] > L:
                d = -1; stop = ext_hi + BUF[sym]
            elif lo_sw and c[i] > L and c[i] < H:
                d = 1; stop = ext_lo - BUF[sym]
            else:
                continue
            e = o[i + 1]; R = (e - stop) * d
            if R <= 0: break
            if tgt == 'opp': t = H if d == 1 else L
            elif tgt == 'mid': t = (H + L) / 2
            else: t = e + d * rr * R
            if (t - e) * d <= 0: break
            trade = (i + 1, d, e, stop, t, R); break
        if trade is None: continue
        j, d, e, stop, t, R = trade
        res = None; k = j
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
        out.append(dict(td=day, d=d, entry=e, risk=R, pts=pts, R=pts / R, rng=rng))
    return pd.DataFrame(out)

MODELS = {
    # name: (range start, range end, entry start, entry end, flat)
    'NY ATM (Chermane): range 7:00-9:30, entry 9:30-10:30, flat 11:30': ('7:00', '9:30', '9:30', '10:30', '11:30'),
    'NY ATM, entry to 11:30, flat 12:00':                               ('7:00', '9:30', '9:30', '11:30', '12:00'),
    'Asia ATM: range 18:00-19:00, entry 19:00-21:00, flat 23:00':       ('18:00', '19:00', '19:00', '21:00', '23:00'),
    'Asia ATM: range 18:00-20:00, entry 20:00-22:00, flat 0:00':        ('18:00', '20:00', '20:00', '22:00', '0:00'),
    'Asia ATM: range 18:00-20:00, entry 20:00-0:00, flat 2:00':         ('18:00', '20:00', '20:00', '0:00', '2:00'),
    'Asia ATM: range 19:00-20:00, entry 20:00-23:00, flat 2:00':        ('19:00', '20:00', '20:00', '23:00', '2:00'),
    'Asia range 18:00-0:00, London sweep entry 0:00-3:00, flat 5:00':   ('18:00', '0:00', '0:00', '3:00', '5:00'),
}

if __name__ == '__main__':
    pd.set_option('display.width', 260)
    rows = []
    for name, (a, b, c_, d_, e_) in MODELS.items():
        for sym in ['MGC1', 'MNQ1', 'MES1']:
            for tf in ['5m', '15m', '30m', '1h']:
                if tf == '1h' and (name.startswith('NY')): continue
                for tgt in ['opp', 'mid', 'rr']:
                    t = run(sym, tf, W(a), W(b), W(c_), W(d_), W(e_) if W(e_) > W(d_) else 1439, tgt=tgt)
                    if len(t) < 10: continue
                    rows.append(dict(model=name, sym=sym, tf=tf, tgt=tgt, n=len(t), win=round((t.pts > 0).mean() * 100),
                                     avgR=round(t.R.mean(), 3), PF=round(t[t.pts > 0].pts.sum() / max(1e-9, -t[t.pts <= 0].pts.sum()), 2),
                                     days=f'{t.td.iloc[0]}..{t.td.iloc[-1]}'))
    r = pd.DataFrame(rows); r.to_csv('atm_results.csv', index=False)
    print(r.pivot_table(index=['model', 'tgt'], columns=['sym', 'tf'], values='avgR').round(2).to_string())
    print(r.pivot_table(index=['model'], columns=['sym', 'tf'], values='n', aggfunc='max').to_string())
