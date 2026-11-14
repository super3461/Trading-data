"""Opulence 8AM: 2m. Range 8:00-9:00 ET. Signal 9:00-12:00. Price breaks range by >= minbrk pts, then IFVG back
(FVG from the break leg inverted by a close) -> fade. Stop = 20-bar lowest low/highest high. TP = rr x risk. Max 2/day, stop after loss. Flat 16:00."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
rng=np.random.default_rng(0)
def ev(R,risk=250,tgt=3000,dd=2000,n=2000):
    p=0
    for _ in range(n):
        b=pk=0
        for _ in range(1500):
            b+=rng.choice(R)*risk; pk=max(pk,b)
            if b>=tgt: p+=1;break
            if b<=pk-dd: break
    return round(p/n*100)
def bars2(sym):
    df=load(sym+'_1m'); x=df.set_index('dt')
    r=x.resample('2min').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
    r['m']=r.dt.dt.hour*60+r.dt.dt.minute; r['d']=r.dt.dt.date; return r
def run(r,cost,minbrk,rr=1.0,lb=20,maxt=2,stop_after_loss=True,range_=(480,540),sig=(540,720),flat=960):
    out=[]
    for d0,g in r[(r.m>=range_[0])&(r.m<flat)].groupby('d'):
        m,o,h,l,c=[g[k].values for k in ['m','o','h','l','c']]
        rm=(m>=range_[0])&(m<range_[1])
        if rm.sum()<20: continue
        RH,RL=h[rm].max(),l[rm].min()
        n=len(c); i=int(np.argmax(m>=sig[0])); trades=0; brk={1:False,-1:False}
        while i<n and m[i]<sig[1] and trades<maxt:
            if h[i]>=RH+minbrk: brk[-1]=True
            if l[i]<=RL-minbrk: brk[1]=True
            ent=None
            for d in (-1,1):
                if not brk[d]: continue
                for k in range(i,max(2,i-lb),-1):
                    if d==-1 and l[k]>h[k-2]+1e-9 and c[i]<h[k-2] and (i==k or c[i-1]>=h[k-2]) and m[k]>=range_[0]: ent=d;break
                    if d==1 and h[k]<l[k-2]-1e-9 and c[i]>l[k-2] and (i==k or c[i-1]<=l[k-2]) and m[k]>=range_[0]: ent=d;break
                if ent: break
            if ent:
                d=ent; e=c[i]; s0=max(0,i-lb+1)
                st=l[s0:i+1].min() if d==1 else h[s0:i+1].max(); R=(e-st)*d
                if R>0:
                    tg=e+d*rr*R; res=None
                    for q in range(i+1,n):
                        if (d==1 and l[q]<=st) or (d==-1 and h[q]>=st): res=st; break
                        if (d==1 and h[q]>=tg) or (d==-1 and l[q]<=tg): res=tg; break
                    if res is None: res=c[-1]; q=n-1
                    pts=(res-e)*d-cost; out.append(dict(td=d0,R=pts/R,risk=R)); trades+=1
                    brk={1:False,-1:False}
                    if stop_after_loss and pts<0: break
                    i=q
            i+=1
    T=pd.DataFrame(out); T['y']=pd.to_datetime(T.td).dt.year; return T
if __name__=='__main__':
    rows=[]
    for sym,cost,mb in [('NQ1M',1.0,5),('ES1M',0.5,1.25),('YM1M',2.0,8)]:
        r=bars2(sym)
        for rr in [1.0,1.5,2.0]:
            for sal in [True,False]:
                T=run(r,cost,mb,rr,stop_after_loss=sal); yr=T.groupby('y').R.sum()
                rows.append(dict(sym=sym[:2],rr=rr,stop_after_loss=sal,n_yr=round(len(T)/8.8),win=round((T.R>0).mean()*100),avgR=round(T.R.mean(),3),
                    learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),yrs=f'{(yr>0).sum()}/{len(yr)}',
                    med_risk=round(T.risk.median(),1),pass50K_250=ev(T.R.values),pass50K_150=ev(T.R.values,150)))
                print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv('op8am.csv',index=False)
