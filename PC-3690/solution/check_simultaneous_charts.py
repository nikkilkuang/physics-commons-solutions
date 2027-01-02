"""Physical-vector replay, centered Gram spectra and rational cone separators."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from math import gcd,isqrt,prod
from time import perf_counter

from flint import arb,ctx,fmpz_mat
from numba import njit
import numpy as np
import sympy as sp

from ambient import bounds
from certify import lattices
from flat_support import DATA

PAIRS=list(combinations(range(5),2))
PAIRS6=list(combinations(range(6),2))
LIMIT=Q(1521,1024)
SINGULAR=Q(160,39)
FOLDER=DATA/'simultaneous'


def cap_check(s,t,cut):
    # The k smaller singular values are g/u^(5-k), the larger ones g*u^k.
    # Determine safe rational upper endpoints for both fifth roots and u.
    det={'D5':Q(1,8),'A5plus2':Q(81,512)}
    D=det[s]*det[t]
    l,h=Q(0),Q(1)
    for j in range(120):
        x=(l+h)/2
        if x**10>D:h=x
        else:l=x
    vals=[]
    for k in range(1,5):
        a,b=Q(1),Q(2)
        def mean(x,p):return k/x**((5-k)*p)+(5-k)*x**(k*p)
        assert l*mean(b,1)>SINGULAR
        for j in range(110):
            x=(a+b)/2
            if l*mean(x,1)>SINGULAR:b=x
            else:a=x
        vals.append(h*h*mean(b,2))
    upper=max(vals);dq=2 if t=='D5' else 4
    expected=int(upper*2*dq) if s=='D5' else int(upper*8*dq)//3
    assert expected==cut
    return int(upper*(2 if s=='D5' else 8)*dq)


def physical(target,limit):
    D=2 if target=='D5' else 4
    matrix=lattices()[target];B=np.array(matrix,np.int64)
    R=(matrix.T*matrix).inv()*matrix.T
    v=[];orbit=[];weights=[]
    if target=='D5':
        k=isqrt(limit)
        vectors=(z for z in product(range(-k,k+1),repeat=5) if sum(z)%2==0)
    else:
        k=isqrt(3*limit)
        vectors=(tuple((*p,-sum(p))) for r in range(3) for p in product([u for u in range(-k,k+1) if u%3==r],repeat=5))
    nr=int(sp.ilcm(1,*[sp.denom(x) for x in R]));A=np.array(R*nr,np.int64)
    for z in vectors:
        if not any(z) or next(c for c in z if c)<0:continue
        n=sum(c*c for c in z)
        if target!='D5':
            assert n%3==0;n//=3
        if n>limit:continue
        x=A@np.array(z,np.int64);assert not (x%nr).any();x=x//nr
        assert tuple(B@x)==z
        v.append(x);weights.append(n)
        orbit.append(tuple(sorted(map(abs,z))) if target=='D5' else min(tuple(sorted(z)),tuple(sorted(-c for c in z))))
    ids=sorted(range(len(weights)),key=lambda i:(weights[i],orbit[i],i))
    first={}
    for j,i in enumerate(ids):first.setdefault(orbit[i],j)
    return np.array(v)[ids],np.array(weights,np.int64)[ids],np.array(list(first.values()),np.int64)


@njit(cache=True)
def odd_volume(cols):
    # Bareiss integer elimination with pivot search. Bounds below also hold
    # when a singular prefix is encountered.
    A=cols.copy();prev=1
    for j in range(4):
        i=j
        while i<5 and A[i,j]==0:i+=1
        if i==5:return False
        if i!=j:
            for k in range(j,5):
                x=A[i,k];A[i,k]=A[j,k];A[j,k]=x
        pivot=A[j,j]
        for i in range(j+1,5):
            for k in range(j+1,5):
                num=pivot*A[i,k]-A[i,j]*A[j,k]
                assert num%prev==0
                A[i,k]=num//prev
        prev=pivot
    return abs(A[4,4])==2


@njit(cache=True)
def packkey(raw,action,sg):
    # Minimize the complete sequence under explicit actions, retaining ties.
    best=raw.copy()
    for k in range(len(action)):
        for j in range(15):
            n=sg[k,j]*raw[action[k,j]]
            if n>best[j]:break
            if n<best[j]:
                for a in range(j,15):best[a]=sg[k,a]*raw[action[k,a]]
                break
    lo=np.uint64(0);hi=np.uint64(0)
    for j in range(15):
        t=best[j]+32
        assert 0<=t<256
        if j<8:lo=lo|(np.uint64(t)<<np.uint64(8*j))
        else:hi=hi|(np.uint64(t)<<np.uint64(8*(j-8)))
    return (lo,hi)


def unpack(pair):
    return tuple(((int(pair[j//8])>>(8*(j%8)))&255)-32 for j in range(15))


def key_actions(d):
    aa=[];ss=[]
    if d:
        ij=[(j,j) for j in range(5)]+PAIRS
        for u in permutations(range(5)):
            k=[ij.index(tuple(sorted([u[a],u[b]]))) for a,b in ij]
            for s in product((1,-1),repeat=4):
                sig=(1,)+s;aa.append(k);ss.append([sig[a]*sig[b] for a,b in ij])
    else:
        for u in permutations(range(6)):
            aa.append([PAIRS6.index(tuple(sorted([u[a],u[b]]))) for a,b in PAIRS6]);ss.append([1]*15)
    return np.array(aa,np.int16),np.array(ss,np.int8)


@njit(cache=True)
def rooted(V,W,gram,leads,limit,dcut,action,sg,isD,relative_signs):
    par=np.zeros(len(V),np.int64)
    for j in range(5):par+=V[:,j]%2*2**j
    lists=[np.flatnonzero(par==i) for i in range(32)]
    ans=set();ns=0;tests=0
    for a in leads:
        wa=W[a]
        if 5*wa>limit:continue
        start=np.searchsorted(W,wa)
        for i in range(start,len(V)):
            if wa+4*W[i]>limit:break
            if i==a:continue
            for j in range(i+1,len(V)):
                part=wa+W[i]+W[j]
                if part+2*W[j]>limit:break
                if j==a:continue
                for k in range(j+1,len(V)):
                    rem=limit-part-W[k]
                    if W[k]>rem:break
                    if k==a:continue
                    cand=lists[par[a]^par[i]^par[j]^par[k]]
                    for l in cand[np.searchsorted(cand,k+1):]:
                        if W[l]>rem:break
                        if l==a:continue
                        ii=np.array([a,i,j,k,l])
                        tests+=1
                        if not odd_volume(V[ii]):continue
                        ns+=1
                        R=gram[ii,:][:,ii]
                        raw=np.zeros(15,np.int64)
                        for x in range(5):raw[x]=R[x,x]
                        if isD:
                            o=5
                            for x in range(5):
                                for y in range(x+1,5):raw[o]=R[x,y];o+=1
                            ans.add(packkey(raw,action,sg))
                        else:
                            for s in relative_signs:
                                box=np.zeros(6,np.int64)
                                for x in range(5):box[0]+=R[x,x];box[x+1]=R[x,x]
                                o=5
                                for x in range(5):
                                    for y in range(x+1,5):
                                        r=R[x,x]+R[y,y]-2*s[x]*s[y]*R[x,y];raw[o]=r;o+=1
                                        box[x+1]+=r;box[y+1]+=r
                                if box[0]==np.min(box) and box.sum()<=2*dcut:
                                    ans.add(packkey(raw,action,sg))
    return ans,ns,tests


def characteristic(key,isD,den):
    if isD:
        M=np.diag(key[:5])
        for val,(i,j) in zip(key[5:],PAIRS):M[i,j]=M[j,i]=val
        d=2*den
    else:
        D=np.zeros((6,6),np.int64)
        for v,(i,j) in zip(key,PAIRS6):D[i,j]=D[j,i]=v
        S=6*np.eye(6,dtype=np.int64)-1;M=-3*S@D@S;d=288*den
    p=tuple(map(int,fmpz_mat(M.tolist()).charpoly().coeffs()))
    if not isD:assert p[0]==0;p=p[1:]
    return p,d,np.linalg.eigvalsh(M)[-5:]


@lru_cache(10000)
def trace_roots(p,d,proposals):
    from math import comb
    # Descartes' sign variation counts all the positive roots for a
    # real-rooted polynomial; matching the counts around each cluster verifies
    # the proposed outer intervals even at multiple eigenvalues.
    unit=2**28
    def over(n):
        coeff=[sum(p[j]*comb(j,k)*n**(j-k)*unit**(5-j) for j in range(k,6)) for k in range(6)]
        assert coeff[0]!=0
        v=[q>0 for q in coeff if q];return sum(a!=b for a,b in zip(v,v[1:]))
    out=arb(0);i=0
    while i<5:
        j=i+1
        while j<5 and proposals[j]-proposals[j-1]<12:j+=1
        a=proposals[i]-7;b=proposals[j-1]+7
        assert a>0 and over(a)==5-i and over(b)==5-j
        out+=(j-i)*((arb(a).union(arb(b)))/(unit*d)).sqrt();i=j
    if out>arb(160)/39:return False
    assert out<arb(160)/39
    return True


def std_gram(name):
    B=lattices()[name];m=2 if name=='D5' else 12
    return B.T*B/m


def replay(names):
    tag='_'.join(names);z=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())
    limit=z['numerator_limit'];cut=cap_check(*names,limit);den=2 if names[1]=='D5' else 4
    V,W,lead=physical(names[1],limit-4*den)
    assert len(V)==z['rays'] and int(abs(V).max())<=12 # Bareiss intermediate bounds by Hadamard
    integer=np.array(std_gram(names[1])*den,np.int64)
    gram=V@integer@V.T;assert np.array_equal(np.diag(gram),W)
    action,sg=key_actions(names[0]=='D5')
    t=perf_counter()
    cand,nt,nd=rooted(V,W,gram,lead,limit,cut,action,sg,names[0]=='D5',np.array([(1,)+s for s in product((-1,1),repeat=4)],np.int64))
    assert len(cand)==z['raw_types'];print('independent raw',tag,len(cand),nt,nd,perf_counter()-t,flush=True)
    kept=set();spel={}
    for packed in cand:
        key=unpack(packed);p,d,eigs=characteristic(key,names[0]=='D5',den)
        if (p,d) not in spel:
            spel[p,d]=trace_roots(p,d,tuple(int(round(x*2**28)) for x in eigs))
        if spel[p,d]:kept.add(key)
    assert kept=={tuple(row['key']) for row in z['survivors']}
    # Each claimed representative has the indicated distance/Gram class.
    P,Qm=map(std_gram,names);T=lattices()[names[0]]
    for row in z['survivors']:
        U=sp.Matrix(row['basis']);assert abs(U.det())==1
        if names[0]=='D5':
            M=np.array(T*U.T*Qm*U*T.T*den,np.int64)
            raw=np.r_[np.diag(M),[M[i,j] for i,j in PAIRS]]
        else:
            X=U*T.T/3;Y=X.T*Qm*X*den
            raw=np.array([int(Y[i,i]+Y[j,j]-2*Y[i,j]) for i,j in PAIRS6])
        assert unpack(packkey(raw,action,sg))==tuple(row['key'])
    return dict(pair=names,independent_rooted_frames=nt,parity_tests=nd,raw=len(cand),spectra=len(spel),kept=len(kept),seconds=perf_counter()-t)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('pair',nargs=2);args=p.parse_args();ctx.prec=160
    z=replay(args.pair);(FOLDER/('_'.join(args.pair)+'_audit.json')).write_text(json.dumps(z,indent=2)+'\n');print(z,flush=True)
