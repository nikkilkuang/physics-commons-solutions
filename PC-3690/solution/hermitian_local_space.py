"""Local-minimum geometry and integral shear mirrors on the four-dimensional charts."""
from functools import lru_cache
from itertools import product
import json

import numpy as np
import sympy as sy
from flint import arb

from ambient import bounds
from flat_support import DATA,saturated_basis
from four_charts import action,box_bounds
from hermitian_local_jets import HermitianJets,iv
from lines import ball
from critical_three_cover import read
from four_cover import RADIUS


@lru_cache(8)
def automorphisms(raw,n):
    K=sy.Matrix(n,n,raw)
    if n==1:return [sy.eye(1),-sy.eye(1)]
    return [m for x in product((-1,0,1),repeat=n*n) for m in [sy.Matrix(n,n,x)]
            if abs(m.det())==1 and m.T*K*m==K]


def affine_mirrors(c):
    r=c.r;t=c.t;B=c.b;Bi=B.inv()
    S=sy.Matrix.hstack(*(h.reshape(r*r,1) for h in c.units));p=list(S.T.rref()[1])
    I=sy.eye(t);M2=S[p,:].inv()
    ring=automorphisms(tuple(c.blocks[0]),r)
    offsets={a:sum((j*x for j,x in zip(a,c.units)),sy.zeros(r)) for a in product(range(-2,3),repeat=t)}
    tests={};coords=list(product(*zip(c.box[0,c.n:],c.box[1,c.n:])))
    for g in ring:
        for h in ring:
            F=sy.Matrix.hstack(*((g.inv()*u*h).reshape(r*r,1) for u in c.units))
            L=M2*F[p,:]
            if S*L!=F or L==I or L*L!=I:continue
            for a,C in offsets.items():
                ident=(tuple(map(int,L)),a)
                if ident in tests or (L+I)*sy.Matrix(a)!=sy.zeros(t,1):continue
                K=np.array(I-L,int)
                # The affine fixed space must meet the initial shear box.
                v=np.asarray(coords)@K.T-np.asarray(a)
                if np.any(v.min(0)>1e-8) or np.any(v.max(0)<-1e-8):continue
                choices=[automorphisms(tuple(b),b.rows) for b in c.blocks[2:]]
                for tail in product(*choices):
                    W=sy.diag(g,h,*tail)*(sy.eye(5)+action(C))
                    U=Bi*W*B
                    if all(z.is_Integer for z in U):
                        assert abs(U.det())==1
                        tests[ident]=dict(linear=L.tolist(),offset=list(a),U=U.tolist())
                        break
    return list(tests.values())


class Region(HermitianJets):
    def __init__(self,i,j):
        raw=json.loads((DATA/'four_factors.json').read_text())[i]
        super().__init__(raw,j);self.family=i
        for du in range(2):
            B=self.b.inv().T if du else self.b;sg=1-2*du
            base=0
            for k,block in enumerate(self.blocks):
                r=block.rows;vv=list(range(base,base+r));base+=r
                if k==(0 if du else 1):continue
                other=B[[j for j in range(5) if j not in vv],:]
                Z=saturated_basis(other.T*other,r);C=B[vv,:]*Z
                G=C.T*(block.inv() if du else block)*C
                vals=[(v.T*G*v)[0] for u in product(range(-3,4),repeat=r) if any(u) for v in [sy.Matrix(u)]]
                shortest=min(vals);scale=self.scale**sg
                row=tuple(map(int,sg*self.slopes[k]))
                self.bounds_poly.append((row,bounds((arb(9)/(8*scale*ball(shortest))).log())[0]))
        self.pm=np.array([w for w,z in self.bounds_poly],float);self.pb=np.array([z for w,z in self.bounds_poly])
        self.box[:,:self.n]=box_bounds(self.bounds_poly,self.n)
        self.mirrors=affine_mirrors(self) if np.all(self.box[0]<=self.box[1]) else []
        self.mir=[]
        self.shear_cuts=[]
        if self.t==1:vertices=sy.Matrix([[sy.Rational(-1,2)],[sy.Rational(1,2)]])
        elif self.omega:vertices=sy.Matrix([[2,1],[1,2],[-1,1],[-2,-1],[-1,-2],[1,-1]])/3
        else:vertices=sy.Matrix(list(product((-1,1),repeat=2)))/2
        objective=sy.Matrix([-17,-3][:self.t])
        for w in self.mirrors:
            L=sy.Matrix(w['linear']);o=sy.Matrix(w['offset']);cols=(sy.eye(self.t)-L).columnspace()
            self.mir.append((np.asarray(L,int),np.asarray(o,int).ravel(),np.array([np.asarray(v,int).ravel() for v in cols])))
            if not any(o) and set(map(tuple,(vertices*L.T).tolist()))==set(map(tuple,vertices.tolist())):
                row=list(map(int,(objective.T*(L-sy.eye(self.t)))))
                if any(row) and row not in self.shear_cuts:self.shear_cuts.append(row)
        if self.shear_cuts:
            bound=[(tuple(r),0.) for r in self.shear_cuts]
            for k in range(self.t):
                for sig in (1,-1):
                    row=tuple(sig*int(i==k) for i in range(self.t))
                    bound.append((row,float(self.box[0,self.n+k] if sig==1 else -self.box[1,self.n+k])))
            self.box[:,self.n:]=box_bounds(bound,self.t)
        self.short=self.packet(self.box.mean(0),True,1.85,3.)
        self.marks=[]
        for file in sorted((DATA/'four_covers').glob(f'chart_{i:02d}_{j:02d}_*.json.gz')):
            for row in read(file)['centers']:
                if row not in self.marks:self.marks.append(row)

    def short_exit(self,l,h):
        for slot,(lab,wt,_,_,c,_) in enumerate(self.short):
            row=(lab,np.abs(lab),bounds(c),wt,None)
            _,hi=self.enclose(row,self.factors(slot,l,h,0))
            up=float(hi[:,0].min())
            if up <= (9/8 if slot<2 else 1.):
                q=int(np.argmin(hi[:,0]));return ['short',slot,lab[q].astype(int).tolist(),up]
        return None

    def geometry(self,l,h):
        z=self.outside(l,h)
        if z:return z
        # The reduced repeated binary/Hermitian basis has second squared
        # diagonal no smaller than its first: exp(b-a)+|X|^2 >= 1.
        phases=[iv(x,y) for x,y in zip(l[self.n:],h[self.n:])]
        for k,c in enumerate(self.shear_cuts):
            if sum(z*v for z,v in zip(c,phases))<0:return ['symmetry',k]
        upper=sum(q*q for q in phases)
        if self.omega:upper-=phases[0]*phases[1]
        if (arb(h[1])-arb(l[0])).exp()+upper<1:return ['order']
        k,d=self.distance(l,h)
        if d<RADIUS:return ['D',k,d]
        return self.short_exit(l,h)

    def mirror_hull(self,l,h,j):
        L,o,V=self.mir[j];I=np.eye(self.t,dtype=int);v=(I+L)
        lo=l.copy();hi=h.copy();x=[iv(a,b) for a,b in zip(l[self.n:],h[self.n:])]
        for k,row in enumerate(v):
            a,b=bounds((sum(int(a)*z for a,z in zip(row,x))+int(o[k]))/2)
            lo[self.n+k]=min(lo[self.n+k],a);hi[self.n+k]=max(hi[self.n+k],b)
        return lo,hi,V


@lru_cache(6)
def model(i,j):
    return Region(i,j)
