"""Necessary projected mixed-plane phase constraints at a candidate minimum."""
import argparse
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import sqrt
import numpy as np
from numba import njit


def unsigned(v):
    return tuple(-x for x in v) if next((x for x in v if x),1)<0 else tuple(v)


def cliques():
    vertices=list(product(range(2),repeat=3))
    rows=sorted({unsigned(np.subtract(a,b)) for a,b in combinations(vertices,2)})
    ids={tuple(k):i for i,k in enumerate(rows)}
    edges=lambda u,v:ids[unsigned(np.subtract(u,v))]
    groups={}
    for n in (3,4,5):
        seen=set()
        for shape in combinations(vertices,n):
            cycles=set()
            for rest in permutations(shape[1:]):
                if rest[0]>rest[-1]:continue
                p=(shape[0],)+rest
                cycles.add(tuple(sorted(edges(p[i-1],p[i]) for i in range(n))))
            seen.add(tuple(sorted(cycles)))
        # Different cycles can yield identical multisets of edges.
        count=max(map(len,seen)); rr=[]
        for z in sorted(seen):rr.append(list(z)+[z[0]]*(count-len(z)))
        groups[n]=np.array(rr,np.int64)
    return np.array(rows,np.int64),groups


@njit(cache=True)
def largest_cycle(delta,cycles):
    best=0.
    for shape in cycles:
        lowest=100.
        for cycle in shape:
            val=0.
            for i in cycle:val+=delta[i]
            lowest=min(lowest,val)
        best=max(best,lowest)
    return best


@njit(cache=True)
def score(gr,ir,rows,t3,t4,t5,area):
    sql=np.empty(len(rows));bmax=2*area/sqrt(3.)
    a=gr[0,0]
    for i,v in enumerate(rows):
        q=0.; iq=0.
        for j in range(3):
            for k in range(3):q+=v[j]*gr[j,k]*v[k];iq+=v[j]*ir[j,k]*v[k]
        if q<a-1.e-9 or iq<39/32*(area/sqrt(2.))**(2/3)-1.e-9:return 200.
        sql[i]=q
    delta=np.sqrt(np.maximum(0.,1-bmax/area**2*sql))
    return max(2*delta.max(),largest_cycle(delta,t3),largest_cycle(delta,t4),largest_cycle(delta,t5))


@njit(cache=True)
def census(area,n,rows,t3,t4,t5):
    best=300.;kept=count=0;arg=np.zeros(5)
    for a in np.linspace(1,(2/area**2)**(1/3),n):
        for x in np.linspace(0,.5,n):
            b0=a*(1-x*x);b1=2/(sqrt(3.)*area*sqrt(a))
            if b0>b1:continue
            for b in np.linspace(b0,b1,n):
                c=1/(area*area*a*b)
                for z in np.linspace(0,.5,n):
                    if c+b*z*z<b-1.e-9:continue
                    for y in np.linspace(-.5,.5,2*n-1):
                        g=np.array([[a,a*x,a*y],[a*x,b+a*x*x,b*z+a*x*y],[a*y,b*z+a*x*y,c+b*z*z+a*y*y]])
                        val=score(g,np.linalg.inv(g),rows,t3,t4,t5,area)
                        if val>100: continue
                        count+=1
                        if val<=1:kept+=1
                        if val<best:best=val;arg=np.array([a,b,x,y,z])
    return best,arg,kept,count


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('areas',nargs='+',type=float);p.add_argument('--n',type=int,default=14)
    a=p.parse_args();v,c=cliques()
    for A in a.areas:
        r=census(A,a.n,v,c[3],c[4],c[5]);print(A,r,flush=True)
