from engine import *
import itertools
pd.set_option('display.width', 250)
COSTS = {'MNQ1': 1.0, 'MES1': 0.5, 'MGC1': 0.3}
rows = []

def wrap(hm):  # minutes since 18:00 for ordering overnight
    m = (hm // 100) * 60 + hm % 100
    return (m - 18 * 60) % (24 * 60)

for sym in ['MNQ1', 'MES1', 'MGC1']:
    df = load(sym + '_1h'); df['w'] = df.hm.apply(wrap); df['atr'] = atr(df, 24)
    cost = COSTS[sym]
    days = list(df.groupby('td'))
    # ---- B/C: Asia box breakout. box = [box_s, box_e) ; stop orders active [box_e, last_entry); exit at exit_w
    def box_break(box_s, box_e, last_entry, exit_w, stopm, rr, mode):
        sigs = []
        for day, g in days:
            box = g[(g.w >= box_s) & (g.w < box_e)]
            if len(box) < (box_e - box_s) // 60 - 1: continue
            H, L = box.h.max(), box.l.min(); mid = (H + L) / 2
            for idx in g.index[(g.w >= box_e) & (g.w < last_entry)]:
                b = df.loc[idx]
                up, dn = b.h > H, b.l < L
                if up and dn: break
                if not (up or dn): continue
                d = 1 if up else -1
                if mode == 'fade': d = -d
                if mode == 'break':
                    e = max(H, b.o) if d == 1 else min(L, b.o)
                    stop = (mid if stopm == 'mid' else (L if d == 1 else H))
                else:  # fade on close back inside next bar open
                    if not (L < b.c < H): break
                    if idx + 1 >= len(df): break
                    e = df.o[idx + 1]; ext = b.h if d == -1 else b.l
                    stop = ext + (2 * cost if d == -1 else -2 * cost)
                R = (e - stop) * d
                if R <= 0: break
                tgt = e + d * rr * R if rr else None
                sigs.append(dict(i=idx if mode == 'break' else idx + 1, entry_px=e, d=d, stop=stop, target=tgt, exit_w=exit_w))
                break
        return sim_w(sigs)
    def sim_w(sigs):
        o, h, l, c, w, td = df.o.values, df.h.values, df.l.values, df.c.values, df.w.values, df.td.values
        out = []
        for s in sigs:
            i, d, e, stop, tgt = s['i'], s['d'], s['entry_px'], s['stop'], s['target']
            res = None; k = i; first = True
            while k < len(df) and td[k] == td[i]:
                if w[k] >= s['exit_w'] and not first: res = o[k]; break
                if d == 1:
                    if l[k] <= stop: res = min(stop, o[k]) if not first else stop; break
                    if tgt is not None and h[k] >= tgt and (not first or c[k] >= tgt): res = tgt; break
                else:
                    if h[k] >= stop: res = max(stop, o[k]) if not first else stop; break
                    if tgt is not None and l[k] <= tgt and (not first or c[k] <= tgt): res = tgt; break
                first = False; k += 1
            if res is None: res = c[k - 1]
            R = (e - stop) * d
            out.append(dict(td=td[i], pts=(res - e) * d - cost, risk=R, R=((res - e) * d - cost) / R))
        return pd.DataFrame(out)
    # windows in minutes since 18:00: 18:00=0, 19:00=60, 20:00=120, 00:00=360, 02:00=480, 03:00=540, 08:00=840, 09:30~, 11:00=1020
    for (bs, be), (le, ex), stopm, rr, mode in itertools.product(
            [(0, 60), (0, 120), (60, 180), (120, 360), (0, 360)],
            [(360, 480), (540, 840), (840, 1020)],
            ['mid', 'opp'], [1, 2, None], ['break', 'fade']):
        if le <= be: continue
        if mode == 'fade' and stopm == 'mid': continue
        t = box_break(bs, be, le, ex, stopm, rr, mode)
        s = stats(t, f'{sym} box {bs//60+18}:00-{(be//60+18)%24}:00 entry<{(le//60+18)%24}:00 exit {(ex//60+18)%24}:00 {mode} stop={stopm} rr={rr}', '2026-01-01')
        s['sym'] = sym; s['family'] = 'asia_box_' + mode; rows.append(s)
    # ---- D: Asia mean reversion to the 18:00 open
    for at_w, ex_w, k_atr in itertools.product([120, 180, 240, 300], [480, 600], [0.5, 1.0, 1.5]):
        sigs = []
        for day, g in days:
            if not len(g) or g.w.iloc[0] != 0: continue
            o18 = g.o.iloc[0]
            kk = g.index[g.w == at_w]
            if not len(kk): continue
            kk = kk[0]; p = df.o[kk]; a = df.atr[kk]
            if np.isnan(a) or abs(p - o18) < k_atr * a: continue
            d = 1 if p < o18 else -1
            dist = abs(p - o18)
            sigs.append(dict(i=kk, entry_px=p, d=d, stop=p - d * dist, target=o18, exit_w=ex_w))
        t = sim_w(sigs)
        s = stats(t, f'{sym} asia MR @{(at_w//60+18)%24}:00 to 18:00 open, move>{k_atr}ATR exit {(ex_w//60+18)%24}:00', '2026-01-01')
        s['sym'] = sym; s['family'] = 'asia_meanrev'; rows.append(s)
        # momentum version
        sigs2 = [dict(x, d=-x['d'], stop=x['entry_px'] + x['d'] * abs(x['entry_px'] - x['target']), target=None) for x in sigs]
        t = sim_w(sigs2)
        s = stats(t, f'{sym} asia MOM @{(at_w//60+18)%24}:00 away from open, move>{k_atr}ATR exit {(ex_w//60+18)%24}:00', '2026-01-01')
        s['sym'] = sym; s['family'] = 'asia_momentum'; rows.append(s)

r = pd.DataFrame(rows); r.to_csv('asia_results.csv', index=False)
print(r.pivot_table(index='family', columns='sym', values='avgR', aggfunc=['mean', 'median', 'max']).round(3))
for fam, g in r.groupby('family'):
    print('\n==', fam); print(g.sort_values('avgR', ascending=False).head(6)[['label', 'n', 'win', 'avgR', 'PF', 'pts', 'maxDD', 'IS_avgR', 'OOS_avgR']].to_string())
