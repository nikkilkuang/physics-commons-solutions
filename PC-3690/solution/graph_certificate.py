"""Directed replay of an A5 perfect-chart witness with the 31 forced graph cuts."""
import argparse,json
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import ceil
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx

from ambient import bounds
from certify import PI
from flat_support import DATA
from polar_cells import BoxProof
from polar_proof import exact_bern
from verify_spectral import A


def frac(x):return Q(str(x))


def down(x,den=1<<48):
    return Q(int((x*den).lower().floor().unique_fmpz()),den)


@lru_cache(None)
def cut_groups():
    # One representative of each complement pair, sorted exactly as in the proposal.
    groups={}
    edge=list(combinations(range(6),2))
    for s in range(1,32):
        n=s.bit_count();j=(s&3).bit_count()
        k=tuple(sorted(((n,j),(6-n,2-j))))
        if k not in groups:groups[k]=[0,min(n,6-n),int(j==1),[Q(0)]*3]
        row=groups[k];row[0]+=1
        weights=[0]*3
        for i,j in edge:
            g=0 if j<2 else 1 if i<2 else 2
            if ((s>>i)^(s>>j))%2:weights[g]+=1
        for i,n in enumerate((1,8,6)):row[3][i]+=Q(weights[i],n)
    return [(n,k,paired,[b/n for b in co]) for n,k,paired,co in groups.values()]


def append_gauss(rows,forms,powers,target,z):
    vals=[sum(c*x for c,x in zip(f,z)) for f in forms]
    deg=sum(powers)
    prod=Q(1)
    for v,m in zip(vals,powers):prod*=v**m
    vector=[sum(Q(m)*f[i]/v for f,m,v in zip(forms,powers,vals)) for i in range(3)]
    rhs=down(deg*A(target/prod).root(deg))
    rows.append((vector,rhs))


def gates(l,h,q):
    rows=[]
    for i,n in enumerate((1,8,6)):
        s=[Q(i==j) for j in range(3)];rows.append((s,Q(0)));rows.append(([-z for z in s],-n/l))
    rows.extend([([-1,-1,-1],-5/l),([1,1,1],down(arb(5)/2*arb(6).root(5))),
                 ([1,Q(1,4),0],1/h)])
    for n,k,p,m in cut_groups():rows.append((m,q))
    forms=[[2,Q(1,2),0],[0,Q(1,4),Q(2,3)],[0,Q(3,4),0]]
    fused=[[0,Q(1,4),0],forms[1]]
    for x in (Q(2,100),Q(23,100),Q(45,100),Q(68,100)):
        for y in (1,Q(165,100),Q(22,10),Q(28,10)):
            for z in (Q(8,10),Q(14,10),2):
                v=x,y,z
                append_gauss(rows,forms,[1,3,1],Q(6),v)
                append_gauss(rows,fused,[1,3],l,v)
    return rows


def exact_lp(co,l,h,q):
    ineq=gates(l,h,q)
    a,bb=zip(*ineq);par=linprog(np.array(co,float),A_ub=-np.array(a,float),b_ub=-np.array(bb,float),
                                  bounds=[(None,None)]*3,method='highs')
    if not par.success:raise ArithmeticError(par.message)
    dual=[Q(max(0,round(-v*(1<<26))),1<<26) for v in par.ineqlin.marginals]
    residual=[t-sum(w*row[i] for w,row in zip(dual,a) if w) for i,t in enumerate(co)]
    z=sum(w*d for w,d in zip(dual,bb) if w)+sum(min(Q(0),t)*n/l for t,n in zip(residual,(1,8,6)))
    return z,[(j,str(x)) for j,x in enumerate(dual) if x]


class Curves:
    def __init__(self,proof,q,rlo,mesh):
        self.m=proof;self.q=q
        ds=proof.residual[1-proof.o];self.S=proof.S
        top=5/rlo
        edges={q,min(5/rlo,10/rlo-5*q),min(5/rlo,10/rlo-4*q),min(5/rlo,10/rlo-3*q),top}
        edges.update(Q(i,mesh) for i in range(int(q*mesh)+1,ceil(top*mesh)))
        self.edges=sorted(edges)
        A2=[]
        for j,d in enumerate(ds):
            c=d.dilation(j+1)
            A2.append(c.dilation(j+1).plus(c.scale(-1)))
        self.endpoints=[]
        for v in self.edges:
            a=A(v);col=[arb(0) for _ in ds]
            for n in (1,2,3):
                x=PI*n*n*a;wt=(-x).exp()
                l,h=bounds(x)
                for j,d in enumerate(ds):col[j]+=wt*d.range(l,h)/a**j
            self.endpoints.append(col)
        self.curves=[]
        for a,b in zip(self.edges,self.edges[1:]):
            low=A(a);c=A(b);col=[arb(0) for _ in ds]
            for n in (1,2,3):
                x=PI*n*n*low;y=PI*n*n*c;wt=(-x).exp()
                l,h=bounds(x)[0],bounds(y)[1]
                for j,d in enumerate(A2):col[j]+=wt*abs(d.range(l,h)).upper()/low**(j+2)
            self.curves.append([down(-d*(c-low)**2/8) for d in col])

    def intercepts(self,rlo,rhi,slopes,groups=None):
        S=self.S
        coeff=[exact_bern(1/A(rhi),1/A(rlo),i,S) for i in range(S+1)]
        vals=[[],[]]
        for ds in self.endpoints:
            vals[0].append(down(ds[0]))
            vals[1].append(min(down(sum(x*y for x,y in zip(ds,g))) for g in coeff))
        loss=[[e[0] for e in self.curves],
              [sum(x/rlo**j for j,x in enumerate(e)) for e in self.curves]]
        res=[]
        for (n,k,p,m),slope in zip(cut_groups() if groups is None else groups,slopes,strict=True):
            top=min(5/rlo,10/rlo-(6-k)*self.q)
            minima=[]
            for j,(a,b) in enumerate(zip(self.edges,self.edges[1:])):
                if a>top:break
                low=min(vals[p][j]-slope*a,vals[p][j+1]-slope*b)+loss[p][j]
                # All actual cut residuals are nonnegative under the sign proof.
                low=max(low,min(-slope*a,-slope*b))
                minima.append(low)
            res.append(min(minima))
        return res


def marked(proof,l,h):
    r=proof.combination(proof.o,[arb(1)]*(proof.S+1))
    d=r.dilation(1);dd=d.dilation(1).plus(d.scale(-1))
    vals=[]
    for q in (l,h):
        z=proof.constant
        for n in (1,2,3):
            x=PI*A(q)*n*n;z+=(-x).exp()*r.range(*bounds(x))
        vals.append(z.lower())
    curv=arb(0)
    for n in (1,2,3):
        x=PI*A(l)*n*n;y=PI*A(h)*n*n
        curv+=(-x).exp()*abs(dd.range(bounds(x)[0],bounds(y)[1])).upper()/A(l)**2
    return down(min(vals)-curv*A(h-l)**2/8)


def cert(record,mesh=128,pieces=8,sign=True):
    m=BoxProof(record)
    lo,hi,q=map(frac,(record['lo'],record['hi'],record['other']))
    assert q==Q(39,32) and Q(39,32)<=lo<=hi<=Q(21,16)
    signs=[m.signs(s) for s in range(4)] if sign else []
    curve=Curves(m,q,lo,mesh)
    # The sampled intercepts are never trusted. Keep only the seven slopes.
    slopes=[frac(t[1]) for t in record['lines'][:7]]
    fam=cut_groups()
    co=[sum(n*b*a[j] for b,(n,k,p,a) in zip(slopes,fam)) for j in range(3)]
    rows=[]
    for j in range(pieces):
        l=lo+(hi-lo)*j/pieces;h=lo+(hi-lo)*(j+1)/pieces
        ints=curve.intercepts(l,h,slopes);base=marked(m,l,h)
        z,du=exact_lp(co,l,h,q);value=base+z+sum(n*v for v,(n,*_) in zip(ints,fam))
        rows.append(dict(l=str(l),h=str(h),intercepts=list(map(str,ints)),Farkas=du,marked=str(base),lower=bounds(A(value))[0]))
    return dict(signs=signs,mesh=mesh,pieces=rows,minimum=min(t['lower'] for t in rows))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('record',type=Path);p.add_argument('--mesh',type=int,default=128)
    p.add_argument('--pieces',type=int,default=8);p.add_argument('--no-sign',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args();z=json.loads(a.record.read_text());ctx.prec=160;t=perf_counter()
    res=cert(z,a.mesh,a.pieces,not a.no_sign);res['seconds']=perf_counter()-t;res['proposal']=a.record.name
    if a.out:a.out.write_text(json.dumps(res,indent=2)+'\n')
    print(a.record.name,res['minimum'],res['seconds'],flush=True)
