"""Load 1-minute data from this repo.
    from load_data import load, resample
    df = load('NQ')                      # all years 2018-2026
    df = load('ES', years=[2023,2024])   # some years
    m5 = resample(df, '5min')
Markets: NQ, ES, YM, GOLD_XAU, SILVER_XAG  (Dukascopy CFD bid prices; NQ=USATECH, ES=USA500, YM=USA30)
Columns: t (unix sec UTC), o,h,l,c, dt (New York time), m (minute of day ET), td (trading day: session 18:00-17:00 ET, dated by the day it ends)
"""
import os, glob, pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__))
def _add(d):
    d['dt']=pd.to_datetime(d.t,unit='s',utc=True).dt.tz_convert('America/New_York')
    d['m']=d.dt.dt.hour*60+d.dt.dt.minute
    d['td']=(d.dt+pd.Timedelta(hours=6)).dt.date
    return d
def load(market='NQ', years=None):
    fs=sorted(glob.glob(os.path.join(HERE,'m1',market,f'{market}_1m_*.csv.gz')))
    if years: fs=[f for f in fs if int(f[-11:-7]) in set(years)]
    d=pd.concat([pd.read_csv(f) for f in fs],ignore_index=True).sort_values('t').reset_index(drop=True)
    return _add(d)
def resample(df, rule='5min'):
    r=df.set_index('dt')[['o','h','l','c']].resample(rule).agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
    r['t']=(r.dt-pd.Timestamp('1970-01-01',tz='UTC')).dt.total_seconds().astype(int)
    r['m']=r.dt.dt.hour*60+r.dt.dt.minute; r['td']=(r.dt+pd.Timedelta(hours=6)).dt.date
    return r
if __name__=='__main__':
    d=load('NQ',[2026]); print(d.head()); print(len(d),'rows')
