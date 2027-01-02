"""Finite torus masks for necessary mixed-plane phases of a ternary projection."""
from itertools import product
import numpy as np
from flint import arb
from numba import njit


def masks(rows,N):
    if N==0:return np.zeros((1,2,1),np.uint64)
    assert N>=8 and not N&(N-1) and N**3<=2**25
    # Global inversion of all three coordinates preserves each distance.
    pts=2*np.indices((N//2,N,N),dtype=np.int16).reshape(3,-1)+1
    result=np.zeros((len(rows),N+2,pts.shape[1]//64),np.uint64)
    for j,row in enumerate(rows):
        a=np.asarray(row@pts,dtype=np.int32)%(2*N);w=np.minimum(a,2*N-a)
        for k in range(N+1):
            bit=np.packbits(w>=k,bitorder='little');result[j,k]=np.ascontiguousarray(bit).view(np.uint64)
    return result


def binary_rows():
    edges=np.linspace(55/64,1.15625,25);pending=[]
    for l,h in zip(edges[:-1],edges[1:]):
        for i in range(8):
            x=arb(i)/16;X=arb(i+1)/16
            b2=1/arb(l)+arb(h)*X**2
            if b2<arb(l):continue
            b3=1/arb(l)+arb(h)*(1-x)**2
            pending.append([h,np.nextafter(float(b2.upper()),np.inf),np.nextafter(float(b3.upper()),np.inf)])
    return np.array([v for i,v in enumerate(pending) if not any(i!=j and all(a<=b for a,b in zip(v,u)) and v!=u for j,u in enumerate(pending))])


@njit(cache=True)
def feasible_mesh(q,rows,grid,binary,area):
    n=grid.shape[1]-2;L=np.empty(len(rows),np.int64);H=np.empty(len(rows),np.int64)
    eps=1.e-10
    for k in range(len(binary)):
        valid=True
        for j in range(len(q)):
            s=q[j]/area+eps
            d1=max(0.,np.sqrt(max(0.,1.-binary[k,0]*s-eps))-eps)
            d2=max(0.,np.sqrt(max(0.,1.-binary[k,1]*s-eps))-eps)
            d3=max(0.,np.sqrt(max(0.,1.-binary[k,2]*s-eps))-eps)
            top=min(.5,1.-d2-d3+eps)
            if max(d1,d2,d3)>.5+eps or top<d1-eps:
                valid=False;break
            m=abs(rows[j,0])+abs(rows[j,1])+abs(rows[j,2])
            L[j]=max(0,int(np.ceil(2*n*d1-m-eps)))
            H[j]=min(n,int(np.floor(2*n*top+m+eps)))+1
        if not valid:continue
        for i in range(grid.shape[2]):
            bits=np.uint64(0xffffffffffffffff)
            for j in range(len(q)):
                bits&=grid[j,L[j],i]&(~grid[j,H[j],i])
                if not bits:break
            if bits:return True
    return False
