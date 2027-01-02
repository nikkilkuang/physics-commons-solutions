"""Chordal trace upper bounds on a block metric and the complete shear cell."""
import json
import numpy as np
import sympy as sp
from flint import arb
from numba import njit
from certify import lattices
from flat_support import DATA
from lines import ball
from binary_support import am

SAFETY=2.**-31


def centers():
    rec=json.loads((DATA/'high_area_centers.json').read_text())
    raw={k:a.T*a for k,a in lattices().items()}
    coeff=[];X=[];ix=[];limits=[]
    for i,r in enumerate(rec):
        H=raw[r['name']]
        scale=1/ball(H.det()).root(5)
        exact=list(map(lambda a:sp.Matrix(a).applyfunc(sp.Rational),(r['B'],r['M'])))
        B,M=[am(m)*scale for m in exact]
        arr=np.zeros((4,3,3))
        for s,A in enumerate((B,B.inv(),M,M.inv())):
            for a in range(A.nrows()):
                for b in range(A.ncols()):
                    z=float(A[a,b].mid())
                    assert abs(A[a,b]-arb(z))<arb(2)**-47 and abs(z)<8
                    arr[s,a,b]=z
        coeff.append(arr);limits.append((9/16 if r['name'] in ('D5','D5dual') else .5)**2)
        for m in r['marks']:
            g=sp.Matrix(m['basis']);x=sp.Matrix(m['X']).applyfunc(sp.Rational)
            assert abs(g.det())==1
            h=g.T*H*g
            assert h[:2,:2]==exact[0] and h[:2,2:]==exact[0]*x and h[2:,2:]==exact[1]+x.T*exact[0]*x
            xx=np.asarray(x,float);X.append(xx.ravel());ix.append(i)
            for a,b in zip(x,xx.ravel()):assert abs(ball(a)-arb(b))<arb(2)**-48
    return np.array(coeff),np.array(limits),np.array(X),np.array(ix)


@njit(cache=True)
def outer(B,low,high,co,rad):
    for i in range(3):
        for j in range(3):
            h=co[i]*co[j]
            d=abs(co[i])*rad[j]+abs(co[j])*rad[i]+rad[i]*rad[j]+SAFETY
            l=h-d;r=h+d
            B[i,j,0]+= min(low*l,high*l)-SAFETY
            B[i,j,1]+= max(low*r,high*r)+SAFETY


@njit(cache=True)
def block_intervals(lo,hi,Alo,Ahi,P):
    a,b,c,A,B,C,x,y,z,ex,ey,ez=P
    k,K=lo[5],hi[5];t=(lo[6]+hi[6])/2;et=(hi[6]-lo[6])/2
    Q=np.zeros((4,3,3,2));zero=np.zeros(3)
    def v(a,b,c):return np.array([a,b,c],np.float64)
    outer(Q[0],Alo*k,Ahi*K,v(1.,t,0.),v(0.,et,0.))
    outer(Q[0],Alo/K,Ahi/k,v(0.,1.,0.),zero)
    outer(Q[1],1/(Ahi*K),1/(Alo*k),v(1.,0.,0.),zero)
    outer(Q[1],k/Ahi,K/Alo,v(-t,1.,0.),v(et,0.,0.))
    outer(Q[2],a,A,v(1.,x,y),v(0.,ex,ey))
    outer(Q[2],b,B,v(0.,1.,z),v(0.,0.,ez))
    outer(Q[2],c,C,v(0.,0.,1.),zero)
    outer(Q[3],1/A,1/a,v(1.,0.,0.),zero)
    outer(Q[3],1/B,1/b,v(-x,1.,0.),v(ex,0.,0.))
    outer(Q[3],1/C,1/c,v(x*z-y,-z,1.),v((abs(x)+ex)*ez+abs(z)*ex+ey,ez,0.))
    return Q


@njit(cache=True)
def shape_limits(lo,hi,Alo,Ahi,P,ref,limits):
    Q=block_intervals(lo,hi,Alo,Ahi,P);out=np.full(len(ref),-1.)
    B=np.max(np.sum(np.maximum(np.abs(Q[0,:,:,0]),np.abs(Q[0,:,:,1])),axis=1))+SAFETY
    C=np.max(np.sum(np.maximum(np.abs(Q[3,:,:,0]),np.abs(Q[3,:,:,1])),axis=1))+SAFETY
    for g,group in enumerate(ref):
        top=-10.
        for s in range(4):
            for a in range(3):
                for b in range(3):
                    r=group[s^1,a,b]
                    top+=max(r*Q[s,a,b,0],r*Q[s,a,b,1])
        # Each fixed matrix entry is independently within 2^-47 of its
        # binary64 approximation, including at the two inverses.
        rad=limits[g]-top-256*SAFETY
        if rad<=0.:continue
        B0=np.max(np.sum(np.abs(group[0]),axis=1))+SAFETY
        C0=np.max(np.sum(np.abs(group[3]),axis=1))+SAFETY
        out[g]=rad/(B*C0+B0*C+64*SAFETY)-64*SAFETY
    return out
