from engine import *
import itertools,sys
pd.set_option('display.width',250)
COSTS={'MNQ1':1.0,'MES1':0.5,'MGC1':0.3}
def wrap(hm):
    m=(hm//100)*60+hm%100; return (m-18*60)%(24*60)
def run(sym,bs=0,be=120,le=840,ex=1020,rr=None,stopm='opp',tf='1h',side=0):
    df=load(f'{sym}_{tf}'); df['w']=df.hm.apply(wrap)
    o,h,l,c,w,td=df.o.values,df.h.values,df.l.values,df.c.values,df.w.values,df.td.values
    out=[]
    for day,g in df.groupby('td'):
        box=g[(g.w>=bs)&(g.w<be)]
        if len(box)==0 or box.w.iloc[0]!=bs: continue
        H,L=box.h.max(),box.l.min()
        if H-L<=0: continue
        idxs=g.index[(g.w>=be)&(g.w<le)]
        for i in idxs:
            up,dn=h[i]>H,l[i]<L
            if not(up or dn): continue
            if up and dn:
                # both sides in one bar: entered one side and stopped on the other -> full loss
                if stopm=='opp':
                    out.append(dict(td=day,d=0,e=np.nan,risk=H-L,pts=-(H-L)-COSTS[sym],R=(-(H-L)-COSTS[sym])/(H-L),box=H-L))
                break
            d=1 if up else -1
            if side and d!=side: break
            e=max(H,o[i]) if d==1 else min(L,o[i])
            stop=(L if d==1 else H) if stopm=='opp' else (H+L)/2
            R=(e-stop)*d
            if R<=0: break
            tgt=e+d*rr*R if rr else None
            res=None;k=i;first=True
            while k<len(df) and td[k]==day:
                if w[k]>=ex and not first: res=o[k];break
                if d==1:
                    if l[k]<=stop: res=stop if first else min(stop,o[k]);break
                    if tgt and h[k]>=tgt and (not first or c[k]>=tgt): res=tgt;break
                else:
                    if h[k]>=stop: res=stop if first else max(stop,o[k]);break
                    if tgt and l[k]<=tgt and (not first or c[k]<=tgt): res=tgt;break
                first=False;k+=1
            if res is None: res=c[k-1]
            pts=(res-e)*d-COSTS[sym]
            out.append(dict(td=day,d=d,e=e,risk=R,pts=pts,R=pts/R,box=H-L))
            break
    return pd.DataFrame(out)
if __name__=='__main__':
    for sym in ['MGC1','MNQ1','MES1']:
        t=run(sym)
        print(sym,'ALL',stats(t,'','2026-01-01'))
        for d in [1,-1]:
            x=t[t.d==d]; print('   side',d,'n',len(x),'avgR',round(x.R.mean(),3),'win',round((x.pts>0).mean(),2))
        t['q']=pd.to_datetime(t.td).dt.to_period('Q')
        print(t.groupby('q').R.agg(['size','mean']).round(2).T.to_string())
