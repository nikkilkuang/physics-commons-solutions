"""Compare marked ambient Plücker sums, direct rank-four sums and vector Poisson."""
from itertools import combinations
from math import gcd
import json
import numpy as np
import sympy as sy
from flint import arb_mat

from box_charges import enumerate_box
from ewald import PAIRS, compound, generic, examples, lattice_vectors
from quotient_heat import OUT, section_features
from spectral_bound import laguerres


def lengths(g,cut):
    rows=lattice_vectors(np.linalg.cholesky(g).T,np.sqrt(cut))
    return np.einsum('ni,ij,nj->n',rows,g,rows)


def check(H,basis,t):
    mark=basis[:,0]
    q=float(mark@H@mark);g0=basis.T@H@basis
    proj=g0[1:,1:]-np.outer(g0[0,1:],g0[0,1:])/q
    assert abs(np.linalg.det(proj)*q-1.)<3.e-13
    deg=7;eps=(-1.)**np.arange(deg+1)
    cut=36.
    v=lengths(np.linalg.inv(proj),cut);w=lengths(proj,cut)
    def radial(y):
        return np.exp(-y)@laguerres(y,deg,2)
    right=eps/(np.sqrt(q)*t*t)
    direct_other=radial(np.pi*t*v)
    direct_proj=radial(np.pi*w/t)
    error=direct_other-right*direct_proj-(right-1.)/2
    # Work in an unrelated rank-five reduced basis and enforce containment by
    # all ten integral components of mark wedge charge.
    U,rows=enumerate_box(arb_mat(H.tolist()),cut,np.sqrt(q*cut))
    planes,weight=rows[1];P=planes@compound(U).T
    ix={tuple(ab):i for i,ab in enumerate(PAIRS)}
    mask=np.ones(len(P),bool)
    for i,j,k in combinations(range(5),3):
        mask &= mark[i]*P[:,ix[j,k]]-mark[j]*P[:,ix[i,k]]+mark[k]*P[:,ix[i,j]]==0
    P=P[mask];weight=weight[mask]
    area=np.sqrt(np.einsum('ni,ij,nj->n',P,compound(H),P))
    z=2*np.pi*area
    section=(weight*np.exp(-z)/area)@section_features(2,0,z,q,deg,[t])
    rem=section+right*direct_proj
    return dict(mark=mark.tolist(),q=q,scale=t,planes=int(mask.sum()),weighted_planes=int(weight.sum()),
                poisson=float(abs(error).max()),divisor_sum=float(abs(rem).max()),orders=deg+1)


if __name__=='__main__':
    U=np.eye(5,dtype=int);U[1,0]=1;U[3,2]=-1
    e=np.eye(5,dtype=int)
    rows=[check(g,u,t) for g,u,t in ((generic(),e,1.),(generic(),U,1.125),
                                    (examples()['D5'],e,1.25))]
    for n in range(1,97):
        assert sum(sy.divisor_sigma(n//d)*sy.mobius(d)*d for d in sy.divisors(n))==1
    assert max(max(v['divisor_sum'],v['poisson']) for v in rows)<1.e-10
    OUT.mkdir(exist_ok=True);(OUT/'identity_check.json').write_text(json.dumps(rows,indent=1)+'\n')
    print(rows)
