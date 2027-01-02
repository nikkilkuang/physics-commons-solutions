"""Independent ordered-multiplicity chamber check of the A4-section stationarity tests."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
from math import isqrt
import json

from flint import arb,ctx
from numba import njit
import numpy as np

from a4_local_fourier import OUT

N=1<<13
C=1<<17
D=1<<21
Q=1<<20


def low(x):return int(x.lower().floor().unique_fmpz())
def high(x):return int(x.upper().ceil().unique_fmpz())


@lru_cache(1)
def trig():
    a=[]
    for j in range(N+1):
        v=C*(arb(j)*arb.pi()/N).cos();a.append([max(-C,low(v)),min(C,high(v))])
    return np.array(a,np.int64)


@lru_cache(1)
def tail_counts():
    # Coordinates relative to the fifth entry enumerate all frequencies exactly once.
    t=16;s=np.arange(-t,t+1);x,y=np.meshgrid(s,s,indexing='ij');out=np.zeros(5*11**2+1,np.int64)
    for a in s:
        for b in s[s<a]:
            n=5*(a*a+b*b+x*x+y*y)-(a+b+x+y)**2
            z=n[(n>125)&(n<=5*11**2)]
            if len(z):out+=np.bincount(z,minlength=len(out))*(a-b)**2
    return out


@lru_cache(80)
def model(p,i,inner):
    mass=json.loads((OUT/'poisson_masses.json').read_text())['rows']
    q0=arb(i)/200;q1=arb(i+1)/200;s=arb(p)/2;r0=(arb(4)/5).sqrt()
    A=2*arb.pi()/arb(5).sqrt()*(2/q1)**(arb(5)/2);B=2*arb.pi()/arb(5).sqrt()*(2/q0)**(arb(5)/2)
    base=next(row['weight'][p-2] for row in mass if row['norm5']==4)
    bottom=arb(base[0])*(B*r0).bessel_k(s);top=arb(base[1])*(A*r0).bessel_k(s)
    c=[];v=[];loss=arb(0)
    # The frequency labels in this expansion retain the paired phase and its sine ratio separately.
    radial={}
    for row in mass:
        j=row['norm5'];r=(arb(j)/5).sqrt()
        if j not in radial:radial[j]=[(r/r0)**s*(B*r).bessel_k(s)/top,(r/r0)**s*(A*r).bessel_k(s)/bottom]
        a,b=row['weight'][p-2];ra,rb=radial[j]
        actual=arb(1) if j==4 else (ra*a).union(rb*b)
        for f in set(permutations(row['u'])):
            d=f[0]-f[1]
            if d<=0:continue
            if j>inner:loss+=actual.upper()*d*d;continue
            c.append([low(D*actual*d),high(D*actual*d)]);v.append(f)
    bound=arb(64)/(4 if p==2 else 9)/arb(base[0]);envelope=lambda r,h:bound*(h/r0)**(s-arb(1)/2)*(1+1/(A*r))*(-A*(r-r0)).exp()
    for j,count in enumerate(tail_counts()):
        if count:
            r=(arb(j)/5).sqrt();loss+=int(count)*envelope(r,r)
    h=arb(12);term=(1+2*h/r0)**4*2*h*h*envelope(arb(11),h)
    ratio=(arb(13)/12)**7*(-A).exp();assert ratio<1
    loss+=term/(1-ratio)
    c=np.array(c,np.int64);v=np.array(v,np.int64);head=high(loss*C*C*D)
    assert int(sum(int(y)*(int(f[0])-int(f[1]))*C*C for (_,y),f in zip(c,v)))+head<2**62
    return v,c,head


@njit(cache=True)
def cos_bound(a,b,tab):
    # Enclose on monotone half-periods. End indices are in units of 1/N.
    i=a//(Q//N);j=-((-b)//(Q//N));u=i%(2*N);v=j%(2*N)
    if u>N:u=2*N-u
    if v>N:v=2*N-v
    l=min(tab[u,0],tab[v,0]);h=max(tab[u,1],tab[v,1]);x=-((-i)//N);y=j//N
    if x<y:return -C,C
    if x==y:
        if x%2:l=-C
        else:h=C
    return l,h


@njit(cache=True)
def check(l,h,ang,delta,c,table,tail):
    L=-tail;H=tail
    for k in range(len(c)):
        dif,idx,jdx,sig=delta[k];p=q=0
        for t in range(len(l)):
            f=ang[k,t]
            p+=f*(l[t] if f>=0 else h[t]);q+=f*(h[t] if f>=0 else l[t])
        low,high=cos_bound(p,q,table)
        if sig<0:low,high=-high,-low
        ua=ub=0
        for n in range(1-dif,dif,2):
            if idx==jdx or n==0:x=y=C
            else:
                a=n*(l[idx]-h[jdx]);b=n*(h[idx]-l[jdx]);x,y=cos_bound(min(a,b),max(a,b),table)
            ua+=x;ub+=y
        aa=min(low*ua,high*ua,low*ub,high*ub);bb=max(low*ua,high*ua,low*ub,high*ub)
        L+=aa*(c[k,1] if aa<0 else c[k,0]);H+=bb*(c[k,0] if bb<0 else c[k,1])
    return L,H


def features(v,counts,m):
    cls=np.repeat(np.arange(len(counts)),counts);pairs={}
    for a,b in combinations(range(5),2):
        t=(cls[a],cls[b]);
        if t in pairs:continue
        ix=[a,b]+[j for j in range(5) if j not in (a,b)];F=(2*v.copy())[:,np.argsort(ix)];F[:,a]=F[:,b]=v[:,0]+v[:,1]
        const=np.sort(F,axis=1)[:,2];F-=const[:,None]
        ang=np.stack([F[:,cls==j].sum(axis=1) for j in range(len(counts))],axis=1)
        extra=np.column_stack([v[:,0]-v[:,1],np.full(len(v),t[0]),np.full(len(v),t[1]),1-2*((m*const)%2)])
        pairs[t]=(np.ascontiguousarray(ang),np.ascontiguousarray(extra))
    return pairs


def one(p,i,m,parts,inner):
    cts=np.array(parts,dtype=np.int64);n=len(parts)
    if max(parts)>=4:return dict(symmetry=1)
    lo=arb(i)/200;hi=arb(i+1)/200;floorq=arb(73)/64
    if 5*hi**4/16<floorq:return dict(vertical=1)
    v,c,loss=model(p,i,inner);tb=trig();ff=features(v,parts,m);record=Counter();depth=0
    threshold=low((lo-16/(5*lo**4))*2/hi*Q**2)
    arc=low(max(arb(0),(floorq-8/(5*lo)).lower())*16/(5*hi**4)*Q**2)
    queue=[(np.zeros(n,dtype=np.int64),np.full(n,Q,dtype=np.int64),0)]
    while queue:
        l,h,d=queue.pop();depth=max(depth,d)
        # Eliminate every coordinate by the weighted sum of all the others.
        for _ in range(3):
            L=np.maximum.accumulate(l);H=np.minimum.accumulate(h[::-1])[::-1].copy()
            l=np.maximum(L,-((cts@H-cts*H-m*Q)//cts));h=np.minimum(H,(m*Q-cts@L+cts*L)//cts)
        if np.any(l>h):record['sum_or_order']+=1;continue
        l5=np.repeat(l,cts);h5=np.repeat(h,cts);w=np.r_[h5[:5-m],Q-l5[5-m:]]
        if w@w<threshold or np.min(np.minimum(h,Q-l)**2)<arc:record['short']+=1;continue
        kind=None
        for (a,b),(f,extra) in ff.items():
            lower,upper=check(l,h,f,extra,c,tb,loss)
            if a!=b and (lower>0 or upper<0):kind='angular_gradient';break
            if a==b and lower>0:kind='negative_second';break
        if kind:record[kind]+=1;continue
        j=int(np.argmax(h-l));mid=(h[j]+l[j])//2
        if d>=64 or h[j]-l[j]<=1: raise ArithmeticError((p,i,m,parts,d,l.tolist(),h.tolist()))
        x=h.copy();y=l.copy();x[j]=mid;y[j]=mid
        queue.extend([(l,x,d+1),(y,h,d+1)]);record['split']+=1
    return dict(depth=depth,**record)


def run(p,i,inner):
    groups=[]
    for mask in range(16):
        cuts=[-1,*[j for j in range(4) if mask&(1<<j)],4]
        groups.append(tuple(b-a for a,b in zip(cuts,cuts[1:])))
    assert len(set(groups))==16
    records=[dict(parts=parts,total=m,tree=one(p,i,m,parts,inner)) for parts in groups for m in (1,2)]
    nodes=sum(sum(x for k,x in r['tree'].items() if k!='depth') for r in records)
    doc=dict(rank=p,lo=f'{i}/200',hi=f'{i+1}/200',inner=inner,records=records,nodes=nodes)
    (OUT/f'composition_{p}_{i}_{inner}.json').write_text(json.dumps(doc,separators=(',',':'))+'\n')
    print(p,i,nodes,flush=True)


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('rank',type=int,choices=[2,3]);ap.add_argument('bins',type=int,nargs='+');ap.add_argument('--inner',type=int,default=24);z=ap.parse_args();ctx.prec=140
    for i in z.bins:run(z.rank,i,z.inner)
