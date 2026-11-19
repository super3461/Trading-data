"""Rebuild the two surviving models on repo data (load_data) to get trade lists for filter tests.
10 AM body model: rules from code/fwd10.py (forward-test version). FVG zone lookback limited for speed
(1H 20 trading days, 4H 60 days, Daily 250 days) - TC.
Noise area: code/noise.py logic, k=1.0, 30-min checks from 10:00, flat 15:59. Dukascopy has no volume, so
VWAP is replaced by a cumulative typical-price average (TWAP) - TC."""
import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np

def tenam(sym):
    MIN,MAX,TICK={'NQ':(15,60,0.25),'ES':(4.7,18.75,0.25)}[sym]; cost=1.0 if sym=='NQ' else 0.5
    d=load(sym)
    h1=d.set_index('dt')[['o','h','l','c']].resample('1h').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna()
    h1['td']=(h1.index+pd.Timedelta(hours=6)).date
    D=h1.groupby('td').agg(o=('o','first'),h=('h','max'),l=('l','min'),c=('c','last'),n=('o','size')); D=D[D.n>=12]
    D['adr']=(D.h-D.l).rolling(10).mean().shift(1); D['pdir']=np.sign(D.c-D.o).shift(1)
    wk=pd.Series([f'{pd.Timestamp(x).isocalendar()[0]}-{pd.Timestamp(x).isocalendar()[1]:02d}' for x in D.index],index=D.index)
    W=D.groupby(wk).agg(o=('o','first'),c=('c','last')); D['wtrend']=wk.map(np.sign(W.c-W.o).shift(1))
    H1=h1[['o','h','l','c']].copy(); H1.index=H1.index.tz_localize(None)
    H4=H1.copy(); H4['b']=(H4.index-pd.Timedelta(hours=18)).floor('4h')+pd.Timedelta(hours=18)
    H4=H4.groupby('b').agg(o=('o','first'),h=('h','max'),l=('l','min'),c=('c','last'))
    Dd=D[['o','h','l','c']].copy(); Dd.index=pd.to_datetime(Dd.index)-pd.Timedelta(hours=6)
    LB={'1H':pd.Timedelta(days=28),'4H':pd.Timedelta(days=85),'D':pd.Timedelta(days=365)}
    def zones(asof):
        out=[]
        for tf,g,dur in [('1H',H1,pd.Timedelta(hours=1)),('4H',H4,pd.Timedelta(hours=4)),('D',Dd,pd.Timedelta(hours=23))]:
            g=g[(g.index+dur<=asof)&(g.index>=asof-LB[tf])]; hh,ll,ix=g.h.values,g.l.values,g.index
            win=H1[(H1.index>=asof-LB[tf])&(H1.index<asof)]
            for k in range(2,len(g)):
                if ll[k]>hh[k-2]: z=(tf,1,hh[k-2],ll[k])
                elif hh[k]<ll[k-2]: z=(tf,-1,hh[k],ll[k-2])
                else: continue
                later=win[win.index>=ix[k]+dur]
                dead=(later.l<z[2]).any() if z[1]==1 else (later.h>z[3]).any()
                if not dead: out.append(z)
        return out
    out=[]
    for td,g in d.groupby('td'):
        if pd.Timestamp(td).dayofweek>4 or td not in D.index: continue
        g=g.reset_index(drop=True); x=D.loc[td]
        if (g.m==600).sum()==0 or np.isnan(x.adr): continue
        i10=g.index[g.m==600][0]; O10=g.o[i10]; tol=0.05*x.adr
        Z=zones(pd.Timestamp(str(td)+' 09:30'))
        up=[z for z in Z if z[1]==1 and z[2]-tol<=O10<=z[3]+tol]; dn=[z for z in Z if z[1]==-1 and z[2]-tol<=O10<=z[3]+tol]
        bias=0
        for q in (x.pdir,x.wtrend):
            if q==1 and up: bias=1; break
            if q==-1 and dn: bias=-1; break
        if bias==0: continue
        dd=bias; ext=None; ent=None
        for k in range(i10,len(g)):
            if g.m[k]>=780 or g.m[k]<540:
                if g.m[k]>=780: break
            if dd==1: ext=g.l[k] if ext is None or g.l[k]<ext else ext
            else: ext=g.h[k] if ext is None or g.h[k]>ext else ext
            if dd==1 and O10-ext>=tol and g.c[k]>O10 and g.c[k]>g.o[k]: ent=k; break
            if dd==-1 and ext-O10>=tol and g.c[k]<O10 and g.c[k]<g.o[k]: ent=k; break
        if ent is None: continue
        e=g.c[ent]; sp=ext-dd*TICK; R=(e-sp)*dd
        if R<MIN or R>MAX: continue
        be=False; res=None
        for q in range(ent+1,len(g)):
            if g.m[q]>=805: res=g.o[q]; break
            if (dd==1 and g.l[q]<=sp) or (dd==-1 and g.h[q]>=sp): res=sp; break
            if not be and ((dd==1 and g.h[q]>=e+2*R) or (dd==-1 and g.l[q]<=e-2*R)): be=True; sp=e
        if res is None: continue
        out.append(dict(td=td,d=dd,e=e,risk=R,r=((res-e)*dd-cost)/R,t_ent=g.dt[ent]))
    return pd.DataFrame(out)

def noise(sym,k=1.0):
    cost=1.0 if sym=='NQ' else 0.5
    d=load(sym); r=d[(d.m>=570)&(d.m<960)].copy(); r['k']=r.m-570; r['date']=r.dt.dt.date
    C=r.pivot_table(index='date',columns='k',values='c').reindex(columns=range(390)).ffill(axis=1)
    O=r.pivot_table(index='date',columns='k',values='o').reindex(columns=range(390))
    H=r.pivot_table(index='date',columns='k',values='h').reindex(columns=range(390)); L=r.pivot_table(index='date',columns='k',values='l').reindex(columns=range(390))
    ok=C.notna().sum(axis=1)>=350; C,O,H,L=C[ok],O[ok],H[ok],L[ok]
    op=O[0].fillna(C[0]).values; cl=C.values; pc=np.r_[np.nan,cl[:-1,-1]]
    sig=pd.DataFrame(np.abs(cl/op[:,None]-1)).rolling(14).mean().shift(1).values
    tp=((H+L+C)/3).values; vw=np.nancumsum(np.nan_to_num(tp),axis=1)/np.cumsum(~np.isnan(tp),axis=1)
    out=[]; days=C.index.values; end=389
    for i in range(len(days)):
        if np.isnan(sig[i]).any() or np.isnan(pc[i]): continue
        ub=max(op[i],pc[i])*(1+k*sig[i]); lb=min(op[i],pc[i])*(1-k*sig[i]); pnl=0; pos=0; e=None; n=0
        for t in list(range(29,end,30))+[end]:
            p=cl[i,t]
            if t==end:
                if pos: pnl+=(p-e)*pos-cost; n+=1
                break
            if pos==1 and p<max(ub[t],vw[i,t]): pnl+=p-e-cost; pos=0; n+=1
            elif pos==-1 and p>min(lb[t],vw[i,t]): pnl+=e-p-cost; pos=0; n+=1
            if pos==0:
                if p>ub[t]: pos=1; e=p; d0=1
                elif p<lb[t]: pos=-1; e=p; d0=-1
                if pos and 'first' not in locals(): pass
        if n: out.append(dict(td=days[i],pts=pnl,n=n))
    return pd.DataFrame(out)

if __name__=='__main__':
    which,sym=sys.argv[1],sys.argv[2]
    t=tenam(sym) if which=='tenam' else noise(sym)
    t.to_csv(f'/home/claude/work/surv_{which}_{sym}.csv',index=False)
    t['y']=pd.to_datetime(t.td).dt.year
    col='r' if which=='tenam' else 'pts'
    print(which,sym,len(t),'mean',round(t[col].mean(),3),'by yr',t.groupby('y')[col].mean().round(2).to_dict(),flush=True)
