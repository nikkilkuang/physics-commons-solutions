# Where is the lapse maximal?  On the scale D the lapse of the glued solution is
# N = 1 - D^2 W(y) + o(D^2),  W(y) = (1/sigma) sum_b 1/|y-p_b| + |y|^2/2   (x = D y, D^3 = sigma m, s -> 1).
# This script finds the global minimum of W and the Hessian there (rank 3 = isolated point).
import numpy as np, itertools
from scipy.optimize import minimize
phi=(1+5**.5)/2
def norm(P): P=np.array(P,float); return P/np.linalg.norm(P[0])
def ngon(n): return norm([(np.cos(2*np.pi*k/n),np.sin(2*np.pi*k/n),0) for k in range(n)])
tet=norm([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
octa=norm([v for i in range(3) for v in (np.eye(3)[i],-np.eye(3)[i])])
cube=norm(list(itertools.product((1,-1),repeat=3)))
def cyc(v): return [v,(v[1],v[2],v[0]),(v[2],v[0],v[1])]
ico=norm([w for s in itertools.product((1,-1),repeat=2) for w in cyc((0,s[0]*1,s[1]*phi))])
dod=norm(list(itertools.product((1,-1),repeat=3))+[w for s in itertools.product((1,-1),repeat=2) for w in cyc((0,s[0]/phi,s[1]*phi))])
cases={'2 points':np.array([(0,0,1.),(0,0,-1.)]),**{f'{n}-gon':ngon(n) for n in range(3,9)},
       'tetrahedron':tet,'octahedron':octa,'cube':cube,'icosahedron':ico,'dodecahedron':dod}
rng=np.random.default_rng(1)
for name,P in cases.items():
    sig=sum(1/(2*np.linalg.norm(P[0]-q)) for q in P[1:])
    def W(y): r=np.linalg.norm(y-P,axis=1); return (1/r).sum()/sig+y@y/2
    def g(y): d=y-P; r=np.linalg.norm(d,axis=1); return -(d/r[:,None]**3).sum(0)/sig+y
    def H(y):
        d=y-P; r=np.linalg.norm(d,axis=1)
        return sum((3*np.outer(a,a)/q**5-np.eye(3)/q**3) for a,q in zip(d,r))/sig+np.eye(3)
    best=[]
    for _ in range(400):
        y0=rng.normal(size=3); y0*=rng.uniform(0,2.2)/np.linalg.norm(y0)
        if min(np.linalg.norm(y0-P,axis=1))<.05: continue
        r=minimize(W,y0,jac=g,method='BFGS',options={'gtol':1e-11})
        best.append((r.fun,r.x))
    m=min(b[0] for b in best)
    pts=[b[1] for b in best if b[0]<m+1e-9]
    dist=[]
    for p in pts:
        if all(np.linalg.norm(p-q)>1e-4 for q in dist): dist.append(p)
    ev=np.linalg.eigvalsh(H(dist[0]))
    print(f"{name:13s} n={len(P):2d} sigma={sig:.5f} min W={m:.6f} number of minimum points found={len(dist):3d} |y|={np.linalg.norm(dist[0]):.5f} y={np.round(dist[0],4)} Hessian eigenvalues={np.round(ev,4)} trace={ev.sum():.6f}")
