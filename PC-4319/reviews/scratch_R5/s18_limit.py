"""R5 script 18: m->0 limit of the one-hole lower bounds in the long intermediate region: min over xi of sigma_min of the flat operator on r^{nu+i xi}, in the norm of s13."""
import numpy as np, sympy as sp, pickle
from s13_onehole import run
sy=sp.symbols('n0 n1 n2 w0 w1 w2'); lam=sp.symbols('lam')
def flat(l,par):
    co,names=pickle.load(open('oh_%d_%s.pkl'%(l,par),'rb'))
    # flat space: N=1, W=rho=e^t ; w^2*T with w=rho ; k comps ~ rho^lam => d/dt -> lam
    sub={sy[0]:1,sy[1]:0,sy[2]:0,sy[3]:1,sy[4]:1,sy[5]:1}   # evaluate at rho=1
    M=sp.Matrix(len(names),len(names),lambda e,q: sp.expand(co[e][q][0].subs(sub)*lam**2+co[e][q][1].subs(sub)*lam+co[e][q][2].subs(sub)-(3 if e==q else 0)))   # remove the term 3k, which scales away
    return M,names
for l,par in ((0,'even'),(1,'even'),(1,'odd'),(2,'even'),(2,'odd'),(3,'even'),(3,'odd')):
    M,names=flat(l,par); L=l*(l+1)
    cw=dict(a=1,b=1,j=2**.5,i=(2*L)**.5,g=(L*(L-2)/2.)**.5 if L>2 else 1,p=(2*L)**.5,q=(2.*L*(L-2))**.5 if L>2 else 1); D=np.diag([cw[n] for n in names]); Di=np.linalg.inv(D)
    F=sp.lambdify(lam,M,'numpy'); out=[]
    for nu in (-.5,-.1):
        v=[np.linalg.svd(D @ np.array(F(nu+1j*x),complex)@Di,compute_uv=False)[-1] for x in np.linspace(0,10,4001)]; out.append((min(v),np.linspace(0,10,4001)[int(np.argmin(v))]))
    print('l=%d %s det roots %s ; limit nu=-1/2: %.4f (xi=%.2f), nu=-1/10: %.4f (xi=%.2f)'%(l,par,{sp.nsimplify(k):v for k,v in sp.roots(sp.Poly(M.det(),lam)).items()},*out[0],*out[1]),flush=True)
