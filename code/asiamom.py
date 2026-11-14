import sys; sys.path.insert(0,'/home/claude/bt')
from engine import *
COSTS={'MNQ1':1.0,'MES1':0.5,'MGC1':0.3}
def wrap(hm):
    m=(hm//100)*60+hm%100; return (m-18*60)%(24*60)
def run(sym,tf,at_w,ex_w,k):
    h1=load(sym+'_1h'); h1['atr']=atr(h1,24); h1['dt']=h1.dt.astype('datetime64[ns, America/New_York]')
    df=load(f'{sym}_{tf}'); df['dt']=df.dt.astype('datetime64[ns, America/New_York]')
    df=pd.merge_asof(df,h1[['dt','atr']],on='dt'); df['w']=df.hm.apply(wrap)
    o,h,l,c,w,td=df.o.values,df.h.values,df.l.values,df.c.values,df.w.values,df.td.values
    out=[]
    for day,g in df.groupby('td'):
        if g.w.iloc[0]!=0: continue
        kk=g.index[g.w==at_w]
        if not len(kk): continue
        i=kk[0]; o18=g.o.iloc[0]; p=o[i]; a=df.atr[i]
        if np.isnan(a) or abs(p-o18)<k*a: continue
        d=1 if p>o18 else -1; dist=abs(p-o18); stop=p-d*dist
        res=None;j=i
        while j<len(df) and td[j]==day:
            if w[j]>=ex_w: res=o[j];break
            if (d==1 and l[j]<=stop) or (d==-1 and h[j]>=stop): res=stop if j==i else (min(stop,o[j]) if d==1 else max(stop,o[j]));break
            j+=1
        if res is None: res=c[j-1]
        out.append(((res-p)*d-COSTS[sym])/dist)
    return np.array(out)
rows=[]
for sym in ['MNQ1','MES1','MGC1']:
    for tf in ['1h','30m','15m']:
        for at_w,ex_w,k in [(120,480,0.5),(120,480,1.0),(180,600,1.0),(120,600,1.0),(180,480,0.5)]:
            r=run(sym,tf,at_w,ex_w,k)
            rows.append(dict(sym=sym,tf=tf,var=f'@{(at_w//60+18)%24}:00 exit {(ex_w//60+18)%24}:00 k={k}',n=len(r),avgR=round(r.mean(),3)))
r=pd.DataFrame(rows); pd.set_option('display.width',200)
print(r.pivot_table(index='var',columns=['sym','tf'],values='avgR').round(2).to_string())
print(r.pivot_table(index='var',columns=['sym','tf'],values='n').to_string())
