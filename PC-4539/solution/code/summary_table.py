"""Transition line in numbers (solution.md, section 0): s*(T) for N -> infinity and the jump k(s*-), for both models.
T <= 0.05: s* = r0/k(0) with k(0) measured at L = 64 (k0_lowT.json); this is the exact lower bound (F2), and k changes by less than about 10 % up to s* there (5.1).
T = 0.1 (scalar): integral (5.1), L = 16.   T >= 0.15 (tensorial model: T >= 0.1): event chain at e = 0, extrapolated in 1/N where three sizes exist (extrapolate.py), otherwise the largest size (marked L = ..).  Tensorial model, T >= 0.5: make_tables.revised (6.3).   usage: summary_table.py"""
import numpy as np, make_tables as mt, extrapolate as ex
SUP=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def num(x): m,q=('%.1e'%x).split('e'); return '%s·10%s'%(m,str(int(q)).translate(SUP))
def column(model):
    R=mt.load(*(mt.SC if model=='scalar' else mt.TE)); ex.R=R; E={r['T']:r for r in ex.rows()}; K0={r['T']:r['k32'] for r in mt.load('k0_table.json') if r['model']==model}; LS=(6,8,12,16,20,24,32,48,64); out={}
    for r in mt.load('k0_lowT.json'):
        if r['model']==model and r['L']==64 and r['T'] in (.015,.02,.03,.05): out[r['T']]=(num(10**r['log10_s_low']),'≈ 1',' ')
    if model=='scalar':
        for r in mt.lowT_rows():
            if r['T']==.1 and r['L']==16: out[.1]=(num(r['s']),'%.2f'%(r['ks']/r['k0']),'%.3g'%(r['ks']*.1))
    for T in mt.Ts(R):
        if T is not None and T<(.15 if model=='scalar' else .1): continue
        b=[(L,mt.best(R,T,L,0) if model=='scalar' else mt.point(R,T,L)) for L in LS]; b=[q for q in b if q[1]]
        if not b: continue
        k=np.mean([q['kT'] for _,q in b[-2:]]); t=np.log(T) if T else 0
        if T in E: r=E[T]; q=max(1,round(1e4*r['e'])); s=('%.4f(%.0f)'%(t+r['l'],q)) if T else 'log T+%.3f(%.0f)'%(r['l'],max(1,round(1e3*r['e'])))
        else: L,g=b[-1]; s='%.4f(%.0f) (L = %d)'%(t+g['l'],max(1,round(1e4*g['e'])),L)
        if model=='tensor' and (T is None or T>=.5):                                # values for the simple guide (6.3, make_tables.revised)
            v=mt.revised(mt.simple_runs(),T)
            if v: k=v['k']; s=('%.4f(%.0f)'%(t+v['l'],max(1,round(1e4*v['e'])))) if T else 'log T+%.3f(%.0f)'%(v['l'],max(1,round(1e3*v['e'])))
        out[T]=(s,('%.2f' if k/T/K0[T]>.095 else '%.3f')%(k/T/K0[T]) if T in K0 else '→ 0' if T is None else ' ','%.3g'%k if k>=1 else '%.2f'%k)
    return out
if __name__=='__main__':
    a,b=column('scalar'),column('tensor'); print('| T | scalar: s*(T) | k(s*⁻)/k(0) | T·k(s*⁻)/r₀ | tensorial: s*(T) | k(s*⁻)/k(0) | T·k(s*⁻)/r₀ |'); print('|'+'---|'*7)
    for T in sorted({x for x in list(a)+list(b) if x})+[None]: print('| %s | %s |'%(mt.f(T) if T else '→ ∞',' | '.join((a.get(T) or (' ',' ',' '))+(b.get(T) or (' ',' ',' ')))))
