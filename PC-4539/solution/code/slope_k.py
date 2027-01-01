"""k(s*-) from the measured s(psi) alone, without the Hellmann-Feynman estimator (4.3): fit ln rho~(x) = c0 - c1 x + c2 x^2 at x = psi/r0+1 = 0, .01, .02, .05 (three or four of them; largest population common to the rows); T k(s*-)/r0 = T/c1.
usage: slope_k.py scalar|tensor"""
import sys,numpy as np, make_tables as mt
w=sys.argv[1] if len(sys.argv)>1 else 'scalar'; R=mt.load(*(mt.SC+('guided_E_slope.json',) if w=='scalar' else mt.TB)); X=(0.,.01,.02,.05)
print('| T | L | M | T k(s*⁻)/r₀ from the slope of s(ψ) | from (4.3) |'); print('|---|---|---|---|---|')
for T in (.2,.3,.5,1.,2.,None):
    for L in (8,12,16,32):
        xs=[x for x in X if mt.groups(R,T,L,x)]; g=[mt.groups(R,T,L,x) for x in xs]
        if len(xs)<3 or xs[0]!=0: continue
        Ms=set.intersection(*[{a['M'] for a in q} for q in g])
        if not Ms: continue
        M=max(Ms); b=[[a for a in q if a['M']==M][0] for q in g]; y=np.array([a['l'] for a in b]); e=np.maximum([a['e'] for a in b],1.5e-4); x=np.array(xs); A=np.c_[np.ones(len(x)),-x,x*x]/e[:,None]; C=np.linalg.inv(A.T@A); c=C@A.T@(y/e); k=(T or 1)/c[1]
        print('| %s | %d | %d | %.3f(%.0f) | %.3f |'%(mt.f(T),L,M,k,1e3*k*np.sqrt(C[1,1])/c[1],b[0]['kT']))
