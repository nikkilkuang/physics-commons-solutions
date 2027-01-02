"""Euclidean-coordinate replay of the competing shortest directions in the two rank-five charts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import gcd,isqrt
from pathlib import Path
import argparse,json

import numpy as np
import sympy as sp

DATA=Path(__file__).resolve().parent/'data'


def primitive(v):return gcd(*v)==1


def sign(v):
    q=tuple(map(int,v));return q if next(x for x in q if x)>0 else tuple(-x for x in q)


def frames(name):
    if name=='D5':
        B=sp.eye(5)
        for i in range(4):B[4,i]=-1
        B[4,4]=2
        m=F(2)
    else:
        B=sp.eye(5).col_join(-sp.ones(1,5))
        B[:,4]=sp.Matrix([2,2,-1,-1,-1,-1])/3;m=F(4,3)
    return B,m,B*(B.T*B).inv()


def symmetries(name,V,W):
    n=len(V)
    a=np.array(list(permutations(range(n))))
    signs=np.array(list(product([-1,1],repeat=4))) if n==5 else np.zeros((1,0),int)
    family=[]
    for s in signs:
        b=np.r_[s,1] if n==5 else np.ones(6,int)
        target=b*W[a];keep=np.all(target==W,axis=1)|np.all(target==-W,axis=1)
        if V is not None:
            v=b*V[a];keep&=np.all(v==V,axis=1)|np.all(v==-V,axis=1)
        family.extend((x,b) for x in a[keep])
    return np.array([x for x,y in family]),np.array([y for x,y in family])


def euclid_orbit(v,indices,signs):
    vals=signs*v[indices]
    return {sign(x) for x in vals}


def possible(name):
    b,m,J=frames(name);n=b.rows
    cap=13 if n==5 else 10
    lim=F(4*cap)/m
    mx=isqrt(lim.numerator//lim.denominator)
    # Coordinates v/2 in the primal physical lattice.
    pi=3 if n==6 else 1
    BT=np.array(b.T*pi,np.int64);r=[]
    for z in product(range(-mx,mx+1),repeat=5):
        if n==6:z=(*z,-sum(z))
        if len(set(k%2 for k in z))!=1 or not any(z) or next(k for k in z if k)<0:continue
        if sum(k*k for k in z)>lim:continue
        u=BT@z
        if np.any(u%(2*pi)):continue
        u=u//(2*pi)
        if primitive(u):r.append(tuple(z))
    # Physical coordinates scaled by 1 on D, by 3 on the extension.
    amt=1 if n==5 else 3
    dual=set()
    cut=F(3)*m*amt**2
    mx=isqrt((cut.numerator-1)//cut.denominator)
    for z in product(range(-mx,mx+1),repeat=5):
        if n==6:z=(*z,-sum(z))
        if not any(z) or next(k for k in z if k)<0 or sum(k*k for k in z)>=cut:continue
        if n==5 and sum(z)%2 or n==6 and len(set(i%3 for i in z))!=1:continue
        dual.add(tuple(z))
    return set(r),dual


def rays(name):
    n=5 if name=='D5' else 6
    out=[]
    for i,j in combinations(range(n),2):
        if n==5:
            for sig in [1,-1]:
                z=[0]*5;z[i]=1;z[j]=sig;out.append(z)
        else:
            z=[-1]*6;z[i]=z[j]=2;out.append(z)
    return np.array(out,np.int64)


def verify_flags(name,rr,prims):
    B,m,J=frames(name);n=B.rows
    # Every integral chart covector is J times an integer vector, with 2J integral.
    J2=np.array(2*J,np.int64);assert sp.Matrix(J2)==2*J
    a=1 if n==5 else 3
    ar=2*a
    K=np.array(a*B,np.int64);assert sp.Matrix(K)==a*B
    R=rays(name)
    bnd=F(39,32)**2
    assert F(11313,8000)*F(5,4)**4/(F(39,32)**4*F((B.T*B/(sp.Rational(m))).det())) < (13 if n==5 else 10)
    totals=[];hard=[]
    for idx in sorted({s['dual_index'] for s in rr}):
        sub=[s for s in rr if s['dual_index']==idx]
        w=np.array(sub[0]['w']);W=K@w
        assert F(sum(int(j)**2 for j in W),a*a)/m==(F(1) if idx==0 else F(3,2))
        # Dummy nonrestricting primal vector for the stabilizer of the mark.
        dummy=np.zeros(n,int)
        inds,sgn=symmetries(name,dummy,W);cover=set()
        for s in sub:
            assert np.array_equal(w,s['w'])
            V=J2@np.array(s['v'])
            group=euclid_orbit(V,inds,sgn)
            assert not group&cover and group<=prims
            cover|=group
            uv=int(V@W);assert uv%ar==0 and abs(uv)//ar==s['pair']
            if s['kind']=='pairing':
                assert uv**2>=4*ar*ar;continue
            if s['kind']=='open':
                hard.append(dict(chart=name,dual_index=idx,primal_index=s['primal_index'],
                                 v_2=V.tolist(),w_scaled=W.tolist()));continue
            assert s['kind']=='dual'
            ii,ss=symmetries(name,V,W)
            start=(R@V)**2
            coeff=[F(int(z),ar*ar) for z in start];const=F(0)
            for kind,integer,alpha in s['inequalities']:
                assert kind in ('v','t')
                assert len(integer)==5 and max(map(abs,integer))<10**6 and int(abs(J2).max())<100
                x=J2@np.array(integer);orb=np.array(sorted(euclid_orbit(x,ii,ss)))
                weight=F(alpha);assert weight>=0
                for i,z in enumerate(R):
                    avg=F(sum(int(y)**2 for y in orb@z),len(orb)*ar*ar)
                    if kind=='v':avg-=F(int(start[i]),ar*ar)
                    coeff[i]+=weight*avg
                if kind=='t':
                    squares={int(z)**2 for z in orb@W};assert len(squares)==1
                    const+=weight*F(squares.pop(),ar*ar)
            value=5*max(F(0),*coeff)-const
            assert value==F(s['upper'])<bnd
            totals.append(float(value))
        assert cover==prims
    return hard,max(totals)


def exceptional():
    p=F(39,32)**2;b=(6-3*p)/2;r=F(16,13)
    assert 0<1-b<b<1<p and p**4-p*p*(b*b+(1-b)**2)>r**5
    # Direct check of the six possible incidences of an active pair of edges.
    low=F(100)
    for (a,c),(d,e) in permutations(combinations(range(4),2),2):
        Z=sp.eye(4)*p;Z[a,c]=Z[c,a]=b;Z[d,e]=Z[e,d]=1-b
        low=min(low,F(Z.det()))
    assert low==p**4-p*p*(b*b+(1-b)**2)
    W=[1,-2,-2,-2,4,1]
    t=[-1,3,3,3,-7,-1]
    h=[[-1,-1,1,1,1,-1],[-1,1,1,-1,1,-1],[-1,1,-1,1,1,-1]]
    root=[]
    for i,j in combinations([1,2,3],2):
        a=[0]*6;a[i]=1;a[j]=-1;root.append(a)
    costs=[]
    for ray in rays('A5plus2'):
        ca=sum(F(int(ray@a)**2,36) for a in h)*F(5,18)
        cb=sum(F(int(ray@a)**2,9) for a in root)*F(1,18)
        costs.append(ca+cb+F(int(ray@t)**2,36*18))
    assert F(np.dot(t,W).item(),6)==-8
    assert 5*max(costs)-F(64,18)==F(8,9)
    return float(low),float(r**5)


def run():
    rr=json.loads((DATA/'cone_flags.json').read_text())
    out=[]
    for name in ('D5','A5plus2'):
        P,W=possible(name);sub=[s for s in rr if s['chart']==name]
        B,m,_=frames(name);sc=1 if name=='D5' else 3
        raw=set()
        for w in W:
            if name=='D5':key=tuple(sorted(abs(x) for x in w))
            else:key=min(tuple(sorted(w)),tuple(sorted(-v for v in w)))
            raw.add(key)
        assert len(raw)==(3 if name=='D5' else 4)
        x,y=verify_flags(name,sub,P)
        out.append(dict(chart=name,primal_count=len(P),dual_count=len(W),dual_types=[list(t) for t in sorted(raw)],
                        marks=len(sub),types=dict(Counter(z['kind'] for z in sub)),max_excluded=y,remaining=x))
    return dict(charts=out,exceptional=exceptional())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DATA/'cone_flags_checked.json');z=p.parse_args()
    data=run();z.out.write_text(json.dumps(data,indent=2)+'\n')
    print([(g['chart'],g['primal_count'],g['dual_count'],g['types'],g['max_excluded']) for g in data['charts']],data['exceptional'])
