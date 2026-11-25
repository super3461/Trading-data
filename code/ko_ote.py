"""NQ.Christian KO + OTE model backtest (NQ 1m, Dukascopy CFD 2018-2026).
KO line = prior NY session's 10:00 open (1m open of the 10:00 bar = 10 AM hourly open; identical on 1m data).
Model A: limit at KO, side = the side price comes from (touch from above -> long, from below -> short).
Model B: same tap, but only when KO sits at the 0.88-1.0 retracement (0.95 OTE +/-0.07) of a leg that broke a
  prior high (longs) / low (shorts) since 9:30; trigger = touch (limit) or confirm (1m close back through KO within 5 bars).
  The 'rejection order block CE' can't be defined objectively, so B = KO tap + 0.95 OTE confluence (TC).
Tester choices: windows, line validity, stop 15/20/25, target liq/2R/3R/10R, flat 15:55, cost 1 pt/trade,
same-bar stop counts, target not counted on the fill bar (conservative)."""
import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np, itertools

COST=1.0
WIN={'930-1100':(570,660),'930-1600':(570,955),'1000-1200':(600,720)}

def prep():
    d=load('NQ'); d['date']=d.dt.dt.date
    days=[]
    prevko=None; prevH=prevL=None
    for dd,x in d.groupby('date'):
        if pd.Timestamp(dd).weekday()>=5: continue
        x=x.reset_index(drop=True)
        r=x[(x.m>=570)&(x.m<960)]
        if len(r)<300: prevko=None; continue
        ko10=x.o[x.m==600]
        td=d[d.td==dd] if False else None
        if prevko is not None:
            days.append(dict(date=dd,ko=prevko,m=x.m.values,o=x.o.values,h=x.h.values,l=x.l.values,c=x.c.values,pdh=prevH,pdl=prevL))
        prevko=ko10.iloc[0] if len(ko10) else None; prevH=r.h.max(); prevL=r.l.min()
    return days

def sim(D,k,side,E,stop,tgt):
    m,h,l,c=D['m'],D['h'],D['l'],D['c']
    SL=E-side*stop
    if tgt=='liq':
        pre_h=h[(m>=0)&(np.arange(len(m))<k)]; pre_l=l[(m>=0)&(np.arange(len(m))<k)]
        cands=[pre_h.max() if len(pre_h) else np.nan, D['pdh']] if side==1 else [pre_l.min() if len(pre_l) else np.nan, D['pdl']]
        cands=[x for x in cands if pd.notna(x) and (x-E)*side>=stop]
        if not cands: return None
        TP=min(cands,key=lambda x:abs(x-E))
    else: TP=E+side*tgt*stop
    if (side==1 and l[k]<=SL) or (side==-1 and h[k]>=SL): return -stop-COST, k
    for q in range(k+1,len(m)):
        if m[q]>=955: return (c[q]-E)*side-COST, q
        if (side==1 and l[q]<=SL) or (side==-1 and h[q]>=SL): return -stop-COST, q
        if (side==1 and h[q]>=TP) or (side==-1 and l[q]<=TP): return abs(TP-E)-COST, q
    return (c[-1]-E)*side-COST, len(m)-1

def taps(D,ws,we):
    """yield (bar index, side) each time price touches KO coming from one side."""
    m,h,l,c,ko=D['m'],D['h'],D['l'],D['c'],D['ko']
    for k in range(1,len(m)):
        if m[k]<ws or m[k]>=we: continue
        if c[k-1]>ko and l[k]<=ko: yield k,1
        elif c[k-1]<ko and h[k]>=ko: yield k,-1

def ote_ok(D,k,side):
    m,h,l=D['m'],D['h'],D['l']; ko=D['ko']
    s=np.where(m>=570)[0]; s=s[s<k]
    if len(s)<5: return False
    i0=s[0]
    if side==1:
        iH=i0+np.argmax(h[i0:k]); H=h[iH]
        if iH==i0: return False
        iL=i0+np.argmin(l[i0:iH]); Lw=l[iL]
        prior=h[:iL]                                   # highs before the leg low (overnight + session)
        if len(prior)==0 or H<=prior.max(): return False   # leg must break a previous high
        if l[iH:k].min()<Lw if k>iH else False: return False
        rng=H-Lw;
        if rng<=0: return False
        ret=(H-ko)/rng
    else:
        iL=i0+np.argmin(l[i0:k]); Lw=l[iL]
        if iL==i0: return False
        iH=i0+np.argmax(h[i0:iL]); H=h[iH]
        prior=l[:iH]
        if len(prior)==0 or Lw>=prior.min(): return False
        if k>iL and h[iL:k].max()>H: return False
        rng=H-Lw
        if rng<=0: return False
        ret=(ko-Lw)/rng
    return 0.88<=ret<=1.0

def run(days,model,win,valid,stop,tgt,trig='touch'):
    ws,we=WIN[win]; out=[]
    for D in days:
        n=0; busy_until=-1
        for k,side in taps(D,ws,we):
            if k<=busy_until: continue
            if model=='B' and not ote_ok(D,k,side): continue
            E=D['ko']; kk=k
            if model=='B' and trig=='confirm':
                kk=None
                for q in range(k,min(k+6,len(D['m']))):
                    if (side==1 and D['c'][q]>E) or (side==-1 and D['c'][q]<E): kk=q; break
                if kk is None: continue
                E=D['c'][kk]
                if (side==1 and D['l'][kk]<=E-stop) or (side==-1 and D['h'][kk]>=E+stop): pass
            res=sim(D,kk,side,E,stop,tgt)
            if res is None: continue
            pts,qx=res; out.append(dict(date=D['date'],side=side,pts=pts)); n+=1; busy_until=qx
            if valid=='first' or n>=2 or pts>0: break
    return pd.DataFrame(out)

def summ(t,stop):
    if len(t)==0: return dict(n=0)
    t=t.copy(); t['yr']=pd.to_datetime(t.date).dt.year
    w=t[t.pts>0]; ls=t[t.pts<=0]
    eq=(t.pts*2).cumsum(); dd=(eq-eq.cummax()).min()
    y=t.groupby('yr').pts.sum()
    return dict(n=len(t),per_yr=round(len(t)/8.8),win=round(len(w)/len(t),3),avg_win=round(w.pts.mean(),1) if len(w) else 0,
        avg_loss=round(ls.pts.mean(),1),PF=round(w.pts.sum()/-ls.pts.sum(),2) if len(ls) else np.inf,
        pts_tr=round(t.pts.mean(),2),R=round(t.pts.mean()/stop,3),R1822=round(t[t.yr<=2022].pts.mean()/stop,3),R2326=round(t[t.yr>=2023].pts.mean()/stop,3),
        usd_yr_MNQ=round(t.pts.sum()*2/8.8),maxDD_MNQ=round(dd),green=f"{(y>0).sum()}/{len(y)}",t=round(t.pts.mean()/t.pts.std()*np.sqrt(len(t)),2))

if __name__=='__main__':
    part=sys.argv[1]
    days=prep()
    rows=[]
    grid=[('A',w,v,s,g,'touch') for w in WIN for v in ['first','rearm'] for s in [15,20,25] for g in ['liq',2,3,10]] if part=='A' else \
         [('B',w,'first',s,g,tr) for w in WIN for tr in ['touch','confirm'] for s in [15,20,25] for g in ['liq',2,3,10]]
    for model,w,v,s,g,tr in grid:
        t=run(days,model,w,v,s,g,tr)
        rows.append(dict(model=model,window=w,valid=v,trigger=tr,stop=s,target=g,**summ(t,s)))
        print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv(f'/home/claude/work/ko_results_{part}.csv',index=False)
