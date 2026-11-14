import sys; sys.argv=[sys.argv[0],sys.argv[1]]
exec(open('tenam.py').read().split("rows=[]\nimport itertools")[0])
import itertools
def run2(bias,wm,tg,smt,pd_,days,stop_min):
    T=run(bias,wm,720,tg,smt,pd_,days=days)
    if len(T)==0: return T
    return T[T.risk>=stop_min*k_]
rows=[]
for bias,wm,tg,pd_,days,smn in itertools.product(['pdir','london','wtrend','coded'],[0.0,0.05],[None,3.0],[True,False],['tue-thu','all'],[0,10,15]):
    T=run2(bias,wm,tg,False,pd_,days,smn)
    if len(T)==0: continue
    y=pd.to_datetime(T.td).dt.year
    for part,sub in [('train',T[y<=2022]),('test',T[y>=2023]),('all',T)]:
        s=summ(sub); s.update(sym=sym,bias=bias,wick=wm,tgt=str(tg),pd=pd_,days=days,stop_min=smn,part=part); rows.append(s)
pd.DataFrame(rows).to_csv(f'tenam2_{sym}.csv',index=False); print('done')
