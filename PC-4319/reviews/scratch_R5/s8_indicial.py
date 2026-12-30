"""R5 script 8: indicial roots of the flat operator (leading part of L_S at infinity), and singular values at the lines Re lambda=-1/2, -1/10;
then the smallest singular value of the full L_S on a logarithmic grid with polynomial elements (weight -1/2)."""
import sympy as sp, numpy as np
from s7_kernel import system, r
lam=sp.symbols('lam')
def indicial(l,par):
    co,names=system(l,par); n=len(names); M=sp.zeros(n,n)
    for e in range(n):
        for q in range(n):
            pw=lam+(1 if names[q] in 'IP' else 0)
            c2,c1,c0=co[e][q]
            k=(1 if names[q] in 'IP' else 0)-(1 if names[e] in 'IP' else 0)
            lead=lambda c,p: sp.limit(sp.together(c*sp.Integer(1)*r**p),r,sp.oo)
            M[e,q]=pw*(pw-1)*lead(c2,k)+pw*lead(c1,k+1)+lead(c0,k+2)
    return M.applyfunc(sp.expand),names
for l in range(0,6 if False else 5):
    for par in ('even','odd'):
        if par=='odd' and l==0: continue
        M,names=indicial(l,par); det=sp.factor(M.det())
        roots=sp.roots(sp.Poly(sp.expand(det),lam))
        F=sp.lambdify(lam,M,'numpy'); out=[]
        for re in (-.5,-.1):
            out.append(min(np.linalg.svd(np.array(F(re+1j*x),complex),compute_uv=False)[-1] for x in np.linspace(-12,12,2401)))
        print('l=%d %s'%(l,par),'indicial roots',dict(roots),' min sing. value on Re=-1/2: %.3f, Re=-1/10: %.3f'%tuple(out),flush=True)
