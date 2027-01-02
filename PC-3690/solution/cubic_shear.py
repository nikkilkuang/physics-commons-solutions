"""Parity-averaged Fourier comparisons on the cubic 2+3 torus through D5."""
import argparse
import json
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm
from pathlib import Path
from time import perf_counter

import numpy as np

from flat_support import DATA, REF
from parabolic23 import Expansion, gram
from ewald import energy

CYCLES=[(a,b,a+3,b+3) for a,b in combinations(range(3),2)]


@lru_cache(None)
def polynomials(n):
    T=[[1],[1,-2]];U=[[1],[2,-4]]
    for j in range(2,n+1):
        for list_ in (T,U):
            a=list_[-1];b=list_[-2];row=[0]*(len(a)+1)
            for k,x in enumerate(a):row[k]+=2*x;row[k+1]-=4*x
            for k,x in enumerate(b):row[k]-=x
            list_.append(row)
    return T,U


def controls(power,degree):
    return [sum((F(comb(i,k),comb(degree,k))*x for k,x in enumerate(power) if k<=i),F()) for i in range(degree+1)]


def basis(degree):
    T,U=polynomials(degree)
    plain=list(map(lambda x:controls(x,degree),T[:degree+1]))
    sinus=[[F(0)]*(degree+1)]+[controls(x,degree) for x in U[:degree]]
    den=lcm(*(v.denominator for a in plain+sinus for v in a))
    return den,[np.array([[int(z*den) for z in row] for row in a],dtype=np.int64).T for a in (plain,sinus)]


def contract(array,matrices):
    for i,m in enumerate(matrices):
        array=np.moveaxis(np.tensordot(m,array,axes=(1,i)),0,i)
    return array


def build_floating(B,C,cut):
    spec=Expansion(B,C,cut,24);F0=energy(gram(B,C,np.zeros((2,3))),5.5,13.)
    w=spec.freq;n=int(abs(w).max());coef=spec.coeff[:,1:];base=2*spec.const[1:]-F0[1:]+coef.sum(axis=0)
    ans=[]
    for s in range(2):
        ans.append(grid_tensor(w,coef[:,s],base[s],n))
    return np.stack(ans),spec


def grid_tensor(w,coef,base,n):
    # Dense Bernstein representation of the lower polynomial after bounding
    # each four-sine term by the average of its six pairwise square products.
    den,(T,U)=basis(n)
    a=np.abs(w);inds=tuple(a.T);parity=1-2*(w.sum(axis=1)%2)
    counts=np.zeros((n+1,)*6)
    np.add.at(counts,inds,parity*coef)
    model=contract(counts,[T/den]*6)+base
    square=np.array(controls([0,4,-4],n),float)
    for cyc in CYCLES:
        # Each U_(k-1) has absolute value at most k on [-1,1].
        sig=np.prod(np.sign(w[:,cyc]),axis=1)
        amp=np.zeros((n+1,)*6);np.add.at(amp,inds,parity*coef*sig)
        # First combine modes with equal entry magnitudes and different signs.
        m=np.arange(n+1,dtype=float)
        tensor=abs(amp)
        for i in cyc:
            sh=[1]*6;sh[i]=n+1;tensor=tensor*m.reshape(sh)
        K=tensor.sum()
        poly=np.zeros_like(model)
        for i,j in combinations(cyc,2):
            s=[1]*6;r=s.copy();s[i]=r[j]=n+1
            poly+=square.reshape(s)*square.reshape(r)/6
        model-=K*poly
    return model


def split_tensor(x,i):
    q=np.moveaxis(x,i,-1);l=np.empty_like(q);r=np.empty_like(q)
    n=q.shape[-1]-1
    for j in range(n+1):
        l[...,j]=q[...,0];r[...,n-j]=q[...,-1]
        if j<n:q=(q[...,:-1]+q[...,1:])/2
    return np.moveaxis(l,-1,i),np.moveaxis(r,-1,i)


def visit(net,depth,scale,delta,cap,ref=REF):
    # Pilot. Final certificate uses integer bisection and Arb for each D leaf.
    counts={};minval=np.ones(2)*1.e4;maxr=0.;nn=0;worst=0
    def rec(lo,hi,A,d):
        nonlocal nn,minval,maxr,worst
        nn+=1;worst=max(worst,d)
        mn=np.min(A,axis=(1,2,3,4,5,6))
        if np.all(mn>ref+1.e-9):
            t='value';minval=np.minimum(minval,mn)
        else:
            rad=delta+scale*np.linalg.norm(np.arcsin(np.sqrt(hi)))/np.pi
            if rad<51/256:
                t='D';maxr=max(maxr,rad)
            elif d>=depth or nn>=cap:t='open'
            else:
                # Longest coordinate width in physical shear angle.
                width=np.arcsin(np.sqrt(hi))-np.arcsin(np.sqrt(lo))
                j=np.argmax(width)
                left,right=split_tensor(A,j+1)
                m=(lo[j]+hi[j])/2;l=lo.copy();h=hi.copy();l[j]=h[j]=m
                rec(lo,h,left,d+1);rec(l,hi,right,d+1);return
        counts[t]=counts.get(t,0)+1
    rec(np.zeros(6),np.ones(6),net,0)
    return dict(counts=counts,nodes=nn,minima=minval.tolist(),largest_D=maxr,depth=worst)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--beta',type=float,default=2*4**(-.2));p.add_argument('--cut',type=float,default=22.)
    p.add_argument('--depth',type=int,default=45);p.add_argument('--cap',type=int,default=120000);p.add_argument('--out',type=Path)
    a=p.parse_args();at=perf_counter()
    beta=a.beta;gamma=beta**(2/3)
    net,spec=build_floating(beta*np.eye(2),gamma*np.eye(3),a.cut)
    delta=np.sqrt(2+3*(2/3)**2)*abs(np.log(beta/(2*4**(-.2))))
    z=visit(net,a.depth,2.,delta,a.cap)
    z.update(beta=a.beta,cut=a.cut,degree=net.shape[1]-1,corner=net[(slice(None),)+(0,)*6].tolist(),
             initial=np.min(net,axis=(1,2,3,4,5,6)).tolist(),seconds=perf_counter()-at)
    if a.out:a.out.write_text(json.dumps(z,indent=2)+'\n')
    print(z,flush=True)
