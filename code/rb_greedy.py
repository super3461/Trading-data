import sys, pickle; sys.path.insert(0,'/home/claude/bt')
from rulebook import *
sym=sys.argv[1]; setup=sys.argv[2]; other='ES1M' if sym=='NQ1M' else 'NQ1M'
D={}
for s in ['NQ1M','ES1M']:
    df=load(s+'_1m'); df['m']=(df.hm//100)*60+df.hm%100; D[s]=(df,pickle.load(open(f'ctx_{s}.pkl','rb')))
LOOSE=dict(bias='none',respect=False,profile=False,news=False,prior_range=False,days='mon-fri',keylevel=False,weekly_stop=False)
opts={'bias=coded':{'bias':'coded'},'bias=coded+respect':{'bias':'coded','respect':True},'bias=pdir':{'bias':'pdir'},'profile':{'profile':True},
      'news':{'news':True},'prior_range':{'prior_range':True},'tue-thu':{'days':'tue-thu'},'keylevel':{'keylevel':True},'smt':{'smt':True},
      'sweep0':{'sweep_pts':0},'tf5':{'shift_tf':5},'wick':{'stop_kind':'wick'},'floor':{'stop_floor':True},'fixed3R':{'target':'fixed3R'},
      'noBE':{'be':'none'},'flat12':{'time_stop':'12'},'mid_bonus':{'mid_bonus':True}}
if setup=='A': opts.pop('mid_bonus')
else:
    for k in ['keylevel','smt','sweep0']: opts.pop(k)
def ev(s,ch):
    df,ctx=D[s]; p=defaults(s); p.update(LOOSE); p.update(ch)
    T=run(s,df,ctx,D['ES1M' if s=='NQ1M' else 'NQ1M'][0],p,setup)
    if len(T)==0: return T,T,T
    y=pd.to_datetime(T.td).dt.year
    return T[y<=2022],T[y>=2023],T
cur={}; chosen=[]
tr,_,_=ev(sym,cur); best=tr.R.mean()
print('base train',len(tr),round(best,3))
for step in range(5):
    cand=[]
    for name,ch in opts.items():
        if name in chosen or (name.startswith('bias') and any(c.startswith('bias') for c in chosen)): continue
        t,_,_=ev(sym,{**cur,**ch})
        if len(t)>=40: cand.append((t.R.mean(),name,len(t)))
    if not cand: break
    cand.sort(reverse=True)
    if cand[0][0]<=best+0.02: break
    best=cand[0][0]; chosen.append(cand[0][1]); cur.update(opts[cand[0][1]])
    print('add',cand[0][1],'train n',cand[0][2],'avgR',round(best,3),flush=True)
res={}
for s in ['NQ1M','ES1M']:
    tr,te,al=ev(s,cur)
    res[s]=dict(train=summarize(tr),test=summarize(te),all=summarize(al))
    al.to_csv(f'rbbest_{sym}_{setup}_on_{s}.csv',index=False)
print('CHOSEN',sym,setup,chosen)
for s,v in res.items(): print('RESULT',s,v)
