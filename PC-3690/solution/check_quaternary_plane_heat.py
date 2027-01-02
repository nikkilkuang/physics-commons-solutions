"""Check the section-plane identity by Gauss pairs, and its marked-ambient reindexing."""
from itertools import combinations
from math import gcd
import json
import numpy as np
from flint import arb_mat
from numba import njit
from scipy.special import eval_genlaguerre
from sympy import Matrix, divisor_sigma, mobius

from box_charges import enumerate_box
from ewald import PAIRS, compound, examples, generic, lattice_vectors
from quaternary_plane_heat import constant, features
from quotient_heat import OUT


def vect(g,r):
    v=lattice_vectors(np.linalg.cholesky(g).T,np.sqrt(r))
    t=np.einsum('ij,ij->i',v@g,v)
    i=t.argsort()
    return v[i],t[i]


@njit(cache=True)
def gauss_areas(v,t,prod,limit):
    out=[];wt=[]
    for j,a in enumerate(t):
        if a>2*limit/np.sqrt(3.)*(1+2.e-11):break
        upper=limit**2/a+a/4
        for k in range(j+1,len(v)):
            b=t[k]
            if b>upper*(1+2.e-11):break
            w=prod[j]@v[k].astype(np.float64)
            if 2*abs(w)>a*(1+2.e-11):continue
            A=np.sqrt(max(0.,a*b-w*w))
            if A>limit*(1+2.e-11) or A<1.e-10:continue
            equal=abs(b-a)<a*2.e-11
            edge=abs(2*abs(w)-a)<2.e-11*a
            # Unordered first and second vectors are already selected once on equal-length boundaries.
            wt.append(1./(3 if edge and equal else 2 if edge else 1));out.append(A)
    return np.array(out),np.array(wt)


def four(g,cap):
    _,t=vect(g,min(np.diag(g))+.0001);m=min(t)
    v,t=vect(g,max(35.,cap**2/m+m/4))
    return gauss_areas(v,t,np.ascontiguousarray(v@g),cap)


def test(H,U,high):
    mark=U[:,0];G=np.linalg.inv(H);q=mark@H@mark
    K=np.linalg.inv(U).T[:,1:];S=K.T@G@K
    B=S/q**.25
    assert abs(np.linalg.det(B)-1.)<1.e-12
    A,wt=four(B,high);Ainv,wi=four(np.linalg.inv(B),high)
    _,v=vect(B,37);_,u=vect(np.linalg.inv(B),37)
    x=np.pi*np.r_[v,u];ev=np.sum(np.exp(-x)/x)
    def weighted(a,weights,j,t):
        y=2*np.pi*t*a
        return np.sum(weights*np.exp(-y)*eval_genlaguerre(j,1,2*y)/(1+j)/a)
    J=[(j,t) for t in (1.,1.125) for j in range(10)]
    err=max(abs(weighted(A,wt,j,t)-(-1.)**j/t**2*weighted(Ainv,wi,j,1/t)+
                (1-(-1.)**j/t**2)*ev/2-constant(j,t)) for j,t in J)
    dual=max(abs(weighted(A,wt,j,t)-weighted(Ainv,wi,j,t)) for j,t in J)
    # Cut at a non-shell radius and reconstruct orthogonal 5D planes in an unrelated integer basis.
    cutoff=4.671
    Basis,rows=enumerate_box(arb_mat(G.tolist()),13.,cutoff)
    pl,w=rows[1];pl=pl@compound(Basis).T
    Z=np.zeros((len(pl),5,5),dtype=np.int64);Z[:,PAIRS[:,0],PAIRS[:,1]]=pl
    keep=np.all((Z-Z.transpose(0,2,1))@mark==0,axis=1)
    pl=pl[keep];w=w[keep];areas=np.sqrt(np.einsum('ai,ij,aj->a',pl,compound(G),pl))
    xx=2*np.pi*areas
    direct=(w*np.exp(-xx)/areas)@features('orthogonal_plane',xx,q,J)
    b=q**(-.25);sel=(A<=b*cutoff+1.e-10)
    ref=np.array([weighted(A[sel],wt[sel],j,t)-(-1)**j/t**2*weighted(A[sel],wt[sel],j,1/t) for j,t in J])
    maperr=float(np.max(np.abs(direct-ref)))
    assert abs(wt[sel].sum()-w.sum())<1.e-8
    # The lifted projected-vector sum is folded through the sigma_1 multiplicity on line-containing planes.
    Basis,rows=enumerate_box(arb_mat(H.tolist()),18.,np.sqrt(q**.75*37))
    pl,w=rows[1];pl=pl@compound(Basis).T
    ix={tuple(pair):i for i,pair in enumerate(PAIRS)}
    mask=np.ones(len(w),bool)
    for i,j,k in combinations(range(5),3):mask&=mark[i]*pl[:,ix[j,k]]-mark[j]*pl[:,ix[i,k]]+mark[k]*pl[:,ix[i,j]]==0
    pl=pl[mask];w=w[mask];areas=np.sqrt(np.einsum('ai,ij,aj->a',pl,compound(H),pl));xx=2*np.pi*areas
    direct=(w*np.exp(-xx)/areas)@features('containing_plane',xx,q,J)
    pure=np.sum(np.exp(-np.pi*u)/(np.pi*u))
    folderr=max(abs(direct[k]-(1-(-1)**j/t**2)*pure/2) for k,(j,t) in enumerate(J))
    assert max(err,dual,maperr,folderr)<7.e-9,(err,dual,maperr,folderr)
    return dict(q=float(q),section_planes=int(wt.sum()+.5),orders=len(J),rank_four=float(err),plane_duality=float(dual),
                orthogonal_plane_reindex=maperr,containing_plane_reindex=float(folderr))


if __name__=='__main__':
    for n in range(1,101):assert sum(divisor_sigma(n//j)*mobius(j)*j for j in range(1,n+1) if n%j==0)==1
    u=np.eye(5,dtype=np.int64);v=u.copy();v[1,0]=1;v[2,4]=-1
    z=[test(H,T,13.3) for H,T in ((generic(),u),(generic(),v),(examples()['D5'],u))]
    dest=OUT/'rank_two';dest.mkdir(exist_ok=True)
    (dest/'identities.json').write_text(json.dumps(z,indent=1)+'\n');print(z)
