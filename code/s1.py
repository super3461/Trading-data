from engine import *
import itertools, sys
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)

TF = sys.argv[1] if len(sys.argv) > 1 else 'MNQ1_1h'
df = load(TF)
lv = daily_levels(df)
SPLIT = '2026-01-01' if '1h' in TF else '2026-09-20'
rows = []

def sessrange(df, start, end):
    """high/low per td for bars with hm in [start,end) where session may wrap midnight (start>end)"""
    if start < end: m = (df.hm >= start) & (df.hm < end)
    else: m = (df.hm >= start) | (df.hm < end)
    return df[m].groupby('td').agg(h=('h', 'max'), l=('l', 'min'))

asia = sessrange(df, 2000, 0)
lon = sessrange(df, 200, 500)
mid_open = df[df.hm == 0].set_index('td').o

# ---------- S1: PDH/PDL turtle soup in NY AM ----------
def s1(win_start, win_end, tgt_mode, rr=2.0, buf=2.0, exit_hm=1600, lvl='PD'):
    sigs = []
    for day, g in df[(df.hm >= win_start) & (df.hm < win_end)].groupby('td'):
        if day not in lv.index or pd.isna(lv.loc[day, 'PDH']): continue
        if lvl == 'PD': H, Lo = lv.loc[day, 'PDH'], lv.loc[day, 'PDL']
        elif lvl == 'ASIA':
            if day not in asia.index: continue
            H, Lo = asia.loc[day, 'h'], asia.loc[day, 'l']
        elif lvl == 'LON':
            if day not in lon.index: continue
            H, Lo = lon.loc[day, 'h'], lon.loc[day, 'l']
        # the levels must not already be taken before window
        pre = df[(df.td == day) & (df.index < g.index[0])]
        if lvl in ('PD',):
            if len(pre) and (pre.h.max() > H or pre.l.min() < Lo): pass
        done = False
        for idx in g.index:
            if done: break
            b = df.loc[idx]
            if idx + 1 >= len(df): break
            ext_hi = df.loc[g.index[0]:idx, 'h'].max(); ext_lo = df.loc[g.index[0]:idx, 'l'].min()
            if b.h > H and b.c < H:
                stop = ext_hi + buf; e = df.o[idx+1]; R = stop - e
                t = {'rr': e - rr*R, 'opp': Lo, 'eod': None}[tgt_mode]
                if t is not None and t >= e: t = e - rr*R
                sigs.append(dict(i=idx+1, d=-1, stop=stop, target=t, exit_hm=exit_hm)); done = True
            elif b.l < Lo and b.c > Lo:
                stop = ext_lo - buf; e = df.o[idx+1]; R = e - stop
                t = {'rr': e + rr*R, 'opp': H, 'eod': None}[tgt_mode]
                if t is not None and t <= e: t = e + rr*R
                sigs.append(dict(i=idx+1, d=1, stop=stop, target=t, exit_hm=exit_hm)); done = True
    return sigs

for lvl, (ws, we), tm in itertools.product(['PD', 'ASIA', 'LON'], [(800, 1100), (930, 1130), (900, 1200), (1300, 1500)], ['rr', 'opp', 'eod']):
    t = sim(df, s1(ws, we, tm, lvl=lvl))
    rows.append(stats(t, f'S1 soup {lvl} {ws}-{we} {tm}', SPLIT))

# ---------- S1b: breakout continuation instead of fade (close beyond level) ----------
def s1b(win_start, win_end, lvl, rr=1.5, exit_hm=1600):
    sigs = []
    for day, g in df[(df.hm >= win_start) & (df.hm < win_end)].groupby('td'):
        src = {'PD': lv[['PDH', 'PDL']].rename(columns={'PDH': 'h', 'PDL': 'l'}), 'ASIA': asia, 'LON': lon}[lvl]
        if day not in src.index or pd.isna(src.loc[day, 'h']): continue
        H, Lo = src.loc[day, 'h'], src.loc[day, 'l']
        for idx in g.index:
            b = df.loc[idx]
            if idx + 1 >= len(df): break
            if b.c > H and b.o <= H:
                e = df.o[idx+1]; stop = b.l; R = e - stop
                if R <= 0: continue
                sigs.append(dict(i=idx+1, d=1, stop=stop, target=e + rr*R, exit_hm=exit_hm)); break
            if b.c < Lo and b.o >= Lo:
                e = df.o[idx+1]; stop = b.h; R = stop - e
                if R <= 0: continue
                sigs.append(dict(i=idx+1, d=-1, stop=stop, target=e - rr*R, exit_hm=exit_hm)); break
    return sigs

for lvl, (ws, we) in itertools.product(['PD', 'ASIA', 'LON'], [(800, 1100), (930, 1130), (900, 1300)]):
    t = sim(df, s1b(ws, we, lvl))
    rows.append(stats(t, f'S1b brk {lvl} {ws}-{we}', SPLIT))

# ---------- S3: midnight open / PO3 bias ----------
def s3(at_hm, mode, exit_hm=1600, stop_mode='day'):
    sigs = []
    for day, g in df.groupby('td'):
        if day not in mid_open.index: continue
        mo = mid_open[day]
        k = g.index[g.hm == at_hm]
        if not len(k): continue
        k = k[0]
        pre = df.loc[g.index[0]:k-1]
        price = df.o[k]
        d = 1 if price < mo else -1     # discount -> long (ICT: buy below midnight open on bullish day)
        if mode == 'with': d = -d
        stop = (pre.l.min() - 2) if d == 1 else (pre.h.max() + 2)
        sigs.append(dict(i=k, d=d, stop=stop, target=None, exit_hm=exit_hm))
    return sigs

for at, mode in itertools.product([800, 900, 930, 1000], ['fade', 'with']):
    if at not in df.hm.values: continue
    t = sim(df, s3(at, mode))
    rows.append(stats(t, f'S3 midnight {mode} @{at}', SPLIT))

# ---------- S2: London raid one side -> NY trades opposite (Judas) ----------
def s2(entry_hm, mode, exit_hm=1600):
    sigs = []
    for day, g in df.groupby('td'):
        if day not in asia.index or day not in lon.index: continue
        ah, al = asia.loc[day, 'h'], asia.loc[day, 'l']; lh, ll = lon.loc[day, 'h'], lon.loc[day, 'l']
        k = g.index[g.hm == entry_hm]
        if not len(k): continue
        k = k[0]
        if lh > ah and ll >= al: d = -1      # London took Asia high only -> bearish NY
        elif ll < al and lh <= ah: d = 1
        else: continue
        if mode == 'cont': d = -d
        stop = lh + 2 if d == -1 else ll - 2
        if mode == 'cont': stop = (df.loc[g.index[0]:k-1].l.min() - 2) if d == 1 else (df.loc[g.index[0]:k-1].h.max() + 2)
        sigs.append(dict(i=k, d=d, stop=stop, target=None, exit_hm=exit_hm))
    return sigs

for e, m in itertools.product([500, 800, 930, 1000] if '15m' in TF else [500, 800, 900, 1000], ['judas', 'cont']):
    t = sim(df, s2(e, m))
    rows.append(stats(t, f'S2 london {m} @{e}', SPLIT))

r = pd.DataFrame(rows)
print(r.to_string())
