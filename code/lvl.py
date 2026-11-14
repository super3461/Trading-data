"""Level bounce + 3m IFVG + EMA filter. NY 9:30-12:00 entries, flat 13:25 ET.
Levels: PDH/PDL (prior full session 18:00-17:00), Asia H/L (18:00-24:00), London H/L (2:00-5:00).
Long: a 3m bar trades at/through a support level (low <= lvl). Within 20 bars, a bearish 3m FVG from the down leg is inverted by a close above its top -> long at close.
Stop = lowest low since touch - tick. Short mirrored. Max 1 trade/day.
EMA filter: none | ema21_3m (close above 3m EMA21 for longs) | ema9x21_3m (EMA9>EMA21) | ema50_1h_trend (price above 1h EMA50 for longs) | against_1h (counter-trend only).
Targets: 2R | 3R | next level (nearest opposite-side level beyond entry, else none->hold) | hold to 13:25."""
import sys; sys.path.insert(0,'/home/claude/bt')
import numpy as np, pandas as pd, itertools
from engine import load
rng=np.random.default_rng(0)
def ev(R,risk=150,n=2000):
    p=0
    for _ in range(n):
        b=pk=0
        for _ in range(1000):
            b+=rng.choice(R)*risk; pk=max(pk,b)
            if b>=3000: p+=1;break
            if b<=pk-2000: break
    return round(p/n*100)
def prep(sym):
    df=load(sym+'_1m'); x=df.set_index('dt')
    r=x.resample('3min').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna().reset_index()
    r['m']=r.dt.dt.hour*60+r.dt.dt.minute
    r['td']=(r.dt+pd.Timedelta(hours=6)).dt.date
    r['e9']=r.c.ewm(span=9,adjust=False).mean(); r['e21']=r.c.ewm(span=21,adjust=False).mean()
    h1=x.c.resample('1h').last().dropna(); e50=h1.ewm(span=50,adjust=False).mean().shift(1)
    r['e50h']=e50.reindex(r.dt,method='ffill').values
    S=r.groupby('td').agg(H=('h','max'),L=('l','min'))
    S['PDH']=S.H.shift(1); S['PDL']=S.L.shift(1)
    A=r[r.m>=1080].groupby('td').agg(AH=('h','max'),AL=('l','min'))
    Lo=r[(r.m>=120)&(r.m<300)].groupby('td').agg(LH=('h','max'),LL=('l','min'))
    S=S.join(A).join(Lo); return r,S
def run(r,S,cost,tick,levels='all',ema='none',tgt=2.0,minstop=0):
    out=[]
    for td,g in r[(r.m>=570)&(r.m<=805)].groupby('td'):
        if td not in S.index: continue
        s=S.loc[td]
        sup=[];res_=[]
        if levels in ('pd','all'): sup+=[s.PDL]; res_+=[s.PDH]
        if levels in ('sess','all'): sup+=[s.AL,s.LL]; res_+=[s.AH,s.LH]
        sup=[v for v in sup if v==v]; res_=[v for v in res_ if v==v]
        if not sup and not res_: continue
        m,o,h,l,c,e9,e21,e50=[g[k].values for k in ['m','o','h','l','c','e9','e21','e50h']]
        n=len(c); trade=None; arm={1:None,-1:None}
        for i in range(2,n):
            if m[i]>=720: break
            # arm on touch
            for v in sup:
                if l[i]<=v and h[i]>=v-1e9 and (arm[1] is None): arm[1]=dict(i=i,ext=l[i],lvl=v)
            for v in res_:
                if h[i]>=v and (arm[-1] is None): arm[-1]=dict(i=i,ext=h[i],lvl=v)
            for d in (1,-1):
                a=arm[d]
                if a is None: continue
                a['ext']=min(a['ext'],l[i]) if d==1 else max(a['ext'],h[i])
                if i-a['i']>20: arm[d]=None; continue
                ok=False
                for k in range(i-1,max(2,a['i']-6)-1,-1):
                    if d==1 and h[k]<l[k-2] and c[i]>l[k-2] and c[i-1]<=l[k-2]: ok=True;break
                    if d==-1 and l[k]>h[k-2] and c[i]<h[k-2] and c[i-1]>=h[k-2]: ok=True;break
                if not ok: continue
                if ema=='ema21_3m' and not ((c[i]>e21[i]) if d==1 else (c[i]<e21[i])): continue
                if ema=='ema9x21_3m' and not ((e9[i]>e21[i]) if d==1 else (e9[i]<e21[i])): continue
                if ema=='ema50_1h_trend' and not ((c[i]>e50[i]) if d==1 else (c[i]<e50[i])): continue
                if ema=='against_1h' and not ((c[i]<e50[i]) if d==1 else (c[i]>e50[i])): continue
                e=c[i]; st=a['ext']-d*tick; R=(e-st)*d
                if R<=0 or R<minstop: arm[d]=None; continue
                if tgt=='level':
                    cand=[v for v in (res_ if d==1 else sup) if (v-e)*d>R*1.0]
                    T=(min(cand) if d==1 else max(cand)) if cand else None
                elif tgt=='hold': T=None
                else: T=e+d*tgt*R
                trade=(i,d,e,st,T,R); break
            if trade: break
        if not trade: continue
        i,d,e,st,T,R=trade; res=None
        for q in range(i+1,n):
            if m[q]>=805: res=o[q]; break
            if (d==1 and l[q]<=st) or (d==-1 and h[q]>=st): res=st; break
            if T is not None and ((d==1 and h[q]>=T) or (d==-1 and l[q]<=T)): res=T; break
        if res is None: res=c[-1]
        pts=(res-e)*d-cost; out.append(dict(td=td,R=pts/R,risk=R,d=d))
    T=pd.DataFrame(out)
    if len(T): T['y']=pd.to_datetime(T.td).dt.year
    return T
if __name__=='__main__':
    rows=[]
    for sym,cost,tick,ms in [('NQ1M',1.0,0.25,10),('ES1M',0.5,0.25,2.5)]:
        r,S=prep(sym)
        for lv,em,tg in itertools.product(['pd','sess','all'],['none','ema21_3m','ema9x21_3m','ema50_1h_trend','against_1h'],[2.0,3.0,'level','hold']):
            T=run(r,S,cost,tick,lv,em,tg,ms)
            if len(T)<40: continue
            yr=T.groupby('y').R.sum()
            rows.append(dict(sym=sym[:2],levels=lv,ema=em,target=str(tg),n_yr=round(len(T)/8.8),win=round((T.R>0).mean()*100),avgR=round(T.R.mean(),3),
                learn=round(T[T.y<=2022].R.mean(),3),test=round(T[T.y>=2023].R.mean(),3),yrs=f'{(yr>0).sum()}/{len(yr)}',pass50K_150=ev(T.R.values)))
            print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv('lvl.csv',index=False)
