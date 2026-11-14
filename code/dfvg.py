"""Daily FVG + LTF IFVG, 1:3. Entries 9:30-12:00 ET, flat 13:25.
Zones = unfilled daily FVGs alive at 9:30 (ctx). Bull zone: price trades down into it (low <= top) -> look for a bearish LTF FVG
(h[k] < l[k-2]) inverted by a close above its top -> long at close. Invalid if a bar closes below zone bottom before entry.
Stop: 'ext' = lowest low since touching the zone - tick | 'zone' = below zone bottom - tick. Target 3R (also 2R / hold for reference)."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd, pickle, itertools
from engine import load
rng=np.random.default_rng(0)
def ev(R,risk=150,n=2000):
    p=0
    for _ in range(n):
        b=pk=0
        for _ in range(1500):
            b+=rng.choice(R)*risk; pk=max(pk,b)
            if b>=3000: p+=1;break
            if b<=pk-2000: break
    return round(p/n*100)
def bars(sym,tf):
    df=load(sym+'_1m'); x=df.set_index('dt')
    r=x.resample(f'{tf}min').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
    r['m']=r.dt.dt.hour*60+r.dt.dt.minute; r['td']=(r.dt+pd.Timedelta(hours=6)).dt.date; return r
def run(r,ctx,cost,tick,stopm='ext',tgt=3.0,minstop=0,maxwait=60):
    out=[]
    for td,g in r[(r.m>=570)&(r.m<=805)].groupby('td'):
        if td not in ctx: continue
        Z=[(int(z[1]),float(z[2]),float(z[3])) for z in ctx[td]['zones'] if z[0]=='1d']
        if not Z: continue
        m,o,h,l,c=[g[k].values for k in ['m','o','h','l','c']]; n=len(c)
        arm={}; trade=None
        for i in range(2,n):
            if m[i]>=720: break
            for zi,(d,bot,top) in enumerate(Z):
                if zi in arm and arm[zi] is None: continue
                if zi not in arm:
                    if (d==1 and l[i]<=top and h[i]>=bot) or (d==-1 and h[i]>=bot and l[i]<=top):
                        arm[zi]=dict(i=i,ext=l[i] if d==1 else h[i])
                    else: continue
                a=arm[zi]
                if (d==1 and c[i]<bot) or (d==-1 and c[i]>top): arm[zi]=None; continue
                if i-a['i']>maxwait: arm[zi]=None; continue
                a['ext']=min(a['ext'],l[i]) if d==1 else max(a['ext'],h[i])
                ok=False
                for k in range(i-1,max(2,a['i']-3)-1,-1):
                    if d==1 and h[k]<l[k-2] and c[i]>l[k-2] and c[i-1]<=l[k-2]: ok=True;break
                    if d==-1 and l[k]>h[k-2] and c[i]<h[k-2] and c[i-1]>=h[k-2]: ok=True;break
                if not ok: continue
                e=c[i]; st=(a['ext'] if stopm=='ext' else (bot if d==1 else top))-d*tick; R=(e-st)*d
                if R<=0 or R<minstop: continue
                T=None if tgt=='hold' else e+d*tgt*R
                trade=(i,d,e,st,T,R); break
            if trade: break
        if not trade: continue
        i,d,e,st,T,R=trade; res=None; hit=0
        for q in range(i+1,n):
            if m[q]>=805: res=o[q]; break
            if (d==1 and l[q]<=st) or (d==-1 and h[q]>=st): res=st; break
            if T is not None and ((d==1 and h[q]>=T) or (d==-1 and l[q]<=T)): res=T; hit=1; break
        if res is None: res=c[-1]
        pts=(res-e)*d-cost; out.append(dict(td=td,d=d,R=pts/R,risk=R,hit=hit))
    T=pd.DataFrame(out)
    if len(T): T['y']=pd.to_datetime(T.td).dt.year
    return T
if __name__=='__main__':
    rows=[]
    for sym,cost,tick,ms in [('NQ1M',1.0,0.25,10),('ES1M',0.5,0.25,2.5)]:
        ctx=pickle.load(open(f'ctx_{sym}.pkl','rb'))
        for tf in [1,2,3]:
            r=bars(sym,tf)
            for stopm,tgt,mstop in itertools.product(['ext','zone'],[3.0,2.0,'hold'],[0,ms]):
                T=run(r,ctx,cost,tick,stopm,tgt,mstop)
                if len(T)<30: continue
                yr=T.groupby('y').R.sum()
                rows.append(dict(sym=sym[:2],tf=f'{tf}m',stop=stopm,minstop=mstop,target=str(tgt),n_yr=round(len(T)/8.8),win=round((T.R>0).mean()*100),
                    hit3R=round(T.hit.mean()*100) if tgt==3.0 else None,avgR=round(T.R.mean(),3),learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),
                    yrs=f'{(yr>0).sum()}/{len(yr)}',med_stop=round(T.risk.median(),1),pass50K=ev(T.R.values)))
                print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv('dfvg.csv',index=False)
