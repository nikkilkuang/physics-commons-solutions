"""Degree nine and above with exact integer jets and dyadic sum guards."""
import argparse
from collections import Counter, defaultdict
import ctypes
from functools import lru_cache
import json
from math import comb, factorial, prod
from itertools import combinations_with_replacement, product
from pathlib import Path
from time import perf_counter

from flint import arb, ctx
import numpy as np

from radial_polynomials import COORD, PERMS, MASK, DATA, Derivative, bounds, induced, packets

LIB=Path(__file__).resolve().parents[1]/'.build/radial_high.so'
FUNC=ctypes.CDLL(str(LIB)).shell_jets
IP=np.ctypeslib.ndpointer(np.int64,flags='C_CONTIGUOUS')
DP=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
FUNC.restype=None
FUNC.argtypes=[ctypes.c_int64]*6+[IP]*5+[DP,DP]


@lru_cache(None)
def canonical(key):
    if not key:return ()
    candidates=np.sort(PERMS[:,key],axis=1)
    return min(map(tuple,candidates.tolist()))


def groups(n):
    # Extend all signed-permutation representatives before filtering parity.
    reps={()}
    for _ in range(n):
        reps={canonical(tuple(sorted(key+(i,)))) for key in reps for i in range(15)}
    for rep in sorted(reps):
        if int(np.bitwise_xor.reduce(MASK[list(rep)]))==0:
            yield rep,len(set(map(tuple,np.sort(PERMS[:,rep],axis=1).tolist())))


class High(Derivative):
    def at(self,key):
        if key in self.cache:return self.cache[key]
        M=np.zeros((5,5),np.int64)
        for q,j in Counter(key).items():
            i,h=COORD[q];M[i,h]=M[h,i]=j
        M=5*M-np.trace(M)*np.eye(5,dtype=np.int64)
        value=[arb(0) for _ in range(4)]
        for p,idx,mat,wt,weights,nk in self.data:
            A=np.array(induced(M,p),dtype=np.int64,copy=True,order='C')
            g=int(np.gcd.reduce(abs(A).ravel())) or 1
            A//=g
            K=max(1,int(np.max(abs(A).sum(axis=1))))
            d=mat.shape[1];u=max(1,int(abs(mat).max()));h=d*u*u
            assert h*K**self.n<2**125
            assert len(mat)*int(wt.max())*(h*K)**self.n<2**900
            t=np.zeros((len(self.pa),nk));ab=np.zeros_like(t)
            args=[np.ascontiguousarray(x,dtype=np.int64) for x in (mat,wt,idx,A,self.rows)]
            FUNC(int(h*K**self.n>=2**62),len(mat),d,self.n,nk,len(self.pa),*args,t,ab)
            fac=2.*(len(mat)+self.n+4)*2.**-52
            for j in range(nk):
                mom=[arb(t[i,j],np.nextafter(fac*ab[i,j],np.inf)) for i in range(len(t))]
                for k in range(4):
                    value[k]+=g**self.n*sum(z*w for z,w in zip(mom,weights[k//2][j][k%2]))
        self.cache[key]=value
        return value


def decompose(key):
    index,counts=zip(*sorted(Counter(key).items()));result=Counter()
    for c in product(*(range(i+1) for i in counts)):
        if any(c):
            k=canonical(tuple(v for v,i in zip(index,c) for _ in range(i)))
            result[k]+=(-1)**(len(key)-sum(c))*prod(comb(j,h) for j,h in zip(counts,c))
    return result,prod(factorial(j) for j in counts)


def run(n,vc,rc):
    ctx.prec=160;at=perf_counter()
    model=High(n,packets(vc,rc));data=[]
    for key,count in groups(n):
        coeff,den=decompose(key)
        vals=[arb(0) for _ in range(4)]
        for m,c in coeff.items():
            if c:
                z=model.at(m)
                for i in range(4):vals[i]+=c*z[i]
        data.append(dict(key=list(key),multiplicity=count,coeff=[list(bounds(x/den)) for x in vals]))
        if len(data)%100==0:print(n,len(data),len(model.cache),round(perf_counter()-at,1),flush=True)
    out=dict(degree=n,cutoffs=[vc,rc],directions=len(model.cache),orbits=data)
    (DATA/f'radial_high_polynomial_{n}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('done',n,len(data),len(model.cache),round(perf_counter()-at,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('n',type=int);p.add_argument('--vector',type=int,default=12)
    p.add_argument('--area',type=float,default=5.)
    a=p.parse_args();assert 4<=a.n<=12;run(a.n,a.vector,a.area)
