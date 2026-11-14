from engine import *
import itertools, sys
TF=sys.argv[1]; SPLIT=sys.argv[2]
df=load(TF); df['atr']=atr(df); df['ema']=df.c.ewm(span=int(sys.argv[3]) if len(sys.argv)>3 else 50).mean()
o,h,l,c=df.o.values,df.h.values,df.l.values,df.c.values
def gen(disp, entry_mode, rr, trend, side, exp):
    sigs=[]
    for i in range(60,len(df)-1):
        a=df.atr[i]
        body=abs(c[i-1]-o[i-1])
        if body < disp*a: continue
        if l[i]>h[i-2] and side in (0,1):     # bullish FVG
            if trend=='with' and not c[i]>df.ema[i]: continue
            if trend=='against' and not c[i]<df.ema[i]: continue
            top,bot=l[i],h[i-2]
            e = top if entry_mode=='edge' else (top+bot)/2
            stop=l[i-2] if entry_mode!='tight' else bot - 0.25*a
            if entry_mode=='tight': e=top
            R=e-stop
            if R<=0: continue
            sigs.append(dict(i=i+1,d=1,entry=e,limit=True,stop=stop,target=e+rr*R,expire=exp))
        if h[i]<l[i-2] and side in (0,-1):
            if trend=='with' and not c[i]<df.ema[i]: continue
            if trend=='against' and not c[i]>df.ema[i]: continue
            bot,top=h[i],l[i-2]
            e = bot if entry_mode=='edge' else (top+bot)/2
            stop=h[i-2] if entry_mode!='tight' else top + 0.25*a
            if entry_mode=='tight': e=bot
            R=stop-e
            if R<=0: continue
            sigs.append(dict(i=i+1,d=-1,entry=e,limit=True,stop=stop,target=e-rr*R,expire=exp))
    return sigs
rows=[]
for disp,em,rr,tr,side in itertools.product([0.8,1.2],['edge','ce','tight'],[1,2,3],['with','none'],[0,1,-1]):
    t=sim_bars(df,gen(disp,em,rr,tr,side,6),max_bars=30)
    rows.append(stats(t,f'disp{disp} {em} rr{rr} {tr} side{side}',SPLIT))
r=pd.DataFrame(rows)
pd.set_option('display.width',250)
print(r.sort_values("avgR",ascending=False).head(25).to_string()); r.to_csv(TF+"_fvg.csv")
print(r.sort_values('avgR').head(8).to_string())
print('median avgR', r.avgR.median())
