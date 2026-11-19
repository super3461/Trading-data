"""ICT filters on the two survivors: high/low resistance (first-30-min candle overlap), opening-gap size,
Monday, ES/NQ relative-strength leader, calendar no-trade days (post-holiday, NFP week, day after a large-range day)."""
import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np

def features(mk):
    d=load(mk); d['date']=d.dt.dt.date
    rows=[]
    for dd,x in d.groupby('date'):
        if pd.Timestamp(dd).weekday()>=5: continue
        x=x.set_index('m')
        a=x.loc[570:599]
        if len(a)<20: continue
        h,l=a.h.values,a.l.values
        ov=(np.minimum(h[1:],h[:-1])-np.maximum(l[1:],l[:-1]))/np.maximum(h[1:]-l[1:],1e-9)
        rows.append(dict(date=dd,overlap=np.clip(ov,0,1).mean(),o930=x.o.get(570,np.nan),
            c1614=x.c.get(974,np.nan),c1559=x.c.get(959,np.nan),
            o_mid=x.o.get(0,np.nan),c0959=x.c.get(599,np.nan),
            rh=x.h.loc[570:959].max(),rl=x.l.loc[570:959].min()))
    f=pd.DataFrame(rows).sort_values('date').reset_index(drop=True)
    f['prevc']=f.c1614.shift(1).fillna(f.c1559.shift(1))
    f['adr']=(f.rh-f.rl).rolling(20).mean().shift(1)
    f['gap']=(f.o930-f.prevc).abs(); f['gapz']=f.gap/f.adr
    f['rs']=(f.c0959-f.o_mid)/f.adr           # move midnight->10:00 in ADR units (signed)
    f['bigprev']=((f.rh-f.rl).shift(1)>1.5*f.adr)
    dt=pd.to_datetime(f.date)
    f['mon']=dt.dt.weekday==0
    # post-holiday: previous weekday has no data (exchange closed)
    prev_bd=dt-pd.offsets.BDay(1)
    have=set(dt.dt.date)
    f['posthol']=[p.date() not in have for p in prev_bd]; f.loc[0,'posthol']=False
    # NFP Friday = first Friday of month (approx, TC); NFP week = Mon-Fri containing it
    fri=dt+pd.to_timedelta((4-dt.dt.weekday)%7,unit='D')
    nfp_fri=fri.dt.day<=7
    f['nfpweek']=nfp_fri; f['wd']=dt.dt.weekday
    f['nfp_late']=nfp_fri&((f.wd>=3))      # Thu/Fri of NFP week (Wed after 11:00 handled per trade)
    f['nfp_wed']=nfp_fri&(f.wd==2)
    return f.set_index('date')

def stat(s):
    s=s.dropna()
    if len(s)<5: return f"n={len(s)}"
    return f"n={len(s):4d} avg={s.mean():+.3f} t={s.mean()/s.std()*np.sqrt(len(s)):+.2f}"

if __name__=='__main__':
    F={mk:features(mk) for mk in ['NQ','ES']}
    for mk in F: F[mk].to_csv(f'/home/claude/work/feat_{mk}.csv')
    out=[]
    def P(*a):
        s=' '.join(str(x) for x in a); print(s); out.append(s)
    # ---- 10 AM model ----
    T=[]
    for mk in ['NQ','ES']:
        t=pd.read_csv(f'/home/claude/work/surv_tenam_{mk}.csv')
        t['date']=pd.to_datetime(t.td).dt.date; t['mk']=mk
        t=t.join(F[mk],on='date')
        t['ent_m']=t.t_ent.str[11:13].astype(int)*60+t.t_ent.str[14:16].astype(int)
        t['tight']=t.risk<0.127*t.adr*1.0
        T.append(t)
    T=pd.concat(T); T['yr']=pd.to_datetime(T.date).dt.year; T['half']=np.where(T.yr<=2022,'18-22','23-26')
    def split(df,col,name,val='r'):
        for h in ['18-22','23-26']:
            x=df[df.half==h]
            P(f"  {name:28s} {h}: KEPT {stat(x[~x[col]][val])} | REMOVED {stat(x[x[col]][val])}")
    P("=== 10 AM body model (NQ+ES, all trades) — base:",stat(T.r))
    T['tercile']=pd.qcut(T.overlap,3,labels=['low-res','mid','high-res'])
    P("Resistance (first-30-min overlap terciles):")
    for h in ['18-22','23-26']:
        P('  ',h,{k:stat(v.r) for k,v in T[T.half==h].groupby('tercile',observed=True)})
    T['f_highres']=T.tercile=='high-res'
    split(T,'f_highres','skip high-resistance days')
    T['f_mon']=T.mon; split(T,'f_mon','skip Mondays')
    T['f_smallgap']=T.gapz<0.15; split(T,'f_smallgap','skip gap<0.15 ADR')
    T['f_posthol']=T.posthol; split(T,'f_posthol','skip post-holiday days')
    T['f_nfp']=T.nfp_late|(T.nfp_wed&(T.ent_m>=660)); split(T,'f_nfp','skip NFP wk Wed>11/Thu/Fri')
    T['f_bigprev']=T.bigprev; split(T,'f_bigprev','skip day after big range')
    # relative strength: both markets traded same day same direction
    both=T.pivot_table(index='date',columns='mk',values=['r','d'],aggfunc='first').dropna()
    both=both[both[('d','NQ')]==both[('d','ES')]]
    rsN=F['NQ'].rs.reindex(both.index); rsE=F['ES'].rs.reindex(both.index)
    dirn=both[('d','NQ')]
    nq_lead=(rsN*dirn)>(rsE*dirn)   # NQ stronger in trade direction
    lead=np.where(nq_lead,both[('r','NQ')],both[('r','ES')]); lag=np.where(nq_lead,both[('r','ES')],both[('r','NQ')])
    P(f"RS leader (days both fired same way, n={len(both)}): leader {stat(pd.Series(lead))} | laggard {stat(pd.Series(lag))} | rulebook 'take NQ' {stat(both[('r','NQ')])}")
    # ---- Noise area NQ ----
    N=pd.read_csv('/home/claude/work/surv_noise_NQ.csv'); N['date']=pd.to_datetime(N.td).dt.date
    N=N.join(F['NQ'],on='date'); N['yr']=pd.to_datetime(N.date).dt.year; N['half']=np.where(N.yr<=2022,'18-22','23-26')
    N['rsdiff']=(F['NQ'].rs.reindex(N.date).values-F['ES'].rs.reindex(N.date).values)
    P("\n=== Noise area NQ (pts/day) — base:",stat(N.pts))
    N['tercile']=pd.qcut(N.overlap,3,labels=['low-res','mid','high-res'])
    for h in ['18-22','23-26']:
        P('  ',h,{k:stat(v.pts) for k,v in N[N.half==h].groupby('tercile',observed=True)})
    N['f_highres']=N.tercile=='high-res'; split(N,'f_highres','skip high-resistance days','pts')
    N['f_mon']=N.mon; split(N,'f_mon','skip Mondays','pts')
    N['f_smallgap']=N.gapz<0.15; split(N,'f_smallgap','skip gap<0.15 ADR','pts')
    N['f_posthol']=N.posthol; split(N,'f_posthol','skip post-holiday days','pts')
    N['f_nfp']=N.nfp_late|N.nfp_wed; split(N,'f_nfp','skip NFP wk Wed/Thu/Fri','pts')
    N['f_bigprev']=N.bigprev; split(N,'f_bigprev','skip day after big range','pts')
    N['f_eslead']=N.rsdiff.abs()<0;
    q=pd.qcut(N.rsdiff.abs(),3,labels=['NQ≈ES','mid','big divergence'])
    for h in ['18-22','23-26']:
        P('   RS |NQ-ES| divergence',h,{k:stat(v.pts) for k,v in N[N.half==h].groupby(q[N.half==h],observed=True)})
    open('/home/claude/work/filters_out.txt','w').write('\n'.join(out))
