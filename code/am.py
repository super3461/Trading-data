import sys; sys.path.insert(0,'/home/claude/bt')
from goldbox import *
pd.set_option('display.width',250)
out=[]
# ---- ORB, stop at opposite side, hold to 16:00, both-sides bars counted as losses
for sym in ['MNQ1','MES1']:
    for tf,orlist in [('5m',[15,30]),('15m',[15,30,60]),('30m',[30,60])]:
        for orm in orlist:
            for rr in [None,1,2]:
                for stopm in ['opp','mid']:
                    t=run(sym,930,930+orm,1080,1320,rr=rr,stopm=stopm,tf=tf)
                    if not len(t): continue
                    out.append(dict(test='ORB',sym=sym,tf=tf,var=f'{orm}min rr={rr} stop={stopm}',n=len(t),avgR=round(t.R.mean(),3),pts=round(t.pts.sum()),span=f'{t.td.iloc[0]}..{t.td.iloc[-1]}'))
# ---- intraday momentum: first 30 min direction -> last 30 min ; also first 30m -> hold to close
for sym in ['MNQ1','MES1']:
    for tf in ['30m','15m','5m']:
        df=load(f'{sym}_{tf}')
        g=df.groupby('td')
        res1=[];res2=[];res3=[]
        for day,x in g:
            a=x[x.hm==930]; b=x[x.hm==1000]; c=x[x.hm==1530]; e=x[x.hm>=1555]
            if not(len(a) and len(b) and len(c)): continue
            close_px=x[x.hm<1600].c.iloc[-1]
            d=np.sign(b.o.iloc[0]-a.o.iloc[0])
            if d==0: continue
            res1.append(d*(close_px-c.o.iloc[0])-COSTS[sym])
            res2.append(d*(close_px-b.o.iloc[0])-COSTS[sym])
            pc=x[(x.hm>=1600)|(x.hm<930)]
        for nm,r in [('first30->last30',res1),('first30->hold to close',res2)]:
            r=np.array(r); out.append(dict(test='MOM',sym=sym,tf=tf,var=nm,n=len(r),avgR=None,pts=round(r.sum()),avg_pts=round(r.mean(),2),win=round((r>0).mean(),2)))
# ---- gap fade at 9:30 toward prior 16:00 close (30m data)
for sym in ['MNQ1','MES1']:
    df=load(f'{sym}_30m')
    days=list(df.groupby('td')); prev=None
    for lo,hi in [(0.1,0.4),(0.4,1.0),(0.1,1.0)]:
        r=[];prev=None
        for day,x in days:
            o930=x[x.hm==930]; c16=x[x.hm==1530]
            if prev is not None and len(o930):
                op=o930.o.iloc[0]; gp=(op-prev)/prev*100
                if lo<=abs(gp)<hi:
                    d=-np.sign(gp); dist=abs(op-prev); stop=op-d*dist; tgt=prev
                    seg=x[(x.hm>=930)&(x.hm<1600)]; res=seg.c.iloc[-1]
                    for _,b in seg.iterrows():
                        if (d==1 and b.l<=stop) or (d==-1 and b.h>=stop): res=stop;break
                        if (d==1 and b.h>=tgt) or (d==-1 and b.l<=tgt): res=tgt;break
                    r.append(((res-op)*d-COSTS[sym])/dist)
            prev=c16.c.iloc[0] if len(c16) else None
        r=np.array(r); out.append(dict(test='GAPFADE',sym=sym,tf='30m',var=f'{lo}-{hi}%',n=len(r),avgR=round(r.mean(),3),win=round((r>0).mean(),2)))
r=pd.DataFrame(out); r.to_csv('am_results.csv',index=False); print(r.to_string())
