"""BOS + FVG, NY session. Swings = fractal pivots (2 bars each side, confirmed after 2 bars).
Bull BOS: close above latest confirmed swing high. Leg = from lowest low since that swing high (leg origin) to BOS bar.
FVG = latest bullish FVG (low[k] > high[k-2]) inside the leg. Entry = limit at FVG top (proximal) or CE, within 'exp' bars.
Stop = leg origin - tick. Target = 2R / 3R / range (opposite side of 9:30-9:45 range).
Context: none | sweep (leg origin swept the 9:30-9:45 low for longs / high for shorts) | sweep+pdir.
Entries 9:45-12:00, flat 13:25. One trade per day."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd, itertools
from engine import load
rng=np.random.default_rng(0)
def ev(R,n=2000):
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
  cost={'NQ1M':1.0,'ES1M':0.5}[sym]
  for tf in ['1m','5m']:
    df=load(f'{sym}_{tf}'); df['m']=(df.hm//100)*60+df.hm%100
    sess=load(sym+'_1m').groupby('td').agg(O=('o','first'),C=('c','last')); pdir=np.sign(sess.C-sess.O).shift(1)
    step=1 if tf=='1m' else 5; exp=30//step if tf=='1m' else 12
    days=[(td,g.m.values,g.o.values,g.h.values,g.l.values,g.c.values) for td,g in df[(df.m>=570)&(df.m<=805)].groupby('td') if len(g)>=200//step]
    for ctx_,entry,tgt in itertools.product(['none','sweep','sweep+pdir'],['edge','ce'],[2.0,3.0,'range']):
        out=[]
        for td,m,o,h,l,c in days:
            rm=m<585
            if rm.sum()<10//step: continue
            RH,RL=h[rm].max(),l[rm].min(); pb=pdir.get(td,0)
            n=len(c); trade=None; sh=[];sl=[]
            i=4
            while i<n and trade is None:
                # confirm pivot at i-2
                p=i-2
                if h[p]==h[p-2:p+3].max(): sh.append(p)
                if l[p]==l[p-2:p+3].min(): sl.append(p)
                if m[i]>=585 and m[i]<720:
                    for d in (1,-1):
                        piv=sh if d==1 else sl
                        if not piv: continue
                        lvl=h[piv[-1]] if d==1 else l[piv[-1]]
                        brk=(c[i]>lvl and c[i-1]<=lvl) if d==1 else (c[i]<lvl and c[i-1]>=lvl)
                        if not brk: continue
                        a=piv[-1]
                        seg=range(a,i+1)
                        oi=min(seg,key=lambda k:l[k]) if d==1 else max(seg,key=lambda k:h[k])
                        origin=l[oi] if d==1 else h[oi]
                        if ctx_!='none' and not ((d==1 and origin<RL) or (d==-1 and origin>RH)): continue
                        if ctx_=='sweep+pdir' and pb!=d: continue
                        fv=None
                        for k in range(i,oi+1,-1):
                            if d==1 and l[k]>h[k-2]: fv=(h[k-2],l[k]); break
                            if d==-1 and h[k]<l[k-2]: fv=(h[k],l[k-2]); break
                        if fv is None: continue
                        bot,top=fv; px=(top if d==1 else bot) if entry=='edge' else (top+bot)/2
                        sp=origin-d*0.25; R=(px-sp)*d
                        if R<=0: continue
                        tg=px+d*tgt*R if tgt!='range' else (RH if d==1 else RL)
                        if (tg-px)*d<=0: continue
                        # wait for fill
                        for j in range(i+1,min(n,i+1+exp)):
                            if m[j]>=720: break
                            if (d==1 and h[j]>=tg) or (d==-1 and l[j]<=tg): break   # ran away
                            if (d==1 and l[j]<=px) or (d==-1 and h[j]>=px): trade=(j,d,px,sp,tg,R); break
                        if trade: break
                i+=1
            if not trade: continue
            j,d,e,sp,tg,R=trade; res=None
            for q in range(j,n):
                if m[q]>=805: res=o[q]; break
                if (d==1 and l[q]<=sp) or (d==-1 and h[q]>=sp): res=sp; break
                if q>j and ((d==1 and h[q]>=tg) or (d==-1 and l[q]<=tg)): res=tg; break
            if res is None: res=c[-1]
            pts=(res-e)*d-cost; out.append(dict(td=td,R=pts/R,rr=(tg-e)*d/R))
        T=pd.DataFrame(out)
        if len(T)<50: continue
        T['y']=pd.to_datetime(T.td).dt.year; yr=T.groupby('y').R.sum()
        rows.append(dict(sym=sym[:2],tf=tf,context=ctx_,entry=entry,target=str(tgt),n_yr=round(len(T)/8.8),win=round((T.R>0).mean()*100),
            avgR=round(T.R.mean(),3),learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),yrs=f'{(yr>0).sum()}/{len(yr)}',pass50K=ev(T.R.values)))
        print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv('bosfvg.csv',index=False)
