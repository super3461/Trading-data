from engine import *
import itertools,sys
sym=sys.argv[1]
df=load(sym+'_1h')
h4=load(sym+'_4h'); 
res=[]
for span in [20,50,100]:
    h4['ema']=h4.c.ewm(span=span).mean(); h4['bull']=h4.c>h4.ema
    s=h4[['dt','bull']].copy(); s['dt']=(s.dt+pd.Timedelta(hours=4)).astype('datetime64[ns, America/New_York]')
    d=df.copy(); d['dt']=d.dt.astype('datetime64[ns, America/New_York]')
    d=pd.merge_asof(d.sort_values('dt'),s.sort_values('dt'),on='dt').reset_index(drop=True)
    o,h,l,c=d.o.values,d.h.values,d.l.values,d.c.values
    for win,rr,en,filt in itertools.product([(900,1200),(800,1300),(900,1500)],[1.5,2,3],['tight','edge','ce'],['htf','none','counter']):
        sigs=[]
        for day,g in d.groupby('td'):
            for i in g[(g.hm>=win[0])&(g.hm<win[1])].index:
                if i<2 or i+1>=len(d): continue
                want={'htf':1 if d.bull[i] else -1,'none':0,'counter':-1 if d.bull[i] else 1}[filt]
                if l[i]>h[i-2] and want in (0,1):
                    top,bot=l[i],h[i-2]; e=top if en!='ce' else (top+bot)/2; stop=bot-2 if en=='tight' else l[i-2]
                    sigs.append(dict(i=i+1,d=1,entry=e,limit=True,stop=stop,target=e+rr*(e-stop),exit_hm=1600,expire_hm=1500));break
                if h[i]<l[i-2] and want in (0,-1):
                    bot,top=h[i],l[i-2]; e=bot if en!='ce' else (top+bot)/2; stop=top+2 if en=='tight' else h[i-2]
                    sigs.append(dict(i=i+1,d=-1,entry=e,limit=True,stop=stop,target=e-rr*(stop-e),exit_hm=1600,expire_hm=1500));break
        t=sim(d,sigs,cost=1.0 if 'MNQ' in sym else 0.5)
        st=stats(t,f'ema{span} {win} rr{rr} {en} {filt}','2026-01-01'); res.append(st)
r=pd.DataFrame(res); r.to_csv(f'{sym}_ny1h.csv')
pd.set_option('display.width',250)
print(r.groupby(r.label.str.split().str[-1]).avgR.describe().round(3))
print(r.sort_values('avgR',ascending=False).head(12).to_string())
