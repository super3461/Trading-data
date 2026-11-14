import sys; sys.path.insert(0,'/home/claude/bt')
from engine import *
COSTS={'MNQ1':1.0,'MES1':0.5,'MGC1':0.3}
def run(sym,tf='1h',win=(800,1500),flat=1600,rr=2.0,valid_h=24):
    h4=load(sym+'_4h'); h4['atr']=atr(h4); h4['ema']=h4.c.ewm(span=50).mean()
    df=load(f'{sym}_{tf}'); dts=df.dt.values
    o,h,l,c,hm,td=df.o.values,df.h.values,df.l.values,df.c.values,df.hm.values,df.td.values
    O,H,L,C=h4.o.values,h4.h.values,h4.l.values,h4.c.values
    out=[];busy=-1
    for i in range(60,len(h4)-1):
        if abs(C[i-1]-O[i-1])<0.8*h4.atr[i] or not(L[i]>H[i-2] and C[i]>h4.ema[i]): continue
        e=L[i]; stop=H[i-2]-0.25*h4.atr[i]; R=e-stop; tgt=e+rr*R
        t0=h4.dt[i]+pd.Timedelta(hours=4); t1=t0+pd.Timedelta(hours=valid_h)
        j=df.dt.searchsorted(t0); 
        filled=False
        while j<len(df) and df.dt[j]<t1:
            if j<=busy: j+=1; continue
            inwin = (win[0]<=hm[j]<win[1]) if win[0]<win[1] else (hm[j]>=win[0] or hm[j]<win[1])
            if inwin and l[j]<=e:
                filled=True;break
            if h[j]>=tgt: break   # ran away
            j+=1
        if not filled: continue
        ent=min(e,o[j]); k=j; res=None
        while k<len(df):
            if k>j and (td[k]!=td[j] or (hm[k]>=flat and (flat>win[0] or hm[k]<win[0]))): res=o[k] if td[k]==td[j] else c[k-1]; break
            if l[k]<=stop: res=min(stop,o[k]) if k>j else stop;break
            if h[k]>=tgt and (k>j or c[k]>=tgt): res=tgt;break
            k+=1
        if res is None: break
        busy=k
        pts=(res-ent)-COSTS[sym]; out.append(dict(td=td[j],R=pts/(ent-stop),pts=pts))
    return pd.DataFrame(out)
for sym in ['MNQ1','MES1','MGC1']:
    for tf in ['1h','30m','15m']:
        for win,flat,lab in [((800,1500),1600,'NY 8-15, flat 16'),((930,1200),1600,'NY 9:30-12, flat 16'),((1800,200),400,'Asia 18-2, flat 4'),((0,1500),1600,'any time til 15, flat 16')]:
            t=run(sym,tf,win,flat)
            if len(t)==0: print(sym,tf,lab,'no trades');continue
            print(f'{sym} {tf:>3} {lab:26} n={len(t):3} win={(t.pts>0).mean():.2f} avgR={t.R.mean():+.3f}')
