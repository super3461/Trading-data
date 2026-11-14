from engine import *
import itertools, sys
TF = sys.argv[1] if len(sys.argv) > 1 else 'MNQ1_30m'
df = load(TF)
step = int(TF.split('_')[1].replace('m', ''))
SPLIT = '2026-06-15'
# HTF trend from 4h
h4 = load(TF.split('_')[0] + '_4h'); h4['ema'] = h4.c.ewm(span=50).mean()
h4['bull'] = h4.c > h4.ema
h4s = h4[['dt', 'bull', 'c', 'ema']].rename(columns={'c': 'c4'})
df['dt']=df.dt.astype('datetime64[ns, America/New_York]'); h4s=h4s.assign(dt=(h4s.dt + pd.Timedelta(hours=4)).astype('datetime64[ns, America/New_York]'))
df = pd.merge_asof(df.sort_values('dt'), h4s.sort_values('dt'), on='dt', direction='backward')
df['td'] = (df.dt + pd.Timedelta(hours=6)).dt.date
rth_close = df[df.hm == 1600 - step].set_index('td').c  # last RTH bar close (15:30 bar)
mid_open = df[df.hm == 0].set_index('td').o
rows = []
days = list(df.groupby('td'))

def orb(or_end, mode, rr, filt, exit_hm=1555, last_entry=1200):
    sigs = []
    for day, g in days:
        orb_ = g[(g.hm >= 930) & (g.hm < or_end)]
        if len(orb_) == 0: continue
        H, L = orb_.h.max(), orb_.l.min()
        after = g[(g.hm >= or_end) & (g.hm < last_entry)]
        for idx in after.index:
            b = df.loc[idx]
            d = 1 if b.c > H else (-1 if b.c < L else 0)
            if d == 0: continue
            if filt == 'htf' and (b.bull != (d == 1)): break
            if filt == 'mid' and day in mid_open.index and ((b.c > mid_open[day]) != (d == 1)): break
            if idx + 1 >= len(df): break
            e = df.o[idx + 1]
            stop = (L if d == 1 else H) if mode == 'opp' else (H + L) / 2
            R = (e - stop) * d
            if R <= 0: break
            sigs.append(dict(i=idx + 1, d=d, stop=stop, target=e + d * rr * R if rr else None, exit_hm=exit_hm))
            break
    return sigs

for oe, mode, rr, f in itertools.product([1000, 1030] if step == 30 else [945, 1000, 1030], ['opp', 'mid'], [None, 1, 2], ['none', 'htf', 'mid']):
    rows.append(stats(sim(df, orb(oe, mode, rr, f)), f'ORB {oe} stop={mode} rr={rr} f={f}', SPLIT))

# HTF-trend NY FVG: take first FVG in 4h direction between 9:30 and 11:30
def nyfvg(win=(930, 1130), rr=2, entry='ce', filt='htf', exit_hm=1555):
    o, h, l, c = df.o.values, df.h.values, df.l.values, df.c.values
    sigs = []
    for day, g in days:
        idxs = g[(g.hm >= win[0]) & (g.hm < win[1])].index
        for i in idxs:
            if i < 2: continue
            if filt == 'htf': want = 1 if df.bull[i] else -1
            elif filt == 'mid': want = 1 if (day in mid_open.index and c[i] > mid_open[day]) else -1
            else: want = 0
            if l[i] > h[i-2] and want in (0, 1):
                top, bot = l[i], h[i-2]; e = top if entry == 'edge' else (top + bot) / 2; stop = l[i-2] if entry != 'tight' else bot - 2
                if entry == 'tight': e = top
                sigs.append(dict(i=i+1, d=1, entry=e, limit=True, stop=stop, target=e + rr*(e-stop), exit_hm=exit_hm, expire_hm=1300)); break
            if h[i] < l[i-2] and want in (0, -1):
                bot, top = h[i], l[i-2]; e = bot if entry == 'edge' else (top + bot) / 2; stop = h[i-2] if entry != 'tight' else top + 2
                if entry == 'tight': e = bot
                sigs.append(dict(i=i+1, d=-1, entry=e, limit=True, stop=stop, target=e - rr*(stop-e), exit_hm=exit_hm, expire_hm=1300)); break
    return sigs

for rr, en, f in itertools.product([1, 2, 3], ['ce', 'edge', 'tight'], ['htf', 'mid', 'none']):
    rows.append(stats(sim(df, nyfvg(rr=rr, entry=en, filt=f)), f'NYFVG rr={rr} {en} f={f}', SPLIT))

# Gap fade: RTH open vs prior RTH close
def gap(minpct, maxpct, mode, stopmult=1.0):
    sigs = []
    tds = sorted(rth_close.index)
    prev = {tds[k]: rth_close[tds[k-1]] for k in range(1, len(tds))}
    for day, g in days:
        if day not in prev: continue
        k = g.index[g.hm == 930]
        if not len(k): continue
        k = k[0]; op = df.o[k]; pc = prev[day]; gp = (op - pc) / pc * 100
        if not (minpct <= abs(gp) < maxpct): continue
        d = -1 if gp > 0 else 1
        if mode == 'go': d = -d
        gsz = abs(op - pc)
        stop = op - d * gsz * stopmult
        tgt = pc if mode == 'fade' else op + d * gsz
        sigs.append(dict(i=k, d=d, stop=stop, target=tgt, exit_hm=1555))
    return sigs

for mn, mx, m, sm in itertools.product([0.1, 0.3, 0.6], [0.3, 0.6, 2.0], ['fade', 'go'], [1.0, 1.5]):
    if mn >= mx: continue
    rows.append(stats(sim(df, gap(mn, mx, m, sm)), f'GAP {mn}-{mx}% {m} stop{sm}', SPLIT))

r = pd.DataFrame(rows)
pd.set_option('display.width', 250)
r.to_csv(f'{TF}_intra.csv')
print(r.sort_values('avgR', ascending=False).head(25).to_string())
print('median avgR', r.avgR.median())
