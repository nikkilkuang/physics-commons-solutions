"""Rational vertex replay and independent charge supports on the D4-section tori."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
import gzip
import json
from math import gcd,prod

import numpy as np
import sympy as sp
from flint import arb

from ambient import bounds,wedge
from binary_support import am
from box_charges import enumerate_box
from certify import PI,X4,X5,X2,CFP,XI2DER
from ewald import compound
from flat_support import DATA
from four_section_torus import DIR,ROOT,halves,SCALE
from lines import ball

ALT=2**38
DEN=128
IDX=list(combinations(range(5),2))
D=sp.eye(5)
for i in range(4):D[i+1,i]=-1
D[:,4]=sp.Matrix([0,0,0,1,1]);D=D.T*D
B=sp.eye(5);B[:4,3]=sp.ones(4,1)/2
B0=[B,B.inv().T]


def input_gram(point,du):
    a,*x=map(lambda z:sp.Rational(float(z)),point)
    N=sp.eye(5);N[:4,4]=sp.Matrix(x)
    G=(N*B).T*sp.diag(a,a,a,a,4/a**4)*(N*B)
    return G.inv() if du else G


@lru_cache(128)
def packet(anchor):
    # Pivots and Pluecker rows follow the coordinate-box enumeration. The
    # two production sets instead came from bases reduced by Gauss.
    sets=[]
    for du in (0,1):
        G=input_gram(anchor,du);U,rows=enumerate_box(am(G),8.,3.6)
        for p,(z,w) in enumerate(rows,1):
            T=U if p==1 else compound(U)
            assert z.shape[1]*int(abs(z).max())*int(abs(T).max())<2**32
            Z=z@T.T
            if p==1:
                A=Z[:,:,None]*Z[:,None,:]
            else:
                A=np.zeros((len(Z),5,5),np.int64)
                for k,(i,j) in enumerate(IDX):A[:,i,j]=Z[:,k];A[:,j,i]=-Z[:,k]
            sets.append((A,w))
    return sets


@lru_cache(2)
def kernel_table():
    den=1/(X4*X5)
    tab=np.zeros((4,24*DEN+1,2,2),np.int64)
    # Constants rounded *again* to an exact, common dyadic denominator.
    c1=(-arb(1)/5-CFP)/X5
    c3=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)*den
    off=np.array([int((v*(4*ALT)).lower().floor().unique_fmpz()) for v in [c3,arb(5).zeta()*(c1+PI*c3/15)]*2],np.int64)
    for j in range(DEN//2,24*DEN+1):
        q=arb(j)/DEN;x=PI*q;y=2*PI*q.sqrt()
        def J(t,z):return z.gamma_upper(arb(t))/z**arb(t)
        for du in (0,1):
            for p in (1,2):
                if p==1:
                    if j<DEN:continue
                    s=0 if du else 2.5
                    one=J(s,x)/X5;da=PI*J(s+1,x)/X5
                    u,v=(1.5,1.) if du else (1.,1.5)
                    three=(J(u,x)-J(v,x)/4)*den;b=PI*(J(u+1,x)-J(v+1,x)/4)*den
                else:
                    m=4 if du else -1;one=da=arb(0)
                    three=2*J(m,y)/q.sqrt()*den
                    b=(J(m,y)+y*J(m+1,y))/(q*q.sqrt())*den
                w=arb(5).zeta()*(one+PI*three/15);db=arb(5).zeta()*(da+PI*b/15)
                for o,(v,h) in enumerate(((three,b),(w,db))):
                    A=(v+p*q*h)*ALT;B=h*(q.sqrt() if p==2 else 1)*ALT
                    tab[2*(p-1)+du,j,o]=int(A.lower().floor().unique_fmpz()),int(B.upper().ceil().unique_fmpz())
    assert tab.min()>=0
    return off,tab


def separate(anchor,center):
    C,tab=kernel_table();C=C.copy();slopes=np.zeros((4,2,5,5),np.int64)
    for du in (0,1):
        # Different proxy and a rational positive-definiteness check.
        G=input_gram(center,du);K=np.array([[int(round(t*256)) for t in r] for r in G.tolist()],np.int64)
        mat=sp.Matrix(K);assert all(mat[:j,:j].det()>0 for j in range(1,6))
        coef=np.zeros((4,5,5),np.int64)
        for p in (1,2):
            A,w=packet(anchor)[2*du+p-1];amax=int(abs(A).max());kmax=int(abs(K).max())
            assert 625*kmax*kmax*max(1,amax)**2<2**59
            if p==2:
                T=(A@K)@A.transpose(0,2,1);twice=np.einsum('nij,ij->n',T,K);assert np.all(twice%2==0)
                Q=twice//2
            else:T=A;Q=np.einsum('nij,ij->n',A,K)
            assert np.all(Q>0) and int(Q.max())*DEN<2**61
            ix=np.maximum(DEN if p==1 else DEN//2,(Q*DEN)//(256**p))
            use=ix<=24*DEN;ids=ix[use];T=T[use];wt=w[use];q=Q[use]
            if p==2:
                rden=1024
                while int(q.max())*rden**2>=2**59:rden//=2
                t=q*rden**2;s=np.floor(np.sqrt(t.astype(float))).astype(np.int64)
                s-=s*s>t;s+=(s+1)**2<=t
                assert np.all(s*s<=t) and np.all(t<(s+1)**2) and s.min()>0
            for reverse in (0,1):
                k=2*(p-1)+(du^reverse)
                for o in (0,1):
                    intercept=tab[k,ids,o,0];beta=tab[k,ids,o,1]
                    if p==2:
                        assert int(beta.max())*rden+int(s.max())<2**62
                        beta=(beta*rden+s-1)//s
                    idx=2*reverse+o
                    assert int(wt.max())*int(max(intercept.max(),beta.max()))<2**58
                    a=intercept*wt;b=beta*wt
                    assert sum(map(int,a))*4+int(C.max())<2**60
                    C[idx]+=4*a.sum()
                    assert sum(map(int,b))*int(abs(T).max())+int(abs(coef).max())<2**61
                    coef[idx]+=np.einsum('n,nij->ij',b,T)
        P=np.array(2*B0[du],np.int64);assert 25*int(abs(P).max())**2*int(abs(coef).max())<2**61
        slopes[:,du]=P@coef@P.T
    return C,slopes


def integer_polys(T):
    # Reconstruct each quadratic by integer evaluations of squared row lengths.
    out=[]
    for positive,inverse in T.tolist():
        def at(x):
            I=sp.eye(5);I[:4,4]=sp.Matrix(x)
            w=I*sp.Matrix(positive)*I.T
            Z=I.inv().T;v=Z*sp.Matrix(inverse)*Z.T
            return np.array([int(w[:4,:4].trace()),int(w[4,4]),int(v[:4,:4].trace()),int(v[4,4])],dtype=object)
        z=at([0]*4);linear=[];quad=[];eye=np.eye(4,dtype=int)
        for i in range(4):
            pp=at(eye[i]);mm=at(-eye[i]);linear.append((pp-mm)//2)
            quad.append((pp+mm)//2-z)
        mixed=[at(eye[i]+eye[j])-z-linear[i]-linear[j]-quad[i]-quad[j] for i,j in combinations(range(4),2)]
        out.append(np.array([z,*linear,*quad,*mixed],dtype=object))
    return np.array(out,dtype=object)


def direct_poly(T):
    # Exact algebraic coefficient form of integer_polys, used on the full census.
    P=np.empty((len(T),15,4),dtype=object);P[:]=0
    for o in range(len(T)):
        plus,minus=T[o]
        P[o,0]=[sum(int(plus[k,k]) for k in range(4)),int(plus[4,4]),sum(int(minus[k,k]) for k in range(4)),int(minus[4,4])]
        for i in range(4):
            P[o,1+i]=[2*int(plus[i,4]),0,0,-2*int(minus[i,4])]
            P[o,5+i]=[int(plus[4,4]),0,0,int(minus[i,i])]
        for k,(i,j) in enumerate(combinations(range(4),2)):
            P[o,9+k,3]=2*int(minus[i,j])
    return P


@lru_cache(8192)
def mon(x0,x1):
    coords=list(product(*zip(map(F,x0),map(F,x1))))
    d=max(t.denominator for x in coords for t in x);assert d&(d-1)==0
    vals=[]
    for x in coords:
        v=[int(z*d) for z in x]
        vals.append([d*d,*[z*d for z in v],*[z*z for z in v],*[v[i]*v[j] for i,j in combinations(range(4),2)]])
    return np.array(vals,dtype=object),d


def lower_at_corners(lo,hi,C,T,scale):
    P=direct_poly(T);M,d=mon(tuple(lo[1:]),tuple(hi[1:]))
    Z=M@P;low=[None]*len(T)
    for a in map(F,[lo[0],hi[0]]):
        r=a.numerator;s=a.denominator;den=4*r**4*s**4
        W=np.array([4*r**5*s**3,16*s**8,4*r**3*s**5,r**8],dtype=object)
        maxima=(Z@W).max(axis=1)
        for i,b in enumerate(maxima):
            q=F(int(C[i])*den*d*d-int(b),scale*den*d*d)
            low[i]=q if low[i] is None else min(low[i],q)
    return low


def validate_mark(record,lo,hi):
    U=sp.Matrix(record['basis']);J=sp.Matrix(record['raw']);du=record['dual']
    assert du in (0,1) and abs(U.det())==1 and U.T*J*U==D
    base=2**42;fac=16*base;T=[];root=arb(4).root(5)
    for s,Bs in enumerate(B0):
        v=(root if s==du else 1/root);mul=int((v*base).upper().ceil().unique_fmpz())
        J1=J.inv() if s==du else J
        X=16*Bs*J1*Bs.T;assert all(z.is_Integer for z in X)
        assert max(abs(int(t)) for t in X)*int(mul)<2**61
        T.append(np.array(X,np.int64)*mul)
    return -lower_at_corners(lo,hi,[10*fac],np.array([T]),fac)[0]


def run(task):
    prefix,tube=task;folder=DIR.with_name(DIR.name+'_tube') if tube else DIR
    z=json.load(gzip.open(folder/f'tree_{prefix}.json.gz','rt'))
    targets=list(map(F,(['68.919','26.260'] if tube else ['68.831070127','26.231529092'])*2))
    radius=F(1,2) if tube else F(51,256)
    original=z['supports'];leaves={r[0]:r[1:] for r in z['leaves']};assert len(leaves)==len(z['leaves'])
    lo,hi=ROOT
    for b in prefix:lo,hi=halves(lo,hi)[int(b)]
    anchor=tuple((lo+hi)/2);census=Counter();n=0;checked=0;deep=0;worst=[None]*4;repworst=worst.copy();maxd=F(0)
    def visit(path,l,h):
        nonlocal n,checked,maxd,deep
        n+=1
        if path not in leaves:
            assert len(path)<65
            for j,(a,b) in enumerate(halves(l,h)):visit(path+str(j),a,b)
            return
        k,*values=leaves.pop(path);census[k]+=1
        if k=='order':assert F(l[values[0]])>F(h[values[0]+1]);return
        if k=='sum':assert sum(map(F,l[1:]))>1;return
        if k=='D':
            d=validate_mark(z['marks'][values[0]],l,h);assert d<radius**2
            maxd=max(maxd,d);return
        assert k=='value';s=original[values[0]];v=lower_at_corners(l,h,s['c'],np.array(s['T'],np.int64),SCALE)
        assert all(x>t for x,t in zip(v,targets)),(path,v)
        for j,t in enumerate(v):worst[j]=t if worst[j] is None else min(worst[j],t)
        stack=[(l,h,0)]
        while stack:
            a,b,dep=stack.pop();center=tuple((a+b)/2)
            C,T=separate(anchor if dep<2 else center,center)
            if checked==0:assert np.array_equal(direct_poly(T),integer_polys(T))
            vals=lower_at_corners(a,b,C,T,4*ALT)
            if all(x>t for x,t in zip(vals,targets)):
                checked+=1;deep=max(deep,dep)
                for j,t in enumerate(vals):repworst[j]=t if repworst[j] is None else min(repworst[j],t)
            else:
                assert dep<9,(prefix,path,dep,vals,targets)
                stack.extend((x,y,dep+1) for x,y in halves(a,b))
    visit(prefix,lo,hi)
    assert not leaves and n==z['nodes'] and dict(census)==z['stats']
    return dict(code=prefix,nodes=n,leaves=dict(census),separate_boxes=checked,deepest=deep,minimum_exact=[str(v) for v in worst],
                independent_exact=[str(v) for v in repworst],max_D=str(maxd))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--tube',action='store_true');p.add_argument('--jobs',type=int,default=2);p.add_argument('--codes',nargs='*');a=p.parse_args()
    out=DATA/('four_section_tube_checked' if a.tube else 'four_section_checked');out.mkdir(exist_ok=True)
    codes=a.codes if a.codes else [''.join(x) for x in product('01',repeat=4)]
    with ProcessPoolExecutor(a.jobs) as pool:
        for fut in as_completed([pool.submit(run,(c,a.tube)) for c in codes if not (out/f'{c}.json').exists()]):
            r=fut.result();(out/(r['code']+'.json')).write_text(json.dumps(r,indent=2)+'\n');print(r['code'],r['nodes'],r['separate_boxes'],r['deepest'],flush=True)
