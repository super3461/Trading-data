"""GSTRADES Precision Continuation Protocol - NQ, 2018-2026 (Dukascopy 1m).
Assumptions (his ruleset leaves these open; all named in the report):
 - Triggers on 1m (no 15s/30s data). Range/trend/FVG on 5m.
 - Range = 3 hours of 5m bars before the key time. Trend up if the range high came after the range low (else down). Range >= 30 pts.
 - GS Gap = first FVG formed in the trend leg (after the range low for longs) that is still untapped at the key time.
 - OTE = 79-89% retracement of the range. Variant: require GS Gap to overlap OTE.
 - Window: 9:30-10:30, 15:55-16:30, 18:00-19:00, 20:00-21:00 ET. Tap of the GS Gap must happen inside the window; a close through the far side of the gap = spent.
 - Triggers: IFVG (1m opposite FVG inverted), MSS (1m close through last 2-bar pivot), LIMIT (resting order at gap edge).
 - Target = range extreme in trend direction (DOL). Flat: 16:00 / 16:55 / 23:00 / 01:00 ET by window.
 - Stops: SWING (beyond lowest low/highest high from gap formation to entry), IFVG (far side of inverted 1m FVG; MSS/LIMIT use far side of GS Gap), FIXED 20 pts.
 - 1 MNQ, cost 1.0 pt per round trip (1 tick slippage each side + commission). One trade per window."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd, itertools
from engine import load
def prep(sym):
    d=load(sym+'_1m')[['t','o','h','l','c','dt']].copy()
    d=d.sort_values('t').reset_index(drop=True); return d
N=prep('NQ1M'); E=prep('ES1M')
t1=N.t.values; o1,h1,l1,c1=[N[k].values for k in 'ohlc']
Ei=pd.Series(np.arange(len(E)),index=E.t.values)
eh,el=E.h.values,E.l.values
x=N.set_index('dt')[['o','h','l','c']]
F=x.resample('5min').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
F['t']=((F.dt-pd.Timestamp('1970-01-01',tz='UTC')).dt.total_seconds()).astype(int)
t5=F.t.values; h5,l5,c5=F.h.values,F.l.values,F.c.values
WIN={'0930':(570,60,960),'1555':(955,35,1015),'1800':(1080,60,1380),'2000':(1200,60,60)}
COST=1.0; TICK=0.25
dates=sorted(set(N.dt.dt.date))
def ts(d,minute):  # ET timestamp seconds for date d at minute-of-day (minute may exceed 1440)
    base=pd.Timestamp(d).tz_localize('America/New_York')
    return int((base+pd.Timedelta(minutes=minute)).timestamp())
rows=[]
for d in dates:
    if pd.Timestamp(d).dayofweek>4: continue
    for wn,(ws,wl,fl) in WIN.items():
        if wn in('1800','2000') and pd.Timestamp(d).dayofweek==4: continue   # Friday evening = weekend
        T0=ts(d,ws); flat=ts(d,fl if fl>ws else fl+1440)
        a=np.searchsorted(t5,T0-3*3600); b=np.searchsorted(t5,T0)
        if b-a<12: continue
        H,L=h5[a:b].max(),l5[a:b].min(); iH=a+int(np.argmax(h5[a:b])); iL=a+int(np.argmin(l5[a:b]))
        R0=H-L
        if R0<30: continue
        dr=1 if iH>iL else -1
        start=iL if dr==1 else iH
        gap=None
        for k in range(max(start+2,a+2),b):
            if dr==1 and l5[k]>h5[k-2]: bot,top=h5[k-2],l5[k]
            elif dr==-1 and h5[k]<l5[k-2]: bot,top=h5[k],l5[k-2]
            else: continue
            later=slice(k+1,b)
            tapped=(l5[later]<=top).any() if dr==1 else (h5[later]>=bot).any()
            if not tapped: gap=(k,bot,top); break
        if gap is None: continue
        k5,bot,top=gap
        ote=(H-0.89*R0,H-0.79*R0) if dr==1 else (L+0.79*R0,L+0.89*R0)
        overlap=not (top<ote[0] or bot>ote[1])
        i0=np.searchsorted(t1,T0); iw=np.searchsorted(t1,T0+wl*60); ifl=np.searchsorted(t1,flat)
        if iw-i0<10: continue
        swing_from=np.searchsorted(t1,t5[k5-2])
        # tap
        tap=None
        for i in range(i0,iw):
            if (dr==1 and c1[i]<bot) or (dr==-1 and c1[i]>top): break   # spent
            if (dr==1 and l1[i]<=top) or (dr==-1 and h1[i]>=bot): tap=i; break
        if tap is None: continue
        for trig in ['IFVG','MSS','LIMIT']:
            ent=None; far=None
            if trig=='LIMIT':
                ent=tap; e=min(o1[tap],top) if dr==1 else max(o1[tap],bot)
                far=bot if dr==1 else top
            else:
                for i in range(tap,iw):
                    if i>tap and ((dr==1 and c1[i]<bot) or (dr==-1 and c1[i]>top)): break
                    if trig=='IFVG':
                        for k in range(i-1,max(tap-10,2),-1):
                            if dr==1 and h1[k]<l1[k-2] and c1[i]>l1[k-2] and c1[i-1]<=l1[k-2]: far=h1[k]; break
                            if dr==-1 and l1[k]>h1[k-2] and c1[i]<h1[k-2] and c1[i-1]>=h1[k-2]: far=l1[k]; break
                        if far is not None: ent=i; break
                    else:
                        piv=None
                        for k in range(i-3,max(tap-15,2),-1):
                            if dr==1 and h1[k]==h1[k-2:k+3].max(): piv=h1[k]; break
                            if dr==-1 and l1[k]==l1[k-2:k+3].min(): piv=l1[k]; break
                        if piv is not None and ((dr==1 and c1[i]>piv and c1[i-1]<=piv) or (dr==-1 and c1[i]<piv and c1[i-1]>=piv)):
                            ent=i; far=bot if dr==1 else top; break
                if ent is None: continue
                e=c1[ent]
            tgt=H if dr==1 else L
            tdist=(tgt-e)*dr
            if tdist<=0: continue
            # SMT: during window up to entry, NQ vs ES vs prior 30 min extreme
            p0=np.searchsorted(t1,T0-1800)
            try:
                ea=Ei.loc[t1[p0]] if t1[p0] in Ei.index else None; eb=Ei.loc[t1[ent]] if t1[ent] in Ei.index else None; e0=Ei.loc[t1[i0]] if t1[i0] in Ei.index else None
            except Exception: ea=eb=e0=None
            smt=0
            if ea is not None and eb is not None and e0 is not None and eb>e0 and e0>ea and i0>p0:
                if dr==1:
                    nq_swept=l1[i0:ent+1].min()<l1[p0:i0].min(); es_swept=el[e0:eb+1].min()<el[ea:e0].min()
                else:
                    nq_swept=h1[i0:ent+1].max()>h1[p0:i0].max(); es_swept=eh[e0:eb+1].max()>eh[ea:e0].max()
                smt=int(nq_swept!=es_swept)
            sf=min(swing_from,ent); sw=(l1[sf:ent+1].min()-TICK) if dr==1 else (h1[sf:ent+1].max()+TICK)
            stops={'SWING':sw,'IFVG':(far-TICK*dr),'FIXED20':e-20*dr}
            for sn,sp in stops.items():
                R=(e-sp)*dr
                if R<=0: continue
                res=None; hit=0
                for q in range(ent+(0 if trig=='LIMIT' else 1),ifl):
                    if (dr==1 and l1[q]<=sp) or (dr==-1 and h1[q]>=sp): res=sp; break
                    if (dr==1 and h1[q]>=tgt) or (dr==-1 and l1[q]<=tgt): res=tgt; hit=1; break
                if res is None: res=c1[min(ifl,len(c1)-1)-1]
                pts=(res-e)*dr-COST
                rows.append(dict(date=d,win=wn,dir=dr,trig=trig,stop=sn,overlap=int(overlap),smt=smt,entry=e,stop_px=sp,target=tgt,
                                 risk_pts=R,target_pts=tdist,rr=tdist/R,in_model=int(20<=tdist<=120),pts=pts,R=pts/R,hit=hit))
T=pd.DataFrame(rows); T['y']=pd.to_datetime(T.date).dt.year; T.to_pickle('gs_trades.pkl'); print(len(T),'trade-rows')
