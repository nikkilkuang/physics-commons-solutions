"""Finite jet spanning and exact tests of the Einstein-symbol factorization."""
from itertools import combinations_with_replacement, product
import numpy as np
import sympy as sp
from check_mixed import null_metric, screen_data


def multiindices(D,m):
    for indices in combinations_with_replacement(range(D),m):
        yield tuple(indices.count(i) for i in range(D))


class RowBasis:
    def __init__(self,prime):
        self.p=prime
        self.pivots={}
    def add(self,row):
        p=self.p
        row=row%p
        for j in sorted(self.pivots):
            if row[j]:
                row=(row-row[j]*self.pivots[j])%p
        nz=np.flatnonzero(row)
        if len(nz):
            j=int(nz[0])
            self.pivots[j]=row*pow(int(row[j]),-1,p)%p


def flat_jet_test(D,m):
    d=D-2
    pairs=list(combinations_with_replacement(range(D),2))
    alpha=list(multiindices(D,m))
    units=np.eye(D,dtype='int64')
    loc={(ab,ai):i*len(alpha)+j for i,ab in enumerate(pairs) for j,ai in enumerate(alpha)}
    n=len(loc)
    ric=[]
    g=np.array(null_metric(d),'int64')
    nonzero=[(i,j,int(g[i,j])) for i,j in product(range(D),repeat=2) if g[i,j]]
    for p,q in pairs:
        for b in multiindices(D,m-2):
            row=np.zeros(n,'int64')
            def add(i,j,k,l,v):
                index=loc[tuple(sorted((i,j))),tuple(b+units[k]+units[l])]
                row[index]+=v
            for i,j,v in nonzero:
                add(i,q,j,p,v)
                add(i,p,j,q,v)
                add(p,q,i,j,-v)
                add(i,j,p,q,-v)
            ric.append(row)
    ric=np.array(ric)
    constraints=RowBasis(1009)
    for row in ric:
        constraints.add(row)
    jets=RowBasis(1009)
    # Pure gauge contributions from all homogeneous vector (m+1)-jets.
    for b in multiindices(D,m+1):
        for c in range(D):
            row=np.zeros(n,'int64')
            for j in range(D):
                if b[j]:
                    index=loc[tuple(sorted((j,c))),tuple(b-units[j])]
                    row[index]+=1+int(j==c)
            assert not np.any(ric@row)
            jets.add(row)
    rng=np.random.default_rng(79920000+10*D+m)
    target=n-len(constraints.pivots)
    for _ in range(4*n):
        z=2*rng.integers(-3,4,size=d).astype(object)
        v,E=screen_data(z)
        k=g@v
        A=rng.integers(-3,4,size=(d,d)).astype(object)
        A=A+A.T
        A[-1,-1]-=np.trace(A)
        h=g@E@A@E.T@g
        direction=np.array([np.prod([k[i]**a[i] for i in range(D)])%1009 for a in alpha],
                           dtype='int64')
        row=np.kron(np.array([h[i,j]%1009 for i,j in pairs],dtype='int64'),direction)%1009
        assert not np.any((ric@row)%1009)
        jets.add(row)
        if len(jets.pivots)==target:
            break
    assert len(jets.pivots)==target
    print(f"D={D}, order={m}: null-wave and gauge span {target}, Ricci constraints {len(constraints.pivots)}, ambient {n}.")


def algebra_test():
    t,x,y,z,w=sp.symbols("t x y z w")
    v=sp.Matrix([t,x,y,z,w])
    g=sp.diag(-1,1,1,1,1)
    q=(v.T*g*v)[0]
    # A nonscalar homogeneous coefficient polynomial. Apply the Einstein symbol
    # and recover its pure gauge part from two distinct charts on the cone.
    h=sp.Matrix(5,5,lambda i,j:(i+j+1)*v[(i+j)%5]*v[(i*j+2)%5])
    tr=sp.trace(g*h)
    d=h*g*v-v*tr/2
    two_ric=v*d.T+d*v.T-q*h
    S=two_ric-g*sp.trace(g*two_ric)/2
    B=S-g*sp.trace(g*S)/3
    assert (B-two_ric).applyfunc(sp.expand)==sp.zeros(5)
    assert (S*g*v).applyfunc(sp.expand)==sp.zeros(5,1)
    for j in (0,1):
        # 2 (v^j)^2 d^i from the chart formula, modulo q.
        for i in range(5):
            num=2*v[j]*B[i,j]-v[i]*B[j,j]-2*v[j]**2*d[i]
            assert sp.rem(num,q,t).expand()==0
    print("Exact Einstein and two-chart division identities over a degree-four symbol in D=5.")


if __name__=="__main__":
    algebra_test()
    for D,m in ((5,2),(5,3),(5,4),(6,2)):
        flat_jet_test(D,m)
