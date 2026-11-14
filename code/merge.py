import json,glob,pandas as pd
from collections import defaultdict
g=defaultdict(list)
for f in glob.glob('/root/.claude/projects/-home-claude/8374078e-b8d7-5553-9af5-a25f39bc269f/tool-results/mcp-TradingView*.txt'):
    try: d=json.load(open(f))
    except Exception: continue
    if not isinstance(d,dict): continue
    if 'bars' not in d: continue
    sym=d.get('symbol','CME_MINI:MNQ1!').split(':')[-1].replace('!','')
    g[sym+'_'+d['interval']].append(pd.DataFrame(d['bars']))
for k,v in g.items():
    df=pd.concat(v).drop_duplicates('t').sort_values('t')
    df['dt']=pd.to_datetime(df.t,unit='s',utc=True).dt.tz_convert('America/New_York')
    df.to_csv('/home/claude/data/'+k+'.csv',index=False)
    print(k,len(df),df.dt.iloc[0].date(),df.dt.iloc[-1].date())
