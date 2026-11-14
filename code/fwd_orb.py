"""5-min ORB forward test (NQ). Usage: python3 fwd_orb.py NQ_1m.json
Rule: 9:30-9:35 ET candle color = direction (doji = no trade). Enter at 9:35 open, stop at the other end of that candle (no target).
Exit at 13:25 ET (Shaun's schedule); also shows what holding to 15:55 would give. Cost 1 pt. Size: fixed 1 MNQ ($2/pt) - the ORB stop size swings too much to size by risk."""
import json,sys,numpy as np,pandas as pd
j=json.load(open(sys.argv[1])); b=pd.DataFrame(j['bars'])
b['dt']=pd.to_datetime(b.t,unit='s',utc=True).dt.tz_convert('America/New_York'); b['m']=b.dt.dt.hour*60+b.dt.dt.minute; b['d']=b.dt.dt.date
for d,g in b[(b.m>=570)&(b.m<960)].groupby('d'):
    if pd.Timestamp(d).dayofweek>4: continue
    g=g.reset_index(drop=True); orb=g[g.m<575]
    if len(orb)<4 or (g.m>=575).sum()==0: continue
    o,c,H,L=orb.o.iloc[0],orb.c.iloc[-1],orb.h.max(),orb.l.min()
    if c==o: print(f'{d} NQ ORB: doji first candle - no trade'); continue
    dr=1 if c>o else -1; i=g.index[g.m>=575][0]; e=g.o[i]; st=L if dr==1 else H; R=(e-st)*dr
    if R<=0: print(f'{d} NQ ORB: entry beyond stop - no trade'); continue
    side='LONG' if dr==1 else 'SHORT'
    out={}
    for lab,ex in [('13:25',805),('15:55',955)]:
        res=None; how=None
        for q in range(i,len(g)):
            if g.m[q]>=ex: res=g.o[q]; how='time exit'; break
            if (dr==1 and g.l[q]<=st) or (dr==-1 and g.h[q]>=st): res=st if q>i else min(st,g.o[q]) if dr==1 else max(st,g.o[q]); how='stopped'; break
        if res is None: out[lab]=None; continue
        rr=((res-e)*dr-1.0)/R; out[lab]=(rr,how,res)
    if out['13:25'] is None:
        print(f'{d} NQ ORB: IN {side} 9:35 @ {e:.2f}, stop {st:.2f} ({R:.1f} pts = ${R*2:.0f} risk on 1 MNQ) - still open'); continue
    rr,how,res=out['13:25']; full=out['15:55']
    tail=f" | hold to 15:55 would be {full[0]:+.2f}R" if full else " | 15:55 not reached yet"
    print(f"{d} NQ ORB: TRADE {side} 9:35 @ {e:.2f} stop {st:.2f} ({R:.1f} pts) -> {how} @ {res:.2f} = {rr:+.2f}R = ${(rr*R)*2:+.0f} on 1 MNQ (risk was ${R*2:.0f}){tail}")
