"""Tables of solution.md 5.3 (and 6.3) from finite_law_analysis.py.  usage: finite_law_tables.py main|depth|extrap|heur hist.json [tensor]"""
import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, make_tables as mt
def err(v,e,q): return '%.*f(%.0f)'%(q,v,max(1,10**q*e)) if np.isfinite(e) else '%.*f(?)'%(q,v)
def kind(r):
    """'two': minimum at least 3 deep at s_eq even if the mean over the runs is replaced there by the largest single run, for 20, 30 and 45 bins (lo), and also if the run with the largest weight on either side or both are left out (lo3); in >= 95 % of the bootstrap samples; no single run carries more than half of the weight of either side.
    'two*': the same, but a single run carries more than half of one side (shown in brackets).   'one': at no s of the scan two maxima of equal weight with a minimum deeper than 1.5 between them, in >= 85 % of the bootstrap samples"""
    if r['two']: return ('two' if max(r['fr'][0],r['act'][0])<=.5 else 'two*') if r['frac2']>=.95 and min(r['lo'],r['lo3'])>=3 else '?'
    return 'one' if r['frac2']<=.15 else '?'
def etot(r): return max(float(np.hypot(r['e_eq'],r['e_pop'])),.001 if r['L']<12 else .003)
def cell(r):
    if r is None: return ' '
    k=kind(r); c='%s; %.0f–%.0f'%(err(r['s_eq'],etot(r),4),r['lo'],r['hi']) if k[:3]=='two' else ''; return c if k=='two' else '['+c+']' if k=='two*' else 'one peak' if k=='one' else 'undecided'
def main(H,model):
    H=[r for r in H if r['model']==model]; S=mt.load(*(mt.TE if model=='tensor' else mt.SC)); Ls=sorted({r['L'] for r in H}); f=lambda v:'%g'%v
    print('| T | r₀t | '+' | '.join('L = %d: s_eq; depth'%L for L in Ls)+' | K_fr/N | K_act/N | T k_act/r₀ | U |'); print('|'+'---|'*(6+len(Ls)))
    for T in sorted({r['T'] for r in H}):
        for t in sorted({r['t'] for r in H if r['T']==T}):
            R={r['L']:r for r in H if r['T']==T and r['t']==t}; two=[L for L in R if kind(R[L])[:3]=='two' and L<=8]; b=R[max(two)] if two else None; o=R.get(8) or R[max(R)]
            print('| %s | %s | '%(f(T),f(t))+' | '.join(cell(R.get(L)) for L in Ls)+' | '+(' | '.join([err(b['kf']*t,b['e_kf']*t,1),err(b['ka']*t,b['e_ka']*t,1),err(b['ka']*T,b['e_ka']*T,3),'%.2f'%b['U']]) if b else ' | %.1f | %.3f | '%(o['km']*t,o['km']*T) if 'km' in o and not o['two'] else ' | | | ')+' |')
        B={L:mt.best(S,T,L,0) for L in Ls}; P={L:mt.point(S,T,L) for L in Ls} if model=='tensor' else B; k=[L for L in Ls if B[L] and L<=8]
        if model=='tensor' and T>=.5: P={L:dict(l=b['l'],kT=b['k']) if b else None for L,b in ((L,mt.simple_best(mt.simple_runs(),T,L)) for L in Ls)}        # final values of 6.3: simple guide
        print('| %s | ∞ (§%s) | '%(f(T),'6.3' if model=='tensor' else '5.1')+' | '.join('**%.4f**'%(P[L]['l']+np.log(T)) if P[L] else ' ' for L in Ls)+' |  |  | '+('**%.3f**'%P[max(k)]['kT'] if k else '')+' | 0.67 |')
def depth(H,model='scalar'):
    """depth of the minimum at equal r0 t for all temperatures: when does the second peak appear?"""
    H=[r for r in H if r['model']==model]; Ts=sorted({r['T'] for r in H})
    for L in sorted({r['L'] for r in H if r['L']<12}):
        ts=sorted({r['t'] for r in H if r['L']==L}); print('\nL = %d\n'%L); print('| r₀t | '+' | '.join('T = %g'%T for T in Ts)+' |'); print('|'+'---|'*(1+len(Ts)))
        for t in ts:
            c=[]
            for T in Ts:
                r=[q for q in H if q['L']==L and q['T']==T and q['t']==t]; c.append(' ' if not r else 'one peak' if kind(r[0])=='one' else 'undecided' if not r[0]['two'] else '%.0f–%.0f'%(max(0,min(r[0]['lo'],r[0]['lo3'])),r[0]['hi']))
            print('| %g | '%t+' | '.join(c)+' |')
def extrap(H,model='scalar'):
    """t -> infinity: s_eq = s_inf+[A+alpha_+ ln(r0 t)]/(kbar t), kbar = mean of k_act(s_eq) and k(s*-), alpha_+ at s*_N from alpha_plus.json; s_inf and A are fitted"""
    import freeze_exponent as fe; S=mt.load(*mt.SC); print('| T | L | r₀t used | α₊ | s_∞ (fit) | χ²/dof | s*_N (event chain) |'); print('|'+'---|'*7)
    for T in sorted({r['T'] for r in H}):
        for L in sorted({r['L'] for r in H}):
            R=sorted([r for r in H if r['model']==model and (r['T'],r['L'])==(T,L) and kind(r)[:3]=='two'],key=lambda r:r['t']); b=mt.best(S,T,L,0)
            if len(R)<2 or not b: continue
            g,l=fe.lnLambda(min(L,8)); q=1-g[np.argmin(abs(l-b['l']))] if l[0]>b['l'] else 1-g[0]; kb=np.array([.5*(r['ka']+b['kT']/T) for r in R]); t=np.array([r['t'] for r in R]); e=np.array([etot(r) for r in R]); y=np.array([r['s_eq'] for r in R])-q*np.log(t)/(kb*t); c,V=np.polyfit(1/(kb*t),y,1,w=1/e,cov='unscaled'); x2=(((y-np.polyval(c,1/(kb*t)))/e)**2).sum()
            print('| %g | %d | %s | %.2f | %.4f(%.0f) | %s | %.4f |'%(T,L,', '.join('%g'%v for v in t),q,c[1],max(1,1e4*V[1,1]**.5),'%.1f'%(x2/(len(R)-2)) if len(R)>2 else '–',b['l']+np.log(T)))
def heur(H,model='scalar'):
    """points with two peaks: measured depth, heuristic depth N alpha_+ (l-1-ln l), l = k_act (s_eq-s*_N) t/alpha_+ (solution.md 5.3), chi_max and N t dk^2/4"""
    import freeze_exponent as fe; S=mt.load(*mt.SC); print('| T | L | r₀t | depth a–b | heuristic depth | r₀χ_max | N r₀t Δk²/4 |'); print('|'+'---|'*7)
    for r in sorted(H,key=lambda r:(r['T'],r['L'],r['t'])):
        b=mt.best(S,r['T'],r['L'],0)
        if r['model']!=model or kind(r)[:3]!='two' or not b: continue
        g,l=fe.lnLambda(min(r['L'],8)); q=1-g[np.argmin(abs(l-b['l']))] if l[0]>b['l'] else 1-g[0]; N=r['L']**2; z=r['ka']*(r['s_eq']-b['l']-np.log(r['T']))*r['t']/q
        print('| %g | %d | %g | %.0f–%.0f | %.0f | %.3g | %.3g |'%(r['T'],r['L'],r['t'],r['lo'],r['hi'],N*q*(z-1-np.log(z)) if z>0 else 0,r['chi'],N*r['t']*(r['ka']-r['kf'])**2/4))
if __name__=='__main__':
    H=json.load(open(sys.argv[2])); m='tensor' if len(sys.argv)>3 else 'scalar'; {'main':main,'depth':depth,'extrap':extrap,'heur':heur}[sys.argv[1]](H,m)
