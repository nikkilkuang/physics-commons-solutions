"""Coarse directed gradient ranges from monotone derivative-table envelopes."""
import numpy as np
from numba import njit
from math import frexp

from flat_derivatives import get_scales
from kernel_table import FIRST,PARTS

# Each operation in this module uses binary64 to nearest, without fast-math.
# Positive products and sums in a single charge use at most 32 successive roundings.
SLACK=2.**-40

def scalar_bounds(g):
    n=len(g.table)-1
    values=np.zeros((4,2,n,4))
    for s in range(4):
        for o in range(2):
            for j,kind in enumerate(g.kinds[s]):
                if kind<0:continue
                l,h=g.weights[o,s,j]
                a=g.table[1:,kind,1,0];b=g.table[:-1,kind,1,1]
                for col,factor,raw,sign in ((0,max(l,0),a,-1),(1,max(h,0),b,1),
                                            (2,max(-h,0),a,-1),(3,max(-l,0),b,1)):
                    values[s,o,:,col]=np.nextafter(values[s,o,:,col]+np.nextafter(factor*raw,np.inf*sign),np.inf*sign)
    return values

@njit(cache=True)
def cell(q):
    m,e=frexp(q)
    k=e-1
    return (k-FIRST)*PARTS+int(2*m*PARTS)-PARTS

@njit(cache=True)
def scalar_screen(table,s,a,b,w,sc,dirs):
    nd=len(dirs);N=len(w)
    answer=np.zeros((2,nd,2));absolute=np.zeros((2,nd))
    for i in range(N):
        vl=np.zeros(nd);vh=np.zeros(nd);l=0.;h=0.
        for j in range(a.shape[1]):
            if b[i,j]==0:continue
            x=a[i,j]*sc[j,0];y=b[i,j]*sc[j,1]
            l+=x;h+=y
            for k in range(nd):
                t=dirs[k,j]
                if t>=0:vl[k]+=t*x;vh[k]+=t*y
                else:vl[k]+=t*y;vh[k]+=t*x
        guard=SLACK*(1+h)
        il=cell(l-guard);ih=cell(h+guard)
        assert il>=0 and ih<table.shape[2]
        for o in range(2):
            # f' is minus the signed sum in the table. Its negative and positive
            # parts each have their own monotone envelopes across the whole charge interval.
            dl=table[s,o,ih,2]-table[s,o,il,1]
            du=table[s,o,il,3]-table[s,o,ih,0]
            mag=1+table[s,o,il,1]+table[s,o,il,3]
            dl-=SLACK*mag;du+=SLACK*mag
            for k in range(nd):
                # Every entry of dirs has magnitude at most two.
                x=vl[k]-4*guard;y=vh[k]+4*guard
                l0=min(x*dl,x*du,y*dl,y*du)*w[i]
                h0=max(x*dl,x*du,y*dl,y*du)*w[i]
                answer[o,k,0]+=l0;answer[o,k,1]+=h0
                absolute[o,k]+=max(abs(l0),abs(h0))
    multiplier=(N+12)*2.**-49
    assert multiplier<.01
    for o in range(2):
        for k in range(nd):
            z=multiplier*(1+absolute[o,k])
            answer[o,k,0]-=z;answer[o,k,1]+=z
    return answer

def fast_gradient(g,tables,pack,lo,hi):
    # Coordinate directions and their pairwise differences or sums (fixed linear combinations).
    directions=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1],
                         [.5,.5,0],[.5,0,.5],[0,.5,.5],[.5,.5,.5]],float)
    ans=np.zeros((2,len(directions),2))
    for s,(a,b,w) in enumerate(pack[0]):
        ds=directions@np.array(g.f.slopes[s],float).T
        assert abs(ds).max()<=2 and max(w)<2**49
        sc=get_scales(g.f,s,lo,hi)
        z=scalar_screen(tables,s,a,b,w,sc,ds)
        ans[:,:,0]=np.nextafter(ans[:,:,0]+z[:,:,0],-np.inf)
        ans[:,:,1]=np.nextafter(ans[:,:,1]+z[:,:,1],np.inf)
    rad=pack[1][:,0,None]*abs(directions).sum(axis=1)
    ans[:,:,0]=np.nextafter(ans[:,:,0]-np.nextafter(rad,np.inf),-np.inf)
    ans[:,:,1]=np.nextafter(ans[:,:,1]+np.nextafter(rad,np.inf),np.inf)
    return ans
