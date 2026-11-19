"""ICT 'Ends...' series ES model backtest.
Rules (stated by ICT, Ends Parts 3-4): AM 9:30-11:30 / PM 1:30-3:30 NY; pools = prev week H/L, prev day H/L,
prev session H/L (AM: 8:30-9:30; PM: 9:30-13:30); raid of pool -> displacement -> MSS (5m swing broken)
-> FVG in displacement leg at/above (shorts) / at/below (longs) equilibrium of the swing; drop 5->1m;
limit at FVG near edge (<=5 wide) or CE (>5 wide); 4pt stop, 5.25pt target, never moved, no partials;
never chase; one retry at the same level; one setup per day.
Tester choices are flagged TC.
"""
import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np

def swings_low(l):  # 3-bar swing low confirmed at i+1
    return [(i) for i in range(1,len(l)-1) if l[i]<l[i-1] and l[i]<l[i+1]]

def find_fvg(m1, t0, t1, side, eq):
    """search 5,4,3,2,1m bars covering [t0,t1] for FVG in leg; return (lo,hi,ready_time) of most recent qualifying"""
    seg=m1[(m1.dt>=t0)&(m1.dt<=t1)]
    if len(seg)<3: return None
    for tf in [5,4,3,2,1]:
        b=seg.set_index('dt')[['o','h','l','c']].resample(f'{tf}min',origin=t0).agg({'o':'first','h':'max','l':'min','c':'last'}).dropna()
        if len(b)<3: continue
        h=b.h.values; l=b.l.values; idx=b.index
        best=None
        for i in range(2,len(b)):
            if side=='S' and l[i-2]>h[i]:
                lo,hi=h[i],l[i-2]
                if hi>=eq: best=(lo,hi,idx[i]+pd.Timedelta(minutes=tf))
            if side=='L' and h[i-2]<l[i]:
                lo,hi=h[i-2],l[i]
                if lo<=eq: best=(lo,hi,idx[i]+pd.Timedelta(minutes=tf))
        if best: return best+(tf,)
    return None

def run(mk='ES', stop=4.0, tgt=5.25, cost=0.5, disp=0.0, scale=None, windows=('AM','PM'), bias=None):
    d=load(mk); d['date']=d.dt.dt.date
    d5=d.set_index('dt')[['o','h','l','c']].resample('5min').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
    d5['date']=d5.dt.dt.date; d5['m']=d5.dt.dt.hour*60+d5.dt.dt.minute
    d5['rng']=d5.h-d5.l; d5['avgr']=d5.rng.rolling(48).mean().shift(1)
    # day/week pools from trading-day sessions (18:00-17:00)
    daily=d.groupby('td').agg(h=('h','max'),l=('l','min'),o=('o','first'),c=('c','last'))
    daily.index=pd.to_datetime(daily.index)
    daily=daily[daily.index.weekday<5]
    daily['pdh']=daily.h.shift(1); daily['pdl']=daily.l.shift(1)
    daily['adr']=(daily.h-daily.l).rolling(20).mean().shift(1)
    wk=daily.resample('W-FRI').agg({'h':'max','l':'min','o':'first','c':'last'})
    wk['pwh']=wk.h.shift(1); wk['pwl']=wk.l.shift(1); wk['pwdir']=np.sign(wk.c-wk.o).shift(1)
    daily=daily.join(wk[['pwh','pwl','pwdir']].reindex(daily.index,method='bfill'))
    ref_adr=daily.loc['2022'].adr.mean()
    g1={k:v for k,v in d.groupby('date')}; gtd={k:v for k,v in d.groupby('td')}; g5={k:v.reset_index(drop=True) for k,v in d5.groupby('date')}
    trades=[]
    for day,row in daily.iterrows():
        dd=day.date()
        if dd not in g1 or pd.isna(row.pwh) or pd.isna(row.pdh): continue
        m1=g1[dd]; b5=g5[dd]
        st,tg=stop,tgt
        if scale=='adr': k=row.adr/ref_adr; st,tg=stop*k,tgt*k
        done=False
        for w in windows:
            if done: break
            ws,we=(570,690) if w=='AM' else (810,930)
            if w=='AM':
                ses=m1[(m1.m>=510)&(m1.m<570)]; scan0=510
            else:
                ses=m1[(m1.m>=570)&(m1.m<810)]; scan0=720
            if len(ses)==0: continue
            hp={'PWH':row.pwh,'PDH':row.pdh,'SESH':ses.h.max()}
            lp={'PWL':row.pwl,'PDL':row.pdl,'SESL':ses.l.min()}
            # pools already taken out before scan start (since 18:00) are not fresh -> TC: require untouched until scan0, except session pool (fresh by construction)
            sess=gtd.get(dd); pre=sess[(sess.dt.dt.date<dd)|(sess.m<scan0)] if sess is not None else m1[m1.m<scan0]
            hp={k:v for k,v in hp.items() if k=='SESH' or pre.h.max()<v}
            lp={k:v for k,v in lp.items() if k=='SESL' or pre.l.min()>v}
            bars=b5[(b5.m>=scan0)&(b5.m<we)].reset_index(drop=True)
            if w=='AM':  # session pool only valid from 9:30
                pass
            raidS=raidL=None
            for i in range(len(bars)):
                bar=bars.iloc[i]
                if bar.m>=we-5: break
                # raids
                for k,v in hp.items():
                    if bar.h>v and (k!='SESH' or bar.m>=ws-0):
                        if raidS is None: raidS=dict(pool=k,i=i,ext=bar.h,exti=i)
                if raidS and bar.h>raidS['ext']: raidS['ext']=bar.h; raidS['exti']=i
                for k,v in lp.items():
                    if bar.l<v and (k!='SESL' or bar.m>=ws):
                        if raidL is None: raidL=dict(pool=k,i=i,ext=bar.l,exti=i)
                if raidL and bar.l<raidL['ext']: raidL['ext']=bar.l; raidL['exti']=i
                if bar.m+5<ws+5 and bar.m<ws: continue  # MSS must close inside window
                for side,rd in (('S',raidS),('L',raidL)):
                    if rd is None or i<=rd['exti']: continue
                    if bias=='pw' and ((side=='S' and not row.pwdir<0) or (side=='L' and not row.pwdir>0)): continue
                    # latest confirmed 5m swing before extreme (use bars of whole day up to ext)
                    hist=b5[b5.dt<=bars.dt[rd['exti']]].reset_index(drop=True)
                    if len(hist)<3: continue
                    if side=='S':
                        sw=[j for j in range(1,len(hist)-1) if hist.l[j]<hist.l[j-1] and hist.l[j]<hist.l[j+1]]
                        if not sw: continue
                        lvl=hist.l[sw[-1]]; mss=bar.c<lvl
                    else:
                        sw=[j for j in range(1,len(hist)-1) if hist.h[j]>hist.h[j-1] and hist.h[j]>hist.h[j+1]]
                        if not sw: continue
                        lvl=hist.h[sw[-1]]; mss=bar.c>lvl
                    if not mss: continue
                    leg=bars.iloc[rd['exti']:i+1]
                    # TC displacement: MSS bar range >= disp * avg 5m range and body >=50% of range
                    if disp>0:
                        body=abs(bar.c-bar.o)
                        if not (bar.rng>=disp*bar.avgr and body>=0.5*bar.rng):
                            # idea consumed once MSS happens without displacement
                            if side=='S': raidS=None
                            else: raidL=None
                            continue
                    t0=bars.dt[rd['exti']]; t1=bar['dt']+pd.Timedelta(minutes=5)
                    if side=='S': eq=(rd['ext']+leg.l.min())/2
                    else: eq=(rd['ext']+leg.h.max())/2
                    fv=find_fvg(m1,t0,t1-pd.Timedelta(minutes=1),side,eq)
                    if side=='S': raidS=None
                    else: raidL=None
                    if not fv: continue
                    lo,hi,ready,tf=fv
                    width=hi-lo
                    if width<=5*(st/4.0): E=lo if side=='S' else hi
                    else: E=(lo+hi)/2
                    sgn=-1 if side=='S' else 1
                    SL=E-sgn*st; TP=E+sgn*tg
                    res=simulate(m1,t1,E,SL,TP,sgn,we,lo,hi)
                    if res is None: continue
                    pts=sum(res[0])-cost*res[2]
                    trades.append(dict(date=dd,win=w,side=side,pool=rd['pool'],tf=tf,E=E,width=width,stop=st,tgt=tg,
                        pts=pts,r=pts/st,leg1=res[0][0]-cost,outcome=res[1],legs=res[2],t=res[3]))
                    done=True; break
                if done: break
    return pd.DataFrame(trades)

def simulate(m1,t_start,E,SL,TP,sgn,we,lo,hi,retry_allowed=True):
    """limit at E placed at t_start; must fill before window end; never chase (cancel if TP touched first).
    Returns (list of leg results in points, outcome, n_legs, exit time)."""
    x=m1[m1.dt>=t_start]; vals=x[['m','o','h','l','c']].values; dts=x.dt.values
    st=abs(E-SL); tg=abs(TP-E); legs=[]; state='wait'
    for k in range(len(vals)):
        m,o,h,l,c=vals[k]; ts=pd.Timestamp(dts[k])
        hitE=(sgn==1 and l<=E) or (sgn==-1 and h>=E)
        hitS=(sgn==1 and l<=SL) or (sgn==-1 and h>=SL)
        hitT=(sgn==1 and h>=TP) or (sgn==-1 and l<=TP)
        if state in ('wait','lost','rearm'):
            if m>=we or hitT and state!='lost':   # window over, or never chase
                return (legs,'stop' if legs else None,len(legs),ts) if legs else None
            if state=='lost':
                if (sgn==1 and h>hi) or (sgn==-1 and l<lo): state='rearm'
                continue
            if hitE:
                state='in'
                if hitS:   # same-bar stop, conservative
                    legs.append(-st)
                    if retry_allowed and len(legs)==1: state='lost'; continue
                    return (legs,'stop2' if len(legs)==2 else 'stop',len(legs),ts)
            continue
        if state=='in':
            if hitS:
                legs.append(-st)
                if retry_allowed and len(legs)==1: state='lost'; continue
                return (legs,'stop2' if len(legs)==2 else 'stop',len(legs),ts)
            if hitT: legs.append(tg); return (legs,'target',len(legs),ts)
            if m>=955: legs.append((c-E)*sgn); return (legs,'eod',len(legs),ts)
    return (legs,'end',len(legs),None) if legs else None

if __name__=='__main__':
    import itertools, pickle
    out={}
    for mk,disp,scale in [('ES',0,None),('ES',1.5,None),('ES',0,'adr'),('ES',1.5,'adr')]:
        t=run(mk,disp=disp,scale=scale); out[(mk,disp,scale)]=t
        t.to_csv(f'/home/claude/work/ends_{mk}_d{disp}_{scale}.csv',index=False)
        print(mk,disp,scale,len(t))
