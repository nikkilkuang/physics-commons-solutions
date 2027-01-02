"""Independent vertex, geometry, congruence and transported-Hessian checks."""
from fractions import Fraction
from itertools import combinations,product
from math import sqrt
import json
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.spatial import HalfspaceIntersection
from certify import lattices
from ewald import energy
from flat_support import DATA


def main():
    rec=json.loads((DATA/'dual_peak_19.json').read_text())
    for r in rec['endpoints']:
        g=sp.Matrix(r['gram']);u=sp.Matrix(r['basis']);b=lattices()[r['lattice']]
        assert abs(u.det())==1 and u.T*g*u*sp.Rational(r['scale'])==b.T*b
    edges=list(combinations(range(5),2))
    signs=list((1,)+t for t in product((-1,1),repeat=4))
    W=np.array([[s[i]*s[j] for i,j in edges] for s in signs])
    pol=HalfspaceIntersection(np.column_stack([-W,-np.ones(16)/2]),np.zeros(10))
    V=np.unique(np.rint(4*pol.intersections).astype(int),axis=0)/4
    assert len(V)==56
    verts=np.array([np.eye(5) for _ in V])
    for j,(u,v) in enumerate(edges):verts[:,u,v]=verts[:,v,u]=V[:,j]
    roots=np.array([np.eye(5)[i]+s*np.eye(5)[j] for i,j in edges for s in (-1,1)])
    rng=np.random.default_rng(3690);small=1.e50
    P=np.eye(6)-np.ones((6,6))/6
    coord=np.linalg.qr(np.eye(6)[:,:5]-np.eye(6)[:,5,None])[0]
    axes=[]
    for s in combinations(range(6),3):
        if 0 not in s:continue
        v=-np.ones(6)/2;v[list(s)]=.5;axes.append(v)
    A=np.array(axes)
    np.testing.assert_allclose((A@A.T)**2,2*np.eye(10)+.25)
    np.testing.assert_allclose(A.T@A,3*P)
    for _ in range(100):
        w=rng.dirichlet(np.ones(56)*.13);m=np.einsum('n,nij->ij',w,verts);ig=np.linalg.inv(m)
        rr=np.abs(m-np.eye(5)).sum(axis=1);z=np.diag(ig)-1
        h=2-np.min(((roots@ig)*roots).sum(axis=1))
        assert h+1.e-12>=0 and z@(1-rr)<=2.5*h+1.e-12
        assert np.min(z-rr**2/(8-rr**2))>=-1.e-12
        e=rng.random(10)*1.e-6
        corr=A.T@(e[:,None]*A)/2-e.sum()*P/12
        np.testing.assert_allclose(((A@corr)*A).sum(axis=1),e,atol=1.e-15)
        d=np.sort(rng.uniform(.53,.82,6));d+=(4-d.sum())/6
        if d[0]+d[1]<1:continue
        M=coord.T@np.diag(d)@coord;w=coord.T@np.array([0,0,0,0,1,1])
        u=1/d;l=u[-2:].sum()
        assert abs(w@np.linalg.solve(M,w)-l*(1-l/u.sum()))<2.e-14
        small=min(small,2-l*(1-l/u.sum()))
    cubics=json.loads((DATA/'saddle_cubic.json').read_text())['cubics']
    maxdiff=0.;step=.0015;v=np.array([5,-1,-1,-1,-1,-1])/sqrt(30)
    T=(5*np.outer(v,v)-P)/sqrt(20)
    directions=[T]
    for _ in range(2):
        S=rng.normal(size=(5,5));S=(S+S.T)/2;S-=np.trace(S)*np.eye(5)/5
        directions.append(coord@(S/np.linalg.norm(S))@coord.T)
    for name,raw in cubics.items():
        b=np.array(lattices()[name],float);b/=np.linalg.det(b.T@b)**.1
        c=np.array([float(x.split()[0].strip('[')) for x in raw])
        for S in directions:
            v=[]
            for sign in (-1,1):
                B=expm(sign*step*S/2)@b
                yy=[np.array(energy(B.T@expm(j*step*T)@B,5.8,14.))[1:] for j in (-1,0,1)]
                v.append((yy[0]-2*yy[1]+yy[2])/step**2)
            value=(v[1]-v[0])/(2*step)
            err=max(abs(value-c*np.trace(S@T)));maxdiff=max(maxdiff,err)
            assert err<.002,(name,value,c,err)
    out=dict(mapped_endpoints=6,alternative_D_vertices=len(V),random_geometries=100,
             least_sample_A_slack=small,mixed_cubic_tests=6,largest_mixed_cubic_discrepancy=maxdiff)
    (DATA/'dual_peak_check.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)


if __name__=='__main__':main()
