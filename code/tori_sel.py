import sys; sys.argv=['x']; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd
src=open('/home/claude/bt/tori.py').read().split("if __name__")[0]
src=src.replace("def run(r,cost,N=3,tolk=0.15,mode='BOUNCE+RETEST'):","def run(r,cost,N=3,tolk=0.15,mode='BOUNCE+RETEST',XB=0.0,TP=None,dtrend=None,wtrend=None):")
src=src.replace("""            lv=val(trail,i)
            if (pos==1 and c[i]<lv) or (pos==-1 and c[i]>lv):
                pts=(c[i]-e)*pos-cost""","""            lv=val(trail,i)
            xp=None
            if TP is not None and ((pos==1 and h[i]>=e+TP*R0) or (pos==-1 and l[i]<=e-TP*R0)): xp=e+pos*TP*R0
            elif (pos==1 and c[i]<lv-XB*a) or (pos==-1 and c[i]>lv+XB*a): xp=c[i]
            if xp is not None:
                pts=(xp-e)*pos-cost""")
src=src.replace("trades.append(dict(entry_t=dt[ei],exit_t=dt[i],dir=pos,setup=setup,e=e,x=c[i],R0=R0,pts=pts,R=pts/R0,bars=i-ei))",
 "trades.append(dict(entry_t=dt[ei],exit_t=dt[i],dir=pos,setup=setup,e=e,x=xp,R0=R0,pts=pts,R=pts/R0,bars=i-ei,**feat))")
src=src.replace("""        pos,trail,setup=sig; e=c[i]; ei=i
        R0=max(abs(e-val(trail,i)),0.1*a)""","""        pos,trail,setup=sig; e=c[i]; ei=i
        R0=max(abs(e-val(trail,i)),0.1*a)
        L=trail; slope=abs(L[3]-L[2])/(L[1]-L[0])/a
        prior=sum(1 for k in range(L[1]+1,i) if (pos==1 and l[k]<=val(L,k)+tol and c[k]>val(L,k)) or (pos==-1 and h[k]>=val(L,k)-tol and c[k]<val(L,k)))
        feat=dict(slope=slope,prior_touch=prior,span=L[1]-L[0],line_age=i-L[1],risk_atr=R0/a,hour=pd.Timestamp(dt[i]).tz_localize('UTC').tz_convert('America/New_York').hour if pd.Timestamp(dt[i]).tzinfo is None else pd.Timestamp(dt[i]).hour,
                  dtr=dtrend[i]*pos if dtrend is not None else 0,wtr=wtrend[i]*pos if wtrend is not None else 0)""")
exec(src)
r=bars('NQ1M','4h')
d=load('NQ1M_1m'); cc=d.set_index('dt').c
dd=cc.resample('1D').last().dropna(); ds=np.sign(dd-dd.rolling(20).mean()).shift(1)
wk=cc.resample('W').last().dropna(); ws=np.sign(wk-wk.rolling(10).mean()).shift(1)
idx=pd.DatetimeIndex(r.dt)
dtrend=ds.reindex(idx.normalize(),method='ffill').fillna(0).values
wtrend=ws.reindex(idx,method='ffill').fillna(0).values
out={}
for XB in [0.0,0.25,0.5]:
    for TP in [None,2.0,3.0]:
        out[(XB,TP)]=run(r,1.0,XB=XB,TP=TP,dtrend=dtrend,wtrend=wtrend)
pd.to_pickle(out,'/home/claude/bt/tori_nq4h_feat.pkl')
def s(T):
    u=T.pts*2; eq=u.cumsum(); yr=u.groupby(T.y).sum()
    return dict(n_yr=round(len(T)/8.8),win=round((T.pts>0).mean()*100),L_win=round((T[T.y<=2022].pts>0).mean()*100),T_win=round((T[T.y>=2023].pts>0).mean()*100),
                usd_yr=round(u.sum()/8.8),L_usd=round(u[T.y<=2022].sum()/5),T_usd=round(u[T.y>=2023].sum()/3.83),maxDD=round((eq-eq.cummax()).min()),green=f'{(yr>0).sum()}/{len(yr)}')
for k,T in out.items(): print(k, s(T))
