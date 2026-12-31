"""Lemma 8 search: what happens to separatrices that start on the side turned AWAY from the next vertex?
For random quadratic fields with three saddles at A_1,A_2,A_3: fraction whose separatrix reaches the ray from N through the midpoint of its side."""
import numpy as np, multiprocessing as mp
from test_lemma8b import *
def one(seed):
    rng=np.random.default_rng(1000+seed); K=rng.normal(size=(1500,6)); K/=np.linalg.norm(K,axis=1)[:,None]
    ok=np.ones(len(K),bool)
    for a in A: ok&=np.linalg.det(Jac(K,a))<-1e-3
    K=K[ok]; n=len(K); out=[]
    base=residual(K,np.ones((n,6),int)); out.append((~np.isnan(base)).mean(0))
    away=np.zeros((6,3))
    for c in range(6):
        br=np.ones((n,6),int); br[:,c]=-1; r=residual(K,br); away[c]=(~np.isnan(r)).mean(0)
    # columns: side i uses separatrices 2i (outgoing of A_i) and 2i+1 (incoming of A_{i+1}); report the side concerned
    return n,out[0],np.array([away[c,c//2] for c in range(6)])
if __name__=='__main__':
    with mp.get_context('fork').Pool(12) as P: R=P.map(one,range(12))
    N=sum(r[0] for r in R); print('fields with three saddles:',N)
    print('fraction with both separatrices of a side reaching the ray, branches towards the next vertex:',sum(r[0]*r[1] for r in R)/N)
    print('same, one separatrix started on the opposite branch (6 cases):',sum(r[0]*r[2] for r in R)/N)
