"""Independent Gauss sums and normal-coordinate gradient differences for the axial identities."""
import json
from itertools import combinations
from math import pi

import numpy as np
from scipy.linalg import expm

from axis_functional import radial
from ewald import PAIRS,charges,compound
from flat_support import DATA
from optimize import value_grad
from section_functional import traces,objective_second
from spectral_bound import laguerres,rel


def frames():
    e=np.eye(5);a=np.sqrt(5/4)*(np.outer(e[0],e[0])-e/5)
    def shear(i,j):return (np.outer(e[i],e[j])+np.outer(e[j],e[i]))/np.sqrt(2)
    diag=[]
    for n in range(1,4):
        v=np.zeros(5);v[1:n+1]=1;v[n+1]=-n
        diag.append(np.diag(v/np.linalg.norm(v)))
    return [[a],[shear(0,j) for j in range(1,5)],diag+[shear(i,j) for i,j in combinations(range(1,5),2)]]


def physical(q):
    n=np.eye(5)
    for k,(i,j) in enumerate(PAIRS):
        n[i,j]=((17*(k+1))%53-26)/101
    logs=np.array([np.log(q),.13,.11,.07,0.]);logs[-1]=-logs[:-1].sum()
    return np.diag(np.exp(logs/2))@n


def sigma(n):
    return sum(k for k in range(1,n+1) if n%k==0)


def trial(q,orient,obj):
    V=physical(q);N=9;D=4;K=5
    direct=np.zeros(2*(N+1));dg=np.zeros(2*(D+1)+1);hes=np.zeros(3);sub=np.zeros(K+1)
    for s in range(4):
        same=s%2==orient;p=1+(s>=2);B=V if same else np.linalg.inv(V).T
        vs,ps,pw=charges(B.T@B,8.5,22.)
        if p==1:
            coords=vs@B.T
            norms=np.sum(coords**2,axis=1)
            m=coords[:,0]**2/norms;x=pi*norms;wt=np.exp(-x)
            if not same:
                z=vs[:,0]==0
                sub-=np.sqrt(q)*(-1.)**np.arange(K+1)*(wt[z]@laguerres(x[z],K,2))
        else:
            coords=ps@compound(B).T
            norms=np.sum(coords**2,axis=1)
            m=(coords[:,PAIRS[:,0]==0]**2).sum(axis=1)/norms
            A=np.sqrt(norms);x=2*pi*A;wt=np.exp(-x)*pw/A
            if same:
                # The marked primitive vector is the first integral coordinate.
                z=np.all(ps[:,PAIRS[:,0]!=0]==0,axis=1)
                ind=np.gcd.reduce(abs(ps[z]),axis=1)
                sig=np.array([sigma(i) for i in range(1,int(max(ind))+1)])[ind-1]
                y=pi*A[z]**2/q
                sub+=(pw[z]*np.exp(-y)/sig)@laguerres(y,K,2)
        mat,dmat,f,rhs=radial(x,s,obj,N,D)
        direct+=wt@mat
        dg+=(wt*((1 if same else -1)*(m-p/5)/p))@dmat
        t,u=traces(p,m,m*m);ddf=objective_second(x,s,obj)
        for i in range(3):hes[i]+=wt@(ddf*t[i]/p**2+dmat[:,-1]*u[i]/p)
    disc=direct-rhs
    project=sub-(np.sqrt(q)*(-1.)**np.arange(K+1)-1)/2
    actual=V if orient==0 else np.linalg.inv(V).T
    def grad(t,S):
        a=(1 if orient==0 else -1)*S
        M=expm(t*a)
        metric=actual.T@M@actual
        _,g=value_grad(metric,obj,5.2,13.)
        return np.einsum('ij,ij->',g,actual.T@a@M@actual)
    f=frames();h=.00007
    diff=np.array([sum((grad(h,S)-grad(-h,S))/(2*h) for S in group) for group in f])
    gd=grad(0.,f[0][0])/np.sqrt(5/4)
    return dict(q=q,orientation=orient,objective=obj,poisson=float(max(abs(disc))),first_variations=float(max(abs(dg[:-1]))),
                projected=float(max(abs(project))),gradient_discrepancy=float(abs(gd-dg[-1])),
                trace_discrepancies=list(map(float,abs(hes-diff))),traces=list(map(float,hes)))


if __name__=='__main__':
    out=[]
    for q,o in [(.72,0),(.62,1)]:
        for name in ['E3','Wilson']:
            row=trial(q,o,name);print(row,flush=True);out.append(row)
            assert row['poisson']<2e-5 and row['first_variations']<2e-6 and row['projected']<1e-7
            assert max(row['trace_discrepancies'])<3e-4 and row['gradient_discrepancy']<3e-5
    (DATA/'axis_identity_check.json').write_text(json.dumps(out,indent=2)+'\n')
