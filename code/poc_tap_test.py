"""Shaun's POC tap test: fade POC taps in balance, don't fade in imbalance.
POC = prior RTH day's TPO POC (most 1m bars at price; no volume in data). Value area = 70% of TPOs around POC.
Balance/imbalance (decided BEFORE the tap, 2 definitions):
  OPEN: today's 9:30 open inside prior value area = balance; outside = imbalance (Dalton open type).
  PRIOR: prior day itself balanced = its close inside its own value area and range < 1.0x ADR20; else imbalance.
Tap = first RTH touch of the level, approached from one side (prior 1m close on that side).
Outcome: X = 0.15 x ADR20. Bounce = price moves X back to the approach side before X through; slice = X through first.
Control: the same test on a random price inside the prior day's range (fixed seed) - any-level baseline."""
import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np
rng_=np.random.default_rng(7)

def profile(h,l,step):
    lo=np.floor(l.min()/step)*step; nb=int(np.ceil((h.max()-lo)/step))+1; tpo=np.zeros(nb)
    for a,b in zip(l,h):
        i0=int((a-lo)//step); i1=int((b-lo)//step); tpo[i0:i1+1]+=1
    p=int(np.argmax(tpo)); tot=tpo.sum(); inc=tpo[p]; lo_i=hi_i=p
    while inc<0.7*tot:
        up=tpo[hi_i+1] if hi_i+1<nb else -1; dn=tpo[lo_i-1] if lo_i-1>=0 else -1
        if up>=dn: hi_i+=1; inc+=up
        else: lo_i-=1; inc+=dn
    return lo+(p+0.5)*step, lo+lo_i*step, lo+(hi_i+1)*step

def run(mk):
    d=load(mk); d['date']=d.dt.dt.date
    r=d[(d.m>=570)&(d.m<960)]
    days=[(k,v.reset_index(drop=True)) for k,v in r.groupby('date') if len(v)>=300 and pd.Timestamp(k).weekday()<5]
    rngs=pd.Series([v.h.max()-v.l.min() for _,v in days]); adr=rngs.rolling(20).mean().shift(1).values
    out=[]
    for i in range(1,len(days)):
        if np.isnan(adr[i]): continue
        (pd_,p),(dd,x)=days[i-1],days[i]
        step=max(round(p.c.iloc[-1]*0.0003,2),0.25)
        poc,val,vah=profile(p.h.values,p.l.values,step)
        open_bal=val<=x.o.iloc[0]<=vah
        prior_bal=(val<=p.c.iloc[-1]<=vah) and (p.h.max()-p.l.min())<1.0*adr[i-1 if i>1 else i]
        X=0.15*adr[i]
        for kind,lvl in (('POC',poc),('CONTROL',rng_.uniform(p.l.min(),p.h.max()))):
            h,l,c=x.h.values,x.l.values,x.c.values
            if l[0]<=lvl<=h[0]: continue
            for k in range(1,len(x)):
                if l[k]<=lvl<=h[k]:
                    side=1 if c[k-1]>lvl else -1   # 1 = came from above (fade = long)
                    res='none'
                    for q in range(k,len(x)):
                        up=(h[q]-lvl)*side if side==1 else (lvl-l[q])
                        thr=(lvl-l[q]) if side==1 else (h[q]-lvl)
                        if thr>=X: res='slice'; break       # conservative: through checked first in same bar
                        if up>=X and q>k: res='bounce'; break
                    out.append(dict(date=dd,kind=kind,open_bal=open_bal,prior_bal=prior_bal,res=res,
                        t=x.m[k],X=X,dist_open=abs(x.o.iloc[0]-lvl)/adr[i]))
                    break
    return pd.DataFrame(out)

def table(t,col):
    rows=[]
    for kind in ['POC','CONTROL']:
        for b in [True,False]:
            s=t[(t.kind==kind)&(t[col]==b)&(t.res!='none')]
            if len(s)==0: continue
            br=(s.res=='bounce').mean(); se=np.sqrt(br*(1-br)/len(s))
            rows.append(dict(level=kind,state='balance' if b else 'imbalance',taps=len(s),bounce=f"{br:.1%}",slice=f"{1-br:.1%}",pm=f"±{1.96*se:.1%}"))
    return pd.DataFrame(rows)

if __name__=='__main__':
    for mk in ['NQ','ES']:
        t=run(mk); t.to_csv(f'/home/claude/work/poc_{mk}.csv',index=False)
        t['yr']=pd.to_datetime(t.date).dt.year
        print(f'\n===== {mk}: {len(t[t.kind=="POC"])} POC taps, undecided {(t.res=="none").mean():.1%} =====')
        for col in ['open_bal','prior_bal']:
            print(f'-- balance definition: {col}'); print(table(t,col).to_string(index=False))
        for h,c in [('2018-22',t.yr<=2022),('2023-26',t.yr>=2023)]:
            x=t[c&(t.res!='none')]
            print(h,'OPEN-def bounce rate: POC bal %.1f%% / POC imb %.1f%% | control bal %.1f%% / imb %.1f%%'%tuple(
                100*(x[(x.kind==k)&(x.open_bal==b)].res=='bounce').mean() for k in ['POC','CONTROL'] for b in [True,False]))
