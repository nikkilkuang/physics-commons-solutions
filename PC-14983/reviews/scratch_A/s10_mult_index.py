# Lemma 3: number of zeros (complex, with multiplicity) and total index for random alpha in the polynomial family; Lemma 2: bounded orbits
import numpy as np, sympy as sp
from numpy.polynomial import polynomial as Po
rng=np.random.default_rng(4)
c0=np.array([-1.,0.,1.]); l0=np.array([3.,1.,4.])
Ns=[(0,0,0),(0,1,0),(0,2,0),(1,0,0),(1,1,0),(1,2,0),(1,3,0),(1,4,0),(1,0,1),(1,1,1),(1,2,1),(1,0,2)]
deg=lambda k:k[1]+2*k[2]-(1 if k[0]==0 else 2); w=np.array([3-deg(k) for k in Ns])
x,y=sp.symbols('x y')
f=[y-sp.Rational(ci)*x**2 for ci in c0]
P0=sp.expand(sum(sp.Rational(l0[i])*f[(i+1)%3]*f[(i+2)%3] for i in range(3))); Q0=sp.expand(2*x*sum(sp.Rational(c0[i])*sp.Rational(l0[i])*f[(i+1)%3]*f[(i+2)%3] for i in range(3)))
hist={}
for trial in range(60):
    a=[sp.Rational(int(v*1000),1000) for v in rng.normal(size=12)*rng.choice([0.3,1,3])]
    F=[P0,Q0]
    for k,al in zip(Ns,a): F[k[0]]=F[k[0]]+al*x**k[1]*y**k[2]
    R=sp.Poly(sp.resultant(F[0],F[1],y),x)
    deg_=R.degree()
    rts=np.roots([float(v) for v in R.all_coeffs()])
    fP=sp.lambdify((x,y),F[0]);fQ=sp.lambdify((x,y),F[1])
    J=sp.lambdify((x,y),sp.diff(F[0],x)*sp.diff(F[1],y)-sp.diff(F[0],y)*sp.diff(F[1],x))
    ind=0;n=0
    py=[sp.lambdify(x,co) for co in sp.Poly(F[0],y).all_coeffs()]
    for r in rts:
        if abs(r.imag)<1e-7:
            r=r.real; ys=np.roots([float(q(r)) for q in py])
            best=min(ys,key=lambda v:abs(fQ(r,v)))
            if abs(np.imag(best))<1e-6: n+=1; ind+=int(np.sign(J(r,best.real)))
    key=(deg_,n,ind); hist[key]=hist.get(key,0)+1
print('(degree of the resultant = number of complex zeros, number of real zeros, sum of the indices): counts'); 
for k in sorted(hist): print('  ',k,hist[k])
