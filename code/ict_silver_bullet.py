"""ICT Silver Bullet: first FVG formed at/after 10:00 ET (window 10:00-11:00).
Stated: first FVG at/after 10:00; trade toward the draw. Tester choices (TC): FVG direction = trade direction;
limit at near edge; stop = far side of candle 1 (stop A) or far side of FVG (stop B); target = nearest liquidity
(9:30-10:00 high/low, 8:30-9:30 high/low, PDH/PDL, London high/low beyond entry, min 1R) or fixed 2R/3R;
fill must occur by 11:00; flat 12:00 (TC) or hold to 15:55; costs 1pt NQ / 0.5pt ES."""
import sys; sys.path.insert(0,'/home/claude/trading-data')
from load_data import load
import pandas as pd, numpy as np

def run(mk, tf=1, stopmode='c1', tgtmode='liq', flat=720, minw=0.0, ws=600):
    we=ws+60
    d=load(mk); d['date']=d.dt.dt.date
    cost=1.0 if mk=='NQ' else 0.5
    daily=d.groupby('td').agg(h=('h','max'),l=('l','min')); daily.index=pd.to_datetime(daily.index)
    daily['pdh']=daily.h.shift(1); daily['pdl']=daily.l.shift(1)
    out=[]
    for dd,x in d.groupby('date'):
        if pd.Timestamp(dd).weekday()>=5: continue
        k=pd.Timestamp(dd)
        if k not in daily.index or pd.isna(daily.loc[k,'pdh']): continue
        x=x.set_index('dt')
        if tf>1:
            b=x[['o','h','l','c']].resample(f'{tf}min').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna()
        else: b=x[['o','h','l','c']]
        bm=b.index.hour*60+b.index.minute
        # first FVG whose 3rd candle opens at/after 10:00 and closes by 11:00
        idx=np.where((bm>=ws)&(bm+tf<=we))[0]
        H=b.h.values;L=b.l.values
        fv=None
        for i in idx:
            if i<2: continue
            if L[i]>H[i-2] and L[i]-H[i-2]>minw: fv=('L',H[i-2],L[i],L[i-2],i); break
            if H[i]<L[i-2] and L[i-2]-H[i]>minw: fv=('S',H[i],L[i-2],H[i-2],i); break
        if fv is None: continue
        side,lo,hi,c1x,i=fv; sgn=1 if side=='L' else -1
        E=hi if side=='L' else lo
        SL=(c1x if stopmode=='c1' else (lo if side=='L' else hi)) - sgn*0.25
        risk=abs(E-SL)
        if risk<=0: continue
        t_ready=b.index[i]+pd.Timedelta(minutes=tf)
        m=x.m
        pre=x[x.index<t_ready]
        if tgtmode=='liq':
            cands=[pre[(m[x.index<t_ready]>=570)].h.max(),pre[(m[x.index<t_ready]>=510)&(m[x.index<t_ready]<570)].h.max(),
                   daily.loc[k,'pdh'],pre[(m[x.index<t_ready]>=120)&(m[x.index<t_ready]<300)].h.max()] if side=='L' else \
                  [pre[(m[x.index<t_ready]>=570)].l.min(),pre[(m[x.index<t_ready]>=510)&(m[x.index<t_ready]<570)].l.min(),
                   daily.loc[k,'pdl'],pre[(m[x.index<t_ready]>=120)&(m[x.index<t_ready]<300)].l.min()]
            cands=[c for c in cands if pd.notna(c) and (c-E)*sgn>=1.0*risk]
            if not cands: continue
            TP=min(cands,key=lambda c:abs(c-E))
        else:
            TP=E+sgn*tgtmode*risk
        post=x[x.index>=t_ready]
        V=post[['m','h','l','c']].values
        st='wait'; res=None
        for mm,h,l,c in V:
            if st=='wait':
                if mm>=we: break
                if (sgn==1 and h>=TP) or (sgn==-1 and l<=TP): break   # never chase
                if (sgn==1 and l<=E) or (sgn==-1 and h>=E):
                    st='in'
                    if (sgn==1 and l<=SL) or (sgn==-1 and h>=SL): res=-risk; break
                continue
            if (sgn==1 and l<=SL) or (sgn==-1 and h>=SL): res=-risk; break
            if (sgn==1 and h>=TP) or (sgn==-1 and l<=TP): res=abs(TP-E); break
            if mm>=flat: res=(c-E)*sgn; break
        if res is None: continue
        out.append(dict(date=dd,side=side,E=E,risk=risk,tp=abs(TP-E)/risk,pts=res-cost,r=(res-cost)/risk))
    return pd.DataFrame(out)

if __name__=='__main__':
    mk,tf,sm,tg,fl=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]); ws=int(sys.argv[6]) if len(sys.argv)>6 else 600
    tg=tg if tg=='liq' else float(tg)
    t=run(mk,tf,sm,tg,fl,ws=ws); t.to_csv(f'/home/claude/work/sb_{mk}_{tf}_{sm}_{tg}_{fl}_{ws}.csv',index=False)
    t['yr']=pd.to_datetime(t.date).dt.year; y=t.groupby('yr').r.sum()
    a=t[t.yr<=2022].r.mean(); b2=t[t.yr>=2023].r.mean()
    print(f"win{ws//60}:00 {mk} tf{tf} stop={sm} tgt={tg} flat={fl}: n/yr={len(t)/8.8:.0f} win={(t.r>0).mean():.2f} R={t.r.mean():+.3f} (18-22 {a:+.3f} / 23-26 {b2:+.3f}) green {int((y>0).sum())}/{len(y)} t={t.r.mean()/t.r.std()*np.sqrt(len(t)):+.2f} medrisk={t.risk.median():.1f}",flush=True)
