import pandas as pd, numpy as np, sys
def weekly_mgmt(t):
    t=t.copy(); t['wk']=pd.to_datetime(t.date).dt.to_period('W-FRI'); keep=[]
    for w,x in t.groupby('wk'):
        losses=0
        for i,r in x.iterrows():
            keep.append(i)
            if r.pts>0: break
            losses+=r.legs
            if losses>=2: break
    return t.loc[keep]
def summ(t,name):
    t=t.copy(); t['yr']=pd.to_datetime(t.date).dt.year
    yrs=t.groupby('yr').pts.sum()
    a=t[t.yr<=2022]; b=t[t.yr>=2023]
    pv=50 if 'NQ' not in name else 20
    return dict(name=name,n=len(t),per_yr=round(len(t)/8.8,1),win=round((t.pts>0).mean(),3),pts=round(t.pts.mean(),2),R=round(t.r.mean(),3),
       R_18_22=round(a.r.mean(),3),R_23_26=round(b.r.mean(),3),green_yrs=f"{(yrs>0).sum()}/{len(yrs)}",
       t=round(t.r.mean()/t.r.std()*np.sqrt(len(t)),2), usd_yr_micro=round(t.pts.sum()/8.8*pv/10,0))
if __name__=='__main__':
    rows=[]
    for f in sys.argv[1:]:
        t=pd.read_csv(f); n=f.replace('ends_','').replace('.csv','')
        rows.append(summ(t,n)); rows.append(summ(weekly_mgmt(t),n+'+wk'))
    print(pd.DataFrame(rows).to_string(index=False))
