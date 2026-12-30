# Surjectivity of L on regular tensors between two horizons with different surface gravities (SdS, m=0.02), mode by mode: least squares residual for random regular rhs.
import numpy as np
from numpy.polynomial import chebyshev as Ch
from sds_linear import build
rng=np.random.default_rng(7)
def setup(co,mv,N):
    rt=np.roots([-1,0,1,-2*mv]); rt=np.sort(rt[rt>0].real); a_,b_=np.log(rt[0]),np.log(rt[1])
    ne=4*N; y=np.cos(np.pi*(np.arange(ne)+.5)/ne); t=a_+(y+1)/2*(b_-a_); R=np.exp(t); n=N+1; dy=2/(b_-a_)
    T=[Ch.chebvander(y,N)]+[np.stack([Ch.chebval(y,np.atleast_1d(Ch.chebder(np.eye(n)[j],o))) for j in range(n)],1) for o in (1,2)]
    nu_=len(co[0]); big=[]
    f=(R-rt[0])*(rt[1]-R)*(R+rt[0]+rt[1])/R  # exact factorisation of 1-2m/r-r^2
    for e in range(len(co)):
        blk=[]
        for i in range(nu_):
            c2,c1,c0=[np.broadcast_to(np.asarray(g_(R,mv),float),R.shape) for g_ in co[e][i]]
            # d/dr=(1/r)d/dt
            blk.append(c0[:,None]*T[0]+((c1/R-c2/R**2)*dy)[:,None]*T[1]+(c2/R**2*dy**2)[:,None]*T[2])
        big.append(np.concatenate(blk,1)*(f*R**2)[:,None])   # rows multiplied by f (kills 1/f) 
    return np.concatenate(big,0),y,R,f,nu_,n
for l in (0,1,2,3,4):
    co,un=build(l)
    out=[]
    for N in (20,30,40):
        M,y,R,f,nu_,n=setup(co,0.02,N)
        rng=np.random.default_rng(l)
        P=[np.polynomial.polynomial.polyval(y,rng.normal(size=4)) for _ in range(6)]
        good=[P[0],P[0]+f*P[1]]+P[2:]            # E_tautau = E_rr at both horizons : regular tensor
        bad=[P[0],P[1]]+P[2:]                     # not regular
        res=[]
        for F in (good,bad):
            rhs=np.concatenate([F[e]*f*R**2 for e in range(len(co))])
            cs=np.sqrt((M**2).sum(0)); s,_,rk,sv=np.linalg.lstsq(M/cs,rhs,rcond=1e-15)
            res.append(np.linalg.norm(M/cs@s-rhs)/np.linalg.norm(rhs))
        out.append('N=%d: regular rhs %.1e / irregular rhs %.1e'%(N,*res))
    print('l=%d '%l,' | '.join(out))
