import sys; sym=sys.argv[1]; sys.argv=[sys.argv[0],sym]
exec(open('tenam5.py').read().split("def run5(")[0])
T=pd.read_pickle(f'tenam5_{sym}.pkl')
def sim(r,be=None,part=None,tgt=None,stopmode='wick',trail=None):
    d,e,st0,ent,i14=int(r.d),r.e,r.st,int(r.ent),int(r.i14)
    if stopmode=='930': st0=min(st0,r.lo930-0.25) if d==1 else max(st0,r.hi930+0.25)
    R=(e-st0)*d; st=st0; pnl=0; size=1.0; mfe=0; took=False
    for q in range(ent+1,i14+1):
        if q==i14: pnl+=size*(o[q]-e)*d; break
        if (d==1 and l[q]<=st) or (d==-1 and h[q]>=st): pnl+=size*(st-e)*d; break
        fav=((h[q]-e) if d==1 else (e-l[q]))/R
        if tgt and fav>=tgt: pnl+=size*tgt*R; break
        if part and not took and fav>=part[0]: pnl+=part[1]*part[0]*R; size-=part[1]; took=True
        mfe=max(mfe,fav)
        if be and mfe>=be: st=max(st,e+0.0) if d==1 else min(st,e)  # move to entry after close? conservative: applies next bar
        if trail and mfe>=trail[0]:
            lvl=e+d*(mfe-trail[1])*R
            st=max(st,lvl) if d==1 else min(st,lvl)
    return (pnl-cost)/R
V={'hold to 2pm':{},'BE at 1R':dict(be=1),'BE at 1.5R':dict(be=1.5),'BE at 2R':dict(be=2),
   'half off at 1R, BE':dict(part=(1,0.5),be=1),'half off at 2R, BE':dict(part=(2,0.5),be=2),
   'trail 1.5R behind after 2R':dict(trail=(2,1.5)),'stop beyond 9:30-10 range':dict(stopmode='930'),
   '930 stop + BE 1R':dict(stopmode='930',be=1),'fixed 2R':dict(tgt=2),'fixed 3R':dict(tgt=3),'BE 1R + fixed 3R':dict(be=1,tgt=3)}
rows=[]
y=pd.to_datetime(T.td).dt.year
for n,kw in V.items():
    Rs=np.array([sim(r,**kw) for r in T.itertuples()])
    for part,mk in [('learn',y<=2022),('test',y>=2023)]:
        s=Rs[mk.values]; L=(s<=-0.5); mx=c=0
        for v in L: c=c+1 if v else 0; mx=max(mx,c)
        rows.append(dict(sym=sym,mgmt=n,part=part,win=round((s>0.05).mean()*100),loss=round((s<=-0.5).mean()*100),avgR=round(s.mean(),2),streak=mx))
    T['R_'+n]=Rs
T.to_pickle(f'tenam6_{sym}.pkl')
print(pd.DataFrame(rows).pivot(index='mgmt',columns='part').reindex(list(V)).to_string())
