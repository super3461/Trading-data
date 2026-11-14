"""15-min CRT, NY: range = 9:30-9:45 (1m). After 9:45, a side gets swept -> entry back toward range.
Triggers: close1 (1m close back inside), close5 (5m close back inside), cisd (1m close through open of the run that made the sweep), ifvg (1m FVG in sweep leg inverted).
Stop: sweep extreme +/- 1 tick. Target: opposite side of range. Flat 13:25 ET if neither. One trade/day (first trigger).
Window: entries until 11:00 or 12:00. Bias: none | pdir (only trade toward prior-day color)."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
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
    cost={'NQ1M':1.0,'ES1M':0.5}[sym]; tick=0.25
    df=load(sym+'_1m'); df['m']=(df.hm//100)*60+df.hm%100
    sess=df.groupby('td').agg(O=('o','first'),C=('c','last')); pdir=np.sign(sess.C-sess.O).shift(1)
    days=[]
    for td,g in df[(df.m>=570)&(df.m<=805)].groupby('td'):
        if len(g)<200: continue
        days.append((td,g.m.values,g.o.values,g.h.values,g.l.values,g.c.values))
    for trig in ['close1','close5','cisd','ifvg']:
        for wend in [660,720]:
            for bias in ['none','pdir']:
                out=[]
                for td,m,o,h,l,c in days:
                    rmask=m<585
                    if rmask.sum()<10: continue
                    RH,RL=h[rmask].max(),l[rmask].min()
                    pb=pdir.get(td,0)
                    st={-1:None,1:None}   # side d: -1 = short after high sweep; 1 = long after low sweep
                    trade=None
                    idx=np.where(m>=585)[0]
                    for i in idx:
                        if m[i]>=wend: break
                        if h[i]>RH and (st[-1] is None or h[i]>st[-1]['ext']): st[-1]=dict(ext=h[i],ei=i)
                        if l[i]<RL and (st[1] is None or l[i]<st[1]['ext']): st[1]=dict(ext=l[i],ei=i)
                        for d in (-1,1):
                            s=st[d]
                            if s is None: continue
                            if bias=='pdir' and pb!=d: continue
                            ei=s['ei']; ok=False
                            if trig=='close1': ok=(c[i]<RH) if d==-1 else (c[i]>RL)
                            elif trig=='close5': ok=((m[i]-570)%5==4) and ((c[i]<RH) if d==-1 else (c[i]>RL))
                            elif trig=='cisd':
                                k=ei
                                if d==-1:
                                    while k-1>=0 and c[k-1]>o[k-1]: k-=1
                                    ok=c[i]<o[k] and c[i]<RH
                                else:
                                    while k-1>=0 and c[k-1]<o[k-1]: k-=1
                                    ok=c[i]>o[k] and c[i]>RL
                            else:
                                for k2 in range(ei,max(2,ei-15)-1,-1):
                                    if d==-1 and l[k2]>h[k2-2] and c[i]<h[k2-2] and i>ei: ok=c[i]<RH; break
                                    if d==1 and h[k2]<l[k2-2] and c[i]>l[k2-2] and i>ei: ok=c[i]>RL; break
                            if ok:
                                e=c[i]; sp=s['ext']-d*tick; R=(e-sp)*d; tg=RL if d==-1 else RH
                                if R>0 and (tg-e)*d>0: trade=(i,d,e,sp,tg,R)
                                st[d]=None if trade is None else st[d]
                                break
                        if trade: break
                    if not trade: continue
                    i,d,e,sp,tg,R=trade; res=None
                    for q in range(i+1,len(c)):
                        if m[q]>=805: res=o[q]; break
                        if (d==1 and l[q]<=sp) or (d==-1 and h[q]>=sp): res=sp; break
                        if (d==1 and h[q]>=tg) or (d==-1 and l[q]<=tg): res=tg; break
                    if res is None: res=c[-1]
                    pts=(res-e)*d-cost; out.append(dict(td=td,R=pts/R,risk=R,rr=(tg-e)*d/R,hit=int(res==tg)))
                T=pd.DataFrame(out); T['y']=pd.to_datetime(T.td).dt.year; yr=T.groupby('y').R.sum()
                rows.append(dict(sym=sym[:2],trigger=trig,until=f'{wend//60}:00',bias=bias,n_yr=round(len(T)/8.8),win=round((T.R>0).mean()*100),
                    hitTarget=round(T.hit.mean()*100),avg_RR=round(T.rr.median(),1),avgR=round(T.R.mean(),3),
                    learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),yrs=f'{(yr>0).sum()}/{len(yr)}',pass50K=ev(T.R.values)))
                print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv('crt15.csv',index=False)
