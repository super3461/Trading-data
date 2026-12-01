"""Compare the NQ breakout-pullback candidate with the noise-area model, and run the prop-eval sim.
Candidate: or30 range, 1m MSS pullback, entries to 11:00 ET, stop 0.15 x ADR10, hold to 13:25 ET, $150 risk/trade.
Noise area: ict_survivors.noise logic (k=1.0, 30-min checks, flat 16:00), skip day after big range, 1 MNQ.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
import numpy as np, pandas as pd
import sweep10 as S
from bp10 import bp_trade
from brk10 import day_feats
from load_data import load


def noise_dir(sym='NQ', k=1.0):
    """ict_survivors.noise, plus the direction of the first position each day."""
    cost = 1.0
    d = load(sym); r = d[(d.m >= 570) & (d.m < 960)].copy(); r['k'] = r.m - 570; r['date'] = r.dt.dt.date
    piv = lambda v: r.pivot_table(index='date', columns='k', values=v).reindex(columns=range(390))
    C = piv('c').ffill(axis=1); O, H, L = piv('o'), piv('h'), piv('l')
    ok = C.notna().sum(axis=1) >= 350; C, O, H, L = C[ok], O[ok], H[ok], L[ok]
    op = O[0].fillna(C[0]).values; cl = C.values; pc = np.r_[np.nan, cl[:-1, -1]]
    sig = pd.DataFrame(np.abs(cl / op[:, None] - 1)).rolling(14).mean().shift(1).values
    tp = ((H + L + C) / 3).values; vw = np.nancumsum(np.nan_to_num(tp), axis=1) / np.cumsum(~np.isnan(tp), axis=1)
    out = []; days = C.index.values; end = 389
    for i in range(len(days)):
        if np.isnan(sig[i]).any() or np.isnan(pc[i]):
            continue
        ub = max(op[i], pc[i]) * (1 + k * sig[i]); lb = min(op[i], pc[i]) * (1 - k * sig[i]); pnl = 0; pos = 0; e = None; n = 0; first = 0
        for t in list(range(29, end, 30)) + [end]:
            p = cl[i, t]
            if t == end:
                if pos: pnl += (p - e) * pos - cost; n += 1
                break
            if pos == 1 and p < max(ub[t], vw[i, t]): pnl += p - e - cost; pos = 0; n += 1
            elif pos == -1 and p > min(lb[t], vw[i, t]): pnl += e - p - cost; pos = 0; n += 1
            if pos == 0:
                if p > ub[t]: pos = 1; e = p
                elif p < lb[t]: pos = -1; e = p
                if pos and not first: first = pos
        if n:
            out.append(dict(td=pd.Timestamp(days[i]), pts=pnl, d=first))
    return pd.DataFrame(out).set_index('td')


def eval_sim(s, target, dd, maxdays=250, start_from=None):
    v = s.values; idx = s.index; res = []
    for i in range(len(v)):
        if start_from is not None and idx[i] < start_from:
            continue
        bal = hw = 0; out = 'open'; n = 0
        for j in range(i, min(i + maxdays, len(v))):
            bal += v[j]; hw = max(hw, bal); n += 1
            if bal >= target: out = 'pass'; break
            if bal <= hw - dd: out = 'fail'; break
        if out == 'open' and i + maxdays > len(v):
            continue
        res.append((out, n))
    r = pd.DataFrame(res, columns=['out', 'n'])
    return (r.out == 'pass').mean(), (r.out == 'fail').mean(), r[r.out == 'pass'].n.median()


def stats(s, yrs):
    act = s[s != 0]; eq = s.cumsum(); y = s.groupby(s.index.year).sum()
    return dict(usd_yr=round(s.sum() / yrs), days_yr=round(len(act) / yrs), win_days=round((act > 0).mean() * 100),
                worst_day=round(act.min()), maxDD=round((eq - eq.cummax()).min()), green=f'{(y > 0).sum()}/{len(y)}')


if __name__ == '__main__':
    D = S.days_of('NQ'); F = day_feats('NQ'); T = []
    for day in D:
        t = S.find_trade(day, 'or30', 1, 'mss', 660); ts = pd.Timestamp(day[0])
        if not t or ts not in F.index or np.isnan(F.adr10[ts]):
            continue
        r = bp_trade(day, t, 'adr', 'hold', F.adr10[ts], 1.0)
        if r: T.append(r)
    B = pd.DataFrame(T); B['td'] = pd.to_datetime(B.td); B = B.set_index('td')
    B.to_csv(os.path.join(HERE, '..', 'strategy-tests', 'bp10_candidate_trades.csv'))
    N = noise_dir('NQ'); big = F.big.reindex(N.index).fillna(False).astype(bool); Nf = N[~big]
    days = pd.DatetimeIndex(sorted(set(F.index[F.index >= B.index.min()]))); yrs = (days[-1] - days[0]).days / 365.25
    b = (B.r * 150).reindex(days).fillna(0); n = (Nf.pts * 2).reindex(days).fillna(0)
    both = (b != 0) & (n != 0)
    agree = (B.d.reindex(days)[both] == Nf.d.reindex(days)[both]).mean()
    print(f'Breakout-pullback days/yr {round((b != 0).sum() / yrs)}, noise days/yr {round((n != 0).sum() / yrs)}, both {round(both.sum() / yrs)}/yr')
    print(f'Same direction on shared days: {agree:.0%}.  Daily P&L correlation on shared days: {np.corrcoef(b[both], n[both])[0, 1]:.2f}; all days: {np.corrcoef(b, n)[0, 1]:.2f}')
    print(f'Breakout P&L on days noise does NOT trade: ${b[(b != 0) & (n == 0)].sum() / yrs:.0f}/yr ; on shared days: ${b[both].sum() / yrs:.0f}/yr')
    # does the breakout still make money on shared days where noise LOSES?
    print(f'Shared days where noise loses: breakout avg ${b[both & (n < 0)].mean():.0f}; where noise wins: ${b[both & (n > 0)].mean():.0f}')
    rows = []
    for name, s in {'Breakout-pullback ($150)': b, 'Noise filtered 1 MNQ': n, 'COMBO both': b + n,
                    'COMBO, breakout $100': (B.r * 100).reindex(days).fillna(0) + n}.items():
        row = dict(name=name, **stats(s, yrs))
        for acct, (tg, dd) in {'25K': (1500, 1000), '50K': (3000, 2000)}.items():
            p, f, md = eval_sim(s, tg, dd); p2, f2, _ = eval_sim(s, tg, dd, start_from=pd.Timestamp('2023-01-01'))
            row.update({f'{acct}_pass': round(p * 100), f'{acct}_fail': round(f * 100), f'{acct}_days': md, f'{acct}_pass23+': round(p2 * 100)})
        rows.append(row)
    R = pd.DataFrame(rows); pd.set_option('display.width', 250); print(R.to_string(index=False))
    R.to_csv(os.path.join(HERE, '..', 'strategy-tests', 'bp10_vs_noise.csv'), index=False)
    by = B.groupby(B.index.year).r.agg(['size', 'mean', 'sum']).round(2); print(by)
