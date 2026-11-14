import sys; sys.argv=['x']; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
import noise, orb1m
COST={'NQ1M':1.0,'ES1M':0.5,'GC1M':0.3,'SI1M':0.01,'YM1M':2.0}; PV={'NQ1M':2,'ES1M':5,'GC1M':10,'SI1M':1000,'YM1M':0.5}
orb1m.COSTS.update(COST)
rng=np.random.default_rng(0)
def ev_days(D,tgt=3000,dd=2000):
    p=0
    for _ in range(2000):
        b=pk=0
        for _ in range(1500):
            b+=rng.choice(D); pk=max(pk,b)
            if b>=tgt: p+=1;break
            if b<=pk-dd: break
    return round(p/20)
def ev_R(R):
    p=0
    for _ in range(2000):
        b=pk=0
        for _ in range(800):
            b+=rng.choice(R)*150; pk=max(pk,b)
            if b>=3000: p+=1;break
            if b<=pk-2000: break
    return round(p/20)
for sym in ['GC1M','SI1M','YM1M']:
    for end,lbl in [(389,'flat 16:00'),(235,'flat 13:25')]:
        T=noise.run(sym,1.25,vwap=False,cost=COST[sym],end=end); yr=T.groupby('y').pts.sum(); eq=T.pts.cumsum()*PV[sym]
        D=(T.groupby('td').pts.sum()*PV[sym]).values
        print(f"NOISE {sym} {lbl}: {len(T)/8.8:.0f}/yr avg {T.pts.mean():+.3f}pts learn {T[T.y<=2022].pts.mean():+.3f} test {T[T.y>=2023].pts.mean():+.3f} yrs+ {(yr>0).sum()}/{len(yr)} $/yr/micro {T.pts.sum()*PV[sym]/8.8:+.0f} DD {(eq-eq.cummax()).min():.0f} 50K@1micro {ev_days(D)}%",flush=True)
    df=orb1m.prep(sym)
    for ex in ['15:55','13:25']:
        T=orb1m.run(df,sym,5,'candle','opp',None,'11:00',ex); T['y']=pd.to_datetime(T.td).dt.year; yr=T.groupby('y').R.sum()
        print(f"ORB5 {sym} exit {ex}: {len(T)/8.8:.0f}/yr win {(T.pts>0).mean()*100:.0f}% avgR {T.R.mean():+.3f} learn {T[T.y<=2022].R.mean():+.3f} test {T[T.y>=2023].R.mean():+.3f} yrs+ {(yr>0).sum()}/{len(yr)} 50K@$150 {ev_R(T.R.values)}%",flush=True)
