import sys, pickle; sys.path.insert(0,'/home/claude/bt')
from rulebook import *
sym=sys.argv[1]; other='ES1M' if sym=='NQ1M' else 'NQ1M'
df=load(sym+'_1m'); df['m']=(df.hm//100)*60+df.hm%100
ctx=pickle.load(open(f'ctx_{sym}.pkl','rb'))
ES=load(other+'_1m')
P0=defaults(sym)
variants={'DEFAULT':{}}
for k,v in [('bias','pdir'),('bias','none'),('respect',False),('profile',False),('news',False),('prior_range',False),
            ('days','mon-fri'),('sweep_pts',0),('keylevel',False),('smt',True),('shift_tf',5),('stop_kind','wick'),
            ('stop_floor',True),('target','fixed3R'),('be','none'),('time_stop','12'),('weekly_stop',False),
            ('mid_bonus',True),('far_half',False),('open_at_draw',False)]:
    variants[f'{k}={v}']={k:v}
variants['LOOSE (no filters)']=dict(bias='none',respect=False,profile=False,news=False,prior_range=False,days='mon-fri',keylevel=False,weekly_stop=False)
variants['LOOSE + coded bias']=dict(respect=False,profile=False,news=False,prior_range=False,days='mon-fri',keylevel=False,weekly_stop=False)
rows=[]; trades={}
for setup in ['A','B']:
    for name,ch in variants.items():
        if setup=='A' and name=='mid_bonus=True': continue
        if setup=='B' and name in ('sweep_pts=0','keylevel=False','smt=True'): continue
        p=dict(P0); p.update(ch)
        T=run(sym,df,ctx,ES,p,setup)
        trades[(setup,name)]=T
        for part,sub in [('train',T[pd.to_datetime(T.td).dt.year<=2022] if len(T) else T),('test',T[pd.to_datetime(T.td).dt.year>=2023] if len(T) else T),('all',T)]:
            s=summarize(sub); s.update(sym=sym,setup=setup,variant=name,part=part); rows.append(s)
        print(setup,name,len(T),flush=True)
pd.DataFrame(rows).to_csv(f'rb_{sym}.csv',index=False)
pickle.dump(trades,open(f'rbtrades_{sym}.pkl','wb'))
# FVG holds stat (setup B logic, loose)
p=dict(P0); p.update(variants['LOOSE (no filters)'])
T,H=run(sym,df,ctx,ES,p,'B',collect_fvg=True)
print('FVG_HOLDS',sym,len(H),'held(no body close through before 12:00) = %.1f%%'%(100*(1-H.broke.mean())) if len(H) else 'none')
