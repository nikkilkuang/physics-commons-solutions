"""Lower bounds from the five successive minima and their 10 binary sections."""
import argparse
import json
from fractions import Fraction as F
from math import ceil
from pathlib import Path

import numpy as np
from flint import arb
from numba import njit

from ambient import bounds
from flat_support import DATA
from kernel_table import down
from verify_spectral import Functional, PI

RD=2048
END=10
LBASE=1
NCO=4


def divisor(n):
    return sum(k for k in range(1,n+1) if n%k==0)


def lower_table(fun,slot):
    """A sparse range-minimum table for the full nonnegative residual measure."""
    c=(1+int(slot>=2))*PI
    a=np.zeros((END-LBASE)*RD+1)
    for j in range(len(a)-1):
        l=arb(j)/RD+LBASE;h=l+arb(1)/RD
        low,high=bounds(c*l)[0],bounds(c*h)[1]
        v=fun.residual_lower(slot,low,high)
        if v is not None and v>0:
            a[j]=max(0.,bounds(v*(-arb(high)).exp()/(h if slot>=2 else 1))[0])
    ans=np.zeros((len(a).bit_length(),len(a)))
    ans[0]=a
    for k in range(1,len(ans)):
        h=1<<(k-1)
        ans[k,:-h]=np.minimum(ans[k-1,:-h],ans[k-1,h:])
    return ans


@njit(cache=True)
def rmq(tab,l,r):
    i=max(0,min(len(tab[0])-1,int(np.floor((l-LBASE)*RD))))
    j=max(0,min(len(tab[0])-1,int(np.floor((r-LBASE)*RD))))
    m=0
    while 2**(m+1)<=j-i+1:m+=1
    return min(tab[m,i],tab[m,j+1-2**m])


@njit(cache=True)
def pair_tables(vec,pla,D,n,K):
    """Every length, dot and squared-area endpoint before sqrt is dyadic."""
    single=np.zeros(n);pairs=np.zeros((n,n))
    for i in range(n):
        a=LBASE+i/D;A=a+1/D
        for m in range(1,NCO+1):
            single[i]=down(single[i]+rmq(vec,a*m*m,A*m*m))
        for j in range(i,n):
            b=LBASE+j/D;B=b+1/D
            best=1.e300
            for k in range(K):
                t=A*k/(2*K);T=A*(k+1)/(2*K)
                vol=a*b-T*T;Vol=A*B-t*t
                if Vol<1.:continue
                # Enforce the separately proved >1 volume floor.
                v=max(1.,np.nextafter(np.sqrt(max(1.,vol)),-np.inf))
                V=np.nextafter(np.sqrt(Vol),np.inf)
                val=0.
                for m in range(1,NCO+1):
                    val=down(val+down(divisor_jit(m)*rmq(pla,np.nextafter(m*v,-np.inf),np.nextafter(m*V,np.inf))))
                for x in range(1,NCO+1):
                    for y in range(1,NCO+1):
                        if (x*x*a+y*y*b-2*x*y*T)>END:continue
                        val=down(val+rmq(vec,x*x*a+y*y*b+2*x*y*t,x*x*A+y*y*B+2*x*y*T))
                        val=down(val+rmq(vec,max(b,x*x*a+y*y*b-2*x*y*T),x*x*A+y*y*B-2*x*y*t))
                best=min(best,val)
            pairs[i,j]=best
    return single,pairs


@njit(cache=True)
def divisor_jit(n):
    s=0
    for i in range(1,n+1):
        if n%i==0:s+=i
    return s


@njit(cache=True)
def spectra(single,pair,D,index):
    # i,j,k,l,m give ordered lower bin endpoints; at most product 8.
    # For an index-two basis the Gram determinant is 4, so the product of
    # upper endpoints must be at least 4 (Hadamard).
    n=len(single);z=np.full(n,1.e300);counts=np.zeros(n,dtype=np.int64)
    for i in range(n):
        x=D+i
        if x**5>8*D**5:break
        for j in range(i,n):
            y=D+j
            if x*y**4>8*D**5:break
            a=down(down(single[i]+single[j])+pair[i,j])
            for k in range(j,n):
                w=D+k
                if x*y*w**3>8*D**5:break
                b=down(down(down(a+single[k])+pair[i,k])+pair[j,k])
                for l in range(k,n):
                    u=D+l
                    if x*y*w*u*u>8*D**5:break
                    c=down(down(down(down(b+single[l])+pair[i,l])+pair[j,l])+pair[k,l])
                    for m in range(l,n):
                        v=D+m
                        if x*y*w*u*v>8*D**5:break
                        if (x+1)*(y+1)*(w+1)*(u+1)*(v+1)<index**2*D**5:continue
                        d=down(down(down(down(down(c+single[m])+pair[i,m])+pair[j,m])+pair[k,m])+pair[l,m])
                        z[i]=min(z[i],d);counts[i]+=1
    return z,counts


def run(name,D,K,kind):
    src=(DATA/('lower_E3_compact_19.json' if name=='E3' else 'lower_Wilson_19.json')
         if kind=='base' else DATA/'stable_functionals'/(name+'.json'))
    folder=DATA/'successive';folder.mkdir(exist_ok=True)
    floor=F(1)
    if kind not in ('base','stable'):
        src=folder/f'functional_{name}_{kind}.json'
        raw=json.loads(src.read_text())
        floor=F(str(raw['lower_systole']))
    fun=Functional(src)
    if floor>1:
        assert floor<=F(69 if name=='E3' else 71,64)
        allowed=[arb(floor.numerator)/floor.denominator]*2
        allowed.extend([2*max(arb(513)/512,arb(3).sqrt()*allowed[0]/2)]*2)
        assert all(arb(v)<=PI*h for v,h in zip(raw['certified_starts'],allowed))
        signs=fun.verify(raw['certified_starts'])
        (folder/f'signs_{name}_{kind}.json').write_text(json.dumps(signs)+'\n')
    # From a_1>1 and product <=8 follows a_5<8; [1,8] covers every axis.
    n=(8-LBASE)*D
    assert D<=128 and K<=256 and D&(D-1)==0 and K&(K-1)==0
    assert (8*D+1)**5<2**63
    zz=[];cc=[];vecs=[];plas=[]
    for s in (0,1):
        tables=[]
        for slot in (s,s+2):
            filename=folder/f'ranges_{name}_{kind}_{slot}.npy'
            if filename.exists():table=np.load(filename)
            else:
                table=lower_table(fun,slot);np.save(filename,table)
            tables.append(table)
        a,b=pair_tables(*tables,D,n,K)
        q,c=spectra(a,b,D,1)
        zz.append(q);cc.append([int(c.sum()),int(c.max())])
        np.savez(folder/f'pairs_{name}_{kind}_{s}_{D}_{K}.npz',singles=a,pairs=b,conditional=q,counts=c)
    # Both squared systoles exceed one, and their product is at most 2.
    # No Kronecker product or independence of the two bases is necessary.
    base=bounds(fun.lower)[0];best=1.e80;arg=None;listq=[]
    for i,u in enumerate(zz[0]):
        for j,v in enumerate(zz[1]):
            if (D+i)*(D+j)>2*D**2 or F(D+min(i,j)+1,D)<=floor:continue
            z=np.nextafter(np.nextafter(base+u,-np.inf)+v,-np.inf)
            if z<best:best=z;arg=(i,j)
            if z<(68.831070127 if name=='E3' else 26.231529092):
                listq.append([i,j,z])
    path=folder/f'result_{name}_{kind}_{D}_{K}.json'
    out=dict(objective=name,kind=kind,grid=D,tgrid=K,base=base,bound=best,arg=arg,counts=cc,competitors=listq)
    path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(name,kind,D,K,best,arg,len(listq),cc,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective',choices=['E3','Wilson'])
    p.add_argument('--grid',type=int,default=32);p.add_argument('--angle',type=int,default=32)
    p.add_argument('--kind',default='base')
    a=p.parse_args();run(a.objective,a.grid,a.angle,a.kind)
