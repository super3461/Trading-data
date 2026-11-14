"""Quarterly Theory, user's version (Daye): NY 90-min quarters (6:00/7:30/9:00/10:30 ET),
SSMT between consecutive quarters (Q1->Q2 trade in Q3; Q2->Q3 trade in Q4), PSP trigger (5m, NQ & ES opposite colors),
stop beyond the SSMT extreme of the traded market, 3R target, no management, flat at 12:00 or 16:00.
Weekly-quarter bias: (a) weekly true open = Mon 18:00 open; longs only below it (discount), shorts only above;
(b) Tuesday Judas: Tue takes Mon low only -> bull week (Wed-Fri), Mon high only -> bear."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
N=load('NQ1M_5m'); E=load('ES1M_5m')
M=N.merge(E[['t','o','h','l','c']],on='t',suffixes=('','_e')).reset_index(drop=True)
M['m']=(M.hm//100)*60+M.hm%100
COST={'NQ':1.0,'ES':0.5}; MINS={'NQ':10.0,'ES':3.0}
day=M.groupby('td').agg(H=('h','max'),L=('l','min'),He=('h_e','max'),Le=('l_e','min'),O=('o','first'),Oe=('o_e','first'))
day.index=pd.to_datetime(day.index); day['dow']=day.index.dayofweek
day['wk']=[f'{d.isocalendar()[0]}-{d.isocalendar()[1]}' for d in day.index]
wk={}
for w,g in day.groupby('wk'):
    mon=g[g.dow==0]; tue=g[g.dow==1]
    to=(tue.O.iloc[0],tue.Oe.iloc[0]) if len(tue) else (np.nan,np.nan)
    jb=0
    if len(mon) and len(tue):
        tl=tue.L.iloc[0]<mon.L.iloc[0]; th=tue.H.iloc[0]>mon.H.iloc[0]
        jb=1 if (tl and not th) else (-1 if (th and not tl) else 0)
    wk[w]=dict(to=to,judas=jb)
rows=[]
for d0,g in M.groupby('td'):
    D=pd.Timestamp(d0); dow=D.dayofweek; w=f'{D.isocalendar()[0]}-{D.isocalendar()[1]}'
    Q=[g[(g.m>=360+90*k)&(g.m<360+90*(k+1))] for k in range(4)]
    if any(len(q)<12 for q in Q): continue
    for (a,b,tq) in [(0,1,2),(1,2,3)]:
        qa,qb=Q[a],Q[b]
        sig={}
        for side in (1,-1):
            if side==1: tn=qb.l.min()<qa.l.min(); te=qb.l_e.min()<qa.l_e.min()
            else: tn=qb.h.max()>qa.h.max(); te=qb.h_e.max()>qa.h_e.max()
            sig[side]=(tn,te)
        for side in (1,-1):
            tn,te=sig[side]
            if tn==te: continue
            if sig[-side][0]!=sig[-side][1]: continue            # conflicting SSMT
            for rule in ['strong','weak']:                    # strong = market that held (Daye: stronger for longs / weaker for shorts)
                held='ES' if tn else 'NQ'; swept='NQ' if tn else 'ES'
                if side==1: sym=held if rule=='strong' else swept
                else: sym=held if rule=='strong' else swept    # for shorts 'weaker' = lower high = the one that did NOT take the high
                sfx='' if sym=='NQ' else '_e'; osfx='_e' if sym=='NQ' else ''
                ext=qb['l'+sfx].min() if side==1 else qb['h'+sfx].max()
                path=g[(g.m>=360+90*tq)&(g.m<1020)]
                O,H,L,C=[path[x+sfx].values for x in 'ohlc']; m=path.m.values
                oO,oC=path['o'+osfx].values,path['c'+osfx].values
                nq=(m<360+90*(tq+1)).sum(); ent=None
                for k in range(min(nq,len(C)-1)):
                    if (side==1 and L[k]<ext) or (side==-1 and H[k]>ext): break
                    if np.sign(C[k]-O[k])==side and np.sign(oC[k]-oO[k])==-side: ent=k; break
                if ent is None: continue
                e=C[ent]; st=ext-0.25*side; R=(e-st)*side
                if R<=0: continue
                to=wk.get(w,{}).get('to',(np.nan,np.nan)); to=to[0] if sym=='NQ' else to[1]
                tob=0 if (dow in (0,) or np.isnan(to)) else (1 if e<to else -1)     # discount->long ok
                jb=wk.get(w,{}).get('judas',0) if dow>=2 else 0
                for ex in [720,960]:
                    T=e+side*3*R; res=None
                    for q in range(ent+1,len(C)):
                        if m[q]>=ex: res=O[q]; break
                        if side==1:
                            if L[q]<=st: res=st; break
                            if H[q]>=T: res=T; break
                        else:
                            if H[q]>=st: res=st; break
                            if L[q]<=T: res=T; break
                    if res is None: res=C[-1]
                    r=((res-e)*side-COST[sym])/R
                    rows.append(dict(td=d0,dow=dow,q=f'Q{a+1}-Q{b+1}->Q{tq+1}',rule=rule,sym=sym,side=side,ex=ex,R=r,risk=R,
                                     hit3=int(res==T),to_ok=int(tob==side),to_against=int(tob==-side),judas_ok=int(jb==side),judas_against=int(jb==-side)))
T=pd.DataFrame(rows); T['y']=pd.to_datetime(T.td).dt.year; T.to_pickle('qt2_trades.pkl'); print(len(T))
