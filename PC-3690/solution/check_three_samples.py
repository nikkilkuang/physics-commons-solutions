"""Cross-check the restricted jets against incomplete-gamma and physical-coordinate evaluations."""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, product

import numpy as np
import sympy as sp
from flint import arb

from audit_three_kernels import gamma_samples
from binary_derivatives import BinaryJets
from binary_interpolation import samples
from binary_local_cover import PRE, representatives, setup
from cover_flat_minima import build
from flat_support import DATA
from optimize import value_grad


def contractions():
    # Every test differentiates the compressed determinant directly, by its
    # matrix derivative. The inner products are rational even for the
    # orthonormal symmetric tangents carrying a factor 1/sqrt(2).
    rng=np.random.default_rng(53690)
    checks=0
    for ranks in ([1,2,2],[3,1,1],[1,1,1,2]):
        blocks=np.split(np.arange(5),np.cumsum(ranks)[:-1])
        for p in (1,2):
            for _ in range(5):
                V=sp.Matrix(rng.integers(-3,4,size=(5,p)).tolist())
                G=V.T*V
                assert G.det()>0
                Q=G.det()
                P=V*G.inv()*V.T
                integ=[sum(Q*P[k,k] for k in b) for b in blocks]
                for i,J in enumerate(blocks):
                    for h,K in enumerate(blocks[i:],i):
                        r,s=len(J),len(K)
                        if h==i and r==1:continue
                        def quadratic(S,denom):
                            M=G.inv()*V.T*S*V
                            d=Q*sp.trace(M)
                            dd=Q*(sp.trace(G.inv()*V.T*S*S*V)+sp.trace(M)**2-sp.trace(M*M))
                            return sp.Matrix([d*d,dd])/denom
                        lhs=sp.zeros(2,1)
                        if h!=i:
                            pairs=product(J,K)
                        else:
                            I=sp.zeros(5)
                            for a in J:
                                I[a,a]=1
                                S=sp.zeros(5);S[a,a]=1;lhs+=quadratic(S,1)
                            lhs-=quadratic(I,r)
                            pairs=combinations(J,2)
                        area=0
                        for a,b in pairs:
                            S=sp.zeros(5);S[a,b]=S[b,a]=1
                            lhs+=quadratic(S,2)
                            area+=Q*(P[a,a]*P[b,b]-P[a,b]**2)
                        j,k=integ[i],integ[h]
                        if i!=h:
                            rhs=[2*(j*k-Q*area),(r*k+s*j)/2-area]
                        else:
                            u=sp.Rational(1,r)
                            rhs=[(1-u)*j*j-2*Q*area,((r+1)*sp.Rational(1,2)-u)*j-(1+2*u)*area]
                        assert lhs==sp.Matrix(rhs)
                        checks+=2
    return checks


def numeric_gram(c,x):
    # Assemble in the physical binary/ternary block frame before gluing.
    s,r=c.s,c.r
    A=np.asarray(c.lattice,float)
    K0=np.asarray(c.K0,float);K=np.asarray(c.K,float)
    a,b,t=x
    N=np.eye(5)
    N[s:s+r,s+r:]=np.eye(r)*t
    Np=np.zeros((5,5));Np[s:s+r,s+r:]=np.eye(r)
    D=np.zeros((5,5))
    D[:s,:s]=np.exp(-r*(a+b)/s)*K0
    D[s:s+r,s:s+r]=np.exp(a)*K
    D[s+r:,s+r:]=np.exp(b)*K
    D*=float(c.scale.mid())
    H=A.T@N.T@D@N@A
    Hx=[A.T@N.T@(D*np.r_[np.full(s,-r/s),np.full(r,int(k==0)),np.full(r,int(k==1))])@N@A for k in (0,1)]
    Hx.append(A.T@(Np.T@D@N+N.T@D@Np)@A)
    return H,np.array(Hx)


def check_binary(job):
    i,j=job
    with gzip.open(PRE/f'chart_{i}_{j}.json.gz','rt') as z:rec=json.load(z)
    patches=[r for r in rec['leaves'] if r[1]=='patch']
    if not patches:return dict(family=i,chart=j,patches=0)
    # Exercise a patch near the early, middle and late parts of each traversal.
    which=sorted(set([len(patches)//5,len(patches)//2,4*len(patches)//5]))
    c,*_=setup(i,j);g=BinaryJets(c);worst=0.;physical=0.;points=0
    for k in which:
        _,_,l,h=patches[k];lo=np.array(l);hi=np.array(h)
        pack=g.select(g.make(lo,hi,10,4.75,True),lo,hi,10,4.75)
        axes=[[(3*arb(a)+arb(b))/4,(arb(a)+3*arb(b))/4] for a,b in zip(l,h)]
        u,e=samples(g,pack,axes);v,d=gamma_samples(g,pack,axes)
        gap=np.abs(u-v)
        assert np.all(gap<=e+d),(i,j,k,gap.max(),e.max(),d.max())
        worst=max(worst,float(np.max(gap)));points+=int(np.prod(u.shape[:-1]))
        y=np.array([float(s[0].mid()) for s in axes])
        H,dH=numeric_gram(c,y)
        _,orig=value_grad(H,'E3',6.75,16)
        reference=np.einsum('ij,kij->k',orig,dH)
        err=np.abs(reference-u[0,0,0])
        # Independent double-precision full sum; the directed sample covers
        # its finite table and the production bound covers its discarded tail.
        assert np.all(err<e[0,0,0]+pack[1][0]+1.e-7),(i,j,k,err,pack[1][0])
        physical=max(physical,float(err.max()))
    return dict(family=i,chart=j,patches=len(which),gamma_points=points,
                largest_gamma_difference=worst,largest_physical_difference=physical)


def check_flat(i):
    f,g,box,*_=build(i,69/64)
    worst=0.;max_slack=0.
    for t in ((1,2,3),(3,1,2),(2,3,1)):
        y=box[0]+(box[1]-box[0])*np.array(t)/4
        M,sc,*_=f.raw[0]
        w=np.r_[y,-np.dot(f.ranks[:-1],y)/f.ranks[-1]]
        D=np.array([np.asarray(m,float)*np.exp(z)*float(sc.mid()) for m,z in zip(M,w)])
        dH=D[:-1]-(np.array(f.ranks[:-1])/f.ranks[-1])[:,None,None]*D[-1]
        _,dg=value_grad(sum(D),'E3',6.5,16)
        val=np.einsum('ij,kij->k',dg,dH)
        interval=g.eval(g.packet(y,y,15,6),y,y,1)[0]
        assert np.all(val>=interval[:,0]-2.e-7) and np.all(val<=interval[:,1]+2.e-7)
        worst=max(worst,np.max(np.abs(val-interval.mean(axis=1))))
        max_slack=max(max_slack,np.max(interval[:,1]-interval[:,0]))
    return dict(family=i,points=3,worst_midpoint_difference=worst,max_interval_width=max_slack)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=2);p.add_argument('--out',default='three_samples.json')
    a=p.parse_args();report={'tensor_identities':contractions()}
    with ProcessPoolExecutor(a.jobs) as pool:
        report['binary']=list(pool.map(check_binary,representatives()))
        report['flats']=list(pool.map(check_flat,range(8,16)))
    (DATA/a.out).write_text(json.dumps(report,indent=2)+'\n')
    print(report,flush=True)
