"""10AM body model w/ features for filter search. Records hold-to-14:00 result and fixed-3R result."""
import sys; sym=sys.argv[1]; sys.argv=[sys.argv[0],sym]
src=open('tenam.py').read().split("rows=[]\nimport itertools")[0]
exec(src.split("def run(")[0])
def run5(tol=0.05,end_entry=780,stop_min=15):
    out=[]
    for d0,x in ctx.items():
        if d0 in fomc: continue
        i930=x['i930']; i10=i930+30; i14=i10+240
        if i14>x['i1'] or m[i10]!=600 or m[i14]!=840: continue
        O10=o[i10]; A=x['adr']; tl=tol*A
        hz=[(tf,zd) for (tf,zd,zb,zt) in x['zones'] if zb-tl<=O10<=zt+tl]
        hit={zd for _,zd in hz}
        dd=[q for q in (x['pdir'],x['wtrend']) if q in (1,-1) and q in hit]
        if not dd: continue
        d=int(dd[0]); ext=None; ent=None
        for k in range(i10,i10+(end_entry-600)):
            if d==1:
                if ext is None or l[k]<ext: ext=l[k]
                if O10-ext>=0.05*A and c[k]>O10 and c[k]>o[k]: ent=k; break
            else:
                if ext is None or h[k]>ext: ext=h[k]
                if ext-O10>=0.05*A and c[k]<O10 and c[k]<o[k]: ent=k; break
        if ent is None: continue
        e=c[ent]; st=ext-TICK*d; R=(e-st)*d
        if R<stop_min*k_ or R>60*k_: continue
        res=None; mfe=0; hit3=None
        for q in range(ent+1,i14+1):
            if q==i14: res=o[q]; break
            fav=(h[q]-e) if d==1 else (e-l[q]); adv=(l[q]<=st) if d==1 else (h[q]>=st)
            if adv: res=st; break
            mfe=max(mfe,fav/R)
            if hit3 is None and mfe>=3: hit3=True
        R14=((res-e)*d-cost)/R
        R3=(3-cost/R) if hit3 else R14
        rng930=(h[i930:i10].max()-l[i930:i10].min())/A
        mv930=(o[i10]-o[i930])*d/A           # 9:30-10 move in bias dir
        swept=(ext<l[i930:i10].min()) if d==1 else (ext>h[i930:i10].max())
        out.append(dict(td=d0,d=d,R=R14,ent=ent,e=e,st=st,i14=i14,lo930=l[i930:i10].min(),hi930=h[i930:i10].max(),R3=R3,risk_adr=R/A,wick_adr=abs(O10-ext)/A,ent_min=int(m[ent]-600),
            dow=x['dow'],both=int(x['pdir']==x['wtrend']),tfs='/'.join(sorted({tf for tf,zd in hz if zd==d})),
            rng930=rng930,mv930=mv930,swept930=int(swept),prior_big=int(x['prior_big']) if x['prior_big'] is not None else 0,
            news=int(bool(x['news'])),open_vs_mid=(O10-x['mid_open'])*d/A if x.get('mid_open') is not None else 0,
            asia_rng=(x['AH']-x['AL'])/A, conflict=int(len(hit)>1),
            draw=int(x['draws'][d] is not None) if isinstance(x['draws'],dict) else 0, adr=A))
    return pd.DataFrame(out)
T=run5(); T['sym']=sym; T.to_pickle(f'tenam5_{sym}.pkl'); print(sym,len(T),T.R.mean(),(T.R>0).mean(),T.R3.mean(),(T.R3>0).mean())
