"""10 AM 4H Body Model - forward test. Usage: python3 fwd10.py SYMBOL(NQ|ES) 1m.json 1h.json [skip dates YYYY-MM-DD,...]
JSON = TradingView get_ohlcv output, format=columns. Prints one line per trading day found in the 1m data (10:00-13:25 ET complete or in progress).
Rules (backtested 2018-2026, see project rulebook-v2 + tight-stop finding):
 bias = prior session color, else prior week color, whichever has an unfilled 1H/4H/Daily FVG in that direction within 5% ADR10 of the 10:00 open.
 wick against bias >= 5% ADR10 past the 10:00 open, then first 1m candle closing back through the 10:00 open (body in bias color), 10:00-12:59 -> entry at close.
 stop = wick extreme -/+ 1 tick; must be 15-60 pts NQ / 4.7-18.75 ES. BE at +2R. Flat 13:25 ET.
 TIGHT = stop < 0.127 x ADR10 (the higher-edge subset)."""
import json,sys,numpy as np,pandas as pd
sym=sys.argv[1]; f1,fh=sys.argv[2:4]; skip=set(sys.argv[4].split(',')) if len(sys.argv)>4 else set()
MIN,MAX,TICK,PV={'NQ':(15,60,0.25,2),'ES':(4.7,18.75,0.25,5)}[sym]
def ld(p):
    j=json.load(open(p)); b=pd.DataFrame(j['bars'])
    b['dt']=pd.to_datetime(b.t,unit='s',utc=True).dt.tz_convert('America/New_York'); b['m']=b.dt.dt.hour*60+b.dt.dt.minute
    b['td']=(b.dt+pd.Timedelta(hours=6)).dt.date; return b
m1=ld(f1); h1=ld(fh)
D=h1.groupby('td').agg(o=('o','first'),h=('h','max'),l=('l','min'),c=('c','last'),n=('o','size'))
D=D[D.n>=12]
D['adr']=(D.h-D.l).rolling(10).mean().shift(1); D['pdir']=np.sign(D.c-D.o).shift(1)
wk=pd.Series([f'{pd.Timestamp(d).isocalendar()[0]}-{pd.Timestamp(d).isocalendar()[1]:02d}' for d in D.index],index=D.index)
W=D.groupby(wk).agg(o=('o','first'),c=('c','last')); wd=np.sign(W.c-W.o).shift(1); D['wtrend']=wk.map(wd)
# 4h bars anchored 18:00 ET
loc=h1.dt.dt.tz_localize(None); h1['b4']=(loc-pd.Timedelta(hours=18)).dt.floor('4h')+pd.Timedelta(hours=18)
H4=h1.groupby('b4').agg(o=('o','first'),h=('h','max'),l=('l','min'),c=('c','last'))
H1=h1.set_index(loc)[['o','h','l','c']]
Dd=D[['o','h','l','c']].copy(); Dd.index=pd.to_datetime(Dd.index)-pd.Timedelta(hours=6)
def zones(asof):
    out=[]
    for tf,g,dur in [('1H',H1,pd.Timedelta(hours=1)),('4H',H4,pd.Timedelta(hours=4)),('D',Dd,pd.Timedelta(hours=23))]:
        g=g[g.index+dur<=asof]; hh,ll,ix=g.h.values,g.l.values,g.index
        for k in range(2,len(g)):
            if ll[k]>hh[k-2]: z=(tf,1,hh[k-2],ll[k])
            elif hh[k]<ll[k-2]: z=(tf,-1,hh[k],ll[k-2])
            else: continue
            later=H1[(H1.index>=ix[k]+dur)&(H1.index<asof)]
            dead=(later.l<z[2]).any() if z[1]==1 else (later.h>z[3]).any()
            if not dead: out.append(z)
    return out
for td in sorted(m1.td.unique()):
    if pd.Timestamp(td).dayofweek>4 or td not in D.index: continue
    g=m1[m1.td==td].reset_index(drop=True); x=D.loc[td]
    if (g.m==600).sum()==0: continue
    tag=str(td)
    if tag in skip: print(f'{tag} {sym}: SKIP (news/FOMC day)'); continue
    if np.isnan(x.adr): print(f'{tag} {sym}: not enough history'); continue
    i10=g.index[g.m==600][0]; O10=g.o[i10]; tol=0.05*x.adr
    asof=pd.Timestamp(str(td)+' 09:30')
    Z=zones(asof); up=[z for z in Z if z[1]==1 and z[2]-tol<=O10<=z[3]+tol]; dn=[z for z in Z if z[1]==-1 and z[2]-tol<=O10<=z[3]+tol]
    bias=0
    for q in (x.pdir,x.wtrend):
        if q==1 and up: bias=1; zz=up[-1]; break
        if q==-1 and dn: bias=-1; zz=dn[-1]; break
    if bias==0: print(f'{tag} {sym}: NO SETUP (10:00 open {O10:.2f} not at an FVG matching prior-day/week bias; pdir {x.pdir:+.0f} wk {x.wtrend:+.0f})'); continue
    d=bias; ext=None; ent=None
    for k in range(i10,len(g)):
        if g.m[k]>=780: break
        ext=g.l[k] if ext is None or (d==1 and g.l[k]<ext) else ext
        if d==-1: ext=g.h[k] if (ext is None or g.h[k]>ext) else ext
        if d==1 and O10-ext>=0.05*x.adr and g.c[k]>O10 and g.c[k]>g.o[k]: ent=k; break
        if d==-1 and ext-O10>=0.05*x.adr and g.c[k]<O10 and g.c[k]<g.o[k]: ent=k; break
    side='LONG' if d==1 else 'SHORT'; zt=f'{zz[0]} FVG {zz[2]:.2f}-{zz[3]:.2f}'
    if ent is None:
        st='still armed' if g.m.iloc[-1]<780 else 'no entry (no wick + close back through 10:00 open by 13:00)'
        print(f'{tag} {sym}: ARMED {side} at {zt}, 10:00 open {O10:.2f} -> {st}'); continue
    e=g.c[ent]; sp=ext-d*TICK; R=(e-sp)*d
    if R<MIN or R>MAX: print(f'{tag} {sym}: SIGNAL {side} {g.dt[ent]:%H:%M} @ {e:.2f} SKIPPED (stop {R:.1f} pts outside {MIN}-{MAX})'); continue
    tight=R<0.127*x.adr; be=False; res=None; how='open'
    for q in range(ent+1,len(g)):
        if g.m[q]>=805: res=g.o[q]; how='time exit 13:25'; break
        if (d==1 and g.l[q]<=sp) or (d==-1 and g.h[q]>=sp): res=sp; how='breakeven stop' if be else 'stopped'; break
        if not be and ((d==1 and g.h[q]>=e+2*R) or (d==-1 and g.l[q]<=e-2*R)): be=True; sp=e
    cost=1.0 if sym=='NQ' else 0.5
    if res is None: print(f'{tag} {sym}: IN {side} {g.dt[ent]:%H:%M} @ {e:.2f}, stop {ext-d*TICK:.2f} ({R:.1f} pts{", TIGHT" if tight else ""}), BE at {e+2*d*R:.2f} - trade still open'); continue
    rr=((res-e)*d-cost)/R; n=int(150//(R*PV))
    print(f'{tag} {sym}: TRADE {side} {g.dt[ent]:%H:%M} @ {e:.2f} stop {ext-d*TICK:.2f} ({R:.1f} pts{", TIGHT" if tight else ""}) -> {how} @ {res:.2f} = {rr:+.2f}R = ${rr*n*R*PV:+.0f} at {n} micro(s) ($150 risk) | {zt}')
