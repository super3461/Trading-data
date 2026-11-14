"""Ways to get more trades from the 10 AM body + PD-array model."""
import sys; sym=sys.argv[1]; sys.argv=[sys.argv[0],sym]
src=open('tenam.py').read().split("rows=[]\nimport itertools")[0]
exec(src.split("def run(")[0])
def run4(bias='pdir',wick_min=0.05,end_entry=720,tol=0.0,slot=600,no_fomc=True,stop_min=15,tfs=('1h','4h','1d')):
    out=[]
    for d0,x in ctx.items():
        if no_fomc and d0 in fomc: continue
        i930=x['i930']; i10=i930+(slot-570); i14=i10+(240 if slot==600 else 115)
        if i14>x['i1'] or m[i10]!=slot or m[i14]!=(840 if slot==600 else 955): continue
        O10=o[i10]; tl=tol*x['adr']
        hit={zd for (tf,zd,zb,zt) in x['zones'] if tf in tfs and zb-tl<=O10<=zt+tl}
        if bias=='pdir': dd=x['pdir']
        elif bias=='wtrend': dd=x['wtrend']
        elif bias=='either': dd=[q for q in (x['pdir'],x['wtrend']) if q in (1,-1) and q in hit]; dd=dd[0] if dd else 0
        elif bias=='pd': dd=list(hit)[0] if len(hit)==1 else 0
        if dd not in (1,-1) or dd not in hit: continue
        d=int(dd); ext=None; ent=None
        for k in range(i10,min(i10+(end_entry-600),i14-1)):
            if d==1:
                if ext is None or l[k]<ext: ext=l[k]
                if O10-ext>=max(wick_min*x['adr'],0.25) and c[k]>O10 and c[k]>o[k]: ent=k; break
            else:
                if ext is None or h[k]>ext: ext=h[k]
                if ext-O10>=max(wick_min*x['adr'],0.25) and c[k]<O10 and c[k]<o[k]: ent=k; break
        if ent is None: continue
        e=c[ent]; st=ext-0.25*d; R=(e-st)*d
        if R<stop_min*k_ or R>60*k_: continue
        res=None
        for q in range(ent+1,i14+1):
            if q==i14: res=o[q]; break
            if d==1 and l[q]<=st: res=st; break
            if d==-1 and h[q]>=st: res=st; break
        pts=(res-e)*d-cost; n=int(250//(R*ptv))
        out.append(dict(td=d0,d=d,R=pts/R,risk=R,usd=n*pts*ptv if n else 0))
    return pd.DataFrame(out)
import itertools, pickle as pk
res={}
rows=[]
grid=[('base',dict())]
grid+=[('bias=either',dict(bias='either')),('bias=pd only',dict(bias='pd'))]
grid+=[('near zone 5%ADR',dict(tol=0.05)),('near zone 10%ADR',dict(tol=0.10))]
grid+=[('entry till 1pm',dict(end_entry=780)),('keep FOMC',dict(no_fomc=False)),('wick>=0',dict(wick_min=0.0)),('stop>=10',dict(stop_min=10))]
grid+=[('2PM candle',dict(slot=840,end_entry=960)),('either+near5+1pm',dict(bias='either',tol=0.05,end_entry=780)),('pd+near5+1pm',dict(bias='pd',tol=0.05,end_entry=780))]
for name,kw in grid:
    kw2=dict(kw)
    if kw2.get('slot')==840: kw2['end_entry']=690  # window relative 10am grid
    T=run4(**kw2); res[name]=T
    y=pd.to_datetime(T.td).dt.year
    for part,sub in [('learn',T[y<=2022]),('test',T[y>=2023])]:
        nyr=len(sub)/(5 if part=='learn' else 3.83)
        yrs=sub.groupby(pd.to_datetime(sub.td).dt.year).R.sum()
        rows.append(dict(variant=name,part=part,per_yr=round(nyr),avgR=round(sub.R.mean(),2),win=round((sub.R>0).mean()*100),yrs=f'{(yrs>0).sum()}/{len(yrs)}'))
pk.dump(res,open(f'tenam4_{sym}.pkl','wb'))
r=pd.DataFrame(rows).pivot(index='variant',columns='part').reindex([g[0] for g in grid])
print(sym); print(r.to_string())
