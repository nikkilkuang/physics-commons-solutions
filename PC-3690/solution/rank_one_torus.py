"""Directed comparison over a four-shear torus and a closed Levi-shape cell."""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
from math import gcd
from pathlib import Path

from flint import arb,ctx
import numpy as np
import sympy as sy

from ambient import bounds
from certify import CFP,PI,X2,X3,X4,X5,XI2DER,ceil_upper,integer_multiple
from flat_support import REF
from lines import ball,key,levi,rank_shells
from optimize import integer_reduce
from rank_one_shapes import OUT,integer_rows
from reduce_search import exact_vectors
from shear_rank_one import complement

LEFT=Fraction(39,32)
RIGHT=Fraction(11313,8000)


def signed_line(v):
    s=next(int(k) for k in v if k)
    return tuple(int(x) if s>0 else -int(x) for x in v)


def automorphisms(A):
    m=np.array(A,dtype=np.int64);cap=int(max(A.diagonal()))
    vectors=np.array([v for _,v in exact_vectors(integer_rows(A),cap)],np.int64)
    v=np.vstack((vectors,-vectors))
    assert int(abs(m).max())*int(abs(v).max())**2*16<2**58
    G=(v@m)@v.T
    choices=[np.flatnonzero(np.diag(G)==m[i,i]) for i in range(4)]
    result=[]
    def add(indices):
        j=len(indices)
        if j==4:
            U=v[indices].T.copy();assert np.array_equal(U.T@m@U,m)
            result.append(U);return
        nxt=choices[j]
        for k,i in enumerate(indices):nxt=nxt[G[i,nxt]==m[k,j]]
        for idx in nxt:add(indices+[idx])
    add([])
    return np.stack(result)


def packet(i,cut,maxdelta):
    shapes=json.loads((OUT/'shapes.json').read_text())
    A=sy.Matrix(shapes[i]['raw'])
    C=1/ball(A.det()).root(4)
    ucap=ceil_upper((arb(cut)/(2*PI))**2*ball(RIGHT)**(arb(5)/4)*ball(maxdelta).exp()/C)
    frequencies=list(exact_vectors(integer_rows(A),ucap))
    aut=automorphisms(A)
    rep={};ternaries=[];rows=[]
    for q,v in sorted(frequencies):
        g=gcd(*v);u=tuple(a//g for a in v)
        if u not in rep:
            j=len(ternaries)
            for t,U in enumerate(aut):
                w=signed_line(U@np.asarray(u));rep.setdefault(w,(j,t))
                assert rep[w][0]==j
            x=sy.Matrix(u)
            W=sy.Matrix(complement(u))
            assert abs(x.row_join(W).det())==1
            Mraw=(x.T*A*x)[0]*W.T*A*W-W.T*A*x*x.T*A*W
            U=sy.Matrix(integer_reduce(np.asarray(Mraw,float))[1])
            assert abs(U.det())==1
            M=U.T*Mraw*U
            length=levi(3,1,4,key(M))/(C**2*ball(M.det()).root(3))**2
            ternaries.append(dict(u=u,complement=integer_rows(W),basis=integer_rows(U),
                                  gram=integer_rows(M),epstein=list(bounds(length))))
        j,k=rep[u]
        rows.append([v,q,g,j,k])
    minimum=min(q for q,_ in frequencies)
    vc,rc=14,6
    vs=[];ps=[]
    for raw in (A,integer_multiple(A.inv())):
        v,p,s,_=rank_shells(raw,vc,rc)
        vs.append(dict(gram=integer_rows(raw),shells=sorted(v.items())))
        ps.append(sorted(p.items()))
    return dict(index=i,labels=shapes[i]['labels'],gram=integer_rows(A),cut=cut,maximum_radius=str(maxdelta),
                raw_cutoff=ucap,raw_minimum=minimum,automorphisms=aut.tolist(),ternaries=ternaries,rows=rows,
                vector_shells=vs,plane_shells=ps,vector_levi=[list(bounds(levi(4,1,5,key(raw)))) for raw in (A,A.inv())])


def J(x,s):
    return x.gamma_upper(arb(s))/x**s


def constant_floor(scale,p,r,lo,hi):
    """Lower bound for scale*exp(-p*x) + r*x on the log interval."""
    assert scale>0 and p>0 and r>0
    if p*scale*lo**(-p)<=r:
        return scale*lo**(-p)+r*lo.log()
    if p*scale*hi**(-p)>=r:
        return scale*hi**(-p)+r*hi.log()
    return (r/p)*(1+(p*scale/r).log())


def rank_four_hat(dic,delta):
    # At n=4 the two vector correction terms of the binary split combine
    # to (2/3) times a self-dual vector numerator of constant term -1.
    value=-X2*(arb(1)/4+CFP)-XI2DER-arb(2)/3
    for side,(v,planes) in enumerate(zip(dic['vector_shells'],dic['plane_shells'])):
        scale=1/ball(sy.Matrix(v['gram']).det()).root(4)
        dil=scale*delta.exp()
        for q,n in v['shells']:
            value+=arb(2)*n/3*J(PI*dil*q,1)
        for q,n in planes:
            a=arb(q).sqrt()*dil
            value+=2*int(n)*J(2*PI*a,-1 if side else 3)/a
    return (value/(X4*X3)).lower()


@lru_cache(None)
def dsum(g,k):
    return sum((arb(d)**(-k) for d in range(1,g+1) if g%d==0),arb(0))


@lru_cache(None)
def grid_data(N,K):
    assert 2<=N<=64 and N&(N-1)==0 and 0<K<N//2
    d=N-K-1
    w=[(arb(2)/(d+2)).sqrt()*(PI*(j+1)/(d+2)).sin() for j in range(d+1)]
    rho=[sum((w[j]*w[j+n] for j in range(d+1-n)),arb(0)) for n in range(K+1)]
    assert all(z>0 for z in rho)
    rev=np.array([int(f'{j:0{N.bit_length()-1}b}'[::-1],2) for j in range(N)])
    omega={}
    for n in (2**i for i in range(1,N.bit_length())):
        z=[]
        for k in range(n//2):
            x=2*PI*k/n;r=x.cos();s=-x.sin()
            a,b=float(r.mid()),float(s.mid())
            assert abs(r-arb(a))+abs(s-arb(b)) < arb(2)**-50
            z.append(complex(a,b))
        omega[n]=np.asarray(z)
    return rho,rev,omega


def fft_enclosure(grid,mass,uncert,rev,omega):
    # The permutation and butterflies are explicit. Each output is a sum
    # over disjoint input supports at every stage of the transform.
    N=len(rev)
    X=grid
    for axis in range(4):
        a=np.ascontiguousarray(np.moveaxis(X,axis,-1)[...,rev])
        for n,w in omega.items():
            view=a.reshape(*a.shape[:-1],N//n,n)
            left=view[...,:n//2].copy();right=view[...,n//2:]*w
            view[...,:n//2]=left+right;view[...,n//2:]=left-right
        X=np.moveaxis(a,-1,axis)
    guard=arb(2)**-41*(1+mass)+uncert
    assert np.isfinite(X).all()
    return X.real,guard


def fft_lower(grid,mass,uncert,rev,omega):
    values,guard=fft_enclosure(grid,mass,uncert,rev,omega)
    return (arb(float(values.min()))-guard).lower()


class Torus:
    def __init__(self,dic,delta,N,K):
        self.d=dic;self.delta=ball(delta)
        assert 0<=delta<=Fraction(dic['maximum_radius'])
        self.scale=1/ball(sy.Matrix(dic['gram']).det()).root(4)
        self.vec=[arb(l)*(arb(-5)*self.delta/2).exp() for l,_ in dic['vector_levi']]
        self.hat=rank_four_hat(dic,self.delta)
        self.weight=8*PI**2/(3*arb(5).zeta())
        self.rho,self.rev,self.omega=grid_data(N,K);self.N=N;self.K=K
        rank3=[(arb(l)*(-4*self.delta).exp(),arb(h)*(4*self.delta).exp()) for l,h in
               (t['epstein'] for t in dic['ternaries'])]
        self.norm=[];self.slots=[];self.phases=[];self.autocorr=[]
        unique=sorted({r[1] for r in dic['rows']})
        self.norm=[2*PI*(self.scale*k).sqrt() for k in unique]
        idx={q:j for j,q in enumerate(unique)}
        # Combine equal frequencies only in the bound for the total mass.
        self.totals=[[arb(0),arb(0)] for _ in unique]
        for v,q,g,j,_ in dic['rows']:
            first=self.weight*dsum(g,1)
            second=self.weight*dsum(g,3)/(2*PI)
            k=idx[q]
            self.totals[k][0]+=first;self.totals[k][1]+=second*rank3[j][1]
            if max(map(abs,v))>K:continue
            self.phases.append(v)
            self.slots.append((k,first,second*rank3[j][0]))
            self.autocorr.append(1/np.prod([self.rho[abs(x)] for x in v]))
        self.phases=np.asarray(self.phases,dtype=np.int64)
        qmin=self.scale*dic['raw_minimum']*(-self.delta).exp()
        self.short_z=2*PI*ball(RIGHT)**(-arb(5)/8)*qmin.sqrt()
        self.plane=arb(3).sqrt()*qmin/2

    def tail(self):
        t=arb(self.d['cut']);s=self.short_z
        assert (-arb(1)).exp()*(1+1/t)**5 < arb(1)/2
        count=(1+2*(t+1)/s)**4/2
        z=2*count*self.weight*(-t).exp()
        return [z*(t+1)/s, z*arb(3).zeta()*(arb(65)/2)/self.plane**4*(t+2)/(2*PI)]

    def coefficients(self,lo,hi):
        a,b=ball(lo),ball(hi)
        # Lower constant terms for the vector and plane objectives.
        R1=1/(2*X5);R3=X2/(2*X4*X5)
        T1=constant_floor(self.vec[1],arb(5)/8,R1,a,b)
        T3=constant_floor(self.vec[0],arb(15)/8,R3/2,a,b)+X3/X5*self.hat
        zmin=b**(-arb(5)/8)*(-self.delta/2).exp()
        zmax=a**(-arb(5)/8)*(self.delta/2).exp()
        upper=self.tail();low=[]
        for z,co in zip(self.norm,self.totals):
            v=z*zmin;u=z*zmax
            ev=(-v).exp();eu=(-u).exp()
            low.append((eu,(1+u)*eu))
            upper[0]+=ev*co[0];upper[1]+=(1+v)*ev*co[1]
        bases=[T3-upper[1],arb(5).zeta()*(T1-upper[0]+PI*(T3-upper[1])/15)]
        coeff=[[],[]]
        for k,f,g in self.slots:
            a1,a3=f*low[k][0],g*low[k][1]
            coeff[0].append(a3.lower());coeff[1].append((arb(5).zeta()*(a1+PI*a3/15)).lower())
        return bases,coeff,[T1,T3],upper

    def bound(self,lo,hi):
        bases,coeff,constants,upper=self.coefficients(lo,hi)
        res=[];interpolated=[]
        for o,ells in enumerate(coeff):
            scaled=[x*y for x,y in zip(ells,self.autocorr)]
            centers=np.array([float(u.mid()) for u in scaled]);errors=sum((abs(u-arb(m)) for u,m in zip(scaled,centers)),arb(0))
            G=np.zeros((self.N,)*4,dtype=np.complex128)
            assert len({tuple(k) for k in self.phases%self.N})==len(ells)
            G[tuple((self.phases%self.N).T)]=centers/2
            G[tuple((-self.phases%self.N).T)]=centers/2
            m=fft_lower(G,sum(map(abs,scaled),arb(0)),errors,self.rev,self.omega)
            v=bases[o]+sum(ells,arb(0))+m
            res.append(bounds(v)[0]);interpolated.append(bounds(m)[0])
        return dict(lo=str(lo),hi=str(hi),lower=res,grid_min=interpolated,
                    constant_lower=[bounds(t)[0] for t in constants],mass_upper=list(map(lambda u:bounds(u)[1],upper)))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['prepare','run']);ap.add_argument('indices',type=int,nargs='*')
    ap.add_argument('--cut',type=int,default=28);ap.add_argument('--max-radius',type=Fraction,default=Fraction(1,16))
    ap.add_argument('--radius',type=Fraction,default=Fraction(0));ap.add_argument('--grid',type=int,default=16)
    ap.add_argument('--K',type=int,default=4);ap.add_argument('--maxdepth',type=int,default=8)
    ap.add_argument('--excess',type=float,nargs=2,default=[0.,0.])
    a=ap.parse_args();ctx.prec=144;shapes=json.loads((OUT/'shapes.json').read_text())
    for i in a.indices or range(len(shapes)):
        file=OUT/f'packet_{i}.json'
        if a.action=='prepare':
            d=packet(i,a.cut,a.max_radius);file.write_text(json.dumps(d,separators=(',',':'))+'\n')
            print(i,d['labels'],len(d['rows']),len(d['ternaries']),len(d['automorphisms']),flush=True);continue
        d=json.loads(file.read_text());tor=Torus(d,a.radius,a.grid,a.K)
        cells=[];stack=[(LEFT,RIGHT,0)]
        while stack:
            l,h,depth=stack.pop()
            record=tor.bound(l,h)
            if depth<a.maxdepth and not all(np.array(record['lower'])>REF+a.excess):
                m=(l+h)/2;stack.extend(((m,h,depth+1),(l,m,depth+1)))
            else:cells.append(record)
        out=dict(shape=i,radius=str(a.radius),N=a.grid,K=a.K,terms=len(tor.slots),cells=cells,requested_excess=a.excess)
        tag=f'{a.radius.numerator}_{a.radius.denominator}_{a.grid}_{a.K}_{a.maxdepth}'
        if any(a.excess):tag+='_'+('_'.join(map(str,a.excess)))
        (OUT/f'cover_{i}_{tag}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
        print(i,d['labels'],len(cells),np.min([r['lower'] for r in cells],axis=0),flush=True)
