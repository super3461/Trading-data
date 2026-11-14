import pandas as pd, glob, numpy as np, sys
U='/mnt/user-data/uploads/'; A='/mnt/user-data/attachments/8374078e-b8d7-5553-9af5-a25f39bc269f/'
src={'GC1M':[U+'xauusd-m1-bid-2018-01-01-2022-12-31.csv',U+'xauusd-m1-bid-2023-01-01-2026-11-01.csv'],
     'SI1M':sorted(glob.glob(A+'*xagusd-m1-bid-20??-01-01-20??-12-31.csv'))+[U+'xagusd-m1-bid-2023-01-01-2026-11-01.csv'],
     'YM1M':sorted(glob.glob(A+'*usa30idxusd-m1-bid-20??-01-01-20??-12-31.csv'))+[U+'usa30idxusd-m1-bid-2023-01-01-2026-11-01.csv']}
for name,fs in src.items():
    d=pd.concat([pd.read_csv(f) for f in fs]).drop_duplicates('timestamp').sort_values('timestamp')
    d=d.rename(columns={'timestamp':'t','open':'o','high':'h','low':'l','close':'c'})
    d=d[~((d.o==d.h)&(d.h==d.l)&(d.l==d.c))]
    d['t']=d.t//1000; d['v']=0
    d['dt']=pd.to_datetime(d.t,unit='s',utc=True).dt.tz_convert('America/New_York')
    print(name,len(fs),'files',len(d),d.dt.min(),d.dt.max(),flush=True)
    d[['t','o','h','l','c','v','dt']].to_csv(f'/home/claude/data/{name}_1m.csv',index=False)
    x=d.set_index('dt')
    for tf,rule in [('5m','5min'),('15m','15min'),('1h','1h')]:
        r=x.resample(rule).agg({'o':'first','h':'max','l':'min','c':'last','v':'sum'}).dropna().reset_index()
        r['t']=((r.dt-pd.Timestamp('1970-01-01',tz='UTC')).dt.total_seconds()).astype(int)
        r[['t','o','h','l','c','v','dt']].to_csv(f'/home/claude/data/{name}_{tf}.csv',index=False)
