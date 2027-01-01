"""Sign check for Section 4.5, Remark 4 (a heuristic remark; no proof depends on it).
Region E = X n J^+(K_in) in a slice X of flat space, K_in = ball of radius R in {t=0} (convex, so expansions of dK_in are positive;
the check is about the identity theta_l = H + P with l = n + nu, nu the normal of dE in X pointing OUT of E, for l tangent to dJ^+).
Slice X: t = F(x,y,z); convention K = <D_n .,.> with sign such that theta_{n+nu} = H + tr_S K, i.e. K(X,Y) = g4(D_X n, Y), n future unit normal.
dJ^+(ball): t = rho - R (rho = |x|), generators l ~ (1, x/rho), expansion per affine parameter of l0=(1,x/rho): 2/rho  (>0).
We compute H and P of S = X n {t = rho - R} numerically and compare H + P with (2/rho)*c, where n + nu = c*l0.
"""
import numpy as np
def F(p):  # an arbitrary spacelike graph
    x,y,z=p; return 0.35*np.sin(0.7*x+0.2*y)+0.25*np.cos(0.5*z-0.3*x)+0.1*y
def grad(f,p,h=1e-4):
    e=np.eye(3); return np.array([(f(p+h*e[i])-f(p-h*e[i]))/(2*h) for i in range(3)])
R=1.0
def data(p):
    dF=grad(F,p); W=np.sqrt(1-dF@dF); n=np.concatenate([[1.0],dF])/W           # future unit normal (t,x)
    phi=lambda q: np.linalg.norm(q)-R-F(q)                                          # E = {phi <= 0}: t=F >= rho-R  (in J^+)
    dphi=grad(phi,p); g=np.eye(3)-np.outer(dF,dF); gi=np.linalg.inv(g)
    nu=gi@dphi; nu/=np.sqrt(nu@g@nu)                                               # points out of E
    return dF,W,n,nu,g,gi
eta=np.diag([-1.,1,1,1])
def vec4(nu,dF): return np.concatenate([[nu@dF],nu])
rng=np.random.default_rng(1); ok=True
for _ in range(5):
    d=rng.normal(size=3); d/=np.linalg.norm(d)
    lo,hi=0.2,4.0
    f=lambda s: s-R-F(s*d)
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>0: hi=mid
        else: lo=mid
    p=lo*d; dF,W,n,nu,g,gi=data(p)
    # tangent basis of S in coordinates of X
    phi_n=g@nu
    u,s,vt=np.linalg.svd(phi_n.reshape(1,3)); T=vt[1:].T
    gam=T.T@g@T; gami=np.linalg.inv(gam)
    h=1e-4
    # derivative of the 4-vectors nu4 and n along T_a
    H=P=0.0
    D_nu=np.zeros((2,4)); D_n=np.zeros((2,4))
    for a in range(2):
        for sgn in (1,-1):
            q=p+sgn*h*T[:,a]; dFq,Wq,nq,nuq,gq,giq=data(q)      # nu is extended by the level sets of phi; tangential derivative at S only differs by O(h)
            D_nu[a]+=sgn*vec4(nuq,dFq)/(2*h); D_n[a]+=sgn*nq/(2*h)
    T4=np.array([vec4(T[:,b],dF) for b in range(2)])
    H=sum(gami[a,b]*(D_nu[a]@eta@T4[b]) for a in range(2) for b in range(2))
    P=sum(gami[a,b]*(D_n[a]@eta@T4[b]) for a in range(2) for b in range(2))
    l=n+vec4(nu,dF); l0=np.concatenate([[1.0],p/np.linalg.norm(p)])
    c=l[0]/l0[0]
    ok=ok and np.abs(l-c*l0).max()<1e-6 and abs(H+P-c*2/np.linalg.norm(p))<1e-5 and c>0
    print("parallel:",np.abs(l-c*l0).max()<1e-6,"  H+P=%.6f  c*2/rho=%.6f  c>0:%s"%(H+P,c*2/np.linalg.norm(p),c>0))
print("ALL PASS" if ok else "FAILED")
assert ok
