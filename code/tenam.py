"""10 AM 4H body model (video note 01). Long shown; short mirrored.
Bias: pdir (prior day color) | london (opposite side of the London sweep of Asia = 'London formed low of day') | wtrend (weekly candle color) | coded (rulebook: weekly trend + draw exists)
Wick: after 10:00 price trades beyond the 10 AM open AGAINST bias (min depth wick_min*ADR).
Entry: first 1m body close back through the 10 AM open (in bias direction) after the wick, 10:00-end_entry.
Stop: wick extreme (since 10:00) +/- buffer.  Exit: 14:00 (4H close) | fixed RR target (then 14:00).
Filters: smt (ES/NQ fails to take its 9:30-10:00 extreme while traded symbol's wick does), pd (10AM open inside an open HTF FVG in bias dir)."""
import sys, pickle; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
from engine import load
sym=sys.argv[1]; other='ES1M' if sym=='NQ1M' else 'NQ1M'
K={'NQ1M':1.0,'ES1M':1/3.2,'GC1M':0.1007,'SI1M':0.0026,'YM1M':1.719}; CO={'NQ1M':1.0,'ES1M':0.5,'GC1M':0.3,'SI1M':0.01,'YM1M':2.0}; PT={'NQ1M':2.0,'ES1M':5.0,'GC1M':10.0,'SI1M':1000.0,'YM1M':0.5}
TK={'NQ1M':0.25,'ES1M':0.25,'GC1M':0.1,'SI1M':0.005,'YM1M':1.0}
k_=K[sym]; cost=CO[sym]; ptv=PT[sym]; TICK=TK[sym]
df=load(sym+'_1m'); df['m']=(df.hm//100)*60+df.hm%100
o,h,l,c,m,t=df.o.values,df.h.values,df.l.values,df.c.values,df.m.values,df.t.values
ctx=pickle.load(open(f'ctx_{sym}.pkl','rb'))
OT=load(other+'_1m'); oidx=pd.Series(np.arange(len(OT)),index=OT.t.values); oh,ol=OT.h.values,OT.l.values
NEWS=pd.read_csv('/home/claude/data/news_days.csv'); fomc=set(pd.to_datetime(NEWS[NEWS.type=='FOMC'].day).dt.date)
def run(bias='pdir',wick_min=0.0,end_entry=720,tgt=None,smt=False,pd_=False,stop_max=60,days='all',no_fomc=True):
    out=[]
    for d0,x in ctx.items():
        if days=='tue-thu' and x['dow'] not in (1,2,3): continue
        if no_fomc and d0 in fomc: continue
        if bias=='pdir': dd=x['pdir']
        elif bias=='wtrend': dd=x['wtrend']
        elif bias=='coded': dd=x['wtrend'] if (x['wtrend'] in (1,-1) and x['draws'][int(x['wtrend'])] is not None) else 0
        elif bias=='london':
            dl=x['LL']<x['AL']; dh=x['LH']>x['AH']
            dd=1 if (dl and not dh) else (-1 if (dh and not dl) else 0)
        if dd not in (1,-1): continue
        d=int(dd); i930=x['i930']; i10=i930+30; i14=i930+270
        if i14>x['i1'] or m[i10]!=600 or m[i14]!=840: continue
        O10=o[i10]; ext=None; ext_i=None; ent=None
        if pd_:
            if not any(zd==d and zb<=O10<=zt for (tf,zd,zb,zt) in x['zones']): continue
        for k in range(i10,i10+(end_entry-600)):
            if d==1:
                if ext is None or l[k]<ext: ext=l[k]; ext_i=k
                wick=O10-ext
                if wick>=max(wick_min*x['adr'],0.25) and c[k]>O10 and c[k]>o[k] and k>ext_i-1 and ext<O10:
                    ent=k; break
            else:
                if ext is None or h[k]>ext: ext=h[k]; ext_i=k
                wick=ext-O10
                if wick>=max(wick_min*x['adr'],0.25) and c[k]<O10 and c[k]<o[k] and ext>O10:
                    ent=k; break
        if ent is None: continue
        if smt:
            ref=range(i930,i10); js=[oidx.get(t[q],-1) for q in ref]; js=[q for q in js if q>=0]
            jw=[oidx.get(t[q],-1) for q in range(i10,ent+1)]; jw=[q for q in jw if q>=0]
            if not js or not jw: continue
            own_ref=l[i930:i10].min() if d==1 else h[i930:i10].max()
            took_own=(ext<own_ref) if d==1 else (ext>own_ref)
            took_oth=(ol[jw].min()<ol[js].min()) if d==1 else (oh[jw].max()>oh[js].max())
            if not (took_own!=took_oth): continue
        e=c[ent]; st=ext-0.25*d; R=(e-st)*d
        if R<=0 or R>stop_max*k_: continue
        T=None if tgt is None else e+d*tgt*R
        res=None
        for q in range(ent+1,i14+1):
            if q==i14: res=o[q]; break
            if d==1:
                if l[q]<=st: res=st; break
                if T is not None and h[q]>=T: res=T; break
            else:
                if h[q]>=st: res=st; break
                if T is not None and l[q]<=T: res=T; break
        pts=(res-e)*d-cost; n=int(250//(R*ptv))
        out.append(dict(td=d0,d=d,R=pts/R,risk=R,usd=n*pts*ptv if n else 0,hitR=(res-e)*d/R))
    return pd.DataFrame(out)
def summ(T):
    if len(T)==0: return dict(n=0)
    L=(T.R<=0).astype(int).values; mx=cur=0
    for v in L: cur=cur+1 if v else 0; mx=max(mx,cur)
    eq=T.usd.cumsum(); yrs=T.groupby(pd.to_datetime(T.td).dt.year).R.sum()
    return dict(n=len(T),win=round((T.R>0).mean()*100),avgR=round(T.R.mean(),3),streak=mx,maxDD=round((eq-eq.cummax()).min()),usd=round(T.usd.sum()),yrs=f'{(yrs>0).sum()}/{len(yrs)}',risk=round(T.risk.mean(),1))
rows=[]
import itertools
for bias,wm,tg,smt,pd_,days in itertools.product(['pdir','london','wtrend','coded'],[0.0,0.05,0.1],[None,3.0,2.0],[False,True],[False,True],['all','tue-thu']):
    T=run(bias,wm,720,tg,smt,pd_,days=days)
    if len(T)==0: continue
    y=pd.to_datetime(T.td).dt.year
    for part,sub in [('train',T[y<=2022]),('test',T[y>=2023])]:
        s=summ(sub); s.update(sym=sym,bias=bias,wick=wm,tgt=str(tg),smt=smt,pd=pd_,days=days,part=part); rows.append(s)
R=pd.DataFrame(rows); R.to_csv(f'tenam_{sym}.csv',index=False); print('done',len(R))
