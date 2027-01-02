"""Necessary fibre tests in the joint least-plane chart of a competing global minimizer."""
import argparse
import json
from fractions import Fraction
from itertools import product
from math import ceil, floor, sqrt
from time import perf_counter

import numpy as np
from numba import njit

from plane_phase_geometry import cliques


EPS=2.**-32
LIMIT=1.414125
SHORT=39/32
AREA_ROWS=np.array([(1,0),(0,1),(1,1),(1,-1)],np.int64)


def test_rows():
    cube,cycles=cliques()
    extra=[v for v in product(range(-2,3),range(-2,3),range(-1,2))
           if next((k for k in v if k),0)>0 and tuple(v) not in map(tuple,cube)]
    return np.vstack([cube,np.array(extra)]),cycles


def table(v,N):
    nodes=np.indices((N,N,N),dtype=np.int32).reshape(3,-1)
    out=np.empty((len(v),N+2,N**3//64),np.uint64)
    for i,row in enumerate(v):
        a=(row@nodes)%N;w=2*np.minimum(a,N-a)
        for j in range(N+2):out[i,j]=np.ascontiguousarray(np.packbits(w>=j,bitorder='little')).view(np.uint64)
    return out


@njit(cache=True)
def magnitude(v,e):
    return max(0.,abs(v)-e)**2,(abs(v)+e)**2


@njit(cache=True)
def forms(P,s,t,u,ds=0.,dt=0.,du=0.,inverse=False):
    # Q or Q^-1 over the whole ternary shape and the argument box.
    a,b,c,A,B,C,x,y,z,ex,ey,ez=P
    if not inverse:
        f=s+x*t+y*u;e=ds+abs(x)*dt+ex*(abs(t)+dt)+abs(y)*du+ey*(abs(u)+du)
        g=t+z*u;d=dt+abs(z)*du+ez*(abs(u)+du)
        l,h=magnitude(f,e);m,n=magnitude(g,d);r,w=magnitude(u,du)
        return a*l+b*m+c*r-EPS,A*h+B*n+C*w+EPS
    f=t-x*s;e=dt+abs(x)*ds+ex*(abs(s)+ds)
    h0=x*z-y;dh=ex*(abs(z)+ez)+abs(x)*ez+ey
    g=u-z*t+h0*s;d=du+abs(z)*dt+ez*(abs(t)+dt)+abs(h0)*ds+dh*(abs(s)+ds)
    l,h=magnitude(s,ds);m,n=magnitude(f,e);r,w=magnitude(g,d)
    return l/A+m/B+r/C-EPS,h/a+n/b+w/c+EPS


@njit(cache=True)
def scales(lo,hi,Alo,Ahi,v):
    a,b,x,y,z,k,t=lo;A,B,X,Y,Z,K,T=hi
    c=1/(Ahi**2*A*B)-EPS;C=1/(Alo**2*a*b)+EPS
    P=np.array([a,b,c,A,B,C,(x+X)/2,(y+Y)/2,(z+Z)/2,(X-x)/2,(Y-y)/2,(Z-z)/2])
    q=np.empty((len(v),2));st=np.empty((13,2));lens=np.empty((4,2));ds=np.zeros((4,len(v)))
    ret=0
    floor_q=max(SHORT,(4/9)*Alo**4-EPS)
    if B+A*X**2<a-EPS or C+B*Z**2<b-EPS or 1/k+K*T**2<k-EPS or Ahi*K<floor_q-EPS:
        ret=1
    for j,vec in enumerate(v):
        q[j]=forms(P,vec[0],vec[1],vec[2])
        if q[j,1]<a-EPS:ret=2
        if j<13:
            st[j]=forms(P,vec[0],vec[1],vec[2],0.,0.,0.,True)
            if st[j,1]<floor_q-EPS:ret=3
    for i,bc in enumerate(AREA_ROWS):
        h=bc[1];g=-bc[0]
        l,r=magnitude(h+g*(t+T)/2,abs(g)*(T-t)/2)
        lens[i,0]=k*l+g*g/K-EPS;lens[i,1]=K*r+g*g/k+EPS
        for j in range(len(v)):
            d=sqrt(max(0.,1-lens[i,1]*q[j,1]/Alo-EPS))-EPS
            ds[i,j]=max(0.,d)
            if d>.5+EPS:ret=4
    for j in range(len(v)):
        if ds[0,j]+ds[1,j]+max(ds[2,j],ds[3,j])>1+EPS:ret=4
    return ret,P,q,st,lens,ds


@njit(cache=True)
def phase_masks(v,n,tabs,d):
    out=np.full((4,n**3//64),np.uint64(0xffffffffffffffff))
    for i in range(4):
        for j in range(len(v)):
            if i<2:top=1-d[1-i,j]-max(d[2,j],d[3,j])
            else:top=1-d[0,j]-d[1,j]
            rad=(1 if i<2 else 2)*(abs(v[j,0])+abs(v[j,1])+abs(v[j,2]))
            l=max(0,int(ceil(2*n*d[i,j]-rad-EPS)))
            h=min(n,int(floor(2*n*min(.5,top)+rad+EPS)))+1
            if l>=h:out[i,:]=0;break
            for s in range(out.shape[1]):
                out[i,s]&=tabs[j,l,s]&(~tabs[j,h,s])
    return out


@njit(cache=True)
def marked_bit(mask,j):
    return (mask[j//64]>>np.uint64(j%64))&np.uint64(1)


@njit(cache=True)
def coordinates(j,N):
    v=np.array([j//(N*N),(j//N)%N,j%N],np.int64)
    for k in range(3):
        if v[k]>N//2:v[k]-=N
    return v


@njit(cache=True)
def dual_checks(P,y,rad,projlo,projhi,pure,v,st,Alo,extra):
    # Any feasible dual lift of squared length <=LIMIT has all coordinates
    # in this nearest-integer range. For the mixed-plane *upper* tests any
    # finite list of lifts is allowed.
    short=10.;need=(pure>LIMIT and projlo<=LIMIT)
    qmin=max(SHORT,(4/9)*Alo**4-EPS)
    for n0 in range(-1,2):
        for n1 in range(-1,2):
            for n2 in range(-1,2):
                a=y[0]+n0;b=y[1]+n1;c=y[2]+n2
                if need or projhi<qmin:
                    low,high= forms(P,a,b,c,rad,rad,rad,True)
                    if projhi+high<qmin-EPS:return False,10.
                    short=min(short,projlo+low)
                if extra:
                    for h in range(13):
                        threshold=1-projhi*st[h,1]/Alo**2-EPS
                        if threshold<=0:continue
                        x,w,z=v[h]
                        s=w*c-z*b;t=z*a-x*c;u=x*b-w*a
                        _,q= forms(P,s,t,u,rad*(abs(w)+abs(z)),rad*(abs(z)+abs(x)),rad*(abs(x)+abs(w)))
                        if q < threshold:return False,10.
    return True,short


@njit(cache=True)
def short_primal(y1,y2,N,lo,hi,Alo,Ahi,q,v,pure):
    attainable=pure<=LIMIT
    qmin=max(SHORT,(4/9)*Alo**4-EPS)
    k=lo[5];K=hi[5];t=(lo[6]+hi[6])/2;e=(hi[6]-lo[6])/2
    for j,row in enumerate(v):
        m=q[j,0]
        if m>LIMIT or (attainable and q[j,1]>=qmin):continue
        a1=(row[0]*y1[0]+row[1]*y1[1]+row[2]*y1[2])%N
        a2=(row[0]*y2[0]+row[1]*y2[1]+row[2]*y2[2])%N
        if 2*a1>N:a1-=N
        if 2*a2>N:a2-=N
        rad=(abs(row[0])+abs(row[1])+abs(row[2]))/(2*N)
        for n1 in range(-1,2):
            for n2 in range(-1,2):
                a=n1+a1/N;b=n2+a2/N
                f=a+t*b;delta=rad*(1+abs(t))+e*(abs(b)+rad)
                lb=k*max(0.,abs(f)-delta)**2+max(0.,abs(b)-rad)**2/K
                if m+Alo*lb<=LIMIT+EPS:attainable=True
                if q[j,1]<qmin:
                    ub=K*(abs(f)+delta)**2+(abs(b)+rad)**2/k
                    if q[j,1]+Ahi*ub<qmin-EPS:return False
    return attainable


@njit(cache=True)
def solve_mask(lo,hi,Alo,Ahi,v,N,tabs,P,q,st,lens,d,extra=True,cap=200000,centers=None,radii=None):
    masks=phase_masks(v,N,tabs,d)
    if any_empty(masks):return 5,0
    pure_primal=Alo*lo[5]-EPS
    pure_dual=st[:,0].min()-EPS
    indices=np.empty((4,N**3),np.int32);lengths=np.zeros(4,np.int32)
    good_short=np.zeros((4,N**3),np.bool_)
    for j in range(4):
        rad=(1 if j<2 else 2)/(2*N)
        pl=lens[j,0]/Ahi-EPS;ph=lens[j,1]/Alo+EPS
        mixed=extra and ph*st[:,1].min()/Alo**2<1
        needed=(pure_dual>LIMIT and pl<=LIMIT) or ph<max(SHORT,(4/9)*Alo**4-EPS)
        for z in range(N**3):
            if not marked_bit(masks[j],z):continue
            good=True;short=10.
            if mixed or needed:
                y=coordinates(z,N)/N
                good,short=dual_checks(P,y,rad,pl,ph,pure_dual,v,st,Alo,mixed)
            if not good:
                masks[j,z//64]&=~(np.uint64(1)<<np.uint64(z%64));continue
            good_short[j,z]=short<=LIMIT+EPS
            indices[j,lengths[j]]=z;lengths[j]+=1
        if lengths[j]==0:return 6,0
    if pure_dual>LIMIT and not good_short.any():return 7,0
    cost=0;ball_hit=False
    for i in range(lengths[0]):
        ix=indices[0,i];a=coordinates(ix,N)
        for j in range(lengths[1]):
            iy=indices[1,j];b=coordinates(iy,N);cost+=1
            if cost>=cap:return 0,cost
            s=((a[0]+b[0])%N*N+(a[1]+b[1])%N)*N+(a[2]+b[2])%N
            t=((a[0]-b[0])%N*N+(a[1]-b[1])%N)*N+(a[2]-b[2])%N
            if not marked_bit(masks[2],s) or not marked_bit(masks[3],t):continue
            if pure_dual>LIMIT and not (good_short[0,ix] or good_short[1,iy] or good_short[2,s] or good_short[3,t]):continue
            if not short_primal(a,b,N,lo,hi,Alo,Ahi,q,v,pure_primal):continue
            if centers is not None:
                inside=False
                for h in range(len(centers)):
                    dist=0.
                    for k in range(3):
                        e=a[k]/N-centers[h,k];f=b[k]/N-centers[h,3+k]
                        dist+=(abs(e-np.rint(e))+.5/N+EPS)**2+(abs(f-np.rint(f))+.5/N+EPS)**2
                    if dist+EPS<radii[h]:inside=True;break
                if inside:
                    ball_hit=True;continue
            return 0,cost
    return (9 if ball_hit else 8),cost


@njit(cache=True)
def any_empty(masks):
    for i in range(4):
        seen=False
        for k in range(masks.shape[1]):
            if masks[i,k]:seen=True;break
        if not seen:return True
    return False


def witness(N,steps,area):
    from collections import Counter
    from flat_support import DATA
    v,cycles=test_rows();tabs=table(v,N)
    if area==Fraction(33,25):path=DATA/'phase_area_1320_m32.json'
    else:path=DATA/'phase_area_1325_m32.json'
    tlo,thi=np.array(json.loads(path.read_text())['witness'])
    t=perf_counter();counts=Counter();result=[]
    bs=np.linspace(.90625,1.15625,steps+1);ts=np.linspace(0,.5,steps+1)
    Alo=float(area)-EPS;Ahi=4/3+EPS
    for b,B in zip(bs[:-1],bs[1:]):
        for x,X in zip(ts[:-1],ts[1:]):
            lo=np.r_[tlo,b,x];hi=np.r_[thi,B,X]
            ret,P,q,st,lens,d=scales(lo,hi,Alo,Ahi,v)
            if not ret:ret,_=solve_mask(lo,hi,Alo,Ahi,v,N,tabs,P,q,st,lens,d)
            counts[ret]+=1
            if not ret:result.append([b,B,x,X])
    print(N,steps,counts,len(result),perf_counter()-t,result[:3],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mesh',type=int,default=16);p.add_argument('--steps',type=int,default=12)
    p.add_argument('--area',type=Fraction,default=Fraction(33,25))
    a=p.parse_args();witness(a.mesh,a.steps,a.area)
