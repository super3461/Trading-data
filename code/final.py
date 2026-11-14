from engine import *
import json
def signals(df, span=50, disp=0.8, buf=0.25, rr=2.0, through=0.0):
    df=df.copy(); df['atr']=atr(df); df['ema']=df.c.ewm(span=span).mean()
    o,h,l,c=df.o.values,df.h.values,df.l.values,df.c.values
    gap=(df.o-df.c.shift()).abs()/df.c.shift()
    roll=set()
    for i in df.index[(gap>0.004)&(df.dt.dt.month.isin([3,6,9,12]))&(df.dt.dt.day.between(5,22))]: roll.update(range(i-3,i+3))
    sigs=[]
    for i in range(60,len(df)-1):
        if i in roll: continue
        if abs(c[i-1]-o[i-1])<disp*df.atr[i]: continue
        if l[i]>h[i-2] and c[i]>df.ema[i]:
            e=l[i]-through; stop=h[i-2]-buf*df.atr[i]; R=e-stop
            sigs.append(dict(i=i+1,d=1,entry=e,limit=True,stop=stop,target=e+rr*R,expire=6,tag=str(df.dt[i])))
    return df,sigs
out={}
for sym,cost,pv in [('MNQ1',1.0,2.0),('MES1',0.5,5.0)]:
    df=load(sym+'_4h')
    d,s=signals(df)
    base=sim_bars(d,s,cost=cost,max_bars=30)
    print(sym, stats(base,'base','2025-07-01'))
    for lab,kw,cst in [('cost x2',{},cost*2),('fill needs 1pt through',{'through':1.0 if sym=='MNQ1' else 0.25},cost),('rr1.5',{'rr':1.5},cost),('rr3',{'rr':3},cost),('ema100',{'span':100},cost),('disp1.0',{'disp':1.0},cost)]:
        d2,s2=signals(df,**kw); t=sim_bars(d2,s2,cost=cst,max_bars=30); st=stats(t,lab)
        print('   ',lab,'n',st['n'],'win',st['win'],'avgR',st['avgR'],'PF',st['PF'])
    base['yr']=pd.to_datetime(base.td).dt.year
    yr=base.groupby('yr').agg(n=('R','size'),win=('pts',lambda x:round((x>0).mean()*100)),avgR=('R','mean'),pts=('pts','sum')).round(2)
    print(yr)
    # streaks
    lose=(base.pts<=0).astype(int); mx=0;cur=0
    for v in lose: cur=cur+1 if v else 0; mx=max(mx,cur)
    print('max consecutive losses',mx,'avg bars held',base.bars.mean().round(1),'trades/month',round(len(base)/((base.dt.iloc[-1]-base.dt.iloc[0]).days/30.4),1))
    print('last 5 trades'); print(base.tail(5)[['dt','entry','stop','exit','pts','R']].round(1).to_string())
    print('current: close',d.c.iloc[-1],'ema50',round(d.ema.iloc[-1],1))
    base['cumR']=base.R.cumsum()
    base[['dt','R','cumR','pts']].to_csv(f'{sym}_final_trades.csv',index=False)
    out[sym]=dict(yr=yr.reset_index().to_dict('records'))
