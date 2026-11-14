from engine import *
import itertools
df=load('MNQ1_1h')
mid_open=df[df.hm==0].set_index('td').o
def run(at, ex, stopmode, hold_dir=None, thresh=0):
    sigs=[]
    for day,g in df.groupby('td'):
        if day not in mid_open.index: continue
        k=g.index[g.hm==at]
        if not len(k): continue
        k=k[0]; mo=mid_open[day]; p=df.o[k]
        if abs(p-mo)<thresh: continue
        d=1 if p>mo else -1
        if hold_dir and d!=hold_dir: continue
        m0=g.index[g.hm==0][0]
        seg=df.loc[m0:k-1]
        if stopmode=='mid': stop=mo-(5 if d==1 else -5)
        elif stopmode=='ext': stop=seg.l.min()-2 if d==1 else seg.h.max()+2
        else: stop=p-d*stopmode
        sigs.append(dict(i=k,d=d,stop=stop,target=None,exit_hm=ex))
    return sim(df,sigs)
rows=[]
for at,ex,sm in itertools.product([600,700,800,900],[1100,1200,1600],['ext','mid',60,100]):
    t=run(at,ex,sm); s=stats(t,f'{at}->{ex} stop={sm}','2026-01-01')
    s['long_avg']=round(t[t.d==1].pts.mean(),1); s['short_avg']=round(t[t.d==-1].pts.mean(),1)
    rows.append(s)
print(pd.DataFrame(rows).to_string())
