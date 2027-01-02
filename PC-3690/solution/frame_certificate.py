"""Directed projective cover for the five-coordinate, index-two successive frame."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,permutations
import gzip,json
from math import frexp
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit

from flat_support import DATA
from frame_edge_cover import full_domain
from frame_projective_cover import bank,game

FOLDER=DATA/'frame_projective'/'certificates'
BINARY=2**24
A=39/32
AL=1.31950
AH=1.31951
TOP=1.414125
IND=list(combinations(range(5),2))
PR=list(combinations(range(4),2))
PAIR=[(i,j) for i in range(15) for j in range(i)]
COLUMNS=77


@lru_cache(1)
def constants():
    U,S,l=bank();U=np.rint(U*60).astype(np.int64);S=np.rint(S*60).astype(np.int64)
    assert np.max(abs(U))<=120 and np.max(abs(S))<=60
    for i in range(57):assert np.array_equal(U[i].reshape(5,5)@S[i].reshape(5,5),3600*np.eye(5,dtype=int))
    # The excluded centers have projective trace products above these rational floors.
    K=np.r_[np.full(41,3703/128),np.full(16,1681/64),np.full(20,A*AL-2.**-40)]
    assert len(K)==COLUMNS and Q('1.31950')**5<4<Q('1.31951')**5
    assert Q.from_float(float(K[-1]))<Q(39,32)*Q('1.31950')
    # Signs in the expansion of a 4x4 determinant along its first two rows.
    ind=np.array(IND,np.int64);co=np.zeros((5,5,6,5),np.int64)
    for i,j in ((a,b) for a in range(5) for b in range(5)):
        I=[k for k in range(5) if k!=j];J=[k for k in range(5) if k!=i]
        for d,(a,b) in enumerate(PR):
            v=[t for t in range(4) if t not in (a,b)]
            co[i,j,d]=[IND.index(tuple(I[:2])),IND.index((J[a],J[b])),IND.index(tuple(I[2:])),IND.index(tuple(J[h] for h in v)),(-1)**(i+j+a+b+1)]
    floor=Q(15,4)/(4+8/Q(39,32)**5)
    small=float(floor.numerator*2**38//floor.denominator)/2**38
    return U.astype(float),S.astype(float),K,ind,co,small


@njit(cache=True)
def adjugate(V,ind,idx):
    M=V.reshape(5,5);two=np.empty((10,10));out=np.zeros((5,5))
    for i in range(10):
        a,b=ind[i]
        for j in range(10):
            c,d=ind[j];two[i,j]=M[a,c]*M[b,d]-M[a,d]*M[b,c]
    for i in range(5):
        for j in range(i,5):
            z=0.
            for h in range(6):
                a,b,c,d,s=idx[i,j,h];z+=s*two[a,b]*two[c,d]
            out[i,j]=z;out[j,i]=z
    det=0.
    for i in range(5):det+=M[0,i]*out[i,0]
    return out.ravel(),det


@njit(cache=True)
def exclusion_features(V,U,S,levels,ind,idx):
    # All simplex vertices have entries of absolute value <=15/16 and trace 15/4.
    assert np.max(np.abs(V))<=.9375 and np.sum(V[::6])==3.75
    J,d=adjugate(V,ind,idx);lo=d-2.**-36;hi=d+2.**-36
    n=len(levels);f=np.zeros(n+1);lin=U@V
    for j in range(n):f[j]=-lin[j]/60-2.**-37
    if lo<=0:
        f[-1]=-V[0];return f,np.zeros(25),0.
    den=S@J
    for i in range(n):
        b=den[i]+2.**-28
        assert b>0
        f[i]+=(60*levels[i]*lo/b)*(1.-2.**-42)-2.**-48
    gl=max(0.,lo**.2-2.**-40);gh=hi**.2+2.**-40
    assert gl**5*(1.+2.**-45)+2.**-400<=lo and gh**5*(1.-2.**-45)>=hi
    f[-1]=A*gl/AH-V[0]-2.**-40
    # The affine upper tangent for g at this vertex uses J and its denominator lower bound.
    # The additive guard on the trace numerator is attached in make_rows().
    mult=gh/lo/5*(1.+2.**-43)
    return f,J,mult


@njit(cache=True)
def make_rows(V,F,J,mult,small):
    n=len(V);nr=F.shape[1];X=np.zeros((nr+n+1,n));X[:nr]=F.T
    B=J@V.T
    for k in range(n):
        if mult[k]>0:
            for i in range(n):
                t=(B[k,i]+2.**-34)*mult[k]
                X[nr+k,i]=AL*V[i,0]-TOP*t-2.**-38*(1.+abs(t))
    for i in range(n):X[-1,i]=small-V[i,0]
    return X


@njit(cache=True)
def test(F):
    m,n=F.shape;ids=np.empty(m,np.int64);used=0;zero=np.zeros(n)
    for k in range(m):
        if F[k].min()>2.**-34:return True,zero,1
        if F[k].max()>2.**-34:ids[used]=k;used+=1
    if used==0:return False,np.ones(n)/n,0
    M=F[ids[:used]].copy();integers=np.empty((used,n),np.int64)
    for k in range(used):
        # A strictly positive common rescaling of one complete row is allowed.
        # Dyadic scaling is exact. floor then gives genuine integer lower controls.
        e=frexp(np.max(np.abs(M[k])))[1]
        M[k]*=2.**(-e)
        for i in range(n):integers[k,i]=int(np.floor(BINARY*M[k,i]))
        M[k]=integers[k].astype(np.float64)/BINARY
    w,b,_=game(M,n)
    wm=w.max()
    if wm<=0:return False,b,0
    margins=np.zeros(n,np.int64);nn=0
    for k in range(used):
        coef=int(np.rint(w[k]/wm*2**26))
        if coef:
            nn+=1
            for i in range(n):margins[i]+=coef*integers[k,i]
    # Bound all binary integer additions before interpreting their sign.
    assert used<110 and np.max(np.abs(integers))<=BINARY+1
    return margins.min()>0,b,nn


@njit(cache=True)
def split_pair(V,b):
    i=0;j=1;best=-1.
    for a in range(len(V)):
        for c in range(a):
            d=0.
            for k in range(25):d+=(V[a,k]-V[c,k])**2
            score=d*(.018+np.sqrt(b[a]*b[c]));
            if score>best:i,j,best=a,c,score
    return i,j


@njit(cache=True)
def tree(V,U,S,levels,ind,idx,small,record,forced,cap):
    n=len(V);nf=len(U)+1
    F=np.empty((n,nf));J=np.empty((n,25));mult=np.empty(n)
    for i in range(n):F[i],J[i],mult[i]=exclusion_features(V[i],U,S,levels,ind,idx)
    # Each entry stores original vertices at the split and their computed midpoint.
    height=47;nv=25+nf+25+1
    history=np.zeros((height,3,nv));steps=np.zeros((height,3),np.int64)
    it=0;h=0;deep=0;count_weights=0;multi=0;single=0
    while it<cap:
        if forced:
            code=int(record[it]);ok=code==0
            if ok:
                good,b,nw=test(make_rows(V,F,J,mult,small));assert good
            else:
                raw=code-1;i=1
                while raw>=i:raw-=i;i+=1
                j=raw;assert 0<=j<i<n
        else:
            ok,b,nw=test(make_rows(V,F,J,mult,small))
            if not ok:i,j=split_pair(V,b)
            record[it]=0 if ok else 1+i*(i-1)//2+j
        it+=1;deep=max(deep,h)
        if ok:
            count_weights+=nw;single+=int(nw==1);multi+=int(nw>1)
            while h>0 and steps[h-1,2]==1:
                h-=1
                j=steps[h,1];row=history[h,1]
                V[j]=row[:25];F[j]=row[25:25+nf];J[j]=row[25+nf:-1];mult[j]=row[-1]
            if h==0:return it,0,deep,count_weights,single,multi
            k=h-1;i=steps[k,0];j=steps[k,1];steps[k,2]=1
            row=history[k,0];V[i]=row[:25];F[i]=row[25:25+nf];J[i]=row[25+nf:-1];mult[i]=row[-1]
            row=history[k,2];V[j]=row[:25];F[j]=row[25:25+nf];J[j]=row[25+nf:-1];mult[j]=row[-1]
        else:
            # Endpoints have denominator at most 64*2^h. The midpoint remains exactly representable.
            if h>=46:return it,2,deep,count_weights,single,multi
            k=h;h+=1;steps[k]=np.array([i,j,0])
            for a,z in ((0,i),(1,j)):
                row=history[k,a];row[:25]=V[z];row[25:25+nf]=F[z];row[25+nf:-1]=J[z];row[-1]=mult[z]
            V[i]=(V[i]+V[j])*.5;F[i],J[i],mult[i]=exclusion_features(V[i],U,S,levels,ind,idx)
            row=history[k,2];row[:25]=V[i];row[25:25+nf]=F[i];row[25+nf:-1]=J[i];row[-1]=mult[i]
    return it,1,deep,count_weights,single,multi


def root(i):
    Q0=full_domain(i);X=.75*5*Q0/Q0.trace(axis1=1,axis2=2)[:,None,None]
    X=np.rint(64*X).astype(np.int64)
    assert np.max(np.abs(X/64-.75*5*Q0/Q0.trace(axis1=1,axis2=2)[:,None,None]))<1.e-14
    return np.ascontiguousarray((X/64).reshape(15,25))


def one(args):
    i,cap,replay=args;start=perf_counter();p=FOLDER/f'{i:03d}.bin.gz';dest=FOLDER/f'{i:03d}.json'
    if p.exists() and not replay and dest.exists():return i,'saved'
    V=root(i)
    if replay:
        with gzip.open(p,'rb') as src:buf=np.frombuffer(src.read(),dtype=np.uint8).copy()
        cap=len(buf)
    else:buf=np.empty(cap,np.uint8)
    n,stop,dep,nw,ss,mm=tree(V,*constants(),buf,replay,cap)
    z=dict(index=i,nodes=n,stop=stop,depth=dep,weights=nw,single=ss,mixed=mm,seconds=perf_counter()-start)
    if not stop:
        assert n==2*(ss+mm)-1
        if replay:assert n==cap and n==json.loads(dest.read_text())['nodes']
        else:
            FOLDER.mkdir(exist_ok=True);tmp=p.with_suffix('.part')
            with gzip.open(tmp,'wb',compresslevel=4) as f:f.write(buf[:n].tobytes())
            tmp.replace(p);tmp=dest.with_suffix('.part');tmp.write_text(json.dumps(z)+'\n');tmp.replace(dest)
    return i,z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--indices',nargs='*',type=int);p.add_argument('--range',nargs=2,type=int,default=[0,612]);p.add_argument('--cap',type=int,default=12000000);p.add_argument('--replay',action='store_true');p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
    ix=a.indices if a.indices is not None else list(range(*a.range));tasks=[(i,a.cap,a.replay) for i in ix]
    if a.jobs==1:
        for task in tasks:print(one(task),flush=True)
    else:
        with ProcessPoolExecutor(a.jobs) as pool:
            for t in as_completed([pool.submit(one,k) for k in tasks]):print(t.result(),flush=True)
