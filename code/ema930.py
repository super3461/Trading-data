"""quant_lab 'one 5-min candle' algo: NQ/ES 5m. 9:30 candle close vs 12 EMA -> long above / short below. Enter at close.
Stop/trailing params not disclosed -> test several. Flat 15:55 or 13:25."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
def run(sym,stop='candle',trail='none',exit_m=955,k=2.0):
    cost={'NQ1M':1.0,'ES1M':0.5}[sym]
    df=load(sym+'_5m').reset_index(drop=True); df['m']=(df.hm//100)*60+df.hm%100
    df['ema']=df.c.ewm(span=12,adjust=False).mean()
    tr=np.maximum(df.h-df.l,np.maximum((df.h-df.c.shift()).abs(),(df.l-df.c.shift()).abs())); df['atr']=tr.rolling(14).mean()
    o,h,l,c,m,ema,atr=[df[x].values for x in ['o','h','l','c','m','ema','atr']]
    out=[]
    for i in np.where(m==570)[0]:
        if i+1>=len(df): break
        d=1 if c[i]>ema[i] else -1
        e=c[i]
        st=(l[i] if d==1 else h[i]) if stop=='candle' else e-d*k*atr[i]
        st-=d*0.25; R=(e-st)*d
        if R<=0 or np.isnan(R): continue
        mfe=0; res=None; td=df.td[i]
        for q in range(i+1,min(i+90,len(df))):
            if df.td[q]!=td or m[q]>=exit_m: res=o[q]; break
            if (d==1 and l[q]<=st) or (d==-1 and h[q]>=st): res=st if (d==1 and o[q]>st) or (d==-1 and o[q]<st) else o[q]; break
            mfe=max(mfe,((h[q]-e) if d==1 else (e-l[q])))
            if trail=='1R' and mfe>=R: st=max(st,e+mfe-R) if d==1 else min(st,e-(mfe-R))
            elif trail=='ema' and ((d==1 and c[q]<ema[q]) or (d==-1 and c[q]>ema[q])): res=c[q]; break
            elif trail=='atr': lvl=(h[q]-k*atr[q]) if d==1 else (l[q]+k*atr[q]); st=max(st,lvl) if d==1 else min(st,lvl)
        if res is None: res=c[q]
        pts=(res-e)*d-cost; out.append(dict(td=td,d=d,pts=pts,R=pts/R,risk=R))
    T=pd.DataFrame(out); T['y']=pd.to_datetime(T.td).dt.year; return T
rng=np.random.default_rng(0)
def ev(R,n=3000):
    p=0
    for _ in range(n):
        b=pk=0
        for _ in range(800):
            b+=rng.choice(R)*150; pk=max(pk,b)
            if b>=3000: p+=1;break
            if b<=pk-2000: break
    return round(p/n*100)
rows=[]
for sym in ['NQ1M','ES1M']:
  for stop,trail in [('candle','none'),('candle','1R'),('candle','ema'),('atr','atr'),('atr','none'),('candle','atr')]:
    for ex in [955,805]:
        T=run(sym,stop,trail,ex); yr=T.groupby('y').R.sum()
        rows.append(dict(sym=sym[:2],stop=stop,trail=trail,flat='15:55' if ex==955 else '13:25',n_yr=round(len(T)/8.8),win=round((T.pts>0).mean()*100),
            avgR=round(T.R.mean(),3),learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),yrs=f'{(yr>0).sum()}/{len(yr)}',
            risk=round(T.risk.median(),1),pass50K_150=ev(T.R.values)))
        print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv('ema930.csv',index=False)
