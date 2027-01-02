"""Finite polytopes, integral endpoint maps and radius bounds for the high-product comparison."""
import argparse
import json
from fractions import Fraction
from itertools import combinations,product
import numpy as np
import sympy as sp
from flint import arb,fmpz_mat
from ambient import bounds
from certify import all_vectors,lattices
from flat_support import DATA
from lines import ball


def d_vertices():
    ij=list(combinations(range(5),2))
    S=np.array([(1,)+x for x in product((-1,1),repeat=4)])
    W=np.array([S[:,i]*S[:,j] for i,j in ij],np.int64).T
    assert np.array_equal(W.T@W,16*np.eye(10,dtype=int)) and np.all(W.sum(axis=0)==0)
    rhs=fmpz_mat([[-2] for _ in range(10)])
    verts=set();tested=0
    for inds in combinations(range(16),10):
        c=fmpz_mat(W[list(inds)].tolist())
        if c.det()==0:continue
        t=c.solve(rhs);tested+=1
        vals=[t[j,0] for j in range(10)]
        if all(sum(int(m)*v for m,v in zip(row,vals))>=-2 for row in W):
            assert all(v.denominator==1 for v in vals)
            verts.add(tuple(map(int,vals)))
    predicted=set()
    for s in S:
        predicted.add(tuple(int(s[i]*s[j]) for i,j in ij))
        for three in combinations(range(5),3):
            predicted.add(tuple(int(2*s[i]*s[j]) if i in three and j in three else 0 for i,j in ij))
    assert verts==predicted and len(verts)==56
    return dict(nonsingular=tested,bases=8008,vertices=len(verts))


def a_vertices():
    ds=[];yy=[];gap=[]
    for k in range(6):
        if k==0:d=[sp.Rational(2,3)]*6
        elif k==1:d=[sp.Rational(1,4)]+[sp.Rational(3,4)]*5
        else:d=[sp.Rational(1,2)]*k+[(4-sp.Rational(k,2))/(6-k)]*(6-k)
        inv=[1/x for x in d];s=sum(inv[-2:]);c=s/sum(inv)
        y=sp.Matrix([u*(int(j>=4)-c) for j,u in enumerate(inv)])
        gap.append(2-s*(1-c));ds.append(d);yy.append(y)
    ends=(0,1,5)
    md=min((yy[i]-yy[j]).dot(yy[i]-yy[j]) for i,j in combinations(ends,2))
    assert min(gap[2:5])==sp.Rational(2,21) and md==sp.Rational(1,3)
    assert all(gap[j]==0 for j in ends)
    return ds,dict(gaps=list(map(str,gap)),least_endpoint_separation_squared=str(md))


def integral_match(g):
    for name,b in lattices().items():
        if name not in ('D5','D5dual','A5plus2','A5plus3'):continue
        c=b.T*b;scale=(c.det()/g.det())**sp.Rational(1,5)
        if not scale.is_Rational:continue
        source=g*scale
        den=sp.ilcm(1,*[z.q for z in source]);a=source*den
        v=all_vectors(a,max(int(c[i,i]*den) for i in range(5)));v=np.vstack([v,-v])
        pg=np.array(a,np.int64);dots=v@pg@v.T
        target=np.array(c*den,np.int64)
        choices=[np.flatnonzero(dots.diagonal()==target[i,i]) for i in range(5)]
        def visit(t):
            k=len(t)
            if k==5:
                u=sp.Matrix(v[t].T)
                return u if abs(u.det())==1 and u.T*source*u==c else None
            for i in choices[k]:
                if all(dots[j,i]==target[l,k] for l,j in enumerate(t)):
                    z=visit(t+[i])
                    if z is not None:return z
            return None
        u=visit([])
        if u is not None:
            return dict(lattice=name,scale=str(scale),basis=np.asarray(u,dtype=int).tolist(),
                        gram=[[str(t) for t in r] for r in g.tolist()])
    raise ValueError(g)


def endpoints(ds):
    d=sp.eye(5);d[:,4]=sp.ones(5,1)/2
    a=sp.eye(5).col_join(-sp.ones(1,5));a[:,4]=sp.Matrix([1,1,1,-1,-1,-1])/2
    triangle=sp.eye(5)
    for i,j in combinations(range(3),2):triangle[i,j]=triangle[j,i]=sp.Rational(1,2)
    penta=(3*sp.eye(5)+sp.ones(5))/4
    out=[integral_match(d.T*x*d) for x in [sp.eye(5),triangle,penta]]
    out.extend(integral_match(a.T*sp.diag(*ds[k])*a) for k in (0,1,5))
    return out


def radii(eps,ds):
    p=2-eps
    delta=5*eps/p;eta=6*eps
    small=(40*eta).sqrt()
    small=(20*eta/(1-small)).sqrt()
    active=1-80*eta
    zmin=active**2/(8-active**2)
    bad=5*eta/zmin
    def rad(l,h):
        assert l>0
        return bounds(arb(5).sqrt()*(h/l).log()/2)[1]
    # A good vertex touching both sides of K contributes at least one
    # across the cut, and a pentagon meeting a triple contributes 3/2.
    for k in (1,2,4):
        cross=((5-k)*20*eta/(1-small)).sqrt()
        assert cross+arb(3)*bad/2<1-bad
    cross=(2*20*eta/(1-small)).sqrt()
    trin=2*cross/3+2*bad
    d=[rad((1-delta)*(1-t),(1+delta)*(1+t)) for t in [small,3*trin,2*bad]]
    # The smallest eigenvalue of all six ordered vertices, restricted to
    # the sum-zero space, is at least one third.
    xi=10*eps/p;eta=arb(27)*eps/2
    middle=arb(21)*eta/2
    assert middle<1
    largest=(1-middle)/3
    for _ in range(3):largest=1-middle-9*eta/largest
    outside=1-largest
    radii_a=[]
    for k,minimum in ((0,arb(2)/3),(1,arb(1)/3),(5,arb(1)/2)):
        spread=max(abs(a-b) for row in ds for a,b in zip(row,ds[k]))
        rel=ball(spread)*outside/minimum
        radii_a.append(rad((1-5*xi/4)*(1-rel),(1+xi)*(1+rel)))
    return d+radii_a


def main(exponent):
    geom=d_vertices();ds,ag=a_vertices();ends=endpoints(ds)
    out=dict(d_geometry=geom,a_geometry=ag,endpoints=ends)
    rr=radii(arb(2)**-exponent,ds)
    out.update(epsilon=f'1/{2**exponent}',radii=rr)
    balls=json.loads((DATA/'saddle_cubic.json').read_text())['balls']
    for r,v in zip(rr,ends):
        if v['lattice'].startswith('D'):
            assert r<51/256,(r,v['lattice'])
        else:
            for fn in ('E3','Wilson'):
                assert r<=balls[v['lattice']+'_'+fn]['certified_radius'],(r,v['lattice'],fn)
    (DATA/f'dual_peak_{exponent}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(geom,ag,[v['lattice'] for v in ends],rr,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('exponent',type=int,default=19,nargs='?');main(p.parse_args().exponent)
