import sys; sys.path.insert(0,'/home/claude/bt')
import atm, atm2
for m in (atm,atm2):
    m.COSTS.update({'NQ1M':1.0,'ES1M':0.5}); m.BUF.update({'NQ1M':2.0,'ES1M':0.5})
from atm2 import *
sym=sys.argv[1]
rows=[]
setups={'range 7-8 PM':('19:00','20:00','20:00','1:00','3:00'),'range 6-8 PM':('18:00','20:00','20:00','1:00','3:00')}
for tf in ['1m','5m','15m']:
    for look in ([12,30] if tf=='1m' else [12]):
        atm2.LOOK=look
        for nm,st in setups.items():
            for stopm in ['ifvg','sweep']:
                for tgt,rr in [('rr',2.0),('rr',3.0),('opp',2.0)]:
                    t=run(sym,tf,*[W(x) for x in st],tgt=tgt,rr=rr,stopm=stopm)
                    if not len(t): continue
                    t['y']=pd.to_datetime(t.td).dt.year; yr=t.groupby('y').R.mean()
                    rows.append(dict(sym=sym,tf=tf,look=look,setup=nm,stop=stopm,tgt=f'{tgt}{rr if tgt=="rr" else ""}',n=len(t),win=round((t.pts>0).mean()*100),
                        avgR=round(t.R.mean(),3),yrs_pos=f'{(yr>0).sum()}/{len(yr)}',risk=round(t.risk.mean(),1),pts_per_trade=round(t.pts.mean(),2)))
                    print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv(f'res1m_{sym}.csv',index=False)
