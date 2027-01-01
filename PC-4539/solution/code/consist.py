"""Thermodynamic consistency of the tables of k(s) (solution.md 5.2, 6.3): between two neighbouring rows, Delta psi/Delta s must lie between the two values of k (convexity of psi).
usage: consist.py scalar|tensor [L ...]   (last line: number of intervals and those that miss the bracket by more than two standard errors)
       consist.py integral scalar|tensor [L ...] [complete]   (complete: tensorial model, earlier version with the complete guide in all rows)   global test of k: s*_N = int_0^1 dx r0/k(x), x = psi/r0+1 (formula (5.1)), with the k of the tables (monotone interpolation of r0/k), against the directly measured s*_N = s(x=0)-s(x=1)"""
import sys,numpy as np, make_tables as mt
def integral(w,Ls,complete=False):
    from scipy.interpolate import PchipInterpolator
    R=mt.load(*mt.SC) if w=='scalar' else mt.tb(complete); print('| T | '+' | '.join('L = %d: s*_N, integral, ratio'%L for L in Ls)+' |'); print('|'+'---|'*(1+len(Ls)))
    for T in mt.Ts(R):
        c=[]
        for L in Ls:
            xs=sorted({round(r['e']/(T or 1),6) for r in R if r['T']==T and r['L']==L}); g=[(x,mt.best(R,T,L,x)) for x in xs if x<1.0001]; g=[q for q in g if q[1]]
            if len(g)<7 or g[0][0]>0 or g[-1][0]<.9999: c.append(''); continue
            i=(T or 1)*float(PchipInterpolator([q[0] for q in g],[1/q[1]['kT'] for q in g]).integrate(0,1)); d=g[0][1]['l']-g[-1][1]['l']; c.append('%.4f, %.4f, %.3f'%(d,i,i/d))
        if any(c): print('| %s | '%mt.f(T)+' | '.join(c)+' |')
    print(); print('deviation of the integral from the measured difference of s, in % (error from s only), on parts of the branch: psi/r0 = -1 ... -0.95 | -1 ... -0.65 | -0.65 ... 0'); print('| T | '+' | '.join('L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(1+len(Ls)))
    for T in mt.Ts(R):
        c=[]
        for L in Ls:
            xs=sorted({round(r['e']/(T or 1),6) for r in R if r['T']==T and r['L']==L}); g=[(x,mt.best(R,T,L,x)) for x in xs if x<1.0001]; g=[q for q in g if q[1]]; d={q[0]:q[1]['l'] for q in g}; e={q[0]:q[1]['e'] for q in g}
            if len(g)<7 or g[0][0]>0 or g[-1][0]<.9999 or .35 not in d or .05 not in d: c.append(''); continue
            P=PchipInterpolator([q[0] for q in g],[1/q[1]['kT'] for q in g]); c.append(' / '.join('%+.1f(%.0f)'%(100*((T or 1)*float(P.integrate(u,v))/(d[u]-d[v])-1),max(1,1e3*np.hypot(e[u],e[v])/(d[u]-d[v]))) for u,v in ((0,.05),(0,.35),(.35,1.))))
        if any(c): print('| %s | '%mt.f(T)+' | '.join(c)+' |')
if sys.argv[1]=='integral': integral(sys.argv[2],[int(x) for x in sys.argv[3:] if x!='complete'] or ([8,12,16] if sys.argv[2]=='scalar' else [12]),'complete' in sys.argv); sys.exit()
pe=lambda x,e:'%.3g(%s)'%(x,('%.1g' if e<9.5 else '%.0f')%e); w=sys.argv[1]; Ls=[int(x) for x in sys.argv[2:]] or [8,12,16]; R=mt.load(*mt.SC) if w=='scalar' else mt.tb()
n=0; bad=[]
print('| T | L | interval of ψ/r₀ | Δψ/Δs (in r₀) | k at the two ends (in r₀) |'); print('|---|---|---|---|---|')
for T in mt.Ts(R):
    if T is not None and T<.15: continue
    for L in Ls:
        xs=sorted({round(r['e']/(T or 1),6) for r in R if r['T']==T and r['L']==L}); g=[(x,mt.best(R,T,L,x)) for x in xs]; g=[q for q in g if q[1]][:4]
        for (x0,a),(x1,b) in zip(g[:-1],g[1:]):
            n+=1; d_=(a['l']-b['l'],np.hypot(a['e'],b['e'])); f_=(x1-x0)/d_[0]; s_=f_*d_[1]/d_[0]; lo=min(a['kT'],b['kT'])/(T or 1); hi=max(a['kT'],b['kT'])/(T or 1); ke=max(a['kTe'],b['kTe'])/(T or 1); f1=f_
            if f1<lo-2*np.hypot(s_,ke) or f1>hi+2*np.hypot(s_,ke): bad.append('T=%s L=%d %.2f..%.2f: %s vs %.3g..%.3g'%(mt.f(T),L,x0-1,x1-1,pe(f1,s_),lo,hi))
            ds=a['l']-b['l']; e=np.hypot(a['e'],b['e']); fd=(x1-x0)/ds; print('| %s | %d | %.2f … %.2f | %s | %.3g … %.3g  (M=%d, α=%.2f; M=%d, α=%.2f) |'%(mt.f(T),L,x0-1,x1-1,pe(fd,fd*e/ds),a['kT']/(T or 1),b['kT']/(T or 1),a['M'],a['a'],b['M'],b['a']))
print('\n%d intervals; outside by more than 2 standard errors: %s'%(n,bad or 'none'))
