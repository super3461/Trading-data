"""Combine the two survivors and simulate prop evals on the real day sequence.
10 AM body model: NQ+ES, take NQ when both fire, TIGHT filter (stop < 0.127 x ADR10), $150 risk/trade.
Noise area NQ: k=1.0, 30-min checks, flat 16:00, skip day after prior range > 1.5x ADR20, N MNQ ($2/pt each).
Eval: rolling start on every trading day; EOD trailing drawdown from the high-water mark; pass at target.
Daily P&L is end-of-day only (no intraday path), so intraday DLL breaches are not modeled."""
import pandas as pd, numpy as np, sys
W='/home/claude/work/'
def adr10(mk):
    s=pd.read_csv(f'/home/claude/trading-data/sessions/{mk}_daily_sessions_2018_2026.csv',parse_dates=['date'])
    s['adr10']=(s.h-s.l).rolling(10).mean().shift(1); return s.set_index('date').adr10
T=[]
for mk in ['NQ','ES']:
    t=pd.read_csv(W+f'surv_tenam_{mk}.csv',parse_dates=['td']); t['mk']=mk
    t['adr']=adr10(mk).reindex(t.td).values; t['tight']=t.risk<0.127*t.adr; T.append(t)
T=pd.concat(T).sort_values(['td','mk'],ascending=[True,False])
T=T.drop_duplicates('td',keep='first')            # NQ preferred when both fire
T_all=T.set_index('td').r; T_tight=T[T.tight].set_index('td').r
F=pd.read_csv(W+'feat_NQ.csv',parse_dates=['date']).set_index('date')
rng=F.rh-F.rl; big=(rng.shift(1)>1.5*rng.rolling(20).mean().shift(1))
N=pd.read_csv(W+'surv_noise_NQ.csv',parse_dates=['td']).set_index('td').pts
Nf=N[~big.reindex(N.index).fillna(False).values]
days=pd.DatetimeIndex(sorted(set(F.index)))
def daily(tenam_r=None,noise_pts=None,risk=150,mnq=1):
    s=pd.Series(0.0,index=days)
    if tenam_r is not None: s=s.add(tenam_r.reindex(days).fillna(0)*risk,fill_value=0)
    if noise_pts is not None: s=s.add(noise_pts.reindex(days).fillna(0)*2*mnq,fill_value=0)
    return s
def eval_sim(s,target,dd,maxdays=250,start_from=None):
    v=s.values; idx=s.index; res=[]
    starts=range(len(v)) if start_from is None else [i for i in range(len(v)) if idx[i]>=start_from]
    for i in starts:
        bal=0; hw=0; out='open'; n=0
        for j in range(i,min(i+maxdays,len(v))):
            bal+=v[j]; hw=max(hw,bal); n+=1
            if bal>=target: out='pass'; break
            if bal<=hw-dd: out='fail'; break
        if out=='open' and i+maxdays>len(v): continue   # not enough future data
        res.append((out,n))
    r=pd.DataFrame(res,columns=['out','n'])
    return dict(pass_=round((r.out=='pass').mean(),3),fail=round((r.out=='fail').mean(),3),
                open_=round((r.out=='open').mean(),3),med_days_pass=int(r[r.out=='pass'].n.median()) if (r.out=='pass').any() else None,n_starts=len(r))
def stats(s):
    act=s[s!=0]; eq=s.cumsum(); dd=(eq-eq.cummax()).min()
    y=s.groupby(s.index.year).sum()
    return dict(usd_yr=round(s.sum()/8.8),active_days_yr=round(len(act)/8.8),win_days=round((act>0).mean(),3),
                worst_day=round(act.min()),maxDD=round(dd),green_yrs=f"{(y>0).sum()}/{len(y)}")
if __name__=='__main__':
    combos={
      '10AM tight only ($150)':daily(T_tight),
      '10AM all ($150)':daily(T_all),
      'Noise filtered 1 MNQ':daily(noise_pts=Nf,mnq=1),
      'Noise filtered 2 MNQ':daily(noise_pts=Nf,mnq=2),
      'Noise unfiltered 1 MNQ':daily(noise_pts=N,mnq=1),
      'COMBO 10AM tight + Noise filt 1 MNQ':daily(T_tight,Nf,mnq=1),
      'COMBO 10AM tight + Noise filt 2 MNQ':daily(T_tight,Nf,mnq=2),
      'COMBO 10AM all + Noise filt 1 MNQ':daily(T_all,Nf,mnq=1),
      'COMBO 10AM tight $250 + Noise filt 1 MNQ':daily(T_tight,Nf,risk=250,mnq=1),
    }
    # overlap / correlation
    a=T_tight.reindex(days).fillna(0)*150; b=Nf.reindex(days).fillna(0)*2
    both=(a!=0)&(b!=0)
    print(f"Days both models trade: {both.sum()} ({both.sum()/8.8:.0f}/yr). Daily P&L correlation on those days: {np.corrcoef(a[both],b[both])[0,1]:.2f}. "
          f"10AM loss days when noise wins: {((a<0)&(b>0)).sum()}, both lose: {((a<0)&(b<0)).sum()}, both win: {((a>0)&(b>0)).sum()}")
    rows=[]
    for k,s in combos.items():
        r=dict(name=k,**stats(s))
        for acct,(tg,dd) in {'25K':(1500,1000),'50K':(3000,2000)}.items():
            e=eval_sim(s,tg,dd); r[f'{acct}_pass']=e['pass_']; r[f'{acct}_fail']=e['fail']; r[f'{acct}_days']=e['med_days_pass']
            e2=eval_sim(s,tg,dd,start_from=pd.Timestamp('2023-01-01')); r[f'{acct}_pass_23+']=e2['pass_']
        rows.append(r); print(r,flush=True)
    pd.DataFrame(rows).to_csv(W+'combo_results.csv',index=False)
