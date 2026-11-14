from engine import *
pd.set_option('display.width',250)
# ---- overnight vs day session (1h, 22 months) ----
for sym in ['MNQ1','MES1']:
    df=load(sym+'_1h')
    g=df.groupby('td')
    o18=g.o.first(); c16=df[df.hm==1500].set_index('td').c; o9=df[df.hm==900].set_index('td').o; o10=df[df.hm==1000].set_index('td').o
    x=pd.DataFrame({'o18':o18,'o9':o9,'o10':o10,'c16':c16}).dropna()
    on=(x.o10-x.o18); day=(x.c16-x.o10)
    print(sym,'overnight 18:00->10:00 avg pts %.1f win %.2f | 10:00->16:00 avg %.1f win %.2f  n=%d'%(on.mean(),(on>0).mean(),day.mean(),(day>0).mean(),len(x)))
# ---- daily IBS mean reversion & trend (2020-2026) ----
d=load('MNQ1_1D'); d['sma200']=d.c.rolling(200).mean(); d['ibs']=(d.c-d.l)/(d.h-d.l)
gap=(d.o-d.c.shift()).abs()/d.c.shift(); d['roll']=(gap>0.006)&d.dt.dt.month.isin([3,6,9,12])&d.dt.dt.day.between(5,22)
for th in [0.1,0.2,0.3]:
    for filt in [True,False]:
        tr=[]
        for i in range(201,len(d)-1):
            if d.ibs[i]<th and (not filt or d.c[i]>d.sma200[i]) and not d.roll[i+1]:
                tr.append(d.c[i+1]-d.c[i]-1)   # hold 1 day close to close
        tr=np.array(tr); print('IBS<%.1f sma200=%s n=%d avg %.1f pts win %.2f total %.0f'%(th,filt,len(tr),tr.mean(),(tr>0).mean(),tr.sum()))
allr=(d.c.shift(-1)-d.c)[~d.roll.shift(-1).fillna(False).astype(bool)]
print('baseline any day close-to-close avg %.1f win %.2f'%(allr.mean(),(allr>0).mean()))
