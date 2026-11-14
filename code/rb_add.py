import sys, pickle; sys.path.insert(0,'/home/claude/bt')
from rulebook import *
sym=sys.argv[1]; other='ES1M' if sym=='NQ1M' else 'NQ1M'
df=load(sym+'_1m'); df['m']=(df.hm//100)*60+df.hm%100
ctx=pickle.load(open(f'ctx_{sym}.pkl','rb')); ES=load(other+'_1m')
P0=defaults(sym)
LOOSE=dict(bias='none',respect=False,profile=False,news=False,prior_range=False,days='mon-fri',keylevel=False,weekly_stop=False)
adds={'(loose base)':{},'+bias weekly-trend+draw':{'bias':'coded'},'+bias coded & 1H FVG respect':{'bias':'coded','respect':True},
      '+bias prior-day color':{'bias':'pdir'},'+daily profile':{'profile':True},'+news filter':{'news':True},
      '+prior-range filter':{'prior_range':True},'+Tue-Thu only':{'days':'tue-thu'},'+key level (HTF FVG)':{'keylevel':True},
      '+SMT required':{'smt':True},'sweep 0 pts (vs 10)':{'sweep_pts':0},'shift/FVG on 5m':{'shift_tf':5},'stop at wick':{'stop_kind':'wick'},
      'stop floor 15 (widen)':{'stop_floor':True},'fixed 3R target':{'target':'fixed3R'},'no BE at 2R':{'be':'none'},
      'flat at 12:00':{'time_stop':'12'},'no far-half rule':{'far_half':False},'+weekly 3-loss stop':{'weekly_stop':True},'+midnight-open bonus required':{'mid_bonus':True}}
rows=[]
for setup in ['A','B']:
    for name,ch in adds.items():
        if setup=='A' and 'midnight' in name: continue
        if setup=='B' and any(s in name for s in ['sweep 0','key level','SMT']): continue
        p=dict(P0); p.update(LOOSE); p.update(ch)
        T=run(sym,df,ctx,ES,p,setup)
        for part,sub in [('train',T[pd.to_datetime(T.td).dt.year<=2022] if len(T) else T),('test',T[pd.to_datetime(T.td).dt.year>=2023] if len(T) else T)]:
            s=summarize(sub); s.update(sym=sym,setup=setup,variant=name,part=part); rows.append(s)
        print(setup,name,len(T),flush=True)
pd.DataFrame(rows).to_csv(f'rbadd_{sym}.csv',index=False)
# funnel for DEFAULT Setup A/B
p=dict(P0); cnt={}
for d0,x in ctx.items():
    st='days'
    if x['dow'] not in (1,2,3): cnt[st]=cnt.get(st,0)+1; continue
    if x['news']: cnt['news']=cnt.get('news',0)+1; continue
    if x['prior_big']: cnt['prior_range']=cnt.get('prior_range',0)+1; continue
    if (x['AH']-x['AL'])>p['asia_k']*x['adr']: cnt['asia_trended']=cnt.get('asia_trended',0)+1; continue
    d=int(x['wtrend']) if x['wtrend'] in (1,-1) else 0
    if d==0 or x['draws'][d] is None: cnt['no_draw']=cnt.get('no_draw',0)+1; continue
    if not x['resp'][d]: cnt['no_1H_respect']=cnt.get('no_1H_respect',0)+1; continue
    AH,AL,LH,LL,P=x['AH'],x['AL'],x['LH'],x['LL'],x['P']
    sw=(LL<AL) if d==1 else (LH>AH)
    if not sw: cnt['profile_not_AMD/NYrev']=cnt.get('profile_not_AMD/NYrev',0)+1; continue
    cnt['PASSED pre-market']=cnt.get('PASSED pre-market',0)+1
print('FUNNEL',sym,len(ctx),cnt)
