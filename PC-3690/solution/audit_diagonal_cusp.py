"""Replay the cusp cover and independently enclose the accepted diagonal radial tests."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import floor, isqrt
from pathlib import Path

import numpy as np
from flint import arb, ctx
from numba import njit

from ambient import bounds
from certify import CFP, PI, X2, X4, X5, XI2DER
from cover_frequency import TH, domain
from diagonal_cusp_cover import FOL, SCALES, diagonal_test, objectives, old_test
from ewald import PAIRS
from frequency_faces import FrequencyFace
from interval_value import integer_planes
from tail_bounds import split_upper
from uniform_faces import average, lin

def readgz(path):
    with gzip.open(path,'rt') as handle:
        return json.load(handle)

@lru_cache(4)
def face(k):
    return FrequencyFace(k)

def endpoints(form, box):
    # Enumerate all 16 vertices using exact rational linear forms.
    vals=[sum(x*Fraction(y) for x,y in zip(form,v)) for v in product(*box)]
    def fraction(a):return arb(a.numerator)/a.denominator
    return fraction(min(vals)),fraction(max(vals))

@njit(cache=True)
def integer_ellipsoid(diag,lim):
    x=np.zeros(5,np.int64);top=np.zeros(5,np.int64)
    part=np.zeros(6,np.int64)
    j=4;desc=True;out=[]
    while j<5:
        if desc:
            n=0
            while (n+1)**2*diag[j]+part[j+1]<=lim:n+=1
            x[j]=-n;top[j]=n
        if x[j]>top[j]:
            j+=1
            if j<5:x[j]+=1
            desc=False
            continue
        part[j]=part[j+1]+x[j]**2*diag[j]
        if j:
            j-=1;desc=True
        else:
            for t in x:
                if t:
                    if t>0:out.append(x.copy())
                    break
            x[j]+=1;desc=False
    res=np.empty((len(out),5),np.int64)
    for j,row in enumerate(out):res[j]=row
    return res

@lru_cache(64)
def gauss(d,vc,rc):
    den=256
    diag=np.array(d,np.int64);m=min(d);vb=vc*den;pb=(rc*den)**2
    limit=max(vb,isqrt(4*pb//3),(4*pb+m*m)//(4*m))
    assert min(d)>0 and 20*limit**2<2**62
    V=integer_ellipsoid(diag,limit)
    assert int(abs(V).max())**2*max(d)*25<2**61
    q=integer_planes(V,np.diag(diag),pb)
    v=V[(V**2@diag)<=vb]
    return (v**2,np.full(len(v),6,np.int64)),(q[:,:10]**2,q[:,10])

# A direct gamma upper endpoint per radial bin. The argument is a squared length
# or squared area exactly equal to m*2**e/256.
@lru_cache(65536)
def kernel(m,e,kind):
    q=arb(m)*arb(2)**e/256
    z=PI*q if kind<4 else 2*PI*q.sqrt()
    b=[0,1,1.5,2.5,-1,4][kind]
    j=z.gamma_upper(arb(b))*z**(-arb(b))
    return j if kind<4 else 2*j/q.sqrt()

def sqsum(sq,w,ends,sign,kind):
    # All inputs to the positive norm sum are dyadics with denominator 2**36.
    # Retain exact products and evaluate their exact integers in radial bins.
    den=2**36
    v=np.full(len(sq),0,np.int64)
    assert sum(int(k)*int(t) for k,t in zip(sq.max(axis=0),ends))<2**62
    for k,t in enumerate(ends):v+=sq[:,k]*int(t)
    assert v.min()>0 and len(w)*int(w.max())<2**50
    ex=np.frexp(v.astype(float))[1]-1
    # Guard the cast near powers of two by comparing with the exact threshold.
    ex-=v<(np.int64(1)<<ex)
    exp=ex-36
    assert ex.min()>=8 and ex.max()<=61
    mant=v>>(ex-8)
    if sign<0:mant+=(v-((mant)<<(ex-8)))!=0
    keys=exp*1024+mant
    ids,inv=np.unique(keys,return_inverse=True)
    weight=np.zeros(len(ids),np.int64);np.add.at(weight,inv,w)
    total=arb(0);mass=arb(0)
    for k,n in zip(ids,weight):
        e,m=divmod(int(k),1024)
        total+=int(n)*kernel(m,e,kind)/6
        if sign>0:mass+=int(n)*(arb(m)*arb(2)**e/256)**(-3)/6
    return total,mass

def diag_upper(pivots,vc=9,rc=4):
    z=[-arb(1)/5-CFP,-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER]
    mass=[arb(0),arb(0)]
    for reverse in (0,1):
        ep=pivots if not reverse else [(1/b,1/a) for a,b in pivots]
        lo=[int((a*2**18).lower().floor().unique_fmpz()) for a,b in ep]
        hi=[int((b*2**18).upper().ceil().unique_fmpz()) for a,b in ep]
        ds=tuple(a//1024 for a in lo)
        (v,w),(p,h)=gauss(ds,vc,rc)
        f0,d=sqsum(v,w,[a<<18 for a in lo],1,0 if reverse else 3)
        f1,_=sqsum(v,w,[a<<18 for a in lo],1,2 if reverse else 1)
        f2,_=sqsum(v,w,[a<<18 for a in hi],-1,1 if reverse else 2)
        g,d2=sqsum(p,h,[lo[i]*lo[j] for i,j in PAIRS],1,5 if reverse else 4)
        z[0]+=f0;z[1]+=f1-f2/4+g
        mass[0]+=d;mass[1]+=d2
    tv,tp=split_upper(*mass,vc,rc)
    return (z[0]+tv)/X5,(z[1]+tv+tp)/(X4*X5)

def alternate(k,box,ix):
    u=arb(SCALES[ix].numerator)/SCALES[ix].denominator
    # Parameterize all original lengths by cumulative sums of gaps.
    length=[tuple(Fraction(j<i) for j in range(4)) for i in range(5)]
    mean=average(tuple(range(5)))
    pivots=[]
    for i in range(5):
        lf=lin((2,length[i]),(-2,mean))
        a,b=endpoints(lf,box)
        scale=u**(arb(-2*(5-k) if i<k else 2*k)/5)
        pivots.append((a.exp()*scale,b.exp()*scale))
    en=diag_upper(pivots)
    ll=endpoints(lin((1,average(tuple(range(k,5)))),(-1,average(tuple(range(k))))),box)[1]+u.log()
    l=5-k
    lvl=[arb(0) if l==1 else (-arb(1)/l-CFP)/X5,
         [( -arb(1)/4-CFP)*X2/(X5*X4), arb(0),(-arb(1)/3-CFP)*X2/(X5*X4),
          (-X2*(arb(1)/4+CFP)-XI2DER-arb(2)/3)/(X5*X4)][k-1]]
    es=[[[4],[2]],[[3],[1,4]],[[2],[2,6]],[[1],[3]]][k-1]
    dz=[]
    for o in (0,1):
        a=arb(k)/(5*X5) if o==0 else arb([3,6,4,2][k-1])*X2/(5*X5*X4)
        const=lvl[o]-a*ll
        lower=-a
        f=face(k)
        for e,(v,ls),(w,lr) in zip(es[o],f.target[o],f.uniform[o],strict=True):
            n=max((v*endpoints(ls[0],box)[0].exp()).lower(),(w*endpoints(lr,box)[0].exp()).lower())
            lower+=n;const+=n*u**e/e
        e=(k-1) if o and k in (2,3) else 0
        c=2*(-1-(1-u*u)*e/2-e*u.log()).exp()/(1-u*u)
        dz.append(lower-c*max(arb(0),(en[o]-const).upper()))
    return objectives([bounds(x)[0] for x in dz])

def collect(folder,threshold):
    leaves=[];prefixes=[]
    for f in sorted(FOL.glob('*.json.gz')):
        r=readgz(f);assert not r['unresolved']
        for c,k,*_ in r['complete']:
            if k==-1:prefixes.append((r['prefix'],c))
    assert len(prefixes)==len(set(prefixes))==510
    for p,c in prefixes:
        r=readgz(folder/f'{p}_{c}.json.gz');root=p+c
        assert r['roots']==[root] and r['prefix']==p and r['threshold']==threshold
        records=r['records'];book={}
        for node,kind,mask,*extra in records:
            assert node.startswith(root) and 0<mask<8 and kind!='open'
            for o in range(3):
                if mask>>o&1:
                    assert (node,o) not in book;book[node,o]=kind
        tree=set()
        def check(n,o):
            if (n,o) in book:tree.add((n,o));return
            assert len(n)<=50
            for bit in '01':check(n+bit,o)
        for o in range(3):check(root,o)
        assert set(book)==tree
        leaves+=records
    return leaves

def verify(task):
    row,threshold,independent=task
    ctx.prec=144
    path,kind,mask,*args=row
    l,h=domain(path);box=list(zip(l,h))
    if kind=='inside':
        ds=[lin((2,tuple(Fraction(j<i) for j in range(4))),(-2,average(tuple(range(5))))) for i in range(5)]
        iv=[endpoints(d,box) for d in ds]
        assert iv[0][0].exp()>arb(threshold) and all((-b).exp()>arb(threshold) for a,b in iv)
        return (kind,mask,None)
    k,i,recorded=args
    if kind=='frequency':z=objectives(old_test(k,i,box))
    else:
        assert kind=='diagonal'
        z=alternate(k,box,i) if independent else objectives(diagonal_test(k,box,SCALES[i]))
    score=min(z[j] for j in range(3) if mask>>j&1)
    if score<=0:raise ArithmeticError((row,z,independent))
    return (kind,mask,score)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('folder',type=Path)
    a.add_argument('--bound',type=float,default=.3125);a.add_argument('--jobs',type=int,default=2)
    a.add_argument('--alternate',action='store_true');a.add_argument('--sample',type=int,default=0)
    p=a.parse_args()
    leaves=collect(p.folder,p.bound)
    if p.sample:
        test=sorted((v for v in leaves if v[1]=='diagonal'),key=lambda r:min(r[-1][j] for j in range(3) if r[2]>>j&1))
        leaves=test[:p.sample]+[test[i] for i in np.linspace(0,len(test)-1,p.sample,dtype=int)]
    count=Counter();mins={}
    with ProcessPoolExecutor(p.jobs) as pool:
        for f in as_completed([pool.submit(verify,(r,p.bound,p.alternate)) for r in leaves]):
            k,m,v=f.result();key=f'{k}_{m}';count[key]+=1
            if v is not None:mins[key]=min(v,mins.get(key,v))
    z=dict(interior_parents=510,records=len(leaves),counts=dict(sorted(count.items())),minima=mins,alternate=p.alternate,sample=p.sample)
    name='alternate' if p.alternate else 'direct'
    (p.folder/f'check_{name}_{p.sample}.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z,flush=True)
