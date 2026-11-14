"""Daye Quarterly Theory test: SSMT between 90-min Q1 and Q2 (NQ vs ES), trade in Q3 on engulf / PSP / any, stop at SSMT extreme, 3R or hold to session end.
Also baseline: Q2 Judas (one-sided sweep of Q1) -> trade opposite in Q3 (no SMT)."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd, itertools
from engine import load
N=load('NQ1M_5m'); E=load('ES1M_5m')
M=N.merge(E[['t','o','h','l','c']],on='t',suffixes=('','_e'))
M['m']=(M.hm//100)*60+M.hm%100
COST={'NQ':1.0,'ES':0.5}; MINS={'NQ':15.0,'ES':4.7}
SESS={'London':0,'NY':360}   # session start minute (ET); quarters of 90 min
def bars(g,s):
    return {k:g[(g.m>=s+90*k)&(g.m<s+90*(k+1))] for k in range(4)}
rows=[]
days=[(d,g) for d,g in M.groupby('td')]
def sim(path_o,path_h,path_l,path_c,j,d,e,st,tgt,cost):
    R=(e-st)*d
    T=None if tgt is None else e+d*tgt*R
    for q in range(j,len(path_c)):
        if d==1:
            if path_l[q]<=st: return (st-e-cost)/R
            if T is not None and path_h[q]>=T: return (tgt*R-cost)/R
        else:
            if path_h[q]>=st: return (e-st-cost)/R
            if T is not None and path_l[q]<=T: return (tgt*R-cost)/R
    return ((path_c[-1]-e)*d-cost)/R
for sess,s0 in SESS.items():
    for d0,g in days:
        Q=bars(g,s0)
        if any(len(Q[k])<12 for k in range(3)): continue
        q1,q2,q3=Q[0],Q[1],Q[2]
        rest=g[(g.m>=s0+180)&(g.m<s0+360)]          # Q3+Q4 path
        if len(rest)<20: continue
        sig=[]
        for side in (1,-1):   # 1 = bullish (lows), -1 bearish (highs)
            if side==1:
                tn=q2.l.min()<q1.l.min(); te=q2.l_e.min()<q1.l_e.min()
            else:
                tn=q2.h.max()>q1.h.max(); te=q2.h_e.max()>q1.h_e.max()
            sig.append((side,tn,te))
        for side,tn,te in sig:
            other=[s for s in sig if s[0]==-side][0]
            for kind in ['ssmt','judasNQ','judasES']:
                if kind=='ssmt':
                    if tn==te: continue
                    if other[1]!=other[2]: continue           # conflicting SSMT
                    sym='ES' if tn else 'NQ'                  # stronger (didn't take) for longs; weaker for shorts -> same: the one that did NOT sweep
                elif kind=='judasNQ':
                    if not tn or other[1]: continue
                    sym='NQ'
                else:
                    if not te or other[2]: continue
                    sym='ES'
                sfx='' if sym=='NQ' else '_e'
                O,H,L,C=[rest[x+sfx].values for x in 'ohlc']
                oO=rest['o' if sym=='ES' else 'o_e'].values; oC=rest['c' if sym=='ES' else 'c_e'].values
                ext=(q2['l'+sfx].min() if side==1 else q2['h'+sfx].max())
                nQ3=len(q3)
                for trig in ['engulf','psp','first']:
                    ent=None
                    for k in range(min(nQ3,len(C)-1)):
                        if (side==1 and L[k]<ext) or (side==-1 and H[k]>ext): break   # invalidated
                        if trig=='first': ok=True
                        elif trig=='engulf':
                            ok=k>0 and ((side==1 and C[k-1]<O[k-1] and C[k]>O[k] and C[k]>=O[k-1] and O[k]<=C[k-1]) or
                                        (side==-1 and C[k-1]>O[k-1] and C[k]<O[k] and C[k]<=O[k-1] and O[k]>=C[k-1]))
                        else:
                            mine=np.sign(C[k]-O[k]); oth=np.sign(oC[k]-oO[k])
                            ok=mine==side and oth==-side
                        if ok: ent=k; break
                    if ent is None: continue
                    e=C[ent]; st=ext-0.25*side if sym=='NQ' else ext-0.25*side
                    R=(e-st)*side
                    if R<=0: continue
                    for mn in [0,1]:
                        if mn and R<MINS[sym]: continue
                        for tgt in [3.0,None]:
                            r=sim(O,H,L,C,ent+1,side,e,st,tgt,COST[sym])
                            rows.append(dict(sess=sess,td=d0,kind=kind,sym=sym,trig=trig,minstop=mn,tgt=str(tgt),R=r,risk=R))
T=pd.DataFrame(rows); T['y']=pd.to_datetime(T.td).dt.year; T.to_pickle('qt_trades.pkl')
def sm(x):
    yr=x.groupby('y').R.sum()
    return pd.Series(dict(n_yr=round(len(x)/8.8),win=round((x.R>0).mean()*100),avgR=round(x.R.mean(),3),
        learn=round(x[x.y<=2022].R.mean(),3),test=round(x[x.y>=2023].R.mean(),3),yrs=f'{(yr>0).sum()}/{len(yr)}'))
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(T.groupby(['sess','kind','sym','trig','minstop','tgt']).apply(sm).to_string())
