import sys; sys.path.insert(0,'/home/claude/bt')
from atm import *
def ndog(sym,tf,rr=2.0,start='19:00',end='21:00',flat='23:00'):
    df=data(sym,tf); o,h,l,c,w,td=df.o.values,df.h.values,df.l.values,df.c.values,df.w.values,df.td.values
    out=[];prev_close=None
    for day,g in df.groupby('td',sort=False):
        idx=g.index.values
        if prev_close is None or w[idx[0]]!=0: prev_close=c[idx[-1]]; continue
        gh,gl=max(prev_close,o[idx[0]]),min(prev_close,o[idx[0]])
        prev_close=c[idx[-1]]
        s,e,f=W(start),W(end),W(flat)
        hi=-1e18;lo=1e18;trade=None
        for i in idx[(w[idx]>=s)&(w[idx]<e)]:
            hi=max(hi,h[i]);lo=min(lo,l[i])
            if i+1>=len(df) or td[i+1]!=day: break
            if c[i]>gh: d=1;stop=lo-BUF[sym]
            elif c[i]<gl: d=-1;stop=hi+BUF[sym]
            else: continue
            en=o[i+1];R=(en-stop)*d
            if R<=0: break
            trade=(i+1,d,en,stop,en+d*rr*R,R);break
        if not trade: continue
        j,d,en,stop,t,R=trade;res=None;k=j
        while k<len(df) and td[k]==day:
            if w[k]>=f and k>j: res=o[k];break
            if d==1:
                if l[k]<=stop: res=min(stop,o[k]);break
                if h[k]>=t: res=max(t,o[k]) if k>j else t;break
            else:
                if h[k]>=stop: res=max(stop,o[k]);break
                if l[k]<=t: res=min(t,o[k]) if k>j else t;break
            k+=1
        if res is None: res=c[k-1]
        pts=(res-en)*d-COSTS[sym]; out.append(dict(td=day,R=pts/R,pts=pts,risk=R))
    return pd.DataFrame(out)
for sym in ['MGC1','MNQ1','MES1']:
    line=[]
    for tf in ['5m','15m','30m','1h']:
        for rr in [1,2]:
            t=ndog(sym,tf,rr)
            line.append(f'{tf} rr{rr}: n={len(t)} avgR={t.R.mean():+.2f}' if len(t) else f'{tf}: none')
    print(sym,' | '.join(line))
