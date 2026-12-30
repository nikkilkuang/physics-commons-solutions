# indicial matrices of L_flat for mode l; inf over xi of smallest singular value of P(nu+i xi); indicial roots
import sympy as sp, numpy as np
from sds_linear import build, r, m
lam=sp.Symbol('lam')
from scipy.optimize import minimize_scalar
for l in range(0,7):
    LL=l*(l+1)
    co,un=build(l,f=sp.Integer(1)+0*r)
    n=len(un)
    P=sp.zeros(n,n)
    # evaluate at r=1, u=r^p
    for e in range(n):
        for i in range(n):
            p=lam+(1 if (n>=4 and i==2) else 0)
            c2,c1,c0=[float(np.asarray(g_(1.0,0.0))) for g_ in co[e][i]]
            P[e,i]=sp.nsimplify(c2)*p*(p-1)+sp.nsimplify(c1)*p+sp.nsimplify(c0)
    det=sp.factor(P.det())
    roots=sp.roots(sp.Poly(sp.expand(det),lam))
    F=sp.lambdify(lam,P,'numpy')
    def smin(xi,nu): return np.linalg.svd(np.array(F(nu+1j*xi),complex),compute_uv=False)[-1]
    out={}
    for nu in (-0.1,-0.5,-0.9):
        g=[smin(x,nu) for x in np.linspace(0,10,2001)]
        out[nu]=min(g)
    print('l=%d indicial roots (even part) %s ; inf_xi sigma_min: %s'%(l,sorted(roots.items()),{k:round(float(v),4) for k,v in out.items()}))
