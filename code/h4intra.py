from engine import *
import itertools,sys
pd.set_option('display.width',250)
for sym in ['MNQ1','MES1']:
    h4=load(sym+'_4h'); h4['atr']=atr(h4)
    df=load(sym+'_1h'); df['dt']=df.dt.astype('datetime64[ns, America/New_York]')
    cost=1.0 if 'MNQ' in sym else 0.5
    for span,rr,exit_hm,buf,side in itertools.product([50],[1,1.5,2,3,None],[1600],[0.25],[1,0]):
        h4['ema']=h4.c.ewm(span=span).mean()
        o,h,l,c=h4.o.values,h4.h.values,h4.l.values,h4.c.values
        sigs=[]
        for i in range(60,len(h4)-1):
            if abs(c[i-1]-o[i-1])<0.8*h4.atr[i]: continue
            t_act=(h4.dt[i]+pd.Timedelta(hours=4))
            j=df.dt.searchsorted(t_act.tz_convert('America/New_York'))
            if j>=len(df): continue
            if l[i]>h[i-2] and c[i]>h4.ema[i]:
                e=l[i]; stop=h[i-2]-buf*h4.atr[i]; R=e-stop
                for k in [j]:
                    sigs.append(dict(i=k,d=1,entry=e,limit=True,stop=stop,target=e+rr*R if rr else None,exit_hm=exit_hm,expire_hm=1500))
            if side==0 and h[i]<l[i-2] and c[i]<h4.ema[i]:
                e=h[i]; stop=l[i-2]+buf*h4.atr[i]; R=stop-e
                sigs.append(dict(i=j,d=-1,entry=e,limit=True,stop=stop,target=e-rr*R if rr else None,exit_hm=exit_hm,expire_hm=1500))
        t=sim(df,sigs,cost=cost)
        s=stats(t,f'{sym} ema{span} rr{rr} side{side} flat@{exit_hm}','2026-01-01')
        s['long_avgR']=round(t[t.d==1].R.mean(),3); s['short_avgR']=round(t[t.d==-1].R.mean(),3) if (t.d==-1).any() else None
        print(s)
