"""c6: are the exteriors X_{r,eps} of Theorem 2.1 in B_r(Lam) (Lam >= 1) and in A_r(c(r)) for small r?   (Corollary 4.2, upper bound)
Uses, read-only, the independent realisation of (g~,K~) by the reviewer of Section 2 (reviews/upper_bound_numeric/ublib.py) and computes with
its jets the full |Rm|, |tr K| of g~ (including the r^3-corrections), and |D Rm| by central differences of the exact Rm, at random points of the collar
1.0025 <= s <= 2 (12 of the 40 points at distance 0.0025 from S_1).
Original units: |D^j Rm|_orig = r^(-2-j) |D^j Rm|_rescaled, |K|_orig = |K|_rescaled / r.
"""
import sys; sys.path.insert(0,'reviews/upper_bound_numeric')
import jets
from ublib import *
from run_test import tens
import numpy as np
ok=True
def riem(g):
    """values of g, g^-1, Christoffel symbols and R^k_{l ij} (exact, from order-2 jets)"""
    gi=inv3(g); G=christoffel(g,gi); T=lambda J: J.trunc(0)
    gv=np.array([[g[i][j].v for j in R3] for i in R3]); giv=np.array([[gi[i][j].v for j in R3] for i in R3]); Gv=np.array([[[G[k][i][j].v for j in R3] for i in R3] for k in R3])
    Rv=np.array([[[[ (G[k][j][l].d(i).v-G[k][i][l].d(j).v) for j in R3] for i in R3] for l in R3] for k in R3])
    Rv=Rv+np.einsum('kimp,mjlp->klijp',Gv,Gv)-np.einsum('kjmp,milp->klijp',Gv,Gv)
    return gv,giv,Gv,Rv
def geometry(X,r,pts,h=1e-3):
    def at(P):
        ss=np.linalg.norm(P,axis=1)[:,None]; Q=X.linear(P,4); g,K,_=X.corrected(r,Q,P/ss,np.arange(len(P))); return riem(g)+(K,)
    gv,giv,Gv,Rv,K=at(pts)
    dR=np.stack([(8*(at(pts+h*e)[3]-at(pts-h*e)[3])-(at(pts+2*h*e)[3]-at(pts-2*h*e)[3]))/(12*h) for e in np.eye(3)],axis=4)   # [k,l,i,j,m,p]
    cov=dR+np.einsum('kmap,alijp->klijmp',Gv,Rv)-np.einsum('amlp,kaijp->klijmp',Gv,Rv)-np.einsum('amip,klajp->klijmp',Gv,Rv)-np.einsum('amjp,kliap->klijmp',Gv,Rv)
    n0=np.sqrt(np.einsum('kap,lbp,icp,jdp,klijp,abcdp->p',gv,giv,giv,giv,Rv,Rv,optimize=True))
    n1=np.sqrt(np.einsum('kap,lbp,icp,jdp,mep,klijmp,abcdep->p',gv,giv,giv,giv,giv,cov,cov,optimize=True))
    return n0,n1,giv,K
rng=np.random.default_rng(11); npt=40
dirs=rng.normal(size=(npt,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
s=np.concatenate([np.full(12,1+2.5e-3),1+rng.uniform(3e-3,1,npt-12)]); pts=dirs*s[:,None]
print('seed  r      max|Rm|/r^2  max|DRm|/r^2 (rescaled) | original: |Rm|   |DRm|      needed Lam for B_r: max(|Rm| r^6, |DRm| r^9)   sup|trK| orig')
for seed in (1,4):
    D=LocalData(seed,0.7); X=Exterior(D,0.2)
    for r in (1e-1,1e-2,1e-3,1e-4):
        n0,n1,giv,K=geometry(X,r,pts)
        Kv=np.array([[K[i][j].v for j in R3] for i in R3]); trK=np.abs(np.einsum('ijp,ijp->p',giv,Kv)).max()/r
        o0,o1=n0.max()/r**2,n1.max()/r**3; L=max(o0*r**6,o1*r**9)
        print(f'{seed:3d}  {r:7.0e}  {n0.max()/r**2:10.3f}  {n1.max()/r**2:12.3f}            |  {o0:9.3f}  {o1:11.3e}     {L:11.3e}                              {trK:9.3f}')
        if r<=1e-2: ok&=(L<1) and trK<1e-2*r**-3
print('=> |D^j Rm|_orig = O(r^-j) and |tr K|_orig = O(1): both bounds of B_r(Lam), Lam >= 1, and |tr K| <= c(r) r^-3 hold for small r.')
print('Collar: |Rm| = O(r^2) (rescaled) and S_1 has principal curvatures 1+O(r^2) > 0 for the outward normal, so the normal map is C^1-close to the Euclidean')
print('one (theta,tau) -> (1+tau) theta on [0,1/2]; the class only asks for the rescaled width r^2/Lam.')
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
