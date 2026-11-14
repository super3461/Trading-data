import sys; sys.path.insert(0,'/home/claude/bt')
from po3 import *
sym,tf=sys.argv[1],sys.argv[2]; step={'1m':1,'5m':5}[tf]
df,g=prep(sym,tf,18); g=g[g.slot.isin([10,14])]
rng=np.random.default_rng(2); rows=[]
for bias in ['daily','ema','prev','none']:
    for mn,mx in [(0.1,0.6),(0.05,1.5)]:
        for tgt in ['close',2.0,3.0,'prev']:
            t=run(sym,df,g,bias,mn,mx,150,tgt,step)
            t['y']=pd.to_datetime(t.b).dt.year
            for slot,s in list(t.groupby('slot'))+[('both',t)]:
                yr=s.groupby('y').R.mean()
                rows.append(dict(sym=sym,tf=tf,bias=bias,depth=f'{mn}-{mx}',tgt=str(tgt),slot=slot,n=len(s),win=round((s.pts>0).mean()*100),avgR=round(s.R.mean(),3),yrs_pos=f'{(yr>0).sum()}/{len(yr)}',risk=round(s.risk.mean(),1)))
            print(bias,mn,tgt,len(t),round(t.R.mean(),3),flush=True)
            t.to_csv(f'po3t_{sym}_{tf}_{bias}_{mn}_{tgt}.csv',index=False)
pd.DataFrame(rows).to_csv(f'po3_1014_{sym}_{tf}.csv',index=False)
