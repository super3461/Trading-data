import pandas as pd, numpy as np, itertools, sys
pd.set_option('display.width',260)
T=pd.read_pickle(f'hunt_{sys.argv[1]}.pkl')
num=['gap','on_rng','pd_rng','or_sz','stop_atr','open_in_on','absgap']
T['absgap']=T.gap.abs()
cat=['open_vs_pd','with_pd','with_trend','with_on','with_gap','dow','d']
tr=T[T.year<=2022]; te=T[T.year>=2023]
conds=[]
for f in num:
    qs=tr[f].quantile([.2,.33,.5,.67,.8]).values
    for q in qs:
        conds.append((f'{f}<={q:.2f}',lambda x,f=f,q=q:x[f]<=q))
        conds.append((f'{f}>{q:.2f}',lambda x,f=f,q=q:x[f]>q))
for f in cat:
    for v in T[f].dropna().unique():
        conds.append((f'{f}=={v}',lambda x,f=f,v=v:x[f]==v))
res=[]
for setup in T.setup.unique():
    a=tr[tr.setup==setup]; b=te[te.setup==setup]
    singles=[(n,fn(a),fn(b)) for n,fn in conds]
    for (n1,m1a,m1b) in singles:
        x=a[m1a]; 
        if len(x)>=120: res.append((setup,n1,'',len(x),x.win.mean(),x.R.mean(),m1b.sum(),b[m1b].win.mean(),b[m1b].R.mean()))
    for (n1,m1a,m1b),(n2,m2a,m2b) in itertools.combinations(singles,2):
        if n1.split('<')[0].split('>')[0].split('=')[0]==n2.split('<')[0].split('>')[0].split('=')[0]: continue
        ma=m1a&m2a
        if ma.sum()<120: continue
        x=a[ma]; mb=m1b&m2b; y=b[mb]
        res.append((setup,n1,n2,len(x),x.win.mean(),x.R.mean(),len(y),y.win.mean() if len(y) else np.nan,y.R.mean() if len(y) else np.nan))
R=pd.DataFrame(res,columns=['setup','f1','f2','n_train','win_train','R_train','n_test','win_test','R_test'])
print('combos tested:',len(R))
top=R.sort_values('win_train',ascending=False).head(40)
print(top.round(3).to_string())
print('\nTop 40 by train win: mean test win %.3f, mean test R %.3f'%(top.win_test.mean(),top.R_test.mean()))
print('Combos with train win>=0.38:',(R.win_train>=0.38).sum(),'-> of those test win>=0.38:',((R.win_train>=0.38)&(R.win_test>=0.38)).sum())
R.to_pickle(f'search_{sys.argv[1]}.pkl')
