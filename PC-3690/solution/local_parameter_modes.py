"""Locate weak symmetry-breaking modes for starts continued to the physical series."""
from argparse import ArgumentParser
from functools import lru_cache
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy.linalg import expm
from scipy.special import roots_laguerre

from ewald import charges,compound,examples,generic,X4,X5
from optimize import FRAME,compound_pullback,value_grad
from parameter_continuation import energy_gradient

OUT=Path(__file__).resolve().parent/'data/local_modes'
NODES,WEIGHTS=roots_laguerre(24)
PAIRS=[(i,j) for i in range(5) for j in range(i+1,5)]
I=np.eye(5)
FRAME2=np.array([(compound(I+T)-compound(I-T))/2 for T in FRAME])


def jtriple(order,x):
    # Positive Gauss-Laguerre quadrature on u=x(t-1).
    base=1+NODES/x[:,None]
    weighted=(WEIGHTS*base**(order-1))*(np.exp(-x)/x)[:,None]
    return weighted.sum(1),(weighted*base).sum(1),(weighted*base**2).sum(1)


def radial(q,rank,side,ell):
    u,w=(ell-1,4-ell) if not side else (4-ell,ell-1)
    if rank==1:
        x=np.pi*q
        from scipy.special import erfc
        e=np.exp(-x)
        A=e/x;B=(e+.5*np.sqrt(np.pi/x)*erfc(np.sqrt(x)))/x
        a=(e+A)/x;b=(e+1.5*B)/x
        aa=(e+2*a)/x;bb=(e+2.5*b)/x
        return u*A+w*B,-x*(u*a+w*b),x**2*(u*aa+w*bb)
    A=np.sqrt(q);x=2*np.pi*A
    J,J1,J2=jtriple(ell-1 if side else 4-ell,x)
    c=(ell-4)*(ell-1)/A
    return 2*c*J,-c*(J+x*J1),c*(3*J+3*x*J1+x**2*J2)/2


def build(h,area,vcut):
    C=np.linalg.cholesky(h).T
    banks=[]
    for side,G in enumerate((h,np.linalg.inv(h))):
        coord=C if not side else np.linalg.inv(C).T
        v,z,m=charges(G,area,vcut)
        for rank,rows,mult,matrix,gen in ((1,v,np.ones(len(v)),coord,FRAME),(2,z,m,compound(coord),FRAME2)):
            y=rows@matrix.T;q=np.sum(y*y,axis=1)
            unit=y/np.sqrt(q[:,None])
            dy=unit@gen
            rates=np.einsum('adk,dk->da',dy,unit)
            second=np.einsum('adk,bdk->dab',dy,dy,optimize=True)
            banks.append((rank,side,q,mult,rates,second))
    return banks


def normal(banks,ell):
    value=0.;g=np.zeros(14);A=np.zeros((14,14))
    for rank,side,q,m,first,second in banks:
        val,d,dd=radial(q,rank,side,ell)
        value+=m@val
        g+=(-1)**side*(m*d)@first
        A+=np.einsum('n,nij->ij',m*d,second)+first.T@((m*dd)[:,None]*first)
    return value,g,(A+A.T)/2


def physical_gradient(h,ell,area=3.6,vcut=9.5):
    inv=np.linalg.inv(h);M=np.zeros((5,5));value=0.
    for side,G in enumerate((h,inv)):
        v,z,m=charges(G,area,vcut)
        q=np.sum((v@G)*v,axis=1)
        a,b,_=radial(q,1,side,ell)
        X=v.T@((b/q)[:,None]*v)
        q=np.sum((z@compound(G))*z,axis=1)
        x,y,_=radial(q,2,side,ell)
        X+=compound_pullback(z.T@((m*y/q)[:,None]*z),G)
        value+=a.sum()+m@x;M+=-inv@X@inv if side else X
    return value,M


def benchmark():
    OUT.mkdir(exist_ok=True)
    G=generic();B=build(G,4.8,12.)
    times=[]
    for i in range(11):
        t=perf_counter();physical_gradient(G,3.375);times.append(perf_counter()-t)
    normerr=graderr=heserr=0.
    C=np.linalg.cholesky(G).T
    e=FRAME[2]+.3*FRAME[8];p=np.zeros(14);p[2]=1;p[8]=.3
    t=1.e-4
    for ell in (2.5,3.125,4.,4.5,5.,6.,8.):
        f,g,H=normal(B,ell);vals=[]
        for u in (-t,0.,t):
            Z=C.T@expm(u*e)@C
            v,M=physical_gradient(Z,ell,4.8,12.)
            gp=np.sum(M*(C.T@expm(u*e)@e@C))
            vals.append((v,gp))
        graderr=max(graderr,abs(vals[1][1]-p@g))
        heserr=max(heserr,abs((vals[2][1]-vals[0][1])/(2*t)-p@H@p))
        if ell in (5.,6.,8.):
            other,_=energy_gradient(G,int(ell),4.8,12.)
            normerr=max(normerr,abs(f-(ell-4)*(ell-1)*other))
    z=dict(median=float(np.median(times)),direct_gradient_error=graderr,finite_hessian_error=heserr,completed_check=normerr)
    (OUT/'benchmark.json').write_text(json.dumps(z,indent=2)+'\n');print(z,flush=True)


def survey():
    from scipy.optimize import brentq
    OUT.mkdir(exist_ok=True)
    out={}
    for name,H in examples().items():
        B=build(H,5.2,13.)
        def bounds_at(t):
            _,g,A=normal(B,t)
            return np.linalg.eigvalsh(A),np.linalg.norm(g)
        grid=np.linspace(2.5,12,77); vals=[];cross=[]
        gmax=0.
        for t in grid:
            a,g=bounds_at(t);vals.append(a);gmax=max(g,gmax)
        for i in range(1,len(grid)):
            ids=np.flatnonzero(np.sign(vals[i-1])!=np.sign(vals[i]))
            if len(ids):
                k=ids[len(ids)//2]
                r=brentq(lambda t:bounds_at(t)[0][k],grid[i-1],grid[i])
                cross.append(dict(parameter=r,modes=list(map(int,ids)),lower=float(grid[i-1]),upper=float(grid[i])))
        out[name]=dict(grid=grid.tolist(),eigenvalues=[v.tolist() for v in vals],crossings=cross,max_gradient=gmax)
        print(name,cross,flush=True)
    (OUT/'isolated_modes.json').write_text(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('--benchmark',action='store_true');a.add_argument('--survey',action='store_true')
    z=a.parse_args()
    if z.benchmark:benchmark()
    if z.survey:survey()
