"""Backtest of Shaun's Rulebook v1 (Setup A = 10 AM reversal, Setup B = 9:30 expansion -> 10 AM continuation).
Data: Dukascopy 1m CFD (NQ1M / ES1M), 2018-2026, ET.  Learn 2018-2022, test 2023-2026.
Everything is coded long-side; short side is the mirror (prices negated where convenient)."""
import sys, pickle, itertools
sys.path.insert(0, '/home/claude/bt')
import numpy as np, pandas as pd
from engine import load

# --------------------------------------------------------------------------------------------- params
def defaults(sym):
    k = 1.0 if sym == 'NQ1M' else 1 / 3.2          # ES point scaling (NQ moves ~3.2x ES points)
    return dict(
        bias='coded', respect=True, profile=True, asia_k=0.35, news=True, prior_range=True, open_at_draw=True,
        days='tue-thu', sweep_pts=10 * k, keylevel=True, smt=False, shift_tf=1, stop_kind='body',
        stop_min=15 * k, stop_max=50 * k, stop_floor=False, target='draw', be='2R', time_stop='14', weekly_stop=True,
        mid_bonus=False, far_half=True, cost=1.0 if sym == 'NQ1M' else 0.5, k=k,
        ptval=2.0 if sym == 'NQ1M' else 5.0)

NEWS = pd.read_csv('/home/claude/data/news_days.csv')

# --------------------------------------------------------------------------------------------- context
def build_context(sym):
    df = load(sym + '_1m')
    df['m'] = (df.hm // 100) * 60 + df.hm % 100
    t = df.t.values; o, h, l, c, m = df.o.values, df.h.values, df.l.values, df.c.values, df.m.values
    td = df.td.values
    # session bars
    sess = df.groupby('td', sort=True).agg(i0=('o', lambda s: s.index[0]), i1=('o', lambda s: s.index[-1]),
                                           H=('h', 'max'), L=('l', 'min'), O=('o', 'first'), C=('c', 'last'))
    sess['rng'] = sess.H - sess.L
    sess['adr10'] = sess.rng.rolling(10).mean().shift(1)
    sess['prior_rng'] = sess.rng.shift(1)
    sess['prior_adr10'] = sess.rng.rolling(10).mean().shift(2)
    sess['PDH'] = sess.H.shift(1); sess['PDL'] = sess.L.shift(1); sess['PDC'] = sess.C.shift(1); sess['PDO'] = sess.O.shift(1)
    dts = pd.to_datetime(sess.index)
    sess['week'] = [f'{d.isocalendar()[0]}-{d.isocalendar()[1]:02d}' for d in dts]
    sess['dow'] = dts.dayofweek
    wk = sess.groupby('week').agg(WH=('H', 'max'), WL=('L', 'min'), WO=('O', 'first'), WC=('C', 'last'))
    wk['PWH'] = wk.WH.shift(1); wk['PWL'] = wk.WL.shift(1); wk['wtrend'] = np.sign(wk.WC - wk.WO).shift(1)
    sess = sess.join(wk[['PWH', 'PWL', 'wtrend']], on='week')
    # HTF bars from 1m
    loc = df.dt.dt.tz_localize(None)
    df['b1h'] = loc.dt.floor('1h')
    df['b4h'] = (loc - pd.Timedelta(hours=18)).dt.floor('4h') + pd.Timedelta(hours=18)
    def bars(col):
        g = df.groupby(col).agg(o=('o', 'first'), h=('h', 'max'), l=('l', 'min'), c=('c', 'last'))
        return g
    B = {'1h': bars('b1h'), '4h': bars('b4h')}
    dd = sess[['O', 'H', 'L', 'C']].rename(columns=str.lower)
    dd.index = pd.to_datetime(dd.index) - pd.Timedelta(hours=6)   # session starts 18:00 previous day
    B['1d'] = dd
    dur = {'1h': pd.Timedelta(hours=1), '4h': pd.Timedelta(hours=4), '1d': pd.Timedelta(hours=23)}
    # FVG zones with formation time (bar close) and invalidation time (fully traded through)
    zones = []
    for tf, g in B.items():
        gh, gl, gc = g.h.values, g.l.values, g.c.values; idx = g.index
        for k2 in range(2, len(g)):
            if gl[k2] > gh[k2 - 2]:
                z = dict(tf=tf, d=1, bot=gh[k2 - 2], top=gl[k2], formed=idx[k2] + dur[tf])
            elif gh[k2] < gl[k2 - 2]:
                z = dict(tf=tf, d=-1, bot=gh[k2], top=gl[k2 - 2], formed=idx[k2] + dur[tf])
            else:
                continue
            # invalidation: first later bar trading fully through
            j = k2 + 1
            if z['d'] == 1:
                w = np.where(gl[k2 + 1:] < z['bot'])[0]
            else:
                w = np.where(gh[k2 + 1:] > z['top'])[0]
            z['dead'] = (idx[k2 + 1 + w[0]] + dur[tf]) if len(w) else pd.Timestamp('2100-01-01')   # fixed: dead only once the breaking bar has CLOSED (no lookahead)
            zones.append(z)
    Z = pd.DataFrame(zones)
    # per-day context at 9:30
    news = NEWS.copy(); news['day'] = pd.to_datetime(news.day).dt.date
    fomc = set(news[news.type == 'FOMC'].day); anyn = set(news.day)
    allbdays = list(sess.index)
    ctx = {}
    for n_, (d0, r) in enumerate(sess.iterrows()):
        if np.isnan(r.adr10) or np.isnan(r.PDH) or np.isnan(r.PWH): continue
        i0, i1 = int(r.i0), int(r.i1)
        mm = m[i0:i1 + 1]; base = i0
        def sl(a, b):   # indices with minute-of-day window (handles evening part m>=1080)
            if a <= b: w = np.where((mm >= a) & (mm < b))[0]
            else: w = np.where((mm >= a) | (mm < b))[0]
            return w + base
        rth = sl(570, 841)
        if len(rth) < 250: continue
        asia = np.where(mm >= 1080)[0] + base
        lon = sl(120, 300)
        pre = sl(1080, 570)                       # 18:00 -> 9:29
        mid = np.where(mm == 0)[0]
        if len(asia) < 200 or len(lon) < 150 or len(mid) == 0: continue
        i930 = rth[0]
        if m[i930] != 570: continue
        i925 = i930 - 1
        now = pd.Timestamp(d0) + pd.Timedelta(hours=9, minutes=30)
        # zones alive at 9:30, formed before
        alive = Z[(Z.formed <= now) & (Z.dead > now)]
        # 1H respect: zone tapped in last 24h by 1H bars and last 1H close (8:00 bar) beyond zone bottom/top
        g1 = B['1h']; win = g1[(g1.index >= now - pd.Timedelta(hours=24)) & (g1.index < now - pd.Timedelta(minutes=30))]
        lastc = win.c.iloc[-1] if len(win) else np.nan
        resp = {}
        for d in (1, -1):
            a = alive[alive.d == d]; ok = False
            for _, z in a.iterrows():
                if d == 1 and len(win) and win.l.min() <= z.top and lastc > z.bot: ok = True; break
                if d == -1 and len(win) and win.h.max() >= z.bot and lastc < z.top: ok = True; break
            resp[d] = ok
        # week-to-date high/low before 9:30 (for PWH untouched)
        wk_days = sess[(sess.week == r.week) & (sess.index < d0)]
        wtd_h = max([wk_days.H.max() if len(wk_days) else -1e18, h[i0:i930].max()])
        wtd_l = min([wk_days.L.min() if len(wk_days) else 1e18, l[i0:i930].min()])
        on_h, on_l = h[i0:i930].max(), l[i0:i930].min()
        op = o[i930]
        draws = {}
        for d in (1, -1):
            cand = []
            if d == 1:
                if on_h < r.PDH and r.PDH > op: cand.append(r.PDH)
                if wtd_h < r.PWH and r.PWH > op: cand.append(r.PWH)
                dz = alive[(alive.tf == '1d') & (alive.d == -1) & (alive.bot > op)]
                cand += list(dz.bot.values)
                draws[d] = min(cand) if cand else None
            else:
                if on_l > r.PDL and r.PDL < op: cand.append(r.PDL)
                if wtd_l > r.PWL and r.PWL < op: cand.append(r.PWL)
                dz = alive[(alive.tf == '1d') & (alive.d == 1) & (alive.top < op)]
                cand += list(dz.top.values)
                draws[d] = max(cand) if cand else None
        AH, AL = h[asia].max(), l[asia].min(); LH, LL = h[lon].max(), l[lon].min()
        P = c[i925]
        # gap CE levels: NDOG (prior 16:59 close vs 18:00 open)
        ndog_ce = (c[i0 - 1] + o[i0]) / 2 if i0 > 0 else np.nan
        prev_day = allbdays[n_ - 1] if n_ > 0 else None
        nxt = pd.Timestamp(d0) + pd.Timedelta(days=1)
        news_block = (d0 in fomc) or any((pd.Timestamp(d0) + pd.Timedelta(days=k)).date() in anyn for k in (1, 3 if r.dow == 4 else 1))
        ctx[d0] = dict(i930=i930, i1=i1, rth=rth, op=op, mid_open=o[i0 + mid[0]], AH=AH, AL=AL, LH=LH, LL=LL, P=P,
                       PDH=r.PDH, PDL=r.PDL, adr=r.adr10, prior_big=r.prior_rng > 1.5 * r.prior_adr10,
                       wtrend=r.wtrend, pdir=np.sign(r.PDC - r.PDO), dow=r.dow, draws=draws, resp=resp,
                       zones=alive[['tf', 'd', 'bot', 'top']].values, ndog_ce=ndog_ce, news=news_block, week=r.week)
    return df, ctx

# --------------------------------------------------------------------------------------------- engine
def fvgs_after(o, h, l, c, start, end, tf=1):
    """first FVG / volume imbalance whose middle candle is at or after `start` (bar index). returns (d, bot, top, k_first_candle, k_done)."""
    if tf == 1:
        for k in range(start + 1, end):
            # 3-bar FVG (middle candle k)
            if k + 1 <= end:
                if l[k + 1] > h[k - 1]: return (1, h[k - 1], l[k + 1], k - 1, k + 1)
                if h[k + 1] < l[k - 1]: return (-1, h[k + 1], l[k - 1], k - 1, k + 1)
            # volume imbalance between k and k+1 bodies
            if k + 1 <= end:
                b0l, b0h = min(o[k], c[k]), max(o[k], c[k]); b1l, b1h = min(o[k + 1], c[k + 1]), max(o[k + 1], c[k + 1])
                if b1l > b0h and c[k + 1] > o[k + 1] and c[k] > o[k]: return (1, b0h, b1l, k, k + 1)
                if b1h < b0l and c[k + 1] < o[k + 1] and c[k] < o[k]: return (-1, b1h, b0l, k, k + 1)
        return None
    # 5m: aggregate 5 bars
    n5 = (end - start + 1) // 5
    if n5 < 3: return None
    O = [o[start + 5 * j] for j in range(n5)]; C = [c[start + 5 * j + 4] for j in range(n5)]
    H = [h[start + 5 * j:start + 5 * j + 5].max() for j in range(n5)]; L = [l[start + 5 * j:start + 5 * j + 5].min() for j in range(n5)]
    for j in range(1, n5 - 1):
        if L[j + 1] > H[j - 1]: return (1, H[j - 1], L[j + 1], start + 5 * (j - 1), start + 5 * (j + 1) + 4)
        if H[j + 1] < L[j - 1]: return (-1, H[j + 1], L[j - 1], start + 5 * (j - 1), start + 5 * (j + 1) + 4)
    return None

def manage(o, h, l, c, m, j, d, e, st, tgt, p, end_i):
    """walk from entry bar j; returns exit price.  conservative intrabar: stop first."""
    R = (e - st) * d; be_on = False; cur_st = st
    for k in range(j, end_i + 1):
        if k > j and m[k] >= 720 and p['time_stop'] == '12':
            return o[k]
        if k > j and m[k] == 720 and p['time_stop'] == '14':
            if (o[k] - e) * d < R: return o[k]
        if k > j and m[k] >= 840:
            return o[k]
        lo, hi = (l[k], h[k]) if d == 1 else (-h[k], -l[k])
        E, S, T = (e, cur_st, tgt) if d == 1 else (-e, -cur_st, -tgt)
        if lo <= S: return cur_st if k > j or True else cur_st
        if hi >= T and (k > j or (c[k] * d >= tgt * d)): return tgt
        if p['be'] == '2R' and not be_on and hi >= E + 2 * R:
            be_on = True; cur_st = e
    return c[end_i]

def run(sym, df, ctx, ES=None, p=None, setup='A', collect_fvg=False):
    o, h, l, c, m, t = df.o.values, df.h.values, df.l.values, df.c.values, df.m.values, df.t.values
    if ES is not None:
        es_idx = pd.Series(np.arange(len(ES)), index=ES.t.values)
        eh, el = ES.h.values, ES.l.values
    out = []; holds = []
    week_losses = {}
    for d0, x in ctx.items():
        if p['days'] == 'tue-thu' and x['dow'] not in (1, 2, 3): continue
        if p['days'] == 'mon-fri' and x['dow'] > 4: continue
        if p['weekly_stop'] and week_losses.get(x['week'], 0) >= 3: continue
        if p['news'] and x['news']: continue
        if p['prior_range'] and x['prior_big']: continue
        asia_ranged = (x['AH'] - x['AL']) <= p['asia_k'] * x['adr']
        if p['profile'] and not asia_ranged: continue
        # direction(s)
        if p['bias'] == 'coded':
            dirs = [int(x['wtrend'])] if x['wtrend'] in (1, -1) else []
        elif p['bias'] == 'pdir':
            dirs = [int(x['pdir'])] if x['pdir'] in (1, -1) else []
        else:
            dirs = [1, -1]
        trade = None
        for d in dirs:
            draw = x['draws'][d]
            if draw is None: continue
            if p['respect'] and p['bias'] == 'coded' and not x['resp'][d]: continue
            op = x['op']
            if p['open_at_draw'] and (draw - op) * d < 5 * p['k']: continue
            # profile
            AH, AL, LH, LL, P = x['AH'], x['AL'], x['LH'], x['LL'], x['P']
            if d == 1:
                swept_against = LL < AL; reversed_ = P > AL; running = P <= AL
            else:
                swept_against = LH > AH; reversed_ = P < AH; running = P >= AH
            prof = 'amd' if (swept_against and reversed_) else ('nyrev' if (swept_against and running) else 'other')
            if p['profile']:
                if setup == 'A' and prof not in ('amd', 'nyrev'): continue
                if setup == 'B' and prof != 'amd': continue
            rth = x['rth']; i930 = x['i930']
            idx_t = lambda mins: i930 + (mins - 570)        # assume contiguous minutes (checked below)
            if m[min(idx_t(690), len(m) - 1)] != 690 or m[idx_t(600)] != 600: continue
            i1000, i1130, i1200, i1400 = idx_t(600), idx_t(690), idx_t(720), idx_t(840)
            if i1400 > x['i1']: i1400 = x['i1']
            open10 = o[i1000]
            # ---------------- Setup A ----------------
            if setup == 'A':
                lvl930 = l[i930:i930 + 5].min() if d == 1 else h[i930:i930 + 5].max()
                levels = [lvl930, LL if d == 1 else LH, AL if d == 1 else AH, x['PDL'] if d == 1 else x['PDH']]
                levels = [v for v in levels if (v < op if d == 1 else v > op)] or [lvl930]
                swept = False; ext = None; ext_i = None; sweep_lvl = None
                shift_i = None; fv = None
                for k in range(i930 + 5, i1130 + 1):
                    if m[k] < 630 or shift_i is None:
                        pass
                    if shift_i is None:
                        if m[k] <= 630:   # manipulation window 9:30-10:30
                            if d == 1:
                                for v in levels:
                                    if l[k] < v - p['sweep_pts']: swept = True; sweep_lvl = v if sweep_lvl is None else sweep_lvl
                            else:
                                for v in levels:
                                    if h[k] > v + p['sweep_pts']: swept = True; sweep_lvl = v if sweep_lvl is None else sweep_lvl
                        if swept:
                            if ext is None or (l[k] < ext if d == 1 else h[k] > ext): ext = l[k] if d == 1 else h[k]; ext_i = k
                        if swept and m[k] >= 601:
                            if fv is None:
                                fv = fvgs_after(o, h, l, c, i1000, k, p['shift_tf'])
                            if fv is not None:
                                fd, fb, ft, kf, kd = fv
                                if k > kd:
                                    if d == 1 and c[k] > o[k] and c[k] > open10 and c[k] > ft: shift_i = k
                                    if d == -1 and c[k] < o[k] and c[k] < open10 and c[k] < fb: shift_i = k
                        continue
                    # after shift: waiting for retrace entry
                    lvl_e = max(fv[2], open10) if d == 1 else min(fv[1], open10)
                    if (d == 1 and c[k] < open10) or (d == -1 and c[k] > open10):
                        # cancel if a body closes back through the 10AM open before entry (check before fill)
                        if not ((d == 1 and l[k] <= lvl_e) or (d == -1 and h[k] >= lvl_e)):
                            break
                    if (d == 1 and l[k] <= lvl_e) or (d == -1 and h[k] >= lvl_e):
                        e = min(lvl_e, o[k]) if d == 1 else max(lvl_e, o[k])
                        # key level check
                        if p['keylevel']:
                            ok = False
                            for (tf_, zd, zb, zt) in x['zones']:
                                if zd == d and zb - 2 * p['k'] <= ext <= zt + 2 * p['k']: ok = True; break
                            if not ok and not np.isnan(x['ndog_ce']) and abs(ext - x['ndog_ce']) <= 5 * p['k']: ok = True
                            if not ok: break
                        if p['smt'] and ES is not None:
                            # ES must NOT make the new extreme beyond its own same-type level: approximate with ES 9:30-sweep window extremes
                            js = [es_idx.get(t[q], -1) for q in range(i930, ext_i + 1)]
                            js = [q for q in js if q >= 0]
                            jpre = [es_idx.get(t[q], -1) for q in range(i930, i930 + 5)]
                            jpre = [q for q in jpre if q >= 0]
                            if not js or not jpre: break
                            # relative SMT: compare depth below 9:30 low (or own levels) in ATR units
                            nq_depth = (min(levels) - ext) if d == 1 else (ext - max(levels))
                            es_ext = el[js].min() if d == 1 else eh[js].max()
                            es_ref = el[jpre].min() if d == 1 else eh[jpre].max()
                            if d == 1 and es_ext < es_ref: break     # ES also made the new low -> no SMT
                            if d == -1 and es_ext > es_ref: break
                        # stop
                        seg = range(i930, shift_i + 1)
                        if p['stop_kind'] == 'body':
                            st = min(min(o[q], c[q]) for q in seg) if d == 1 else max(max(o[q], c[q]) for q in seg)
                        else:
                            st = ext
                        st = st - 0.25 * d
                        risk = (e - st) * d
                        if risk > p['stop_max']: break
                        if risk < p['stop_min']:
                            if p['stop_floor']: st = e - d * p['stop_min']; risk = p['stop_min']
                            else: break
                        if p['far_half'] and (e - ext) * d > 0.5 * (draw - ext) * d: break
                        if p['target'] == 'draw':
                            if (draw - e) * d < 3 * risk: break
                            tgt = draw
                        else:
                            tgt = e + 3 * risk * d
                        trade = (k, d, e, st, tgt, risk, prof)
                        break
                    if m[k] >= 690: break
            # ---------------- Setup B ----------------
            else:
                if p['mid_bonus'] and not ((op > x['mid_open']) if d == 1 else (op < x['mid_open'])): continue
                fv = fvgs_after(o, h, l, c, i930, i1130, p['shift_tf'])
                if fv is None or fv[0] != d: continue
                fd, fb, ft, kf, kd = fv
                # FVG holds? (stats) - body close beyond far side before 12:00
                if collect_fvg:
                    brk = any((c[q] < fb) if d == 1 else (c[q] > ft) for q in range(kd + 1, i1200))
                    holds.append(dict(td=d0, d=d, broke=brk))
                lo930 = None
                ent = None
                for k in range(kd + 1, i1130 + 1):
                    run_ext = l[i930:k + 1].min() if d == 1 else h[i930:k + 1].max()
                    if (h[i930:k + 1].max() >= draw) if d == 1 else (l[i930:k + 1].min() <= draw): break   # already reached draw
                    if m[k] < 590: continue
                    # entry 1: first retrace into FVG with body holding
                    touched = (l[k] <= ft) if d == 1 else (h[k] >= fb)
                    holds_ = (min(o[k], c[k]) >= fb) if d == 1 else (max(o[k], c[k]) <= ft)
                    if touched and holds_:
                        ent = (k, c[k]); break
                    # entry 2 after 10:00: dip into FVG or 10AM open, body closes back up
                    if m[k] >= 600:
                        lv = [ft, open10] if d == 1 else [fb, open10]
                        for v in lv:
                            if d == 1 and l[k] <= v and c[k] > v and c[k] > o[k]: ent = (k, c[k]); break
                            if d == -1 and h[k] >= v and c[k] < v and c[k] < o[k]: ent = (k, c[k]); break
                        if ent: break
                if not ent: continue
                k, e = ent
                if k + 1 > x['i1']: continue
                cand = [min(o[kf], c[kf]) if d == 1 else max(o[kf], c[kf]),
                        l[i930:k + 1].min() if d == 1 else h[i930:k + 1].max()]
                beyond = [v for v in cand if (v < fb if d == 1 else v > ft)]
                st = (max(beyond) if d == 1 else min(beyond)) if beyond else (min(cand) if d == 1 else max(cand))
                if p['stop_kind'] == 'wick':
                    st = min(l[kf], l[i930:k + 1].min()) if d == 1 else max(h[kf], h[i930:k + 1].max())
                st = st - 0.25 * d
                risk = (e - st) * d
                if risk <= 0 or risk > p['stop_max']: continue
                if risk < p['stop_min']:
                    if p['stop_floor']: st = e - d * p['stop_min']; risk = p['stop_min']
                    else: continue
                low930 = l[i930:k + 1].min() if d == 1 else h[i930:k + 1].max()
                if p['far_half'] and (e - low930) * d > 0.5 * (draw - low930) * d: continue
                if p['target'] == 'draw':
                    if (draw - e) * d < 3 * risk: continue
                    tgt = draw
                else:
                    tgt = e + 3 * risk * d
                trade = (k + 1, d, e, st, tgt, risk, prof)   # filled at close of k -> manage from k+1
            if trade: break
        if not trade: continue
        j, d, e, st, tgt, risk, prof = trade
        ex = manage(o, h, l, c, m, j, d, e, st, tgt, p, min(i1400, x['i1']))
        pts = (ex - e) * d - p['cost']
        ncon = int(250 // (risk * p['ptval']))
        usd = ncon * pts * p['ptval'] if ncon > 0 else 0.0
        R = pts / risk
        out.append(dict(td=d0, d=d, prof=prof, entry=e, stop=st, target=tgt, risk=risk, R=R, usd=usd, ncon=ncon,
                        hitR=(ex - e) * d / risk))
        if R < 0: week_losses[x['week']] = week_losses.get(x['week'], 0) + 1
    T = pd.DataFrame(out)
    return (T, pd.DataFrame(holds)) if collect_fvg else T

def summarize(T):
    if len(T) == 0: return dict(n=0)
    w = (T.R > 0).mean(); L = (T.R <= 0).astype(int).values; mx = cur = 0
    for v in L: cur = cur + 1 if v else 0; mx = max(mx, cur)
    eq = T.usd.cumsum(); dd = (eq - eq.cummax()).min()
    yrs = T.groupby(pd.to_datetime(T.td).dt.year).R.sum()
    return dict(n=len(T), win=round(w * 100), avgR=round(T.R.mean(), 3), streak=mx, maxDD=round(dd), usd=round(T.usd.sum()),
                yrs=f'{(yrs > 0).sum()}/{len(yrs)}', hit3R=round((T.hitR >= 2.99).mean() * 100))

if __name__ == '__main__':
    sym = sys.argv[1]
    df, ctx = build_context(sym)
    pickle.dump(ctx, open(f'ctx_{sym}.pkl', 'wb'))
    print(sym, 'days with context', len(ctx))
