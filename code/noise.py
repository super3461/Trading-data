"""Noise Band (Zarattini, Aziz, Barbon 2024 'Beat the Market') on NQ/ES 1m RTH 2018-2026.
sigma_t = mean over prior 14 days of |close_t/open - 1| (t = minute since 9:30)
UB = max(open, prevclose)*(1+k*sigma_t); LB = min(open, prevclose)*(1-k*sigma_t)
Checks every 30 min from 10:00 (at bar close of :59/:29 -> use minute index 30,60,...).
Long if close>UB, short if close<LB. Exit/flip: long exits if close < max(UB,VWAP); short if close > min(LB,VWAP). Flat 15:59 close.
"""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
def run(sym,k=1.0,every=30,cost=None,vwap=True,first=30,end=389):
    cost=cost if cost is not None else {'NQ1M':1.0,'ES1M':0.5}[sym]
    df=load(sym+'_1m'); df['m']=(df.hm//100)*60+df.hm%100
    r=df[(df.m>=570)&(df.m<960)].copy(); r['k']=r.m-570
    C=r.pivot_table(index='td',columns='k',values='c').reindex(columns=range(390)).ffill(axis=1)
    O=r.pivot_table(index='td',columns='k',values='o').reindex(columns=range(390))
    V=r.pivot_table(index='td',columns='k',values='v').reindex(columns=range(390)).fillna(0)
    H=r.pivot_table(index='td',columns='k',values='h').reindex(columns=range(390)); L=r.pivot_table(index='td',columns='k',values='l').reindex(columns=range(390))
    ok=C.notna().sum(axis=1)>=350; C,O,V,H,L=C[ok],O[ok],V[ok],H[ok],L[ok]
    op=O[0].fillna(C[0]).values; cl=C.values; pc=np.r_[np.nan,cl[:-1,-1]]
    mv=np.abs(cl/op[:,None]-1); sig=pd.DataFrame(mv).rolling(14).mean().shift(1).values
    tp=((H+L+C)/3).values; vv=np.maximum(V.values,1); vw=np.nancumsum(tp*vv,axis=1)/np.cumsum(vv,axis=1)
    out=[]; days=C.index.values
    for i in range(len(days)):
        if np.isnan(sig[i]).any() or np.isnan(pc[i]): continue
        ub=max(op[i],pc[i])*(1+k*sig[i]); lb=min(op[i],pc[i])*(1-k*sig[i])
        pos=0; e=None; risk=None
        for t in [x for x in range(first-1,end,every)]+[end]:
            p=cl[i,t]
            if np.isnan(p): continue
            if t==end:
                if pos: out.append(dict(td=days[i],d=pos,pts=(p-e)*pos-cost,risk=risk)); pos=0
                break
            if pos==1 and p<(max(ub[t],vw[i,t]) if vwap else ub[t]):
                out.append(dict(td=days[i],d=1,pts=p-e-cost,risk=risk)); pos=0
            elif pos==-1 and p>(min(lb[t],vw[i,t]) if vwap else lb[t]):
                out.append(dict(td=days[i],d=-1,pts=e-p-cost,risk=risk)); pos=0
            if pos==0:
                if p>ub[t]: pos=1; e=p; risk=max(p-max(ub[t],vw[i,t]),1e-9)
                elif p<lb[t]: pos=-1; e=p; risk=max(min(lb[t],vw[i,t])-p,1e-9)
    T=pd.DataFrame(out); T['y']=pd.to_datetime(T.td).dt.year; return T
if __name__=='__main__':
    rows=[]
    for sym in ['NQ1M','ES1M']:
        for k in [1.0,1.25,1.5]:
            for vw in [True,False]:
                T=run(sym,k,vwap=vw); T.to_pickle(f'noise_{sym}_{k}_{vw}.pkl')
                yr=T.groupby('y').pts.sum(); eq=T.pts.cumsum(); dd=(eq-eq.cummax()).min()
                pv=2 if sym=='NQ1M' else 5   # micro $/pt
                rows.append(dict(sym=sym,k=k,vwap_stop=vw,n_yr=round(len(T)/8.8),win=round((T.pts>0).mean()*100),avg_pts=round(T.pts.mean(),2),
                   learn=round(T[T.y<=2022].pts.mean(),2),test=round(T[T.y>=2023].pts.mean(),2),yrs=f'{(yr>0).sum()}/{len(yr)}',
                   usd_yr_1micro=round(T.pts.sum()*pv/8.8),maxDD_1micro=round(dd*pv),
                   by_year=' '.join(f'{y%100}:{v*pv:+.0f}' for y,v in yr.items())))
                print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv('noise_results.csv',index=False)
