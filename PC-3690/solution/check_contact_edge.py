"""An independent rational-polynomial and incomplete-gamma check of the fourteen-line edge."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
import json

import numpy as np
import sympy as sp
from flint import arb, ctx

from ambient import am, bounds, charges, chol
from check_hermitian_samples import signed_sum
from check_three_directions import kernels_at
from contact_local_domain import OUT
from certify import X4,X5
from ewald import compound
from lines import ball
from tail_bounds import split_upper


def exterior(g,k):
    indices=list(combinations(range(5),k))
    return sp.Matrix([[g.extract(i,j).det() for j in indices] for i in indices])


def inverse_blades(g,p):
    indices=list(combinations(range(5),p))
    cc=[tuple(k for k in range(5) if k not in v) for v in indices]
    return sp.Matrix([[(-1)**(sum(indices[i])+sum(indices[j]))*g.extract(cc[j],cc[i]).det()
                       for j in range(len(indices))] for i in range(len(indices))])


class Edge:
    def __init__(self):
        r=json.loads((OUT/"domain_13.json").read_text())[0]
        a,b=map(sp.Matrix,r["matrices4"])
        assert r["lines"]==14 and r["types"]==[0,0]
        self.a=a+b;self.b=b-a
        self.ref=[am(a),am(b)]
        pts=list(range(6));inv=sp.Matrix([[t**k for k in range(6)] for t in pts]).inv()
        self.determinant=[int(k) for k in inv*sp.Matrix([(self.a+t*self.b).det() for t in pts])]
        self.sectors=[]
        for dual,p in ((0,1),(0,2),(1,1),(1,2)):
            r=5-p if dual else p
            V=sp.Matrix([[t**k for k in range(r+1)] for t in range(r+1)]).inv()
            m=[(inverse_blades(self.a+t*self.b,p) if dual else exterior(self.a+t*self.b,p))
               for t in range(r+1)]
            w=[sum((V[k,i]*z for i,z in enumerate(m)),sp.zeros(m[0].rows)) for k in range(r+1)]
            assert all(all(q.is_Integer for q in z) for z in w)
            self.sectors.append((dual,p,r,np.array([np.array(z,np.int64) for z in w])))

    def raw(self,t):
        return am(self.a)+arb(t)*am(self.b)

    def gaussian(self,l,h):
        mid=(l+h)/2
        M=self.raw(mid)
        C=M/M.det().root(5)
        scale=arb(3)/4
        # These endpoint checks imply the intervening Loewner inequalities.
        for t in (l,h):
            P=self.raw(t)
            chol(P-scale*M);chol(M/scale-P)
        vc,rc=11,5.0
        self.bank=[]
        for dual,p,r,W in self.sectors:
            metric=C if not dual else C.inv()
            lower=scale**2*metric
            pts,w=charges(lower,vc,rc)[p-1]
            assert len(pts)<2**24 and max(pts.shape[1]**2*int(abs(pts).max())**2*int(abs(g).max())*4 for g in W)<2**44
            axes=list(combinations(range(5),p))
            kinds=[]
            for a in (1,3):
                di=np.array([(int(a in ix)-int(4 in ix))*(1-2*dual) for ix in axes])
                kinds.append(np.stack([np.sum((pts@g)*pts*di,axis=1)*2 for g in W],axis=1))
            norm=np.stack([np.sum((pts@g)*pts,axis=1) for g in W],axis=1)
            # Aggregate identically varying polynomials over the complete Gauss enumeration.
            rows,inverse=np.unique(np.column_stack([norm,*kinds]),axis=0,return_inverse=True)
            weights=np.bincount(inverse,weights=w).astype(np.int64)
            assert int(w.sum())==int(weights.sum()) and int(w.sum())<2**50
            self.bank.append((dual,p,r,rows,weights))
        self.vc,self.rc=vc,rc

    @staticmethod
    def polynomial_ranges(rows,k,x,y):
        # Translate to the midpoint by the binomial theorem, then bound each
        # remaining monomial by the corresponding absolute radius power.
        mid=(x+y)/2;radius=(y-x)/2
        m=np.array([[comb(j,i)*mid**(j-i) if j>=i else 0 for i in range(k+1)] for j in range(k+1)])
        w=rows.reshape(len(rows),-1,k+1).astype(float)
        z=w@m
        gross=abs(w)@abs(m)
        err=np.sum(abs(z[...,1:])*radius**np.arange(1,k+1),axis=2)
        err=(err+2.**-42*np.sum(gross,axis=2)+2.**-750)*(1+2.**-44)
        return np.nextafter(z[...,0]-err,-np.inf),np.nextafter(z[...,0]+err,np.inf)

    def certify(self,l,h):
        lo,hi=self.polynomial_ranges(np.array([self.determinant]),5,l,h)
        d=arb(lo[0,0]).union(arb(hi[0,0])).root(5)
        g=[[arb(0) for _ in range(2)] for _ in range(2)]
        mass=[arb(0),arb(0)]
        for dual,p,r,rows,wt in self.bank:
            a,b=self.polynomial_ranges(rows,r,l,h)
            c,e=bounds(d**(-r))
            low=np.nextafter(np.minimum(c*a,e*a),-np.inf)
            high=np.nextafter(np.maximum(c*b,e*b),np.inf)
            if np.min(low[:,0])<.1:return None
            bins=np.frexp(low[:,0])[1]-1
            mass[p-1]+=sum(arb(int(wt[bins==j].sum()))*arb(2)**(-3*int(j))/6 for j in np.unique(bins))
            for o in (0,1):
                di=dual^o
                terms=[(0,-.25 if di else 1.),(1,1. if di else -.25)] if p==1 else [(2+di,1.)]
                for k,w in terms:
                    al,_=kernels_at(k,high[:,0]);_,br=kernels_at(k,low[:,0])
                    for j in (0,1):
                        v=signed_sum((low[:,j+1],high[:,j+1]),al[:,0],br[:,0],wt)
                        g[o][j]-=arb(w)*(arb(v[0]).union(arb(v[1])))/(6*X4*X5)
        v,p=split_upper(*mass,self.vc,self.rc)
        # Squared complementary minors equal physical squared exterior norms.
        # The generator of the actual congruence is bounded in the physical metric.
        # tr(P)tr(P^{-1}) bounds its squared condition.
        c=self.raw((l+h)/2)
        cs=(c.trace()*c.inv().trace()).sqrt()/(arb(3)/4)
        for t in (l,h):
            chol(self.raw(t)-arb(3)/4*c);chol(c/(arb(3)/4)-self.raw(t))
        tail=4*cs*6*(arb(5)/4*v+p)/(X4*X5)
        signs=[]
        for vals in g:
            rr=[x+arb(0,tail.upper()) for x in vals]
            j=max(range(2),key=lambda j:float(abs(rr[j]).lower()))
            if not (rr[j]>0 or rr[j]<0):return None
            signs.append([j,*bounds(rr[j])])
        return signs

    def run(self):
        leaves=[]
        for i in range(8):
            low=-1+i/4;high=low+.25
            for j,C in enumerate(self.ref):
                if all((C.inv()*self.raw(t)).trace()*(C*self.raw(t).inv()).trace()
                       <25+5*(arb(19)/32)**2 for t in (low,high)):
                    leaves.append([low,high,"D",j]);break
            else:
                self.gaussian(low,high)
                stack=[(low,high)]
                while stack:
                    l,h=stack.pop()
                    z=self.certify(l,h)
                    if z is not None:leaves.append([l,h,"sign",z]);continue
                    assert h-l>2**-14,(l,h)
                    mid=(l+h)/2;stack.extend([(l,mid),(mid,h)])
        leaves.sort()
        assert leaves[0][0]==-1 and leaves[-1][1]==1 and all(a[1]==b[0] for a,b in zip(leaves,leaves[1:]))
        doc=dict(cells=leaves,tally=dict(Counter(v[2] for v in leaves)))
        (OUT/"edge_direct.json").write_text(json.dumps(doc,separators=(",",":"))+"\n")
        print(doc["tally"],min(min(abs(t) for t in row[1:]) for z in leaves if z[2]=="sign" for row in z[3]),flush=True)


if __name__=="__main__":
    ctx.prec=148
    Edge().run()
