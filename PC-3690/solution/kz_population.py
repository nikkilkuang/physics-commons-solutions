"""Estimate the size of a full fourteen-coordinate energy comparison tree by resampling."""
import argparse
from itertools import combinations,product
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit
from scipy.optimize import linprog
from flat_support import DATA,CONST,REF,DEN,MAXQ,TABLE
from area_affine import SKEW,weights_table,PREC
from frame_bernstein import UP
from ewald import charges,PAIRS

AX=np.array(list(combinations(range(5),2)),int)
UT=np.array(UP[1]);UP10=np.array(UP[2])
FLOOR=39/32;TOP=1.414125;AREA=151/128
SLOPE=np.zeros((5,4),float)
for i in range(4):SLOPE[i,i]=1;SLOPE[i+1,i]=-1


def reduced_box():
    rows=list(np.eye(4));rhs=[np.log(FLOOR),2*np.log(AREA),2*np.log(AREA),np.log(FLOOR)]
    rows.append(-np.eye(4)[0]);rhs.append(-np.log(TOP))
    for d,cap in [(2,4/3),(3,2),(4,4),(5,8)]:
        for i in range(6-d):
            rows.append(SLOPE[i:i+d].sum(0)-d*SLOPE[i]);rhs.append(-np.log(cap))
    A=np.stack(rows);b=np.array(rhs);box=np.zeros((2,14))
    for i in range(4):
        for s in (0,1):
            z=linprog((1-2*s)*np.eye(4)[i],A_ub=-A,b_ub=-b,bounds=(None,None),method='highs')
            assert z.success
            box[s,i]=(1-2*s)*z.fun+(2*s-1)*1.e-6
    for j,(i,k) in enumerate(AX):
        box[0,4+j]=0 if k==i+1 else -.5;box[1,4+j]=.5
    return box,A,b


def integer_points(M=1):
    vec=[]
    for z in product(range(-M,M+1),repeat=5):
        if not any(z) or next(x for x in z if x)<0:continue
        if np.gcd.reduce(np.abs(z))!=1:continue
        vec.append(z)
    vec=np.array(vec,np.int64)
    return vec[np.argsort((vec*vec).sum(1),kind='stable')]


@njit(cache=True)
def small_interval(lo,hi,slope=SLOPE):
    m=(lo+hi)/2;r=(hi-lo)/2
    N=np.eye(5);H=np.zeros((5,5))
    for j in range(10):
        i,k=AX[j];N[i,k]=m[4+j];H[i,k]=r[4+j]
    B=np.eye(5)
    for j in range(1,5):
        for i in range(j-1,-1,-1):
            for k in range(i+1,j+1):B[i,j]-=N[i,k]*B[k,j]
    K=np.abs(B)@H;L=K@np.abs(B);R=K@L
    v=K@R;R+=v;R+=K@v
    w=slope@m[:4];wh=np.abs(slope)@r[:4]
    return m,r,N,H,B,L,R,w,wh


@njit(cache=True)
def geometry(lo,hi,m,r,N,h,B,L,R,w,wh,mat,rhs,vec):
    for i in range(len(rhs)):
        if mat[i]@m[:4]+np.abs(mat[i])@r[:4]<rhs[i]-1.e-10:return 1
    upper=np.exp(w+wh);lower=np.exp(w-wh);dmin=np.exp(lo[0])
    # A shortest projected primitive test in every suffix. The upper bound
    # keeps the full translation correlations within each linear shear row.
    for v in vec:
        first=0
        while v[first]==0:first+=1
        q=N@v;delta=h@np.abs(v);z=(np.abs(q)+delta)**2*upper
        s=0.
        for i in range(4,-1,-1):
            s+=z[i]
            if i<=first and s<lower[i]-1.e-9:return 2
    for v in vec:
        q=v@B;delta=np.abs(v)@(L+R)
        if np.sum((np.abs(q)+delta)**2/lower)<FLOOR-1.e-9:return 3
    return 0


@njit(cache=True)
def jets(m,r,N,h,B,L,R,w,wh,slope=SLOPE):
    G=np.empty((2,5,5));D=np.zeros((14,2,5,5));E=np.zeros((2,5,5))
    for du in (0,1):
        if not du:v=N;lin=h;rest=np.zeros((5,5))
        else:v=B.T;lin=L.T;rest=R.T
        sign=1-2*du;e=np.exp(sign*w);up=np.exp(wh)
        G[du]=v.T@(e.reshape((5,1))*v)
        for k in range(4):
            D[k,du]=v.T@((e*slope[:,k]*r[k]*sign).reshape((5,1))*v)
        for j in range(10):
            a,b=AX[j]
            T=np.zeros((5,5))
            if du:T=-np.outer(B[b,:],B[:,a])*r[4+j]
            else:T[a,b]=r[4+j]
            half=T.T@(e.reshape((5,1))*v);D[4+j,du]=half+half.T
        for k in range(5):
            V=np.abs(v[k]);d=lin[k];RR=rest[k];M=d+RR
            E[du]+=e[k]*((np.expm1(wh[k])-wh[k])*np.outer(V,V)
                    +np.expm1(wh[k])*(np.outer(V,d)+np.outer(d,V))
                    +up[k]*(np.outer(V,RR)+np.outer(RR,V)+np.outer(M,M)))
    return G,D,E


@njit(cache=True)
def quadratic_terms(G):
    Q=np.zeros((10,10))
    for i in range(10):
        a,b=AX[i]
        for j in range(10):
            c,d=AX[j];Q[i,j]=G[a,c]*G[b,d]-G[a,d]*G[b,c]
    return Q


@njit(cache=True)
def support(G,V,Z,W,table,orient):
    # Floating pilot. Both vector and binary samples are integral charge packets.
    T=np.zeros((2,5,5));val=CONST[1]
    for du in (0,1):
        A=G[du];Q=quadratic_terms(A)
        for p in (1,2):
            rows=V if p==1 else Z;mat=A if p==1 else Q
            avg=np.zeros_like(mat);slot=2*(p-1)+(du^orient)
            for k in range(len(rows)):
                z=rows[k];q=0.
                for i in range(len(z)):
                    if z[i]:
                        for j in range(len(z)):
                            q+=z[i]*z[j]*mat[i,j]
                ix=int(np.rint(DEN*q));ix=max(DEN if p==1 else DEN//2,ix)
                if ix>MAXQ*DEN:continue
                wt=1 if p==1 else W[k];val+=wt*table[slot,ix,1,0]/PREC
                slope=wt*table[slot,ix,1,1]/PREC
                if p==2:slope/=np.sqrt(q)
                for i in range(len(z)):
                    if z[i]:
                        for j in range(len(z)):
                            avg[i,j]+=slope*z[i]*z[j]
            if p==1:T[du]+=avg
            else:
                for i in range(10):
                    a,b=AX[i]
                    for j in range(10):
                        c,d=AX[j];z=avg[i,j]
                        T[du,a,c]+=z*A[b,d];T[du,a,d]-=z*A[b,c]
                        T[du,b,c]-=z*A[a,d];T[du,b,d]+=z*A[a,c]
    return val,T


@njit(cache=True)
def upper_trace(slopes,G,D,E):
    center=np.sum(slopes*G);delta=np.sum(np.abs(slopes)*E)
    for k in range(14):delta+=abs(np.sum(slopes*D[k]))
    return center+delta


@njit(cache=True)
def grade(lo,hi,mat,rhs,testvec,V,Z,W,table,centers):
    m,r,N,h,B,L,R,w,wh=small_interval(lo,hi)
    g=geometry(lo,hi,m,r,N,h,B,L,R,w,wh,mat,rhs,testvec)
    if g:return g
    G,D,E=jets(m,r,N,h,B,L,R,w,wh)
    # Test all saved determinant-one D/D* center proposals after preselecting
    # at the midpoint. Distance membership is used only as a global-minimum gate.
    for C in centers:
        if np.sum(C*G)<10+(9/16)**2 and upper_trace(C,G,D,E)<10+(9/16)**2:return 4
    val,T=support(G,V,Z,W,table,0)
    if val-upper_trace(T,G,D,E)>REF[1]+1.e-9:return 5
    return 0


@njit(cache=True)
def batch(boxes,mat,rhs,vec,V,Z,W,table,centers):
    out=np.zeros(len(boxes),np.int64)
    for j in range(len(boxes)):out[j]=grade(boxes[j,0],boxes[j,1],mat,rhs,vec,V,Z,W,table,centers)
    return out


def run(args):
    rng=np.random.default_rng(args.seed);root,A,b=reduced_box();A=A.astype(float)
    vec=integer_points().astype(float)
    from area_affine import packet
    class Ident:
        def floating_metric(self,p,d):return np.eye(5)
    raw=packet(Ident(),None,args.vector,args.area);V=raw[0][0];Z,W=raw[1]
    table=weights_table();cc=np.empty((0,2,5,5))
    if args.centers:
        dt=np.load(args.centers);cc=dt['centers']
    measure=np.sqrt(np.r_[np.full(4,2),np.full(10,2.)])
    boxes=root[None];factor=1.;history=[];start=perf_counter()
    for level in range(args.depth+1):
        rs=batch(boxes,A,b,vec,V,Z,W,table,cc);good=(rs==0).sum()
        rec=dict(level=level,tests=len(boxes),kept=int(good),factor=factor,estimated_survivors=float(good*factor),
                 cuts=np.bincount(rs,minlength=6).tolist(),seconds=perf_counter()-start)
        history.append(rec)
        if level%4==0:print(rec,flush=True)
        if not good:break
        bb=boxes[rs==0]
        if len(bb)>args.samples:
            factor*=len(bb)/args.samples;bb=bb[rng.choice(len(bb),args.samples,replace=False)]
        ax=np.argmax((bb[0,1]-bb[0,0])*measure);mid=(bb[:,1,ax]+bb[:,0,ax])/2
        L=bb.copy();R=bb.copy();L[:,1,ax]=mid;R[:,0,ax]=mid;boxes=np.concatenate((L,R))
    return dict(params=vars(args),history=history,seconds=perf_counter()-start,charges=[len(V),len(Z)],box=root.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--samples',type=int,default=128);p.add_argument('--depth',type=int,default=90)
    p.add_argument('--seed',type=int,default=369305);p.add_argument('--vector',type=float,default=7.5);p.add_argument('--area',type=float,default=3.15)
    p.add_argument('--centers');a=p.parse_args();z=run(a)
    f=DATA/f'kz_population_{a.seed}_{a.samples}.json';f.write_text(json.dumps(z,indent=2)+'\n')
