"""Borghini-Mazzieri II (arXiv:1711.07024), Theorem 1.4(ii): for an inner region with virtual mass mu, |S| <= 4 pi r_-(mu)^2 for the
horizon S with the largest surface gravity.  For the solutions of Theorem 1.2 M minus MAX(N) is one inner region.
Leading order: kappa=1/(4m), max N = 1-D^2 Wmin, D^2=(sigma m)^(2/3), |S_a|=16 pi m^2 (1-2 D^2 w_a), where
W(y)=(1/sigma) sum_b 1/|y-p_b| + |y|^2/2 and w_a = (1/sigma) sum_{b!=a} 1/|p_a-p_b| + 1/2 (regular part of W at p_a).
Then |S_a| / (4 pi r_-(mu)^2) = 1 - 2 D^2 ( w_a + (3/2) sigma^(-2/3) - Wmin ) + ...   => bound holds iff the bracket is >= 0."""
import itertools, math, numpy as np, sympy as sp
from scipy.optimize import minimize
# (1) expansion of 4 pi r_-(mu)^2 with k_-(mu)=1/(4 m Nmax)
m,e,c=sp.symbols('m e c',positive=True)   # m=e^3 ; Nmax=1-c e^2
def series_r2():
    mu=sp.symbols('mu',positive=True); x=sp.symbols('x',positive=True) # mu=x^3
    r=2*x**3*(1+4*x**6)                    # small root of r-r^3-2 mu
    k=(1/(2*r))*(1-3*r**2)/sp.sqrt(1-3*x**2)   # surface gravity / max u, max u = sqrt(1-3 mu^(2/3))
    ks=sp.series(k*x**3,x,0,5).removeO()       # = 1/4 (1+ 3/2 x^2 + ...)
    return sp.expand(ks)
ks=series_r2(); print('mu k_-(mu) =',ks)
# solve mu = m Nmax (1+3/2 mu^(2/3)+..): mu/m = 1+(3/2 - c) e^2 + O(e^4)
print('4 pi r_-^2/(16 pi m^2) = 1 + (3-2c) e^2 + ... with e=m^(1/3), Nmax=1-c e^2')
# (2) the bracket
phi=(1+5**.5)/2
def sets():
    for n in range(3,9): yield f'{n}-gon',np.array([[math.cos(2*math.pi*j/n),math.sin(2*math.pi*j/n),0] for j in range(n)])
    s=lambda L:np.array(L,float)/np.linalg.norm(np.array(L,float)[0])
    yield 'tetrahedron',s([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    yield 'octahedron',s([v for i in range(3) for v in (np.eye(3)[i],-np.eye(3)[i])])
    yield 'cube',s(list(itertools.product((1,-1),repeat=3)))
    yield 'icosahedron',s([p for a in (1,-1) for b in (1,-1) for p in ((0,a,b*phi),(a,b*phi,0),(b*phi,0,a))])
    yield 'dodecahedron',s(list(itertools.product((1,-1),repeat=3))+[p for a in (1,-1) for b in (1,-1) for p in ((0,a/phi,b*phi),(a/phi,b*phi,0),(b*phi,0,a/phi))])
    yield 'control: 2 holes',np.array([[1,0,0],[-1,0,0.]])
def data(P):
    d=np.linalg.norm(P[0]-P[1:],axis=1); S=(1/d).sum(); sigma=0.5*S   # normalisation checked below: R^3=sigma m
    W=lambda y:(1/np.linalg.norm(y-P,axis=1)).sum()/sigma+y@y/2
    rng=np.random.default_rng(1); best=min((minimize(W,rng.normal(size=3)*0.8,method='BFGS',options={'gtol':1e-11}) for _ in range(120)),key=lambda r:r.fun)
    wa=S/sigma+0.5
    g=np.zeros(3)
    for b in range(1,len(P)): g+= -(P[0]-P[b])/np.linalg.norm(P[0]-P[b])**3/sigma
    return sigma,best.fun,best.x,wa,np.linalg.norm(g+P[0])
if __name__=='__main__':
    print('%-18s %9s %9s %9s %12s %10s'%('set','sigma','W_min','w_a','bracket','force'))
    for name,P in sets():
        sg,wm,x,wa,f=data(P); print('%-18s %9.5f %9.5f %9.5f %12.5f %10.1e'%(name,sg,wm,wa,wa+1.5*sg**(-2/3)-wm,f))
    # single hole: equality
    sg=1.0; print('one hole at the origin (Schwarzschild-de Sitter): w_a=0, Wmin=(3/2)sigma^(-2/3), bracket 0')
