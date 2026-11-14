from engine import *
import itertools,sys
pd.set_option('display.width',250)
TF=sys.argv[1]
A=load('MNQ1_'+TF); B=load('MES1_'+TF)
m=A.merge(B[['t','o','h','l','c']],on='t',suffixes=('','_b')).reset_index(drop=True)
m['hm']=m.dt.dt.hour*100+m.dt.dt.minute
def ref(df,kind,hc,lc):
    if kind=='PD':
        g=df.groupby('td').agg(H=(hc,'max'),L=(lc,'min')); return g.shift(1)
    s,e={'LON':(200,500),'ASIA':(2000,2400)}[kind]
    msk=(df.hm>=s)&(df.hm<e) if e<2400 else (df.hm>=s)
    return df[msk].groupby('td').agg(H=(hc,'max'),L=(lc,'min'))
res=[]
for kind,win,tm in itertools.product(['PD','LON','ASIA'],[(830,1100),(930,1130),(900,1300)],['rr2','eod','rr1']):
    ra=ref(m,kind,'h','l'); rb=ref(m,kind,'h_b','l_b')
    sigs=[]
    for day,g in m[(m.hm>=win[0])&(m.hm<win[1])].groupby('td'):
        if day not in ra.index or day not in rb.index or pd.isna(ra.loc[day,'H']): continue
        ha,la,hb,lb=ra.loc[day,'H'],ra.loc[day,'L'],rb.loc[day,'H'],rb.loc[day,'L']
        hiA=hiB=-1e18; loA=loB=1e18
        for i in g.index:
            if i+1>=len(m): break
            hiA=max(hiA,m.h[i]); hiB=max(hiB,m.h_b[i]); loA=min(loA,m.l[i]); loB=min(loB,m.l_b[i])
            # bearish SMT: one takes its high, other does not
            if (hiA>ha) != (hiB>hb) and m.c[i]<ha and m.c_b[i]<hb:
                e=m.o[i+1]; stop=hiA+2; R=stop-e
                if R>0: sigs.append(dict(i=i+1,d=-1,stop=stop,target=None if tm=='eod' else e-int(tm[-1])*R,exit_hm=1600)); break
            if (loA<la) != (loB<lb) and m.c[i]>la and m.c_b[i]>lb:
                e=m.o[i+1]; stop=loA-2; R=e-stop
                if R>0: sigs.append(dict(i=i+1,d=1,stop=stop,target=None if tm=='eod' else e+int(tm[-1])*R,exit_hm=1600)); break
    t=sim(m,sigs)
    res.append(stats(t,f'SMT {kind} {win} {tm}','2026-01-01' if TF=='1h' else '2026-09-20'))
r=pd.DataFrame(res); print(r.to_string()); print('mean avgR',r.avgR.mean())
