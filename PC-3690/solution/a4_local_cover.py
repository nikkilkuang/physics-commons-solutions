"""Cover the Weyl chamber of the A4 shortest section by divided shear derivatives."""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,permutations
from pathlib import Path
import json

from flint import arb,ctx
from numba import njit
import numpy as np

from a4_local_fourier import OUT, read

ANGLE=4096
GRID=1<<18
WEIGHT=1<<22
TRIG=1<<24
PAIRS=list(combinations(range(5),2))


def floor(x):return int(x.lower().floor().unique_fmpz())
def ceil(x):return int(x.upper().ceil().unique_fmpz())


@lru_cache(1)
def costable():
    t=[]
    for j in range(2*ANGLE):
        c=TRIG*(arb.pi()*j/ANGLE).cos();t.append([max(-TRIG,floor(c)),min(TRIG,ceil(c))])
    return np.ascontiguousarray(t,dtype=np.int64)


def bessel_bounds(doc,p,q0,q1):
    root=(arb(4)/5).sqrt();rmin=2*arb.pi()/arb(5).sqrt()/(q1/2)**(arb(5)/2)
    rmax=2*arb.pi()/arb(5).sqrt()/(q0/2)**(arb(5)/2)
    smallest=doc['rows'][0]['weight'][p-2];nu=arb(p)/2
    ld=arb(smallest[0])*(rmax*root).bessel_k(nu);hd=arb(smallest[1])*(rmin*root).bessel_k(nu)
    C=[]; knots={}
    for row in doc['rows']:
        if row['norm5']==4:C.append(arb(1));continue
        r=(arb(row['norm5'])/5).sqrt();x,y=map(arb,row['weight'][p-2]);w=(r/root)**nu
        if row['norm5'] not in knots:knots[row['norm5']]=(w*(rmax*r).bessel_k(nu)/hd,w*(rmin*r).bessel_k(nu)/ld)
        small,large=knots[row['norm5']]
        C.append((small*x).union(large*y))
    cut=doc['radius'];b=rmin;n=arb(cut)
    pack=arb(32)/(4 if p==2 else 9)
    count=(2*arb(2).sqrt()*(n+1)+1)**4
    tail=count*2*(n+1)**2*(2*pack/arb(smallest[0]))*((n+1)/root)**(nu-arb(1)/2)*(1+1/(b*n))*(-b*(n-root)).exp()
    ratio=(-b).exp()*((n+2)/(n+1))**7
    assert ratio<1
    return C,(tail/(1-ratio)).upper()


def controls(doc,p,q0,q1,inner,m):
    ratios,tail=bessel_bounds(doc,p,q0,q1);rows=defaultdict(lambda:arb(0))
    for row,c in zip(doc['rows'],ratios):
        for v in set(permutations(row['u'])):
            d=v[0]-v[1]
            if d<=0:continue
            if row['norm5']>inner:
                tail+=d*d*c.upper();continue
            for k in range(1-d,d,2):
                f=[v[0]+v[1]+k,v[0]+v[1]-k,*[2*u for u in v[2:]]]
                j=sorted(f)[2];f=tuple(z-j for z in f)
                f=min(f,tuple(-z for z in f));rows[f]+=(-1 if (m*j)%2 else 1)*d*c
    coeff=[];levels=[]
    for v,z in sorted(rows.items()):
        coeff.append(v);levels.append((floor(z*WEIGHT),ceil(z*WEIGHT)))
    others=[]
    for i,j in PAIRS:
        perm=[i,j]+[h for h in range(5) if h not in (i,j)]
        others.append(np.array(coeff)[:,np.argsort(perm)])
    assert sum(max(abs(a),abs(b))*TRIG for a,b in levels)+ceil(tail*WEIGHT)*TRIG<2**62
    return np.ascontiguousarray(others,dtype=np.int64),np.array(levels,dtype=np.int64),ceil(tail*WEIGHT)*TRIG


@njit(cache=True)
def cosine_range(l,h,table):
    # Integer ticks enclose the whole linear argument of cos(pi*x).
    l=l//(GRID//ANGLE);h=-((-h)//(GRID//ANGLE));period=2*ANGLE
    a=min(table[l%period,0],table[h%period,0]);b=max(table[l%period,1],table[h%period,1])
    if (h-ANGLE)//period>=-((ANGLE-l)//period):a=-TRIG
    if h//period>=-((-l)//period):b=TRIG
    return a,b


@njit(cache=True)
def value(l,h,c,F,table,loss):
    low=-loss;high=loss
    for i in range(len(F)):
        ll=0;hh=0
        for k in range(5):
            if F[i,k]>=0:ll+=F[i,k]*l[k];hh+=F[i,k]*h[k]
            else:ll+=F[i,k]*h[k];hh+=F[i,k]*l[k]
        a,b=cosine_range(ll,hh,table);w,z=c[i]
        low+=min(a*w,b*w,a*z,b*z);high+=max(a*w,b*w,a*z,b*z)
    return low,high


def reduce_box(l,h,g,m):
    for _ in range(4):
        for group in g:
            a=max(l[group]);b=min(h[group]);l[group]=a;h[group]=b
        l=np.maximum.accumulate(l);h=np.minimum.accumulate(h[::-1])[::-1].copy()
        for group in g:
            j=group[0];k=len(group)
            l[group]=max(l[j],-((int(h.sum()-k*h[j])-m*GRID)//k))
            h[group]=min(h[j],(m*GRID-int(l.sum()-k*l[j]))//k)
        if np.any(l>h):return None
    return l,h


def run(p,bin_,den,m,inner,cap,depth,save=False):
    ctx.prec=152;doc=read(5);q0=arb(bin_)/den;q1=arb(bin_+1)/den
    assert 1<q0 and q1<2 and m in (1,2)
    F,W,tail=controls(doc,p,q0,q1,inner,m);table=costable()
    floorq=arb(73)/64;Hmax=16/(5*q0**4)
    # Each geometric comparison is reduced to a necessary lower bound for an integer square sum.
    nearest=floor((q0-Hmax)/(q1/2)*GRID**2)
    arcdist=floor((floorq-8/(5*q0))*(16/(5*q1**4))*GRID**2) if floorq>8/(5*q0) else -1
    count=Counter();vis=0;left=[];largest=0
    if 5*q1**4/16<=floorq:count['vertical']=1;stack=[]
    else:stack=[('',np.zeros(5,dtype=np.int64),np.full(5,GRID,dtype=np.int64),[[i] for i in range(5)],0)]
    while stack:
        path,l,h,g,level=stack.pop();vis+=1;largest=max(largest,level)
        box=reduce_box(l.copy(),h.copy(),g,m)
        if box is None:count['empty']+=1;continue
        l,h=box
        dist=np.r_[h[:5-m],GRID-l[5-m:]]
        if dist@dist<nearest:count['short_primal']+=1;continue
        if arcdist>0 and np.any(np.minimum(h,GRID-l)**2<arcdist):count['short_dual']+=1;continue
        if max(map(len,g))>=4:count['four_equal']+=1;continue
        best=None;positive=False;apart=False
        for ij,(i,j) in enumerate(PAIRS):
            a,b=value(l,h,W,F[ij],table,tail)
            if a>0:positive=True;break
            if b>=0 or any(i in group and j in group for group in g):continue
            if l[j]>h[i]:apart=True;break
            size=j-i
            if best is None or size>best[0]:best=(size,i,j)
        if positive:count['negative_curvature_or_gradient']+=1;continue
        if apart:count['nonzero_gradient']+=1;continue
        if best:
            _,i,j=best;new=[s for s in g if max(s)<i or min(s)>j]
            other=[v for s in g if s not in new for v in s]
            new=sorted(new+[other]);assert len(new)<len(g)
            count['equal_constraint']+=1;stack.append((path+'e',l,h,new,level));continue
        widths=np.array([h[s[0]]-l[s[0]] for s in g]);group=g[int(np.argmax(widths))];j=group[0]
        if vis>cap or level>=depth or widths.max()<2:
            count['open']+=1;left.append([path,l.tolist(),h.tolist(),g]);continue
        mid=(h[j]+l[j])//2;hh=h.copy();hh[group]=mid;ll=l.copy();ll[group]=mid
        count['split']+=1;stack.extend([(path+'0',l,hh,g,level+1),(path+'1',ll,h,g,level+1)])
    assert vis==sum(count.values())-count['vertical']
    res=dict(rank=p,bin=bin_,den=den,sum=m,inner=inner,cut=5,table_rows=len(W),loss=tail/(TRIG*WEIGHT),visits=vis,depth=largest,counts=dict(count),open=left)
    print(p,bin_,den,m,inner,vis,largest,dict(count),'loss',res['loss'],(left[:1] if left else ''),flush=True)
    if save:
        path=OUT/f'cover_{p}_{bin_}_{den}_{m}_{inner}.json';path.write_text(json.dumps(res,separators=(',',':'))+'\n')
    return res


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('--ranks',type=int,nargs='+',default=[2,3]);ap.add_argument('--bins',type=int,nargs='+',default=[354,360,370]);ap.add_argument('--den',type=int,default=256);ap.add_argument('--sums',type=int,nargs='+',default=[1,2]);ap.add_argument('--inner',type=int,default=20);ap.add_argument('--depth',type=int,default=42);ap.add_argument('--cap',type=int,default=100000);ap.add_argument('--save',action='store_true')
    a=ap.parse_args()
    for p in a.ranks:
        for i in a.bins:
            for n in a.sums:run(p,i,a.den,n,a.inner,a.cap,a.depth,a.save)
