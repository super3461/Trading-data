from engine import *
import sys
df=load(sys.argv[1] if len(sys.argv)>1 else 'MNQ1_4h'); df['atr']=atr(df); df['ema']=df.c.ewm(span=50).mean()
o,h,l,c=df.o.values,df.h.values,df.l.values,df.c.values
# roll windows: gap at session open in roll months
gap=(df.o-df.c.shift()).abs()/df.c.shift()
roll=set()
for i in df.index[(gap>0.004)&(df.dt.dt.month.isin([3,6,9,12]))&(df.dt.dt.day.between(5,22))]:
    roll.update(range(i-3,i+3))
print('roll-flagged bars',len(roll))
def gen(disp=0.8,rr=2,side=1,trend=True,excl=True):
    sigs=[]
    for i in range(60,len(df)-1):
        if excl and i in roll: continue
        if abs(c[i-1]-o[i-1])<disp*df.atr[i]: continue
        if side==1 and l[i]>h[i-2] and (not trend or c[i]>df.ema[i]):
            e=l[i]; stop=h[i-2]-0.25*df.atr[i]; R=e-stop
            sigs.append(dict(i=i+1,d=1,entry=e,limit=True,stop=stop,target=e+rr*R,expire=6))
        if side==-1 and h[i]<l[i-2] and (not trend or c[i]<df.ema[i]):
            e=h[i]; stop=l[i-2]+0.25*df.atr[i]; R=stop-e
            sigs.append(dict(i=i+1,d=-1,entry=e,limit=True,stop=stop,target=e-rr*R,expire=6))
    return sigs
t=sim_bars(df,gen(),max_bars=30)
print(stats(t,'4h bull FVG tight rr2 trend, roll-excluded','2025-07-01'))
t['yr']=pd.to_datetime(t.td).dt.year
print(t.groupby('yr').agg(n=('R','size'),avgR=('R','mean'),win=('pts',lambda s:(s>0).mean()),pts=('pts','sum')).round(3))
# baseline: random long entries in uptrend with same risk in ATR terms & same rr
rng=np.random.default_rng(1)
k=(t.risk/ df.atr.mean()).median()
res=[]
for rep in range(20):
    idx=rng.choice(df.index[(df.c>df.ema)&(df.index>60)][:-2], size=len(t), replace=False)
    sigs=[dict(i=i+1,d=1,stop=o[i+1]-df.atr[i]*(t.risk.mean()/df.atr.mean()),target=None) for i in sorted(idx)]
    for s in sigs: s['target']=o[s['i']]+2*(o[s['i']]-s['stop'])
    b=sim_bars(df,sigs,max_bars=30); res.append(b.R.mean())
print('random-long-in-uptrend baseline avgR mean %.3f  sd %.3f'%(np.mean(res),np.std(res)))
