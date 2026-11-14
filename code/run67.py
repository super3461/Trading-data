import sys; sys.path.insert(0,'/home/claude/bt')
import atm, atm2
for m in (atm,atm2):
    m.COSTS.update({'NQ1M':1.0,'ES1M':0.5,'GC1M':0.3,'SI1M':0.01,'YM1M':2.0}); m.BUF.update({'NQ1M':2.0,'ES1M':0.5,'GC1M':0.3,'SI1M':0.01,'YM1M':3.0})
from atm2 import *
sym=sys.argv[1]; rng=np.random.default_rng(3); rows=[]
for tf in ['1m','5m','15m']:
    for win,(es,ee,ex) in {'8PM-1AM, flat 3AM':('20:00','1:00','3:00'),'8PM-midnight, flat 2AM':('20:00','0:00','2:00')}.items():
        for stopm in ['ifvg','sweep']:
            for tgt,rr in [('rr',2.0),('rr',3.0),('opp',2.0)]:
                t=run(sym,tf,W('18:00'),W('19:00'),W(es),W(ee),W(ex),tgt=tgt,rr=rr,stopm=stopm)
                if not len(t): continue
                t['y']=pd.to_datetime(t.td).dt.year; yr=t.groupby('y').R.mean()
                p=0
                for _ in range(3000):
                    bal=peak=0
                    for d in range(500):
                        bal+=rng.choice(t.R.values)*200; peak=max(peak,bal)
                        if bal>=1250: p+=1;break
                        if bal<=peak-1000: break
                rows.append(dict(sym=sym,tf=tf,window=win,stop=stopm,tgt=f'{tgt}{rr if tgt=="rr" else ""}',n=len(t),win=round((t.pts>0).mean()*100),
                    avgR=round(t.R.mean(),3),gross=round(t.R.mean()+atm2.COSTS[sym]/t.risk.mean(),3),yrs_pos=f'{(yr>0).sum()}/{len(yr)}',risk=round(t.risk.mean(),1),eval_pass=round(p/30)))
                print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv(f'res67_{sym}.csv',index=False)
