import sys; sym=sys.argv[1]; sys.argv=[sys.argv[0],sym]
exec(open('tenam.py').read().split("rows=[]\nimport itertools")[0])
rng=np.random.default_rng(5)
for lab,(bias,wm,days) in {'pdir bias, wick>=5% ADR, all days':('pdir',0.05,'all'),'London-sweep bias, wick>=5% ADR, all days':('london',0.05,'all'),
                           'weekly-trend bias, wick>=5% ADR, Tue-Thu':('wtrend',0.05,'tue-thu')}.items():
    T=run(bias,wm,720,None,False,True,days=days); T=T[T.risk>=15*k_].reset_index(drop=True)
    y=pd.to_datetime(T.td).dt.year
    print(f'--- {sym} | {lab} | PD-array at 10AM open | stop>=15(NQ) | hold to 14:00')
    for part,sub in [('learn 18-22',T[y<=2022]),('test 23-26',T[y>=2023]),('all',T)]: print('  ',part,summ(sub))
    print('   by year R:',{yy:round(g.R.sum(),1) for yy,g in T.groupby(y)})
    print('   trades/yr ~%.0f, avg stop %.1f pts, hit>=3R %.0f%%'%(len(T)/8.8,T.risk.mean(),100*(T.hitR>=3).mean()))
    for name,tgt,dd in [('25K',1250,1000),('50K',3000,2000)]:
        p=0
        for _ in range(4000):
            bal=peak=0
            for _d in range(300):
                bal+=rng.choice(T.usd.values); peak=max(peak,bal)
                if bal>=tgt: p+=1;break
                if bal<=peak-dd: break
        print(f'   eval {name} pass ~{p/40:.0f}%')
    T.to_csv(f'tenam_best_{sym}_{bias}.csv',index=False)
