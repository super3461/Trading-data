import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np
for mk in ['NQ','ES']:
    d=load(mk); d['date']=d.dt.dt.date
    # RTH-ish bars by calendar date
    g=d.groupby('date')
    rows=[]
    for dt,x in g:
        x=x.set_index('m')
        rows.append(dict(date=dt,
          c1614=x.c.get(16*60+14,np.nan), c1600=x.c.get(959,np.nan),
          o930=x.o.get(570,np.nan),
          h_930_1000=x.h.loc[570:599].max() if len(x.loc[570:599]) else np.nan,
          l_930_1000=x.l.loc[570:599].min() if len(x.loc[570:599]) else np.nan,
          h_rth=x.h.loc[570:959].max(), l_rth=x.l.loc[570:959].min(),
          wd=pd.Timestamp(dt).weekday()))
    r=pd.DataFrame(rows).dropna(subset=['o930']).sort_values('date').reset_index(drop=True)
    r=r[r.wd<5].reset_index(drop=True)
    r['prev']=r.c1614.shift(1)
    r['prev']=r['prev'].fillna(r.c1600.shift(1))
    r=r.dropna(subset=['prev','h_930_1000']).copy()
    r['gap']=r.o930-r.prev; r['ce']=(r.o930+r.prev)/2
    r['hit']=(r.l_930_1000<=r.ce)&(r.h_930_1000>=r.ce)
    r['full']=(r.l_930_1000<=r.prev)&(r.h_930_1000>=r.prev)
    r['adr']=(r.h_rth-r.l_rth).rolling(20).mean().shift(1)
    r['gz']=r.gap.abs()/r.adr
    r['yr']=pd.to_datetime(r.date).dt.year
    print(f'\n=== {mk}: RTH gap CE hit by 10:00 === days={len(r)}')
    print('ALL: CE hit %.1f%%  full fill %.1f%%'%(100*r.hit.mean(),100*r.full.mean()))
    r['bkt']=pd.cut(r.gz,[0,.05,.1,.2,.35,.5,10])
    print(r.groupby('bkt',observed=True).agg(n=('hit','size'),ce=('hit','mean'),full=('full','mean')).round(3))
    print(r.groupby('yr').hit.mean().round(3).to_dict())
    r.to_csv(f'/home/claude/work/{mk}_gapstats.csv',index=False)
    # inside day
    s=pd.read_csv(f'/home/claude/trading-data/sessions/{mk}_daily_sessions_2018_2026.csv')
    s['rng']=s.h-s.l; s['adr']=s.rng.rolling(20).mean().shift(1)
    s['inside']=(s.h<s.h.shift(1))&(s.l>s.l.shift(1))
    s['comp']=s.rng<s.rng.shift(1).rolling(3).mean()
    s['nxt']=(s.rng.shift(-1)/s.adr)
    s['nxt_rth_trend']=((s.rth_c.shift(-1)-s.rth_o.shift(-1)).abs()/(s.rth_h.shift(-1)-s.rth_l.shift(-1)))
    s=s.dropna(subset=['nxt','adr'])
    print(f'--- {mk} inside day -> next day range / ADR20 ---')
    for nm,msk in [('all days',s.index==s.index),('inside day',s.inside),('not inside',~s.inside),('range<3d avg',s.comp)]:
        t=s[msk]; print(f'{nm:14s} n={len(t):5d} nextRange/ADR mean={t.nxt.mean():.3f} median={t.nxt.median():.3f} P(>1.25ADR)={(t.nxt>1.25).mean():.3f} trendiness={t.nxt_rth_trend.mean():.3f}')
    s['yr']=pd.to_datetime(s.date).dt.year
    print('inside-day effect by half:', {h:round(s[(s.inside)&(cond)].nxt.mean()-s[cond].nxt.mean(),3) for h,cond in [('18-22',s.yr<=2022),('23-26',s.yr>=2023)]})
