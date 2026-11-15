"""Tori Trades trendline model (rules-based approximation). Assumptions are listed in the write-up.
Swings: fractal pivots (N bars each side, confirmed N bars later). Rising line = last two confirmed swing lows when the 2nd is higher;
valid if no candle CLOSED below it since p1. Falling line mirrored on swing highs.
Entries (one position at a time):
 BOUNCE: price touches the respected line (low <= line + tol) and the candle closes back on the right side -> enter at close (in line direction).
 RETEST: an opposite line is broken by a close; later price pulls back to it (within tol) and closes on the new side -> enter.
 REACT:  enter on the candle close that breaks a line (long on falling-line break, short on rising-line break).
Stop/exit: candle CLOSE through the current line in trade direction. The line trails: as new swing pivots confirm in the trade direction
 the newest valid line replaces it (never loosens). No take profit.
R = entry minus line value at entry (min 0.1 ATR). Costs per round trip in points."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
COST={'GC1M':0.3,'SI1M':0.01,'YM1M':2.0,'NQ1M':1.0,'ES1M':0.5}
PV={'GC1M':10,'SI1M':1000,'YM1M':0.5,'NQ1M':2,'ES1M':5}     # micro $/pt
def bars(sym,rule):
    d=load(sym+'_1m'); x=d.set_index('dt')[['o','h','l','c']]
    off='18h' if rule=='4h' else None
    r=x.resample(rule,offset=off).agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index() if off else x.resample(rule).agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
    tr=np.maximum(r.h-r.l,np.maximum((r.h-r.c.shift()).abs(),(r.l-r.c.shift()).abs())); r['atr']=tr.rolling(14).mean()
    return r
def run(r,cost,N=3,tolk=0.15,mode='BOUNCE+RETEST'):
    o,h,l,c,atr,dt=r.o.values,r.h.values,r.l.values,r.c.values,r.atr.values,r.dt.values
    n=len(c); SL=[];SH=[]
    def line(piv,vals,i):
        # newest valid line from last two pivots (ascending for lows / descending for highs) - returns (p1,p2,y1,y2) or None
        if len(piv)<2: return None
        p1,p2=piv[-2],piv[-1]; y1,y2=vals[p1],vals[p2]
        return (p1,p2,y1,y2)
    def val(L,i): p1,p2,y1,y2=L; return y1+(y2-y1)*(i-p1)/(p2-p1)
    up=None; dn=None; up_dead=True; dn_dead=True
    broken_dn=None; broken_up=None    # lines broken, waiting for retest
    pos=0; trades=[]; ent=None
    for i in range(N*2+15,n):
        p=i-N
        if l[p]==l[p-N:p+N+1].min():
            SL.append(p)
            if len(SL)>=2 and l[SL[-1]]>l[SL[-2]]:
                up=line(SL,l,i); up_dead=any(c[k]<val(up,k) for k in range(up[1],i))
        if h[p]==h[p-N:p+N+1].max():
            SH.append(p)
            if len(SH)>=2 and h[SH[-1]]<h[SH[-2]]:
                dn=line(SH,h,i); dn_dead=any(c[k]>val(dn,k) for k in range(dn[1],i))
        a=atr[i]
        if np.isnan(a): continue
        tol=tolk*a
        # manage open trade
        if pos!=0:
            L=trail
            # tighten to newest valid line in trade direction
            if pos==1 and up is not None and not up_dead and up[1]>trail[1] and val(up,i)>=val(trail,i): trail=up
            if pos==-1 and dn is not None and not dn_dead and dn[1]>trail[1] and val(dn,i)<=val(trail,i): trail=dn
            lv=val(trail,i)
            if (pos==1 and c[i]<lv) or (pos==-1 and c[i]>lv):
                pts=(c[i]-e)*pos-cost
                trades.append(dict(entry_t=dt[ei],exit_t=dt[i],dir=pos,setup=setup,e=e,x=c[i],R0=R0,pts=pts,R=pts/R0,bars=i-ei))
                pos=0
        # update line states with this candle's close
        if up is not None and not up_dead and c[i]<val(up,i):
            up_dead=True; broken_up=(up,i)
        if dn is not None and not dn_dead and c[i]>val(dn,i):
            dn_dead=True; broken_dn=(dn,i)
        if pos!=0: continue
        sig=None
        if 'BOUNCE' in mode:
            if up is not None and not up_dead and i>up[1]+N:
                lv=val(up,i)
                if l[i]<=lv+tol and c[i]>lv: sig=(1,up,'BOUNCE')
            if sig is None and dn is not None and not dn_dead and i>dn[1]+N:
                lv=val(dn,i)
                if h[i]>=lv-tol and c[i]<lv: sig=(-1,dn,'BOUNCE')
        if sig is None and 'RETEST' in mode:
            if broken_dn is not None and i>broken_dn[1] and i-broken_dn[1]<=48:
                L=broken_dn[0]; lv=val(L,i)
                if l[i]<=lv+tol and c[i]>lv: sig=(1,L,'RETEST'); broken_dn=None
            if sig is None and broken_up is not None and i>broken_up[1] and i-broken_up[1]<=48:
                L=broken_up[0]; lv=val(L,i)
                if h[i]>=lv-tol and c[i]<lv: sig=(-1,L,'RETEST'); broken_up=None
        if sig is None and mode=='REACT':
            if broken_dn is not None and broken_dn[1]==i: sig=(1,broken_dn[0],'REACT')
            elif broken_up is not None and broken_up[1]==i: sig=(-1,broken_up[0],'REACT')
        if sig is None: continue
        pos,trail,setup=sig; e=c[i]; ei=i
        R0=max(abs(e-val(trail,i)),0.1*a)
    T=pd.DataFrame(trades)
    if len(T): T['y']=pd.to_datetime(T.entry_t).dt.year
    return T
if __name__=='__main__':
    rows=[]
    for sym in ['GC1M','SI1M','YM1M','NQ1M']:
        for tf in ['1h','4h']:
            r=bars(sym,tf)
            for mode in ['BOUNCE+RETEST','REACT']:
                T=run(r,COST[sym],mode=mode)
                if len(T)==0: continue
                T.to_pickle(f'tori_{sym}_{tf}_{mode}.pkl')
                usd=T.pts*PV[sym]; eq=usd.cumsum(); yr=T.groupby('y').R.sum()
                hrs=T.bars.mean()*(1 if tf=='1h' else 4)
                rows.append(dict(mkt=sym[:2],tf=tf,entry=mode,trades_yr=round(len(T)/8.8),win=round((T.pts>0).mean()*100),avgR=round(T.R.mean(),3),
                    totR=round(T.R.sum()),learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),
                    usd_yr_micro=round(usd.sum()/8.8),maxDD_micro=round((eq-eq.cummax()).min()),green=f'{(yr>0).sum()}/{len(yr)}',
                    avg_hold_h=round(hrs,1),bestR=round(T.R.max(),1)))
                print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv('tori_results.csv',index=False)
